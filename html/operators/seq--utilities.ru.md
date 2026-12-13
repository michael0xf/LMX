# Размеры, память и операции контейнеров

Размеры, память и операции контейнеров — библиотеки klib, stb и STC.

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `seq`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| klib | [Справка](../../docs/core_catalog/bindings/base_klib.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_klib.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L2488) | Контейнеры, хеш-таблицы, строки, сортировка и численные утилиты. |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_stb.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L5483) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| STC | [Справка](../../docs/core_catalog/bindings/base_stc.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_stc.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L5724) | Типизированные контейнеры, строки, представления и регулярные выражения. |

<a id="purpose-utilities"></a>
## Размеры, память и операции контейнеров

Служебные семейства обслуживают динамические массивы, битовые наборы, потоки BGZF и корутины. Математические функции рядом принимают собственные численные аргументы и не являются операциями изменения контейнера.

### Потоки BGZF

| Аргументы | Назначение и использование |
| --- | --- |
| `fp`, `mode`, `data`, `length`, `fd`, `fn`, `path`, `size` | Поток BGZF, байты и длина порции; delim выбирает границу строки. Pos/whence задаёт виртуальную позицию в сжатом потоке. |

- [`seq\bgzf_check_EOF`](../../docs/core_catalog/bindings/seq.lm2#L4252)

  Проверьте, присутствует ли маркер конца файла BGZF (EOF).

  **Результат:** 1, если присутствует EOF; 0, если нет или ошибка ввода-вывода

  **Форма вызова [`bgzf_check_EOF`](../../docs/core_catalog/bindings/seq.lm2#L4252):**

  ```lm2
  seq\klib\bgzf_check_EOF(input_fp)
  ```

  **Реализация C:** [bgzf.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-460)

  Источник: [bgzf.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-137) · [Адаптер LMX: seq.lm2:4245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4245) · [bgzf.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-143) · [Адаптер LMX: seq.lm2:4245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4245)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_87da63c2c0b7a463).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: bgzf.h:143 (klib: bgzf_check_EOF)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-143) · [Адаптер LMX: seq.lm2:4245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4245)

- [`seq\bgzf_close`](../../docs/core_catalog/bindings/seq.lm2#L4259)

  Закройте BGZF и освободите все связанные ресурсы.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`bgzf_close`](../../docs/core_catalog/bindings/seq.lm2#L4259):**

  ```lm2
  seq\klib\bgzf_close(input_fp)
  ```

  **Реализация C:** [bgzf.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-433)

  Источник: [bgzf.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-86) · [Адаптер LMX: seq.lm2:4245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4245) · [bgzf.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-92) · [Адаптер LMX: seq.lm2:4245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4245)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_f50ac6a22fbbccee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: bgzf.h:92 (klib: bgzf_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-92) · [Адаптер LMX: seq.lm2:4245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4245)

- [`seq\bgzf_dopen`](../../docs/core_catalog/bindings/seq.lm2#L3214)

  Откройте существующий file descriptor для чтения или записи.

  **Результат:** обработчик файлов BGZF; 0 при ошибке

  **Форма вызова [`bgzf_dopen`](../../docs/core_catalog/bindings/seq.lm2#L3214):**

  ```lm2
  seq\klib\bgzf_dopen(input_fd input_mode)
  ```

  **Реализация C:** [bgzf.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-154)

  Источник: [bgzf.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-69) · [Адаптер LMX: seq.lm2:3204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3204) · [bgzf.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-77) · [Адаптер LMX: seq.lm2:3204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3204)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_485ef2424e2c4cf8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: bgzf.h:77 (klib: bgzf_dopen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-77) · [Адаптер LMX: seq.lm2:3204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3204)

- [`seq\bgzf_flush`](../../docs/core_catalog/bindings/seq.lm2#L4265)

  Запишите данные из buffer в файл.

  **Форма вызова [`bgzf_flush`](../../docs/core_catalog/bindings/seq.lm2#L4265):**

  ```lm2
  seq\klib\bgzf_flush(input_fp)
  ```

  **Реализация C:** [bgzf.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-391)

  Источник: [bgzf.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-114) · [Адаптер LMX: seq.lm2:4245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4245) · [bgzf.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-117) · [Адаптер LMX: seq.lm2:4245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4245)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_ebd7fe240f351982).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: bgzf.h:117 (klib: bgzf_flush)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-117) · [Адаптер LMX: seq.lm2:4245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4245)

- [`seq\bgzf_flush_try`](../../docs/core_catalog/bindings/seq.lm2#L3500)

  Сбросить файл, если оставшийся размер buffer меньше _size_.

  **Форма вызова [`bgzf_flush_try`](../../docs/core_catalog/bindings/seq.lm2#L3500):**

  ```lm2
  seq\klib\bgzf_flush_try(input_fp input_size)
  ```

  **Реализация C:** [bgzf.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-407)

  Источник: [bgzf.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-165) · [Адаптер LMX: seq.lm2:3492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3492) · [bgzf.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-168) · [Адаптер LMX: seq.lm2:3492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3492)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_56fe30f9a753d09e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: bgzf.h:168 (klib: bgzf_flush_try)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-168) · [Адаптер LMX: seq.lm2:3492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3492)

- [`seq\bgzf_getc`](../../docs/core_catalog/bindings/seq.lm2#L4272)

  Прочитайте один byte из файла BGZF. Это быстрее, чем bgzf_read().

  **Результат:** чтение byte; -1 о конце файла или ошибке

  **Форма вызова [`bgzf_getc`](../../docs/core_catalog/bindings/seq.lm2#L4272):**

  ```lm2
  seq\klib\bgzf_getc(input_fp)
  ```

  **Реализация C:** [bgzf.c:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-505)

  Источник: [bgzf.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-170) · [Адаптер LMX: seq.lm2:4245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4245) · [bgzf.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-175) · [Адаптер LMX: seq.lm2:4245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4245)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_81ab0deea6128d3d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: bgzf.h:175 (klib: bgzf_getc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-175) · [Адаптер LMX: seq.lm2:4245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4245)

- [`seq\bgzf_getline`](../../docs/core_catalog/bindings/seq.lm2#L3487)

  Прочитайте одну строку из файла BGZF. Это быстрее, чем bgzf_getc().

  **Результат:** длина string; 0 в конце файла; отрицательный результат по ошибке

  **Форма вызова [`bgzf_getline`](../../docs/core_catalog/bindings/seq.lm2#L3487):**

  ```lm2
  seq\klib\bgzf_getline(input_fp input_delim input_str)
  ```

  **Реализация C:** [bgzf.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-525)

  Источник: [bgzf.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-177) · [Адаптер LMX: seq.lm2:3476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3476) · [bgzf.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-185) · [Адаптер LMX: seq.lm2:3476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3476)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_349a1e80170a7bc3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: bgzf.h:185 (klib: bgzf_getline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-185) · [Адаптер LMX: seq.lm2:3476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3476)

- [`seq\bgzf_is_bgzf`](../../docs/core_catalog/bindings/seq.lm2#L2530)

  Проверьте, имеет ли файл format BGZF.

  **Результат:** 1, если _fn_ равен BGZF; 0 , если нет или ошибка ввода-вывода

  **Форма вызова [`bgzf_is_bgzf`](../../docs/core_catalog/bindings/seq.lm2#L2530):**

  ```lm2
  seq\klib\bgzf_is_bgzf(input_fn)
  ```

  <a id="worked-capi_95c28d4ddeed065c"></a>
  **Пример на LMX · `bgzf_is_bgzf`**

  Сохраним ответ `bgzf_is_bgzf` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  int: flag := seq\klib\bgzf_is_bgzf(fn)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [bgzf.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-493)

  Источник: [bgzf.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-145) · [Адаптер LMX: seq.lm2:2523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2523) · [bgzf.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-151) · [Адаптер LMX: seq.lm2:2523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2523)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_95c28d4ddeed065c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: bgzf.h:151 (klib: bgzf_is_bgzf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-151) · [Адаптер LMX: seq.lm2:2523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2523)

- [`seq\bgzf_open`](../../docs/core_catalog/bindings/seq.lm2#L2551)

  Откройте указанный файл для чтения или записи.

  **Форма вызова [`bgzf_open`](../../docs/core_catalog/bindings/seq.lm2#L2551):**

  ```lm2
  seq\klib\bgzf_open(input_path input_mode)
  ```

  **Реализация C:** [bgzf.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-137)

  Источник: [bgzf.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-81) · [Адаптер LMX: seq.lm2:2543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2543) · [bgzf.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-84) · [Адаптер LMX: seq.lm2:2543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2543)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_d8853ded5ecc1cf0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: bgzf.h:84 (klib: bgzf_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-84) · [Адаптер LMX: seq.lm2:2543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2543)

- [`seq\bgzf_read`](../../docs/core_catalog/bindings/seq.lm2#L3516)

  Считайте до _length_ byte из файла, хранящегося в _data_.

  **Результат:** количество фактически прочитанных byte; 0 при конце файла и -1 при ошибке.

  **Форма вызова [`bgzf_read`](../../docs/core_catalog/bindings/seq.lm2#L3516):**

  ```lm2
  seq\klib\bgzf_read(input_fp input_data input_length)
  ```

  **Реализация C:** [bgzf.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-363)

  Источник: [bgzf.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-94) · [Адаптер LMX: seq.lm2:3505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3505) · [bgzf.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-102) · [Адаптер LMX: seq.lm2:3505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3505)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_82e5a7ae726769ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: bgzf.h:102 (klib: bgzf_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-102) · [Адаптер LMX: seq.lm2:3505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3505)

- [`seq\bgzf_read_block`](../../docs/core_catalog/bindings/seq.lm2#L4278)

  Прочтите следующий блок BGZF.

  **Форма вызова [`bgzf_read_block`](../../docs/core_catalog/bindings/seq.lm2#L4278):**

  ```lm2
  seq\klib\bgzf_read_block(input_fp)
  ```

  **Реализация C:** [bgzf.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-328)

  Источник: [bgzf.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-187) · [Адаптер LMX: seq.lm2:4245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4245) · [bgzf.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-190) · [Адаптер LMX: seq.lm2:4245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4245)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_787f4bf5c702b0f4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: bgzf.h:190 (klib: bgzf_read_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-190) · [Адаптер LMX: seq.lm2:4245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4245)

- [`seq\bgzf_seek`](../../docs/core_catalog/bindings/seq.lm2#L3471)

  Установите файл для чтения из местоположения, указанного _pos_.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`bgzf_seek`](../../docs/core_catalog/bindings/seq.lm2#L3471):**

  ```lm2
  seq\klib\bgzf_seek(input_fp input_pos input_whence)
  ```

  **Реализация C:** [bgzf.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-472)

  Источник: [bgzf.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-127) · [Адаптер LMX: seq.lm2:3460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3460) · [bgzf.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-135) · [Адаптер LMX: seq.lm2:3460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3460)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_193863d0615ac20f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: bgzf.h:135 (klib: bgzf_seek)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-135) · [Адаптер LMX: seq.lm2:3460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3460)

- [`seq\bgzf_write`](../../docs/core_catalog/bindings/seq.lm2#L3443)

  Запишите _length_ byte из _data_ в файл.

  **Результат:** количество фактически записанных byte; -1 при ошибке

  **Форма вызова [`bgzf_write`](../../docs/core_catalog/bindings/seq.lm2#L3443):**

  ```lm2
  seq\klib\bgzf_write(input_fp input_data input_length)
  ```

  **Реализация C:** [bgzf.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-414)

  Источник: [bgzf.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-104) · [Адаптер LMX: seq.lm2:3432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3432) · [bgzf.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-112) · [Адаптер LMX: seq.lm2:3432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3432)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_bbe2962e08dbdaca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: bgzf.h:112 (klib: bgzf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-112) · [Адаптер LMX: seq.lm2:3432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3432)

### Размеры и память контейнеров

| Аргументы | Назначение и использование |
| --- | --- |
| `a` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `a`, `elemsize`, `key`, `keysize`, `str`, `keyoffset`, `addlen`, `min_cap` | Размер элемента, ключ и его размещение в записи либо строковые диапазоны. Addlen/min_cap задают увеличение и минимальную ёмкость контейнера. |

- [`seq\c_next_pow2`](../../docs/core_catalog/bindings/seq.lm2#L6083)

  получить следующую степень двойки

  **Форма вызова [`c_next_pow2`](../../docs/core_catalog/bindings/seq.lm2#L6083):**

  ```lm2
  seq\stc\c_next_pow2(input_n)
  ```

  **Реализация в заголовке:** [common.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=ru#line-285) · [Адаптер LMX: seq.lm2:6077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6077)

  Источник: [common.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=ru#line-284) · [Адаптер LMX: seq.lm2:6077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6077) · [common.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=ru#line-285) · [Адаптер LMX: seq.lm2:6077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6077)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_0053192868758f75).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\c_popcount`](../../docs/core_catalog/bindings/seq.lm2#L7305)

  Аналогично boost::dynamic_bitset / std::bitset

  **Форма вызова [`c_popcount`](../../docs/core_catalog/bindings/seq.lm2#L7305):**

  ```lm2
  seq\stc\c_popcount(input_x)
  ```

  <a id="worked-capi_661e888bfe3d7e20"></a>
  **Пример на LMX · `c_popcount`**

  Сравним результат `c_popcount` с порогом 16, включая саму границу.

  ```lm2
  int: measured := seq\stc\c_popcount(x)
  int: atLeast16 := measured >= 16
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

  **Реализация в заголовке — варианты исходников:** [cbits.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-73) · [Адаптер LMX: seq.lm2:7299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7299) · [cbits.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-75) · [Адаптер LMX: seq.lm2:7299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7299) · [cbits.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-77) · [Адаптер LMX: seq.lm2:7299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7299)

  Источник: [cbits.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-23) · [Адаптер LMX: seq.lm2:7299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7299) · [cbits.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-73) · [Адаптер LMX: seq.lm2:7299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7299)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_661e888bfe3d7e20).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\c_strnstrn`](../../docs/core_catalog/bindings/seq.lm2#L6176)

  **Форма вызова [`c_strnstrn`](../../docs/core_catalog/bindings/seq.lm2#L6176):**

  ```lm2
  seq\stc\c_strnstrn(input_str input_slen input_needle input_nlen)
  ```

  **Реализация в заголовке:** [common.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=ru#line-296) · [Адаптер LMX: seq.lm2:6165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6165)

  Источник: [common.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=ru#line-296) · [Адаптер LMX: seq.lm2:6165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6165)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_1551b2ca9031f033).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\stbds_arrfreef`](../../docs/core_catalog/bindings/seq.lm2#L5662)

  **Форма вызова [`stbds_arrfreef`](../../docs/core_catalog/bindings/seq.lm2#L5662):**

  ```lm2
  seq\stb\stbds_arrfreef(input_a)
  ```

  **Реализация в заголовке:** [stb_ds.h:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-855) · [Адаптер LMX: seq.lm2:5658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5658)

  Источник: [stb_ds.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-535) · [Адаптер LMX: seq.lm2:5658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5658) · [stb_ds.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-535) · [Адаптер LMX: seq.lm2:5658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5658)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_5af6aae7126dd558).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`seq\stbds_arrgrowf`](../../docs/core_catalog/bindings/seq.lm2#L5608)

  Реализация stbds_arr

  **Форма вызова [`stbds_arrgrowf`](../../docs/core_catalog/bindings/seq.lm2#L5608):**

  ```lm2
  seq\stb\stbds_arrgrowf(input_a input_elemsize input_addlen input_min_cap)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  int *prev_allocs[65536];
  int num_prev;

  </details>

  **Реализация в заголовке:** [stb_ds.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-819) · [Адаптер LMX: seq.lm2:5596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5596)

  Источник: [stb_ds.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-812) · [Адаптер LMX: seq.lm2:5596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5596) · [stb_ds.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-534) · [Адаптер LMX: seq.lm2:5596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5596)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_1c35c966fdd19f62).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`seq\stbds_hmdel_key`](../../docs/core_catalog/bindings/seq.lm2#L5576)

  **Форма вызова [`stbds_hmdel_key`](../../docs/core_catalog/bindings/seq.lm2#L5576):**

  ```lm2
  seq\stb\stbds_hmdel_key(input_a input_elemsize input_key input_keysize input_keyoffset input_mode)
  ```

  **Реализация в заголовке:** [stb_ds.h:1512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1512) · [Адаптер LMX: seq.lm2:5561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5561)

  Источник: [stb_ds.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-541) · [Адаптер LMX: seq.lm2:5561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5561) · [stb_ds.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-541) · [Адаптер LMX: seq.lm2:5561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5561)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_54e384ec538dab20).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`seq\stbds_hmfree_func`](../../docs/core_catalog/bindings/seq.lm2#L5509)

  **Форма вызова [`stbds_hmfree_func`](../../docs/core_catalog/bindings/seq.lm2#L5509):**

  ```lm2
  seq\stb\stbds_hmfree_func(input_p input_elemsize)
  ```

  **Реализация в заголовке:** [stb_ds.h:1273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1273) · [Адаптер LMX: seq.lm2:5503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5503)

  Источник: [stb_ds.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-536) · [Адаптер LMX: seq.lm2:5503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5503) · [stb_ds.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-536) · [Адаптер LMX: seq.lm2:5503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5503)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_e05defe3141c41e9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`seq\stbds_hmget_key`](../../docs/core_catalog/bindings/seq.lm2#L5527)

  **Форма вызова [`stbds_hmget_key`](../../docs/core_catalog/bindings/seq.lm2#L5527):**

  ```lm2
  seq\stb\stbds_hmget_key(input_a input_elemsize input_key input_keysize input_mode)
  ```

  **Реализация в заголовке:** [stb_ds.h:1362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1362) · [Адаптер LMX: seq.lm2:5514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5514)

  Источник: [stb_ds.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-537) · [Адаптер LMX: seq.lm2:5514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5514) · [stb_ds.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-537) · [Адаптер LMX: seq.lm2:5514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5514)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_f794267d886a135f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`seq\stbds_hmget_key_ts`](../../docs/core_catalog/bindings/seq.lm2#L5556)

  **Форма вызова [`stbds_hmget_key_ts`](../../docs/core_catalog/bindings/seq.lm2#L5556):**

  ```lm2
  seq\stb\stbds_hmget_key_ts(input_a input_elemsize input_key input_keysize input_temp input_mode)
  ```

  **Реализация в заголовке:** [stb_ds.h:1327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1327) · [Адаптер LMX: seq.lm2:5541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5541)

  Источник: [stb_ds.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-538) · [Адаптер LMX: seq.lm2:5541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5541) · [stb_ds.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-538) · [Адаптер LMX: seq.lm2:5541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5541)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_5ddb6bd12218d75c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`seq\stbds_hminit_impl`](../../docs/core_catalog/bindings/seq.lm2#L5493)

  **Форма вызова [`stbds_hminit_impl`](../../docs/core_catalog/bindings/seq.lm2#L5493):**

  ```lm2
  seq\stb\stbds_hminit_impl(input_a input_elemsize)
  ```

  **Реализация в заголовке:** [stb_ds.h:1349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1349) · [Адаптер LMX: seq.lm2:5486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5486)

  Источник: [stb_ds.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-543) · [Адаптер LMX: seq.lm2:5486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5486) · [stb_ds.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-543) · [Адаптер LMX: seq.lm2:5486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5486)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_9d091ee7573457a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`seq\stbds_hmput_default`](../../docs/core_catalog/bindings/seq.lm2#L5499)

  **Форма вызова [`stbds_hmput_default`](../../docs/core_catalog/bindings/seq.lm2#L5499):**

  ```lm2
  seq\stb\stbds_hmput_default(input_a input_elemsize)
  ```

  **Реализация в заголовке:** [stb_ds.h:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1376) · [Адаптер LMX: seq.lm2:5486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5486)

  Источник: [stb_ds.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-539) · [Адаптер LMX: seq.lm2:5486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5486) · [stb_ds.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-539) · [Адаптер LMX: seq.lm2:5486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5486)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_1f2a5c9bca062d35).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`seq\stbds_hmput_key`](../../docs/core_catalog/bindings/seq.lm2#L5536)

  **Форма вызова [`stbds_hmput_key`](../../docs/core_catalog/bindings/seq.lm2#L5536):**

  ```lm2
  seq\stb\stbds_hmput_key(input_a input_elemsize input_key input_keysize input_mode)
  ```

  **Реализация в заголовке:** [stb_ds.h:1393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1393) · [Адаптер LMX: seq.lm2:5514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5514)

  Источник: [stb_ds.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-540) · [Адаптер LMX: seq.lm2:5514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5514) · [stb_ds.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-540) · [Адаптер LMX: seq.lm2:5514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5514)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_657ae7af41d95dd2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`seq\stbds_shmode_func`](../../docs/core_catalog/bindings/seq.lm2#L5644)

  **Форма вызова [`stbds_shmode_func`](../../docs/core_catalog/bindings/seq.lm2#L5644):**

  ```lm2
  seq\stb\stbds_shmode_func(input_elemsize input_mode)
  ```

  **Реализация в заголовке:** [stb_ds.h:1501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1501) · [Адаптер LMX: seq.lm2:5637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5637)

  Источник: [stb_ds.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-542) · [Адаптер LMX: seq.lm2:5637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5637) · [stb_ds.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-542) · [Адаптер LMX: seq.lm2:5637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5637)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_1c0923d7e39681fe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`seq\stbds_stralloc`](../../docs/core_catalog/bindings/seq.lm2#L5632)

  **Форма вызова [`stbds_stralloc`](../../docs/core_catalog/bindings/seq.lm2#L5632):**

  ```lm2
  seq\stb\stbds_stralloc(input_a input_str)
  ```

  **Реализация в заголовке:** [stb_ds.h:1591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1591) · [Адаптер LMX: seq.lm2:5625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5625)

  Источник: [stb_ds.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-523) · [Адаптер LMX: seq.lm2:5625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5625) · [stb_ds.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-523) · [Адаптер LMX: seq.lm2:5625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5625)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_c0df1e39f82fde06).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`seq\stbds_strreset`](../../docs/core_catalog/bindings/seq.lm2#L5671)

  **Форма вызова [`stbds_strreset`](../../docs/core_catalog/bindings/seq.lm2#L5671):**

  ```lm2
  seq\stb\stbds_strreset(input_a)
  ```

  **Реализация в заголовке:** [stb_ds.h:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1639) · [Адаптер LMX: seq.lm2:5667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5667)

  Источник: [stb_ds.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-524) · [Адаптер LMX: seq.lm2:5667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5667) · [stb_ds.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-524) · [Адаптер LMX: seq.lm2:5667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5667)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_893096e1f030d522).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`seq\stbds_unit_tests`](../../docs/core_catalog/bindings/seq.lm2#L5653)

  нужно #define STBDS_UNIT_TESTS, чтобы вызвать это

  **Форма вызова [`stbds_unit_tests`](../../docs/core_catalog/bindings/seq.lm2#L5653):**

  ```lm2
  seq\stb\stbds_unit_tests()
  ```

  **Реализация в заголовке:** [stb_ds.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1682) · [Адаптер LMX: seq.lm2:5648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5648)

  Источник: [stb_ds.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-526) · [Адаптер LMX: seq.lm2:5648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5648) · [stb_ds.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-527) · [Адаптер LMX: seq.lm2:5648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5648)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_361fda3e73429a48).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

### Битовые наборы

| Аргументы | Назначение и использование |
| --- | --- |
| `self` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `self`, `other`, `size`, `value`, `pattern` | Битовый набор, второй набор для операции, число битов и значение заполнения/битовый шаблон. |

- [`seq\cbits_clone`](../../docs/core_catalog/bindings/seq.lm2#L5752)

  **Форма вызова [`cbits_clone`](../../docs/core_catalog/bindings/seq.lm2#L5752):**

  ```lm2
  seq\stc\cbits_clone(input_other)
  ```

  **Реализация в заголовке:** [cbits.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-169) · [Адаптер LMX: seq.lm2:5747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5747)

  Источник: [cbits.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-169) · [Адаптер LMX: seq.lm2:5747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5747)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_b7675553e296f0df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cbits_copy`](../../docs/core_catalog/bindings/seq.lm2#L6467)

  **Форма вызова [`cbits_copy`](../../docs/core_catalog/bindings/seq.lm2#L6467):**

  ```lm2
  seq\stc\cbits_copy(input_self input_other)
  ```

  **Реализация в заголовке:** [cbits.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-175) · [Адаптер LMX: seq.lm2:6460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6460)

  Источник: [cbits.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-175) · [Адаптер LMX: seq.lm2:6460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6460)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_1ae857ae22428f05).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cbits_drop`](../../docs/core_catalog/bindings/seq.lm2#L6967)

  **Форма вызова [`cbits_drop`](../../docs/core_catalog/bindings/seq.lm2#L6967):**

  ```lm2
  seq\stc\cbits_drop(input_self)
  ```

  **Реализация в заголовке:** [cbits.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-158) · [Адаптер LMX: seq.lm2:6963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6963)

  Источник: [cbits.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-158) · [Адаптер LMX: seq.lm2:6963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6963)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_44a79a73547eb73d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cbits_move`](../../docs/core_catalog/bindings/seq.lm2#L6959)

  **Форма вызова [`cbits_move`](../../docs/core_catalog/bindings/seq.lm2#L6959):**

  ```lm2
  seq\stc\cbits_move(input_self)
  ```

  **Реализация в заголовке:** [cbits.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-203) · [Адаптер LMX: seq.lm2:6954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6954)

  Источник: [cbits.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-203) · [Адаптер LMX: seq.lm2:6954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6954)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_f95f33144e9950e9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cbits_resize`](../../docs/core_catalog/bindings/seq.lm2#L6433)

  **Форма вызова [`cbits_resize`](../../docs/core_catalog/bindings/seq.lm2#L6433):**

  ```lm2
  seq\stc\cbits_resize(input_self input_size input_value)
  ```

  **Реализация в заголовке:** [cbits.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-184) · [Адаптер LMX: seq.lm2:6424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6424)

  Источник: [cbits.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-184) · [Адаптер LMX: seq.lm2:6424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6424)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_689b62b5f0aafd67).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cbits_size`](../../docs/core_catalog/bindings/seq.lm2#L7009)

  **Форма вызова [`cbits_size`](../../docs/core_catalog/bindings/seq.lm2#L7009):**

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

  **Реализация в заголовке:** [cbits.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-159) · [Адаптер LMX: seq.lm2:7004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7004)

  Источник: [cbits.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-159) · [Адаптер LMX: seq.lm2:7004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7004)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_19dd638b323e7de6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cbits_take`](../../docs/core_catalog/bindings/seq.lm2#L6419)

  **Форма вызова [`cbits_take`](../../docs/core_catalog/bindings/seq.lm2#L6419):**

  ```lm2
  seq\stc\cbits_take(input_self input_other)
  ```

  **Реализация в заголовке:** [cbits.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-161) · [Адаптер LMX: seq.lm2:6412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6412)

  Источник: [cbits.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-161) · [Адаптер LMX: seq.lm2:6412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6412)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_114a3aa02750057c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cbits_with_pattern`](../../docs/core_catalog/bindings/seq.lm2#L6215)

  **Форма вызова [`cbits_with_pattern`](../../docs/core_catalog/bindings/seq.lm2#L6215):**

  ```lm2
  seq\stc\cbits_with_pattern(input_size input_pattern)
  ```

  **Реализация в заголовке:** [cbits.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-215) · [Адаптер LMX: seq.lm2:6208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6208)

  Источник: [cbits.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-215) · [Адаптер LMX: seq.lm2:6208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6208)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_35d64d94bfc95728).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cbits_with_size`](../../docs/core_catalog/bindings/seq.lm2#L6203)

  **Форма вызова [`cbits_with_size`](../../docs/core_catalog/bindings/seq.lm2#L6203):**

  ```lm2
  seq\stc\cbits_with_size(input_size input_value)
  ```

  **Реализация в заголовке:** [cbits.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-209) · [Адаптер LMX: seq.lm2:6196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6196)

  Источник: [cbits.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-209) · [Адаптер LMX: seq.lm2:6196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6196)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_ea60dd8195a9ff88).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

### Корутины, время и ожидание

| Аргументы | Назначение и использование |
| --- | --- |
| `tm`, `sec`, `arg1`, `co` | Состояние coroutine или таймера и интервал в секундах. В Sleep arg1 задаёт миллисекунды; в GetSystemTimeAsFileTime — место для времени FILETIME. |

- [`seq\GetSystemTimeAsFileTime`](../../docs/core_catalog/bindings/seq.lm2#L7210)

  **Форма вызова [`GetSystemTimeAsFileTime`](../../docs/core_catalog/bindings/seq.lm2#L7210):**

  ```lm2
  seq\stc\GetSystemTimeAsFileTime(input_arg1)
  ```

  Источник: [coroutine.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-375) · [Адаптер LMX: seq.lm2:7205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7205)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_9130f56d572409ce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\Sleep`](../../docs/core_catalog/bindings/seq.lm2#L7315)

  **Форма вызова [`Sleep`](../../docs/core_catalog/bindings/seq.lm2#L7315):**

  ```lm2
  seq\stc\Sleep(input_arg1)
  ```

  Источник: [coroutine.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-376) · [Адаптер LMX: seq.lm2:7310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7310)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_814d56ceb7aedb7d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cco_restart_timer`](../../docs/core_catalog/bindings/seq.lm2#L6999)

  **Форма вызова [`cco_restart_timer`](../../docs/core_catalog/bindings/seq.lm2#L6999):**

  ```lm2
  seq\stc\cco_restart_timer(input_tm)
  ```

  **Реализация в заголовке:** [coroutine.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-415) · [Адаптер LMX: seq.lm2:6995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6995)

  Источник: [coroutine.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-415) · [Адаптер LMX: seq.lm2:6995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6995)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_cf8202c195d3cbf8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cco_sleep_sec`](../../docs/core_catalog/bindings/seq.lm2#L6038)

  **Форма вызова [`cco_sleep_sec`](../../docs/core_catalog/bindings/seq.lm2#L6038):**

  ```lm2
  seq\stc\cco_sleep_sec(input_sec)
  ```

  **Реализация в заголовке — варианты исходников:** [coroutine.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-384) · [Адаптер LMX: seq.lm2:6034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6034) · [coroutine.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-395) · [Адаптер LMX: seq.lm2:6034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6034)

  Источник: [coroutine.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-384) · [Адаптер LMX: seq.lm2:6034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6034)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_b3d1291644c6a3f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cco_start_timer_sec`](../../docs/core_catalog/bindings/seq.lm2#L6478)

  **Форма вызова [`cco_start_timer_sec`](../../docs/core_catalog/bindings/seq.lm2#L6478):**

  ```lm2
  seq\stc\cco_start_timer_sec(input_tm input_sec)
  ```

  **Реализация в заголовке:** [coroutine.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-410) · [Адаптер LMX: seq.lm2:6472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6472)

  Источник: [coroutine.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-410) · [Адаптер LMX: seq.lm2:6472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6472)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_36502cebfb22ad23).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cco_taskrunner`](../../docs/core_catalog/bindings/seq.lm2#L7220)

  **Форма вызова [`cco_taskrunner`](../../docs/core_catalog/bindings/seq.lm2#L7220):**

  ```lm2
  seq\stc\cco_taskrunner(input_co)
  ```

  **Реализация в заголовке:** [coroutine.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-258) · [Адаптер LMX: seq.lm2:7215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7215)

  Источник: [coroutine.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-241) · [Адаптер LMX: seq.lm2:7215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7215)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_74261830af78f0a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cco_time`](../../docs/core_catalog/bindings/seq.lm2#L6923)

  64-битовое значение, представляющее 1/10-е использование с января 1 1601, 00:00 UTC

  **Форма вызова [`cco_time`](../../docs/core_catalog/bindings/seq.lm2#L6923):**

  ```lm2
  seq\stc\cco_time()
  ```

  <a id="worked-capi_5dce750745df44fd"></a>
  **Пример на LMX · `cco_time`**

  Измерим отклонение результата `cco_time` от опорного значения `reference`.

  ```lm2
  double: observed := seq\stc\cco_time()
  double: difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация в заголовке — варианты исходников:** [coroutine.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-378) · [Адаптер LMX: seq.lm2:6917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6917) · [coroutine.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-389) · [Адаптер LMX: seq.lm2:6917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6917)

  Источник: [coroutine.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-378) · [Адаптер LMX: seq.lm2:6917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6917)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_5dce750745df44fd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cco_timer_elapsed_sec`](../../docs/core_catalog/bindings/seq.lm2#L6977)

  **Форма вызова [`cco_timer_elapsed_sec`](../../docs/core_catalog/bindings/seq.lm2#L6977):**

  ```lm2
  seq\stc\cco_timer_elapsed_sec(input_tm)
  ```

  **Реализация в заголовке:** [coroutine.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-423) · [Адаптер LMX: seq.lm2:6972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6972)

  Источник: [coroutine.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-423) · [Адаптер LMX: seq.lm2:6972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6972)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_283d1f997ad006b6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cco_timer_expired`](../../docs/core_catalog/bindings/seq.lm2#L6991)

  **Форма вызова [`cco_timer_expired`](../../docs/core_catalog/bindings/seq.lm2#L6991):**

  ```lm2
  seq\stc\cco_timer_expired(input_tm)
  ```

  **Реализация в заголовке:** [coroutine.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-419) · [Адаптер LMX: seq.lm2:6986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6986)

  Источник: [coroutine.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-419) · [Адаптер LMX: seq.lm2:6986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6986)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_9849480239cc5025).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\cco_timer_remaining_sec`](../../docs/core_catalog/bindings/seq.lm2#L6982)

  **Форма вызова [`cco_timer_remaining_sec`](../../docs/core_catalog/bindings/seq.lm2#L6982):**

  ```lm2
  seq\stc\cco_timer_remaining_sec(input_tm)
  ```

  **Реализация в заголовке:** [coroutine.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-427) · [Адаптер LMX: seq.lm2:6972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6972)

  Источник: [coroutine.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-427) · [Адаптер LMX: seq.lm2:6972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6972)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_c101cba45f4f8ac1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

### Математические и статистические помощники

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `n`, `x`, `k`, `func`, `size`, `data`, `a`, `b` | Численные аргументы, размер данных и требуемая точность. Func/data задают вычисляемую функцию и её состояние; xmin принимает найденную точку минимума. |
| `km`, `kba`, `text`, `argv`, `fp`, `ptr`, `fd`, `mode` | Аллокатор/объект данных, файловый источник или аргументы служебного парсера; suffix_array и n_threads задают выходной индекс и число потоков соответствующего алгоритма. |

- [`seq\coption_get`](../../docs/core_catalog/bindings/seq.lm2#L6610)

  **Результат:** ASCII val для короткого опциона; longopt.val для длинного опциона; -1, если argv[] полностью обработан; '?' для неизвестной опции или неоднозначной длинной опции; ':', если argument опции отсутствует

  **Форма вызова [`coption_get`](../../docs/core_catalog/bindings/seq.lm2#L6610):**

  ```lm2
  seq\stc\coption_get(input_opt input_argc input_argv input_shortopts input_longopts)
  ```

  **Реализация в заголовке:** [coption.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=ru#line-108) · [Адаптер LMX: seq.lm2:6593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6593)

  Источник: [coption.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=ru#line-103) · [Адаптер LMX: seq.lm2:6593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6593) · [coption.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=ru#line-108) · [Адаптер LMX: seq.lm2:6593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6593)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_e923c076bc8143ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\coption_init`](../../docs/core_catalog/bindings/seq.lm2#L6914)

  **Форма вызова [`coption_init`](../../docs/core_catalog/bindings/seq.lm2#L6914):**

  ```lm2
  seq\stc\coption_init()
  ```

  **Реализация в заголовке:** [coption.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=ru#line-89) · [Адаптер LMX: seq.lm2:6909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6909)

  Источник: [coption.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=ru#line-89) · [Адаптер LMX: seq.lm2:6909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6909)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_f228e61d8d6ee2da).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\coption_permute_`](../../docs/core_catalog/bindings/seq.lm2#L6098)

  переместить argv[j] на n элементов влево

  **Форма вызова [`coption_permute_`](../../docs/core_catalog/bindings/seq.lm2#L6098):**

  ```lm2
  seq\stc\coption_permute_(input_argv input_j input_n)
  ```

  **Реализация в заголовке:** [coption.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=ru#line-95) · [Адаптер LMX: seq.lm2:6088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6088)

  Источник: [coption.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=ru#line-94) · [Адаптер LMX: seq.lm2:6088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6088) · [coption.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=ru#line-95) · [Адаптер LMX: seq.lm2:6088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6088)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_f805820a4f496ba2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Обобщённое программирование](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BE%D0%B1%D1%89%D1%91%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: stc](https://github.com/stclib/STC)

- [`seq\kba_alloc`](../../docs/core_catalog/bindings/seq.lm2#L3612)

  Выделить memory из заблокированной arena

  **Результат:** pointer на memory об успехе; NULL при недостаточности memory или когда len превышает длину блока

  **Форма вызова [`kba_alloc`](../../docs/core_catalog/bindings/seq.lm2#L3612):**

  ```lm2
  seq\klib\kba_alloc(input_kba input_len input_aln)
  ```

  **Реализация C:** [kbarena.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=ru#line-62)

  Источник: [kbarena.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=ru#line-22) · [Адаптер LMX: seq.lm2:3601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3601) · [kbarena.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=ru#line-31) · [Адаптер LMX: seq.lm2:3601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3601)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_2b30ff58570fae00).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kba_capacity`](../../docs/core_catalog/bindings/seq.lm2#L2574)

  Получить емкость в byte

  **Форма вызова [`kba_capacity`](../../docs/core_catalog/bindings/seq.lm2#L2574):**

  ```lm2
  seq\klib\kba_capacity(input_ba_)
  ```

  **Реализация C:** [kbarena.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=ru#line-52)

  Источник: [kbarena.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=ru#line-39) · [Адаптер LMX: seq.lm2:2567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2567) · [kbarena.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=ru#line-40) · [Адаптер LMX: seq.lm2:2567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2567)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_f6d2f072a45130d1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kba_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4195)

  Уничтожить заблокированную arena

  **Форма вызова [`kba_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4195):**

  ```lm2
  seq\klib\kba_destroy(input_kba)
  ```

  **Реализация C:** [kbarena.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=ru#line-42)

  Источник: [kbarena.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=ru#line-19) · [Адаптер LMX: seq.lm2:4190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4190) · [kbarena.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=ru#line-20) · [Адаптер LMX: seq.lm2:4190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4190)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_7618572d6b658ce5).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kba_init`](../../docs/core_catalog/bindings/seq.lm2#L4510)

  Инициализировать заблокированную arena

  **Результат:** pointer на заблокированную arena

  **Форма вызова [`kba_init`](../../docs/core_catalog/bindings/seq.lm2#L4510):**

  ```lm2
  seq\klib\kba_init(input_blen)
  ```

  **Реализация C:** [kbarena.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=ru#line-29)

  Источник: [kbarena.h:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=ru#line-10) · [Адаптер LMX: seq.lm2:4503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4503) · [kbarena.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=ru#line-17) · [Адаптер LMX: seq.lm2:4503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4503)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_bd8c66105a13329d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kba_restore`](../../docs/core_catalog/bindings/seq.lm2#L4180)

  Восстановить состояние (эффективно освободить всю memory, выделенную после сохранения сопряжения)

  **Форма вызова [`kba_restore`](../../docs/core_catalog/bindings/seq.lm2#L4180):**

  ```lm2
  seq\klib\kba_restore(input_kba)
  ```

  **Реализация C:** [kbarena.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=ru#line-96)

  Источник: [kbarena.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=ru#line-36) · [Адаптер LMX: seq.lm2:4174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4174) · [kbarena.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=ru#line-37) · [Адаптер LMX: seq.lm2:4174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4174)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_45db50e4dcaf93f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kba_save`](../../docs/core_catalog/bindings/seq.lm2#L4186)

  Сохранить состояние

  **Форма вызова [`kba_save`](../../docs/core_catalog/bindings/seq.lm2#L4186):**

  ```lm2
  seq\klib\kba_save(input_kba)
  ```

  **Реализация C:** [kbarena.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=ru#line-86)

  Источник: [kbarena.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=ru#line-33) · [Адаптер LMX: seq.lm2:4174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4174) · [kbarena.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=ru#line-34) · [Адаптер LMX: seq.lm2:4174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4174)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_ef03f2a5b75c09d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kcalloc`](../../docs/core_catalog/bindings/seq.lm2#L3596)

  **Форма вызова [`kcalloc`](../../docs/core_catalog/bindings/seq.lm2#L3596):**

  ```lm2
  seq\klib\kcalloc(input_km input_count input_size)
  ```

  **Реализация C:** [kalloc.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-157)

  Источник: [kalloc.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=ru#line-17) · [Адаптер LMX: seq.lm2:3587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3587)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_6bfaf7ab6ec12b22).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kclose`](../../docs/core_catalog/bindings/seq.lm2#L4170)

  **Форма вызова [`kclose`](../../docs/core_catalog/bindings/seq.lm2#L4170):**

  ```lm2
  seq\klib\kclose(input_handle)
  ```

  **Реализация C:** [kopen.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkopen.c&lang=ru#line-305)

  Источник: [kopen.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fkopen.h&lang=ru#line-8) · [Адаптер LMX: seq.lm2:4165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4165)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_7ed11dd71058eaf8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\ketopt`](../../docs/core_catalog/bindings/seq.lm2#L3866)

  Анализ параметров и argument командной строки

  **Результат:** ASCII для короткого опциона; ko_longopt_t::val для длинного варианта; -1, если argv[] полностью обработан; '?' для неизвестной опции или неоднозначной длинной опции; ':', если argument опции отсутствует

  **Форма вызова [`ketopt`](../../docs/core_catalog/bindings/seq.lm2#L3866):**

  ```lm2
  seq\klib\ketopt(input_s input_argc input_argv input_permute input_ostr input_longopts)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function имеет интерфейс, аналогичный GNU() getopt_long(). Каждый вызов анализирует одну опцию и возвращает имя опции.  s->arg указывает на argument опции, если он присутствует. function возвращает -1 при анализе всех argument командной строки. В этом случае s->ind — это index первого argument, не являющегося опцией.

  </details>

  **Реализация в заголовке:** [ketopt.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fketopt.h&lang=ru#line-56) · [Адаптер LMX: seq.lm2:3848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3848)

  Источник: [ketopt.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fketopt.h&lang=ru#line-36) · [Адаптер LMX: seq.lm2:3848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3848) · [ketopt.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fketopt.h&lang=ru#line-56) · [Адаптер LMX: seq.lm2:3848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3848)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_267113ae0eade2bf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\ketopt_permute`](../../docs/core_catalog/bindings/seq.lm2#L3002)

  **Форма вызова [`ketopt_permute`](../../docs/core_catalog/bindings/seq.lm2#L3002):**

  ```lm2
  seq\klib\ketopt_permute(input_argv input_j input_n)
  ```

  **Реализация в заголовке:** [ketopt.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fketopt.h&lang=ru#line-27) · [Адаптер LMX: seq.lm2:2994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2994)

  Источник: [ketopt.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fketopt.h&lang=ru#line-27) · [Адаптер LMX: seq.lm2:2994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2994)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_164756a04184d721).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kf_betai`](../../docs/core_catalog/bindings/seq.lm2#L2596)

  **Форма вызова [`kf_betai`](../../docs/core_catalog/bindings/seq.lm2#L2596):**

  ```lm2
  seq\klib\kf_betai(input_a input_b input_x)
  ```

  **Реализация C:** [kmath.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-405)

  Источник: [kmath.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.h&lang=ru#line-32) · [Адаптер LMX: seq.lm2:2587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2587)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_066063310a7efb8e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kf_erfc`](../../docs/core_catalog/bindings/seq.lm2#L2624)

  дополнительная function ошибок {2}{\sqrt{\pi}} \int_x^{\infty} e^{-t^2} dt AS66, 2-й алгоритм, http://lib.stat.cmu.edu/apstat/66

  **Пример LMX:**

  ```lm2
  seq\klib\kf_erfc(0.0)
  ```

  Ожидаемый результат — `1.0`.

  **Форма вызова [`kf_erfc`](../../docs/core_catalog/bindings/seq.lm2#L2624):**

  ```lm2
  seq\klib\kf_erfc(input_x)
  ```

  **Реализация C:** [kmath.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-287)

  Источник: [kmath.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-283) · [kmath.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.h&lang=ru#line-29) · [Адаптер LMX: seq.lm2:2617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2617)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_1d8797c65cb29796).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kf_gammaq`](../../docs/core_catalog/bindings/seq.lm2#L2613)

  **Форма вызова [`kf_gammaq`](../../docs/core_catalog/bindings/seq.lm2#L2613):**

  ```lm2
  seq\klib\kf_gammaq(input_s input_z)
  ```

  **Реализация C:** [kmath.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-369)

  Источник: [kmath.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.h&lang=ru#line-31) · [Адаптер LMX: seq.lm2:2600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2600)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_1292d6a1fe0b9bfc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kf_lgamma`](../../docs/core_catalog/bindings/seq.lm2#L2634)

  ****************** Специальные function * *******************

  **Форма вызова [`kf_lgamma`](../../docs/core_catalog/bindings/seq.lm2#L2634):**

  ```lm2
  seq\klib\kf_lgamma(input_z)
  ```

  <a id="worked-capi_f822c21eb8a00132"></a>
  **Пример на LMX · `kf_lgamma`**

  Измерим отклонение результата `kf_lgamma` от опорного значения `reference`.

  ```lm2
  double: observed := seq\klib\kf_lgamma(z)
  double: difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Логарифм гамма-function {\Gamma(z)} AS245, 2-й алгоритм, http://lib.stat.cmu.edu/apstat/245

  </details>

  **Реализация C:** [kmath.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-268)

  Источник: [kmath.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-264) · [kmath.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.h&lang=ru#line-24) · [Адаптер LMX: seq.lm2:2628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2628)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_f822c21eb8a00132).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kfree`](../../docs/core_catalog/bindings/seq.lm2#L4205)

  **Форма вызова [`kfree`](../../docs/core_catalog/bindings/seq.lm2#L4205):**

  ```lm2
  seq\klib\kfree(input_km input_ptr)
  ```

  **Реализация C:** [kalloc.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-80)

  Источник: [kalloc.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=ru#line-18) · [Адаптер LMX: seq.lm2:4199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4199)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_4c0805b572634c48).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\km_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4213)

  **Форма вызова [`km_destroy`](../../docs/core_catalog/bindings/seq.lm2#L4213):**

  ```lm2
  seq\klib\km_destroy(input_km)
  ```

  **Реализация C:** [kalloc.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-50)

  Источник: [kalloc.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=ru#line-22) · [Адаптер LMX: seq.lm2:4209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4209)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_6c112a6e25587cc7).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\km_init`](../../docs/core_catalog/bindings/seq.lm2#L4145)

  **Форма вызова [`km_init`](../../docs/core_catalog/bindings/seq.lm2#L4145):**

  ```lm2
  seq\klib\km_init()
  ```

  **Реализация C:** [kalloc.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-48)

  Источник: [kalloc.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=ru#line-20) · [Адаптер LMX: seq.lm2:4140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4140)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_a7848bf20e3dea50).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\km_init2`](../../docs/core_catalog/bindings/seq.lm2#L3571)

  **Форма вызова [`km_init2`](../../docs/core_catalog/bindings/seq.lm2#L3571):**

  ```lm2
  seq\klib\km_init2(input_km_par input_min_core_size)
  ```

  **Реализация C:** [kalloc.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-38)

  Источник: [kalloc.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=ru#line-21) · [Адаптер LMX: seq.lm2:3564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3564)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_dbf9d7c0252d5a23).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\km_stat`](../../docs/core_catalog/bindings/seq.lm2#L3199)

  **Форма вызова [`km_stat`](../../docs/core_catalog/bindings/seq.lm2#L3199):**

  ```lm2
  seq\klib\km_stat(input__km input_s)
  ```

  **Реализация C:** [kalloc.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-197)

  Источник: [kalloc.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=ru#line-23) · [Адаптер LMX: seq.lm2:3193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3193)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_5690b54fd4babcc9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\km_stat_print`](../../docs/core_catalog/bindings/seq.lm2#L2582)

  **Форма вызова [`km_stat_print`](../../docs/core_catalog/bindings/seq.lm2#L2582):**

  ```lm2
  seq\klib\km_stat_print(input_km)
  ```

  **Реализация C:** [kalloc.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-218)

  Источник: [kalloc.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=ru#line-24) · [Адаптер LMX: seq.lm2:2578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2578)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_6dd29116e31cbe03).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kmalloc`](../../docs/core_catalog/bindings/seq.lm2#L3582)

  **Форма вызова [`kmalloc`](../../docs/core_catalog/bindings/seq.lm2#L3582):**

  ```lm2
  seq\klib\kmalloc(input_km input_size)
  ```

  **Реализация C:** [kalloc.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-128)

  Источник: [kalloc.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=ru#line-14) · [Адаптер LMX: seq.lm2:3575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3575)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_d8a4ee7ef195d3fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kmin_brent`](../../docs/core_catalog/bindings/seq.lm2#L3393)

  Эту function я скопировал где-то несколько лет назад с некоторыми своими модификациями, но забыл исходник.

  **Форма вызова [`kmin_brent`](../../docs/core_catalog/bindings/seq.lm2#L3393):**

  ```lm2
  seq\klib\kmin_brent(input_func input_a input_b input_data input_tol input_xmin)
  ```

  **Реализация C:** [kmath.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-88)

  Источник: [kmath.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-87) · [kmath.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.h&lang=ru#line-22) · [Адаптер LMX: seq.lm2:3377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3377)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_457bab0de5be9faa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kmin_hj`](../../docs/core_catalog/bindings/seq.lm2#L3415)

  **Форма вызова [`kmin_hj`](../../docs/core_catalog/bindings/seq.lm2#L3415):**

  ```lm2
  seq\klib\kmin_hj(input_func input_n input_x input_data input_r input_eps input_max_calls)
  ```

  **Реализация C:** [kmath.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-46)

  Источник: [kmath.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.h&lang=ru#line-21) · [Адаптер LMX: seq.lm2:3398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3398)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_733be385083c2ea9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kn_format`](../../docs/core_catalog/bindings/seq.lm2#L3819)

  **Форма вызова [`kn_format`](../../docs/core_catalog/bindings/seq.lm2#L3819):**

  ```lm2
  seq\klib\kn_format(input_node input_root input_s)
  ```

  **Реализация C:** [knhx.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.c&lang=ru#line-145)

  Источник: [knhx.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.h&lang=ru#line-29) · [Адаптер LMX: seq.lm2:3811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3811)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_60b0e8fef4bd3302).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kn_parse`](../../docs/core_catalog/bindings/seq.lm2#L3100)

  **Форма вызова [`kn_parse`](../../docs/core_catalog/bindings/seq.lm2#L3100):**

  ```lm2
  seq\klib\kn_parse(input_nhx input__n input__error)
  ```

  **Реализация C:** [knhx.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.c&lang=ru#line-44)

  Источник: [knhx.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.h&lang=ru#line-28) · [Адаптер LMX: seq.lm2:3091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3091)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_69f6d1e03ed29dc4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\knet_close`](../../docs/core_catalog/bindings/seq.lm2#L4425)

  **Форма вызова [`knet_close`](../../docs/core_catalog/bindings/seq.lm2#L4425):**

  ```lm2
  seq\klib\knet_close(input_fp)
  ```

  **Реализация C:** [knetfile.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=ru#line-572)

  Источник: [knetfile.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=ru#line-69) · [Адаптер LMX: seq.lm2:4420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4420)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_ebfedf6fb5774ca8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\knet_dopen`](../../docs/core_catalog/bindings/seq.lm2#L3226)

  Это работает только с локальными файлами.

  **Форма вызова [`knet_dopen`](../../docs/core_catalog/bindings/seq.lm2#L3226):**

  ```lm2
  seq\klib\knet_dopen(input_fd input_mode)
  ```

  **Реализация C:** [knetfile.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=ru#line-495)

  Источник: [knetfile.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=ru#line-53) · [Адаптер LMX: seq.lm2:3218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3218) · [knetfile.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=ru#line-56) · [Адаптер LMX: seq.lm2:3218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3218)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_70284ead63756455).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\knet_open`](../../docs/core_catalog/bindings/seq.lm2#L2519)

  ***************** Общие процедуры * *******************

  **Форма вызова [`knet_open`](../../docs/core_catalog/bindings/seq.lm2#L2519):**

  ```lm2
  seq\klib\knet_open(input_fn input_mode)
  ```

  **Реализация C:** [knetfile.c:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=ru#line-451)

  Источник: [knetfile.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=ru#line-447) · [knetfile.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=ru#line-51) · [Адаптер LMX: seq.lm2:2511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2511)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_9f83cf5ffdc79db7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\knet_read`](../../docs/core_catalog/bindings/seq.lm2#L3970)

  Если ->is_ready==0, эта процедура обновляет ->fd; в противном случае он просто читает из ->fd.

  **Форма вызова [`knet_read`](../../docs/core_catalog/bindings/seq.lm2#L3970):**

  ```lm2
  seq\klib\knet_read(input_fp input_buf input_len)
  ```

  **Реализация C:** [knetfile.c:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=ru#line-503)

  Источник: [knetfile.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=ru#line-58) · [Адаптер LMX: seq.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3960) · [knetfile.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=ru#line-62) · [Адаптер LMX: seq.lm2:3960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3960)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_1b4b6a2b89a8d2b4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\knet_seek`](../../docs/core_catalog/bindings/seq.lm2#L3955)

  Эта процедура устанавливает только ->offset и ->is_ready=0. . Она не взаимодействует с сервером FTP.

  **Форма вызова [`knet_seek`](../../docs/core_catalog/bindings/seq.lm2#L3955):**

  ```lm2
  seq\klib\knet_seek(input_fp input_off input_whence)
  ```

  **Реализация C:** [knetfile.c:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=ru#line-531)

  Источник: [knetfile.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=ru#line-64) · [Адаптер LMX: seq.lm2:3945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3945) · [knetfile.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=ru#line-68) · [Адаптер LMX: seq.lm2:3945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3945)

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

- [`seq\kopen`](../../docs/core_catalog/bindings/seq.lm2#L3086)

  **Форма вызова [`kopen`](../../docs/core_catalog/bindings/seq.lm2#L3086):**

  ```lm2
  seq\klib\kopen(input_filename input_fd)
  ```

  **Реализация C:** [kopen.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkopen.c&lang=ru#line-236)

  Источник: [kopen.h:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fkopen.h&lang=ru#line-7) · [Адаптер LMX: seq.lm2:3079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3079)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_8b130bd833d3b248).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kr_jump_r`](../../docs/core_catalog/bindings/seq.lm2#L4452)

  **Форма вызова [`kr_jump_r`](../../docs/core_catalog/bindings/seq.lm2#L4452):**

  ```lm2
  seq\klib\kr_jump_r(input_r)
  ```

  **Реализация в заголовке:** [krng.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=ru#line-27) · [Адаптер LMX: seq.lm2:4448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4448)

  Источник: [krng.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=ru#line-27) · [Адаптер LMX: seq.lm2:4448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4448)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_5227200831c24753).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kr_splitmix64`](../../docs/core_catalog/bindings/seq.lm2#L4529)

  **Форма вызова [`kr_splitmix64`](../../docs/core_catalog/bindings/seq.lm2#L4529):**

  ```lm2
  seq\klib\kr_splitmix64(input_x)
  ```

  **Реализация в заголовке:** [krng.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=ru#line-8) · [Адаптер LMX: seq.lm2:4524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4524)

  Источник: [krng.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=ru#line-8) · [Адаптер LMX: seq.lm2:4524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4524)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_15e106d5859a0bf6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\krealloc`](../../docs/core_catalog/bindings/seq.lm2#L3559)

  **Форма вызова [`krealloc`](../../docs/core_catalog/bindings/seq.lm2#L3559):**

  ```lm2
  seq\klib\krealloc(input_km input_ptr input_size)
  ```

  **Реализация C:** [kalloc.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-168)

  Источник: [kalloc.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=ru#line-15) · [Адаптер LMX: seq.lm2:3550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3550)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_f79ee37bb30d4da2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\krelocate`](../../docs/core_catalog/bindings/seq.lm2#L3546)

  **Форма вызова [`krelocate`](../../docs/core_catalog/bindings/seq.lm2#L3546):**

  ```lm2
  seq\klib\krelocate(input_km input_ap input_n_bytes)
  ```

  **Реализация C:** [kalloc.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-187)

  Источник: [kalloc.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=ru#line-16) · [Адаптер LMX: seq.lm2:3537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3537)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_70387ab551504eea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\ksa_bwt`](../../docs/core_catalog/bindings/seq.lm2#L4104)

  **Форма вызова [`ksa_bwt`](../../docs/core_catalog/bindings/seq.lm2#L4104):**

  ```lm2
  seq\klib\ksa_bwt(input_text input_n input_k)
  ```

  **Реализация C:** [ksa.c:231 (SAIS_BWT)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fksa.c&lang=ru#line-231)

  Источник: [ksa.h:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fksa.h&lang=ru#line-10) · [Адаптер LMX: seq.lm2:4095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4095)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_1ef1fe81deae22a0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\ksa_bwt64`](../../docs/core_catalog/bindings/seq.lm2#L4090)

  **Форма вызова [`ksa_bwt64`](../../docs/core_catalog/bindings/seq.lm2#L4090):**

  ```lm2
  seq\klib\ksa_bwt64(input_text input_n input_k)
  ```

  **Реализация C:** [ksa.c:231 (SAIS_BWT)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fksa.c&lang=ru#line-231)

  Источник: [ksa.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fksa.h&lang=ru#line-12) · [Адаптер LMX: seq.lm2:4081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4081)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_6a62bb59ad999d66).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\ksa_sa`](../../docs/core_catalog/bindings/seq.lm2#L3156)

  **Форма вызова [`ksa_sa`](../../docs/core_catalog/bindings/seq.lm2#L3156):**

  ```lm2
  seq\klib\ksa_sa(input_text input_suffix_array input_n input_k)
  ```

  **Реализация C:** [ksa.c:224 (SAIS_MAIN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fksa.c&lang=ru#line-224)

  Источник: [ksa.h:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fksa.h&lang=ru#line-9) · [Адаптер LMX: seq.lm2:3145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3145)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_ccdc0bc387d82b22).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\ksa_sa64`](../../docs/core_catalog/bindings/seq.lm2#L3140)

  **Форма вызова [`ksa_sa64`](../../docs/core_catalog/bindings/seq.lm2#L3140):**

  ```lm2
  seq\klib\ksa_sa64(input_text input_suffix_array input_n input_k)
  ```

  **Реализация C:** [ksa.c:224 (SAIS_MAIN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fksa.c&lang=ru#line-224)

  Источник: [ksa.h:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fksa.h&lang=ru#line-11) · [Адаптер LMX: seq.lm2:3129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3129)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_0a4b483227fbe3ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kt_for`](../../docs/core_catalog/bindings/seq.lm2#L3270)

  **Форма вызова [`kt_for`](../../docs/core_catalog/bindings/seq.lm2#L3270):**

  ```lm2
  seq\klib\kt_for(input_n_threads input_func input_data input_n)
  ```

  **Реализация C:** [kthread.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.c&lang=ru#line-48)

  Источник: [kthread.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.h&lang=ru#line-8) · [Адаптер LMX: seq.lm2:3259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3259)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_82b9d4ab2138a4b3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

- [`seq\kt_pipeline`](../../docs/core_catalog/bindings/seq.lm2#L3286)

  **Форма вызова [`kt_pipeline`](../../docs/core_catalog/bindings/seq.lm2#L3286):**

  ```lm2
  seq\klib\kt_pipeline(input_n_threads input_func input_shared_data input_n_steps)
  ```

  **Реализация C:** [kthread.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.c&lang=ru#line-228)

  Источник: [kthread.h:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.h&lang=ru#line-9) · [Адаптер LMX: seq.lm2:3275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3275)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_8efff6fdce9faf4f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

<a id="example-capi_1d8797c65cb29796"></a>
#### Пример на LMX · `kf_erfc`

Для стандартного нормального распределения найдём вероятность оказаться выше среднего. В этой точке аргумент дополнительной функции ошибок `erfc` равен 0.

```lm2
UpperHalf:
    return: double
    run:
        double: offset := 0.0
        double: tail := seq\klib\kf_erfc(offset)
        return: tail / 2.0
```

Значение `erfc(0)` равно 1. После деления на два получаем вероятность 0,5.

[`kf_erfc`](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_1d8797c65cb29796) · [Исходные данные](../../docs/core_catalog/bindings/base_klib.help.lm2#L42) · [Проверка вызова](../../docs/core_catalog/bindings/base_klib.help.lm2#L54)

**Практические примеры**

- [Собрать строку с числом и передать буфер](../../docs/core_catalog/bindings/help/base_klib.ru.md#scenario-more_data_klib_string)
