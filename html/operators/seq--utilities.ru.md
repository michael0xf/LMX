# Размеры, память и операции контейнеров

Размеры, память и операции контейнеров — библиотеки klib, stb и STC.

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `seq`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| klib | [Справка](../../docs/core_catalog/bindings/base_klib.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_klib.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L2470) | Контейнеры, хеш-таблицы, строки, сортировка и численные утилиты. |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_stb.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L5427) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| STC | [Справка](../../docs/core_catalog/bindings/base_stc.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_stc.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L5665) | Типизированные контейнеры, строки, представления и регулярные выражения. |

<a id="purpose-utilities"></a>
## Размеры, память и операции контейнеров

Служебные семейства обслуживают динамические массивы, битовые наборы, потоки BGZF и корутины. Математические функции рядом принимают собственные численные аргументы и не являются операциями изменения контейнера.

### Потоки BGZF

| Аргументы | Назначение и использование |
| --- | --- |
| `fp`, `mode`, `data`, `length`, `fd`, `fn`, `path`, `size` | Поток BGZF, байты и длина порции; delim выбирает границу строки. Pos/whence задаёт виртуальную позицию в сжатом потоке. |

- [`seq.bgzf_check_EOF`](../../docs/core_catalog/bindings/seq.lm2#L3926)

  Проверьте, присутствует ли маркер конца файла BGZF (EOF).

  **Результат:** 1, если присутствует EOF; 0, если нет или ошибка ввода-вывода

  **Форма вызова [`bgzf_check_EOF`](../../docs/core_catalog/bindings/seq.lm2#L3926):**

  ```lm2
  seq.klib\bgzf_check_EOF(input_fp)
  ```

  **Реализация C:** [bgzf.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-460)

  Источник: [bgzf.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-137) · [LMX adapter: seq.lm2:3919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3919) · [bgzf.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-143) · [LMX adapter: seq.lm2:3919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3919)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_87da63c2c0b7a463).

  <a id="reading-method-capi_87da63c2c0b7a463"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.bgzf_close`](../../docs/core_catalog/bindings/seq.lm2#L3933)

  Закройте BGZF и освободите все связанные ресурсы.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`bgzf_close`](../../docs/core_catalog/bindings/seq.lm2#L3933):**

  ```lm2
  seq.klib\bgzf_close(input_fp)
  ```

  **Реализация C:** [bgzf.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-433)

  Источник: [bgzf.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-86) · [LMX adapter: seq.lm2:3919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3919) · [bgzf.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-92) · [LMX adapter: seq.lm2:3919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3919)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_f50ac6a22fbbccee).

  <a id="reading-method-capi_f50ac6a22fbbccee"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.bgzf_dopen`](../../docs/core_catalog/bindings/seq.lm2#L2903)

  Откройте существующий file descriptor для чтения или записи.

  **Результат:** обработчик файлов BGZF; 0 при ошибке

  **Форма вызова [`bgzf_dopen`](../../docs/core_catalog/bindings/seq.lm2#L2903):**

  ```lm2
  seq.klib\bgzf_dopen(input_fd input_mode)
  ```

  **Реализация C:** [bgzf.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-154)

  Источник: [bgzf.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-69) · [LMX adapter: seq.lm2:2893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2893) · [bgzf.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-77) · [LMX adapter: seq.lm2:2893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2893)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_485ef2424e2c4cf8).

  <a id="reading-method-capi_485ef2424e2c4cf8"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.bgzf_flush`](../../docs/core_catalog/bindings/seq.lm2#L3939)

  Запишите данные из buffer в файл.

  **Форма вызова [`bgzf_flush`](../../docs/core_catalog/bindings/seq.lm2#L3939):**

  ```lm2
  seq.klib\bgzf_flush(input_fp)
  ```

  **Реализация C:** [bgzf.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-391)

  Источник: [bgzf.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-114) · [LMX adapter: seq.lm2:3919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3919) · [bgzf.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-117) · [LMX adapter: seq.lm2:3919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3919)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_ebd7fe240f351982).

  <a id="reading-method-capi_ebd7fe240f351982"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.bgzf_flush_try`](../../docs/core_catalog/bindings/seq.lm2#L3182)

  Сбросить файл, если оставшийся размер buffer меньше _size_.

  **Форма вызова [`bgzf_flush_try`](../../docs/core_catalog/bindings/seq.lm2#L3182):**

  ```lm2
  seq.klib\bgzf_flush_try(input_fp input_size)
  ```

  **Реализация C:** [bgzf.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-407)

  Источник: [bgzf.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-165) · [LMX adapter: seq.lm2:3174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3174) · [bgzf.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-168) · [LMX adapter: seq.lm2:3174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3174)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_56fe30f9a753d09e).

  <a id="reading-method-capi_56fe30f9a753d09e"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.bgzf_getc`](../../docs/core_catalog/bindings/seq.lm2#L3946)

  Прочитайте один byte из файла BGZF. Это быстрее, чем bgzf_read().

  **Результат:** чтение byte; -1 о конце файла или ошибке

  **Форма вызова [`bgzf_getc`](../../docs/core_catalog/bindings/seq.lm2#L3946):**

  ```lm2
  seq.klib\bgzf_getc(input_fp)
  ```

  **Реализация C:** [bgzf.c:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-505)

  Источник: [bgzf.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-170) · [LMX adapter: seq.lm2:3919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3919) · [bgzf.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-175) · [LMX adapter: seq.lm2:3919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3919)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_81ab0deea6128d3d).

  <a id="reading-method-capi_81ab0deea6128d3d"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.bgzf_getline`](../../docs/core_catalog/bindings/seq.lm2#L3169)

  Прочитайте одну строку из файла BGZF. Это быстрее, чем bgzf_getc().

  **Результат:** длина string; 0 в конце файла; отрицательный результат по ошибке

  **Форма вызова [`bgzf_getline`](../../docs/core_catalog/bindings/seq.lm2#L3169):**

  ```lm2
  seq.klib\bgzf_getline(input_fp input_delim input_str)
  ```

  **Реализация C:** [bgzf.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-525)

  Источник: [bgzf.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-177) · [LMX adapter: seq.lm2:3158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3158) · [bgzf.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-185) · [LMX adapter: seq.lm2:3158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3158)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_349a1e80170a7bc3).

  <a id="reading-method-capi_349a1e80170a7bc3"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.bgzf_is_bgzf`](../../docs/core_catalog/bindings/seq.lm2#L2512)

  Проверьте, имеет ли файл format BGZF.

  **Результат:** 1, если _fn_ равен BGZF; 0 , если нет или ошибка ввода-вывода

  **Форма вызова [`bgzf_is_bgzf`](../../docs/core_catalog/bindings/seq.lm2#L2512):**

  ```lm2
  seq.klib\bgzf_is_bgzf(input_fn)
  ```

  <a id="worked-capi_95c28d4ddeed065c"></a>
  **Пример на LMX · `bgzf_is_bgzf`**

  Сохраним ответ `bgzf_is_bgzf` и отметим его в счётчике истинных ответов.

  ```lm2
  int:
      matches := 0, flag := seq.klib\bgzf_is_bgzf(fn)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [bgzf.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-493)

  Источник: [bgzf.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-145) · [LMX adapter: seq.lm2:2505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2505) · [bgzf.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-151) · [LMX adapter: seq.lm2:2505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2505)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_95c28d4ddeed065c).

  <a id="reading-method-capi_95c28d4ddeed065c"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.bgzf_open`](../../docs/core_catalog/bindings/seq.lm2#L2532)

  Откройте указанный файл для чтения или записи.

  **Форма вызова [`bgzf_open`](../../docs/core_catalog/bindings/seq.lm2#L2532):**

  ```lm2
  seq.klib\bgzf_open(input_path input_mode)
  ```

  **Реализация C:** [bgzf.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-137)

  Источник: [bgzf.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-81) · [LMX adapter: seq.lm2:2525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2525) · [bgzf.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-84) · [LMX adapter: seq.lm2:2525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2525)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_d8853ded5ecc1cf0).

  <a id="reading-method-capi_d8853ded5ecc1cf0"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.bgzf_read`](../../docs/core_catalog/bindings/seq.lm2#L3198)

  Считайте до _length_ byte из файла, хранящегося в _data_.

  **Результат:** количество фактически прочитанных byte; 0 при конце файла и -1 при ошибке.

  **Форма вызова [`bgzf_read`](../../docs/core_catalog/bindings/seq.lm2#L3198):**

  ```lm2
  seq.klib\bgzf_read(input_fp input_data input_length)
  ```

  **Реализация C:** [bgzf.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-363)

  Источник: [bgzf.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-94) · [LMX adapter: seq.lm2:3187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3187) · [bgzf.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-102) · [LMX adapter: seq.lm2:3187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3187)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_82e5a7ae726769ca).

  <a id="reading-method-capi_82e5a7ae726769ca"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.bgzf_read_block`](../../docs/core_catalog/bindings/seq.lm2#L3952)

  Прочтите следующий блок BGZF.

  **Форма вызова [`bgzf_read_block`](../../docs/core_catalog/bindings/seq.lm2#L3952):**

  ```lm2
  seq.klib\bgzf_read_block(input_fp)
  ```

  **Реализация C:** [bgzf.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-328)

  Источник: [bgzf.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-187) · [LMX adapter: seq.lm2:3919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3919) · [bgzf.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-190) · [LMX adapter: seq.lm2:3919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3919)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_787f4bf5c702b0f4).

  <a id="reading-method-capi_787f4bf5c702b0f4"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.bgzf_seek`](../../docs/core_catalog/bindings/seq.lm2#L3153)

  Установите файл для чтения из местоположения, указанного _pos_.

  **Результат:** 0 в случае успеха и -1 в случае ошибки.

  **Форма вызова [`bgzf_seek`](../../docs/core_catalog/bindings/seq.lm2#L3153):**

  ```lm2
  seq.klib\bgzf_seek(input_fp input_pos input_whence)
  ```

  **Реализация C:** [bgzf.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-472)

  Источник: [bgzf.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-127) · [LMX adapter: seq.lm2:3142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3142) · [bgzf.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-135) · [LMX adapter: seq.lm2:3142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3142)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_193863d0615ac20f).

  <a id="reading-method-capi_193863d0615ac20f"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.bgzf_write`](../../docs/core_catalog/bindings/seq.lm2#L3125)

  Запишите _length_ byte из _data_ в файл.

  **Результат:** количество фактически записанных byte; -1 при ошибке

  **Форма вызова [`bgzf_write`](../../docs/core_catalog/bindings/seq.lm2#L3125):**

  ```lm2
  seq.klib\bgzf_write(input_fp input_data input_length)
  ```

  **Реализация C:** [bgzf.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-414)

  Источник: [bgzf.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-104) · [LMX adapter: seq.lm2:3114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3114) · [bgzf.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.h&lang=ru#line-112) · [LMX adapter: seq.lm2:3114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3114)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_bbe2962e08dbdaca).

  <a id="reading-method-capi_bbe2962e08dbdaca"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

### Размеры и память контейнеров

| Аргументы | Назначение и использование |
| --- | --- |
| `a` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `a`, `elemsize`, `key`, `keysize`, `str`, `keyoffset`, `addlen`, `min_cap` | Размер элемента, ключ и его размещение в записи либо строковые диапазоны. Addlen/min_cap задают увеличение и минимальную ёмкость контейнера. |

- [`seq.c_next_pow2`](../../docs/core_catalog/bindings/seq.lm2#L5859)

  получить следующую степень двойки

  **Форма вызова [`c_next_pow2`](../../docs/core_catalog/bindings/seq.lm2#L5859):**

  ```lm2
  seq.stc\c_next_pow2(input_n)
  ```

  **Реализация в заголовке:** [common.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=ru#line-285) · [LMX adapter: seq.lm2:5853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5853)

  Источник: [common.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=ru#line-284) · [LMX adapter: seq.lm2:5853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5853) · [common.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=ru#line-285) · [LMX adapter: seq.lm2:5853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5853)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_0053192868758f75).

  <a id="reading-method-capi_0053192868758f75"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.c_popcount`](../../docs/core_catalog/bindings/seq.lm2#L7047)

  Аналогично boost::dynamic_bitset / std::bitset

  **Форма вызова [`c_popcount`](../../docs/core_catalog/bindings/seq.lm2#L7047):**

  ```lm2
  seq.stc\c_popcount(input_x)
  ```

  <a id="worked-capi_661e888bfe3d7e20"></a>
  **Пример на LMX · `c_popcount`**

  Сравним результат `c_popcount` с порогом 16, включая саму границу.

  ```lm2
  int:
      measured := seq.stc\c_popcount(x), atLeast16 := measured >= 16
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

  **Реализация в заголовке — варианты исходников:** [cbits.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-73) · [LMX adapter: seq.lm2:7041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7041) · [cbits.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-75) · [LMX adapter: seq.lm2:7041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7041) · [cbits.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-77) · [LMX adapter: seq.lm2:7041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7041)

  Источник: [cbits.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-23) · [LMX adapter: seq.lm2:7041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7041) · [cbits.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-73) · [LMX adapter: seq.lm2:7041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7041)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_661e888bfe3d7e20).

  <a id="reading-method-capi_661e888bfe3d7e20"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.c_strnstrn`](../../docs/core_catalog/bindings/seq.lm2#L5950)

  **Форма вызова [`c_strnstrn`](../../docs/core_catalog/bindings/seq.lm2#L5950):**

  ```lm2
  seq.stc\c_strnstrn(input_str input_slen input_needle input_nlen)
  ```

  **Реализация в заголовке:** [common.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=ru#line-296) · [LMX adapter: seq.lm2:5939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5939)

  Источник: [common.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcommon.h&lang=ru#line-296) · [LMX adapter: seq.lm2:5939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5939)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_1551b2ca9031f033).

  <a id="reading-method-capi_1551b2ca9031f033"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.stbds_arrfreef`](../../docs/core_catalog/bindings/seq.lm2#L5603)

  **Форма вызова [`stbds_arrfreef`](../../docs/core_catalog/bindings/seq.lm2#L5603):**

  ```lm2
  seq.stb\stbds_arrfreef(input_a)
  ```

  **Реализация в заголовке:** [stb_ds.h:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-855) · [LMX adapter: seq.lm2:5599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5599)

  Источник: [stb_ds.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-535) · [LMX adapter: seq.lm2:5599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5599) · [stb_ds.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-535) · [LMX adapter: seq.lm2:5599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5599)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_5af6aae7126dd558).

  <a id="reading-method-capi_5af6aae7126dd558"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.stbds_arrgrowf`](../../docs/core_catalog/bindings/seq.lm2#L5549)

  Реализация stbds_arr

  **Форма вызова [`stbds_arrgrowf`](../../docs/core_catalog/bindings/seq.lm2#L5549):**

  ```lm2
  seq.stb\stbds_arrgrowf(input_a input_elemsize input_addlen input_min_cap)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  int *prev_allocs[65536];
  int num_prev;

  </details>

  **Реализация в заголовке:** [stb_ds.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-819) · [LMX adapter: seq.lm2:5539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5539)

  Источник: [stb_ds.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-812) · [LMX adapter: seq.lm2:5539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5539) · [stb_ds.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-534) · [LMX adapter: seq.lm2:5539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5539)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_1c35c966fdd19f62).

  <a id="reading-method-capi_1c35c966fdd19f62"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.stbds_hmdel_key`](../../docs/core_catalog/bindings/seq.lm2#L5520)

  **Форма вызова [`stbds_hmdel_key`](../../docs/core_catalog/bindings/seq.lm2#L5520):**

  ```lm2
  seq.stb\stbds_hmdel_key(input_a input_elemsize input_key input_keysize input_keyoffset input_mode)
  ```

  **Реализация в заголовке:** [stb_ds.h:1512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1512) · [LMX adapter: seq.lm2:5506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5506)

  Источник: [stb_ds.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-541) · [LMX adapter: seq.lm2:5506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5506) · [stb_ds.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-541) · [LMX adapter: seq.lm2:5506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5506)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_54e384ec538dab20).

  <a id="reading-method-capi_54e384ec538dab20"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.stbds_hmfree_func`](../../docs/core_catalog/bindings/seq.lm2#L5454)

  **Форма вызова [`stbds_hmfree_func`](../../docs/core_catalog/bindings/seq.lm2#L5454):**

  ```lm2
  seq.stb\stbds_hmfree_func(input_p input_elemsize)
  ```

  **Реализация в заголовке:** [stb_ds.h:1273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1273) · [LMX adapter: seq.lm2:5448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5448)

  Источник: [stb_ds.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-536) · [LMX adapter: seq.lm2:5448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5448) · [stb_ds.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-536) · [LMX adapter: seq.lm2:5448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5448)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_e05defe3141c41e9).

  <a id="reading-method-capi_e05defe3141c41e9"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.stbds_hmget_key`](../../docs/core_catalog/bindings/seq.lm2#L5472)

  **Форма вызова [`stbds_hmget_key`](../../docs/core_catalog/bindings/seq.lm2#L5472):**

  ```lm2
  seq.stb\stbds_hmget_key(input_a input_elemsize input_key input_keysize input_mode)
  ```

  **Реализация в заголовке:** [stb_ds.h:1362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1362) · [LMX adapter: seq.lm2:5459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5459)

  Источник: [stb_ds.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-537) · [LMX adapter: seq.lm2:5459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5459) · [stb_ds.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-537) · [LMX adapter: seq.lm2:5459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5459)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_f794267d886a135f).

  <a id="reading-method-capi_f794267d886a135f"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.stbds_hmget_key_ts`](../../docs/core_catalog/bindings/seq.lm2#L5501)

  **Форма вызова [`stbds_hmget_key_ts`](../../docs/core_catalog/bindings/seq.lm2#L5501):**

  ```lm2
  seq.stb\stbds_hmget_key_ts(input_a input_elemsize input_key input_keysize input_temp input_mode)
  ```

  **Реализация в заголовке:** [stb_ds.h:1327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1327) · [LMX adapter: seq.lm2:5486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5486)

  Источник: [stb_ds.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-538) · [LMX adapter: seq.lm2:5486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5486) · [stb_ds.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-538) · [LMX adapter: seq.lm2:5486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5486)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_5ddb6bd12218d75c).

  <a id="reading-method-capi_5ddb6bd12218d75c"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.stbds_hminit_impl`](../../docs/core_catalog/bindings/seq.lm2#L5438)

  **Форма вызова [`stbds_hminit_impl`](../../docs/core_catalog/bindings/seq.lm2#L5438):**

  ```lm2
  seq.stb\stbds_hminit_impl(input_a input_elemsize)
  ```

  **Реализация в заголовке:** [stb_ds.h:1349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1349) · [LMX adapter: seq.lm2:5431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5431)

  Источник: [stb_ds.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-543) · [LMX adapter: seq.lm2:5431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5431) · [stb_ds.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-543) · [LMX adapter: seq.lm2:5431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5431)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_9d091ee7573457a6).

  <a id="reading-method-capi_9d091ee7573457a6"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.stbds_hmput_default`](../../docs/core_catalog/bindings/seq.lm2#L5444)

  **Форма вызова [`stbds_hmput_default`](../../docs/core_catalog/bindings/seq.lm2#L5444):**

  ```lm2
  seq.stb\stbds_hmput_default(input_a input_elemsize)
  ```

  **Реализация в заголовке:** [stb_ds.h:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1376) · [LMX adapter: seq.lm2:5431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5431)

  Источник: [stb_ds.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-539) · [LMX adapter: seq.lm2:5431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5431) · [stb_ds.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-539) · [LMX adapter: seq.lm2:5431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5431)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_1f2a5c9bca062d35).

  <a id="reading-method-capi_1f2a5c9bca062d35"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.stbds_hmput_key`](../../docs/core_catalog/bindings/seq.lm2#L5481)

  **Форма вызова [`stbds_hmput_key`](../../docs/core_catalog/bindings/seq.lm2#L5481):**

  ```lm2
  seq.stb\stbds_hmput_key(input_a input_elemsize input_key input_keysize input_mode)
  ```

  **Реализация в заголовке:** [stb_ds.h:1393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1393) · [LMX adapter: seq.lm2:5459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5459)

  Источник: [stb_ds.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-540) · [LMX adapter: seq.lm2:5459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5459) · [stb_ds.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-540) · [LMX adapter: seq.lm2:5459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5459)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_657ae7af41d95dd2).

  <a id="reading-method-capi_657ae7af41d95dd2"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.stbds_shmode_func`](../../docs/core_catalog/bindings/seq.lm2#L5585)

  **Форма вызова [`stbds_shmode_func`](../../docs/core_catalog/bindings/seq.lm2#L5585):**

  ```lm2
  seq.stb\stbds_shmode_func(input_elemsize input_mode)
  ```

  **Реализация в заголовке:** [stb_ds.h:1501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1501) · [LMX adapter: seq.lm2:5578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5578)

  Источник: [stb_ds.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-542) · [LMX adapter: seq.lm2:5578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5578) · [stb_ds.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-542) · [LMX adapter: seq.lm2:5578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5578)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_1c0923d7e39681fe).

  <a id="reading-method-capi_1c0923d7e39681fe"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.stbds_stralloc`](../../docs/core_catalog/bindings/seq.lm2#L5573)

  **Форма вызова [`stbds_stralloc`](../../docs/core_catalog/bindings/seq.lm2#L5573):**

  ```lm2
  seq.stb\stbds_stralloc(input_a input_str)
  ```

  **Реализация в заголовке:** [stb_ds.h:1591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1591) · [LMX adapter: seq.lm2:5566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5566)

  Источник: [stb_ds.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-523) · [LMX adapter: seq.lm2:5566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5566) · [stb_ds.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-523) · [LMX adapter: seq.lm2:5566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5566)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_c0df1e39f82fde06).

  <a id="reading-method-capi_c0df1e39f82fde06"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.stbds_strreset`](../../docs/core_catalog/bindings/seq.lm2#L5612)

  **Форма вызова [`stbds_strreset`](../../docs/core_catalog/bindings/seq.lm2#L5612):**

  ```lm2
  seq.stb\stbds_strreset(input_a)
  ```

  **Реализация в заголовке:** [stb_ds.h:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1639) · [LMX adapter: seq.lm2:5608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5608)

  Источник: [stb_ds.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-524) · [LMX adapter: seq.lm2:5608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5608) · [stb_ds.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-524) · [LMX adapter: seq.lm2:5608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5608)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_893096e1f030d522).

  <a id="reading-method-capi_893096e1f030d522"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.stbds_unit_tests`](../../docs/core_catalog/bindings/seq.lm2#L5594)

  нужно #define STBDS_UNIT_TESTS, чтобы вызвать это

  **Форма вызова [`stbds_unit_tests`](../../docs/core_catalog/bindings/seq.lm2#L5594):**

  ```lm2
  seq.stb\stbds_unit_tests()
  ```

  **Реализация в заголовке:** [stb_ds.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1682) · [LMX adapter: seq.lm2:5589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5589)

  Источник: [stb_ds.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-526) · [LMX adapter: seq.lm2:5589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5589) · [stb_ds.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-527) · [LMX adapter: seq.lm2:5589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5589)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_361fda3e73429a48).

  <a id="reading-method-capi_361fda3e73429a48"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

### Битовые наборы

| Аргументы | Назначение и использование |
| --- | --- |
| `self` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `self`, `other`, `size`, `value`, `pattern` | Битовый набор, второй набор для операции, число битов и значение заполнения/битовый шаблон. |

- [`seq.cbits_clone`](../../docs/core_catalog/bindings/seq.lm2#L5684)

  **Форма вызова [`cbits_clone`](../../docs/core_catalog/bindings/seq.lm2#L5684):**

  ```lm2
  seq.stc\cbits_clone(input_other)
  ```

  **Реализация в заголовке:** [cbits.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-169) · [LMX adapter: seq.lm2:5679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5679)

  Источник: [cbits.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-169) · [LMX adapter: seq.lm2:5679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5679)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_b7675553e296f0df).

  <a id="reading-method-capi_b7675553e296f0df"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.cbits_copy`](../../docs/core_catalog/bindings/seq.lm2#L6236)

  **Форма вызова [`cbits_copy`](../../docs/core_catalog/bindings/seq.lm2#L6236):**

  ```lm2
  seq.stc\cbits_copy(input_self input_other)
  ```

  **Реализация в заголовке:** [cbits.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-175) · [LMX adapter: seq.lm2:6229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6229)

  Источник: [cbits.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-175) · [LMX adapter: seq.lm2:6229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6229)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_1ae857ae22428f05).

  <a id="reading-method-capi_1ae857ae22428f05"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.cbits_drop`](../../docs/core_catalog/bindings/seq.lm2#L6733)

  **Форма вызова [`cbits_drop`](../../docs/core_catalog/bindings/seq.lm2#L6733):**

  ```lm2
  seq.stc\cbits_drop(input_self)
  ```

  **Реализация в заголовке:** [cbits.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-158) · [LMX adapter: seq.lm2:6729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6729)

  Источник: [cbits.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-158) · [LMX adapter: seq.lm2:6729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6729)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_44a79a73547eb73d).

  <a id="reading-method-capi_44a79a73547eb73d"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.cbits_move`](../../docs/core_catalog/bindings/seq.lm2#L6725)

  **Форма вызова [`cbits_move`](../../docs/core_catalog/bindings/seq.lm2#L6725):**

  ```lm2
  seq.stc\cbits_move(input_self)
  ```

  **Реализация в заголовке:** [cbits.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-203) · [LMX adapter: seq.lm2:6720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6720)

  Источник: [cbits.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-203) · [LMX adapter: seq.lm2:6720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6720)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_f95f33144e9950e9).

  <a id="reading-method-capi_f95f33144e9950e9"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.cbits_resize`](../../docs/core_catalog/bindings/seq.lm2#L6202)

  **Форма вызова [`cbits_resize`](../../docs/core_catalog/bindings/seq.lm2#L6202):**

  ```lm2
  seq.stc\cbits_resize(input_self input_size input_value)
  ```

  **Реализация в заголовке:** [cbits.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-184) · [LMX adapter: seq.lm2:6193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6193)

  Источник: [cbits.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-184) · [LMX adapter: seq.lm2:6193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6193)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_689b62b5f0aafd67).

  <a id="reading-method-capi_689b62b5f0aafd67"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.cbits_size`](../../docs/core_catalog/bindings/seq.lm2#L6775)

  **Форма вызова [`cbits_size`](../../docs/core_catalog/bindings/seq.lm2#L6775):**

  ```lm2
  seq.stc\cbits_size(input_self)
  ```

  <a id="worked-capi_19dd638b323e7de6"></a>
  **Пример на LMX · `cbits_size`**

  Соберём входные данные для `cbits_size` в одном описании метода.

  ```lm2
  ReadCbitsSize:
      const: self :@seq.stc\cbits
      return: seq.stc\isize
      run:
          return: seq.stc\cbits_size(self)
  ```

  При вызове `run` получим значение типа `isize`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [cbits.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-159) · [LMX adapter: seq.lm2:6770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6770)

  Источник: [cbits.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-159) · [LMX adapter: seq.lm2:6770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6770)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_19dd638b323e7de6).

  <a id="reading-method-capi_19dd638b323e7de6"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.cbits_take`](../../docs/core_catalog/bindings/seq.lm2#L6188)

  **Форма вызова [`cbits_take`](../../docs/core_catalog/bindings/seq.lm2#L6188):**

  ```lm2
  seq.stc\cbits_take(input_self input_other)
  ```

  **Реализация в заголовке:** [cbits.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-161) · [LMX adapter: seq.lm2:6181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6181)

  Источник: [cbits.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-161) · [LMX adapter: seq.lm2:6181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6181)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_114a3aa02750057c).

  <a id="reading-method-capi_114a3aa02750057c"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.cbits_with_pattern`](../../docs/core_catalog/bindings/seq.lm2#L5988)

  **Форма вызова [`cbits_with_pattern`](../../docs/core_catalog/bindings/seq.lm2#L5988):**

  ```lm2
  seq.stc\cbits_with_pattern(input_size input_pattern)
  ```

  **Реализация в заголовке:** [cbits.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-215) · [LMX adapter: seq.lm2:5981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5981)

  Источник: [cbits.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-215) · [LMX adapter: seq.lm2:5981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5981)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_35d64d94bfc95728).

  <a id="reading-method-capi_35d64d94bfc95728"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.cbits_with_size`](../../docs/core_catalog/bindings/seq.lm2#L5976)

  **Форма вызова [`cbits_with_size`](../../docs/core_catalog/bindings/seq.lm2#L5976):**

  ```lm2
  seq.stc\cbits_with_size(input_size input_value)
  ```

  **Реализация в заголовке:** [cbits.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-209) · [LMX adapter: seq.lm2:5969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5969)

  Источник: [cbits.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcbits.h&lang=ru#line-209) · [LMX adapter: seq.lm2:5969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5969)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_ea60dd8195a9ff88).

  <a id="reading-method-capi_ea60dd8195a9ff88"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

### Корутины, время и ожидание

| Аргументы | Назначение и использование |
| --- | --- |
| `tm`, `sec`, `arg1`, `co` | Состояние coroutine или таймера и интервал в секундах. В Sleep arg1 задаёт миллисекунды; в GetSystemTimeAsFileTime — место для времени FILETIME. |

- [`seq.GetSystemTimeAsFileTime`](../../docs/core_catalog/bindings/seq.lm2#L6972)

  **Форма вызова [`GetSystemTimeAsFileTime`](../../docs/core_catalog/bindings/seq.lm2#L6972):**

  ```lm2
  seq.stc\GetSystemTimeAsFileTime(input_arg1)
  ```

  Источник: [coroutine.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-375) · [LMX adapter: seq.lm2:6967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6967)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_9130f56d572409ce).

  <a id="reading-method-capi_9130f56d572409ce"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.Sleep`](../../docs/core_catalog/bindings/seq.lm2#L7057)

  **Форма вызова [`Sleep`](../../docs/core_catalog/bindings/seq.lm2#L7057):**

  ```lm2
  seq.stc\Sleep(input_arg1)
  ```

  Источник: [coroutine.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-376) · [LMX adapter: seq.lm2:7052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-7052)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_814d56ceb7aedb7d).

  <a id="reading-method-capi_814d56ceb7aedb7d"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.cco_restart_timer`](../../docs/core_catalog/bindings/seq.lm2#L6765)

  **Форма вызова [`cco_restart_timer`](../../docs/core_catalog/bindings/seq.lm2#L6765):**

  ```lm2
  seq.stc\cco_restart_timer(input_tm)
  ```

  **Реализация в заголовке:** [coroutine.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-415) · [LMX adapter: seq.lm2:6761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6761)

  Источник: [coroutine.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-415) · [LMX adapter: seq.lm2:6761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6761)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_cf8202c195d3cbf8).

  <a id="reading-method-capi_cf8202c195d3cbf8"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.cco_sleep_sec`](../../docs/core_catalog/bindings/seq.lm2#L5826)

  **Форма вызова [`cco_sleep_sec`](../../docs/core_catalog/bindings/seq.lm2#L5826):**

  ```lm2
  seq.stc\cco_sleep_sec(input_sec)
  ```

  **Реализация в заголовке — варианты исходников:** [coroutine.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-384) · [LMX adapter: seq.lm2:5822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5822) · [coroutine.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-395) · [LMX adapter: seq.lm2:5822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5822)

  Источник: [coroutine.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-384) · [LMX adapter: seq.lm2:5822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5822)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_b3d1291644c6a3f8).

  <a id="reading-method-capi_b3d1291644c6a3f8"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.cco_start_timer_sec`](../../docs/core_catalog/bindings/seq.lm2#L6247)

  **Форма вызова [`cco_start_timer_sec`](../../docs/core_catalog/bindings/seq.lm2#L6247):**

  ```lm2
  seq.stc\cco_start_timer_sec(input_tm input_sec)
  ```

  **Реализация в заголовке:** [coroutine.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-410) · [LMX adapter: seq.lm2:6241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6241)

  Источник: [coroutine.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-410) · [LMX adapter: seq.lm2:6241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6241)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_36502cebfb22ad23).

  <a id="reading-method-capi_36502cebfb22ad23"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.cco_taskrunner`](../../docs/core_catalog/bindings/seq.lm2#L6982)

  **Форма вызова [`cco_taskrunner`](../../docs/core_catalog/bindings/seq.lm2#L6982):**

  ```lm2
  seq.stc\cco_taskrunner(input_co)
  ```

  **Реализация в заголовке:** [coroutine.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-258) · [LMX adapter: seq.lm2:6977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6977)

  Источник: [coroutine.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-241) · [LMX adapter: seq.lm2:6977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6977)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_74261830af78f0a6).

  <a id="reading-method-capi_74261830af78f0a6"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.cco_time`](../../docs/core_catalog/bindings/seq.lm2#L6689)

  64-битовое значение, представляющее 1/10-е использование с января 1 1601, 00:00 UTC

  **Форма вызова [`cco_time`](../../docs/core_catalog/bindings/seq.lm2#L6689):**

  ```lm2
  seq.stc\cco_time()
  ```

  <a id="worked-capi_5dce750745df44fd"></a>
  **Пример на LMX · `cco_time`**

  Измерим отклонение результата `cco_time` от опорного значения `reference`.

  ```lm2
  double:
      observed := seq.stc\cco_time(), difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация в заголовке — варианты исходников:** [coroutine.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-378) · [LMX adapter: seq.lm2:6683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6683) · [coroutine.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-389) · [LMX adapter: seq.lm2:6683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6683)

  Источник: [coroutine.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-378) · [LMX adapter: seq.lm2:6683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6683)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_5dce750745df44fd).

  <a id="reading-method-capi_5dce750745df44fd"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.cco_timer_elapsed_sec`](../../docs/core_catalog/bindings/seq.lm2#L6743)

  **Форма вызова [`cco_timer_elapsed_sec`](../../docs/core_catalog/bindings/seq.lm2#L6743):**

  ```lm2
  seq.stc\cco_timer_elapsed_sec(input_tm)
  ```

  **Реализация в заголовке:** [coroutine.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-423) · [LMX adapter: seq.lm2:6738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6738)

  Источник: [coroutine.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-423) · [LMX adapter: seq.lm2:6738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6738)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_283d1f997ad006b6).

  <a id="reading-method-capi_283d1f997ad006b6"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.cco_timer_expired`](../../docs/core_catalog/bindings/seq.lm2#L6757)

  **Форма вызова [`cco_timer_expired`](../../docs/core_catalog/bindings/seq.lm2#L6757):**

  ```lm2
  seq.stc\cco_timer_expired(input_tm)
  ```

  **Реализация в заголовке:** [coroutine.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-419) · [LMX adapter: seq.lm2:6752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6752)

  Источник: [coroutine.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-419) · [LMX adapter: seq.lm2:6752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6752)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_9849480239cc5025).

  <a id="reading-method-capi_9849480239cc5025"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.cco_timer_remaining_sec`](../../docs/core_catalog/bindings/seq.lm2#L6748)

  **Форма вызова [`cco_timer_remaining_sec`](../../docs/core_catalog/bindings/seq.lm2#L6748):**

  ```lm2
  seq.stc\cco_timer_remaining_sec(input_tm)
  ```

  **Реализация в заголовке:** [coroutine.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-427) · [LMX adapter: seq.lm2:6738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6738)

  Источник: [coroutine.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoroutine.h&lang=ru#line-427) · [LMX adapter: seq.lm2:6738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6738)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_c101cba45f4f8ac1).

  <a id="reading-method-capi_c101cba45f4f8ac1"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

### Математические и статистические помощники

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `n`, `x`, `k`, `func`, `size`, `data`, `a`, `b` | Численные аргументы, размер данных и требуемая точность. Func/data задают вычисляемую функцию и её состояние; xmin принимает найденную точку минимума. |
| `km`, `kba`, `text`, `argv`, `fp`, `ptr`, `fd`, `mode` | Аллокатор/объект данных, файловый источник или аргументы служебного парсера; suffix_array и n_threads задают выходной индекс и число потоков соответствующего алгоритма. |

- [`seq.coption_get`](../../docs/core_catalog/bindings/seq.lm2#L6378)

  **Результат:** ASCII val для короткого опциона; longopt.val для длинного опциона; -1, если argv[] полностью обработан; '?' для неизвестной опции или неоднозначной длинной опции; ':', если argument опции отсутствует

  **Форма вызова [`coption_get`](../../docs/core_catalog/bindings/seq.lm2#L6378):**

  ```lm2
  seq.stc\coption_get(input_opt input_argc input_argv input_shortopts input_longopts)
  ```

  **Реализация в заголовке:** [coption.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=ru#line-108) · [LMX adapter: seq.lm2:6361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6361)

  Источник: [coption.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=ru#line-103) · [LMX adapter: seq.lm2:6361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6361) · [coption.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=ru#line-108) · [LMX adapter: seq.lm2:6361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6361)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_e923c076bc8143ea).

  <a id="reading-method-capi_e923c076bc8143ea"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.coption_init`](../../docs/core_catalog/bindings/seq.lm2#L6680)

  **Форма вызова [`coption_init`](../../docs/core_catalog/bindings/seq.lm2#L6680):**

  ```lm2
  seq.stc\coption_init()
  ```

  **Реализация в заголовке:** [coption.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=ru#line-89) · [LMX adapter: seq.lm2:6675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6675)

  Источник: [coption.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=ru#line-89) · [LMX adapter: seq.lm2:6675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-6675)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_f228e61d8d6ee2da).

  <a id="reading-method-capi_f228e61d8d6ee2da"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.coption_permute_`](../../docs/core_catalog/bindings/seq.lm2#L5873)

  переместить argv[j] на n элементов влево

  **Форма вызова [`coption_permute_`](../../docs/core_catalog/bindings/seq.lm2#L5873):**

  ```lm2
  seq.stc\coption_permute_(input_argv input_j input_n)
  ```

  **Реализация в заголовке:** [coption.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=ru#line-95) · [LMX adapter: seq.lm2:5864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5864)

  Источник: [coption.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=ru#line-94) · [LMX adapter: seq.lm2:5864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5864) · [coption.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstc%2Finclude%2Fstc%2Fcoption.h&lang=ru#line-95) · [LMX adapter: seq.lm2:5864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-5864)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stc.ru.md#method-capi_f805820a4f496ba2).

  <a id="reading-method-capi_f805820a4f496ba2"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.kba_alloc`](../../docs/core_catalog/bindings/seq.lm2#L3290)

  Выделить memory из заблокированной arena

  **Результат:** pointer на memory об успехе; NULL при недостаточности memory или когда len превышает длину блока

  **Форма вызова [`kba_alloc`](../../docs/core_catalog/bindings/seq.lm2#L3290):**

  ```lm2
  seq.klib\kba_alloc(input_kba input_len input_aln)
  ```

  **Реализация C:** [kbarena.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=ru#line-62)

  Источник: [kbarena.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=ru#line-22) · [LMX adapter: seq.lm2:3280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3280) · [kbarena.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=ru#line-31) · [LMX adapter: seq.lm2:3280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3280)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_2b30ff58570fae00).

  <a id="reading-method-capi_2b30ff58570fae00"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.kba_capacity`](../../docs/core_catalog/bindings/seq.lm2#L2555)

  Получить емкость в byte

  **Форма вызова [`kba_capacity`](../../docs/core_catalog/bindings/seq.lm2#L2555):**

  ```lm2
  seq.klib\kba_capacity(input_ba_)
  ```

  **Реализация C:** [kbarena.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=ru#line-52)

  Источник: [kbarena.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=ru#line-39) · [LMX adapter: seq.lm2:2548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2548) · [kbarena.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=ru#line-40) · [LMX adapter: seq.lm2:2548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2548)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_f6d2f072a45130d1).

  <a id="reading-method-capi_f6d2f072a45130d1"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.kba_destroy`](../../docs/core_catalog/bindings/seq.lm2#L3871)

  Уничтожить заблокированную arena

  **Форма вызова [`kba_destroy`](../../docs/core_catalog/bindings/seq.lm2#L3871):**

  ```lm2
  seq.klib\kba_destroy(input_kba)
  ```

  **Реализация C:** [kbarena.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=ru#line-42)

  Источник: [kbarena.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=ru#line-19) · [LMX adapter: seq.lm2:3866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3866) · [kbarena.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=ru#line-20) · [LMX adapter: seq.lm2:3866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3866)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_7618572d6b658ce5).

  <a id="reading-method-capi_7618572d6b658ce5"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.kba_init`](../../docs/core_catalog/bindings/seq.lm2#L4184)

  Инициализировать заблокированную arena

  **Результат:** pointer на заблокированную arena

  **Форма вызова [`kba_init`](../../docs/core_catalog/bindings/seq.lm2#L4184):**

  ```lm2
  seq.klib\kba_init(input_blen)
  ```

  **Реализация C:** [kbarena.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=ru#line-29)

  Источник: [kbarena.h:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=ru#line-10) · [LMX adapter: seq.lm2:4177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4177) · [kbarena.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=ru#line-17) · [LMX adapter: seq.lm2:4177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4177)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_bd8c66105a13329d).

  <a id="reading-method-capi_bd8c66105a13329d"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.kba_restore`](../../docs/core_catalog/bindings/seq.lm2#L3856)

  Восстановить состояние (эффективно освободить всю memory, выделенную после сохранения сопряжения)

  **Форма вызова [`kba_restore`](../../docs/core_catalog/bindings/seq.lm2#L3856):**

  ```lm2
  seq.klib\kba_restore(input_kba)
  ```

  **Реализация C:** [kbarena.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=ru#line-96)

  Источник: [kbarena.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=ru#line-36) · [LMX adapter: seq.lm2:3850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3850) · [kbarena.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=ru#line-37) · [LMX adapter: seq.lm2:3850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3850)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_45db50e4dcaf93f8).

  <a id="reading-method-capi_45db50e4dcaf93f8"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.kba_save`](../../docs/core_catalog/bindings/seq.lm2#L3862)

  Сохранить состояние

  **Форма вызова [`kba_save`](../../docs/core_catalog/bindings/seq.lm2#L3862):**

  ```lm2
  seq.klib\kba_save(input_kba)
  ```

  **Реализация C:** [kbarena.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=ru#line-86)

  Источник: [kbarena.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=ru#line-33) · [LMX adapter: seq.lm2:3850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3850) · [kbarena.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.h&lang=ru#line-34) · [LMX adapter: seq.lm2:3850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3850)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_ef03f2a5b75c09d2).

  <a id="reading-method-capi_ef03f2a5b75c09d2"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.kcalloc`](../../docs/core_catalog/bindings/seq.lm2#L3275)

  **Форма вызова [`kcalloc`](../../docs/core_catalog/bindings/seq.lm2#L3275):**

  ```lm2
  seq.klib\kcalloc(input_km input_count input_size)
  ```

  **Реализация C:** [kalloc.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-157)

  Источник: [kalloc.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=ru#line-17) · [LMX adapter: seq.lm2:3267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3267)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_6bfaf7ab6ec12b22).

  <a id="reading-method-capi_6bfaf7ab6ec12b22"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.kclose`](../../docs/core_catalog/bindings/seq.lm2#L3846)

  **Форма вызова [`kclose`](../../docs/core_catalog/bindings/seq.lm2#L3846):**

  ```lm2
  seq.klib\kclose(input_handle)
  ```

  **Реализация C:** [kopen.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkopen.c&lang=ru#line-305)

  Источник: [kopen.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fkopen.h&lang=ru#line-8) · [LMX adapter: seq.lm2:3841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3841)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_7ed11dd71058eaf8).

  <a id="reading-method-capi_7ed11dd71058eaf8"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.ketopt`](../../docs/core_catalog/bindings/seq.lm2#L3544)

  Анализ параметров и argument командной строки

  **Результат:** ASCII для короткого опциона; ko_longopt_t::val для длинного варианта; -1, если argv[] полностью обработан; '?' для неизвестной опции или неоднозначной длинной опции; ':', если argument опции отсутствует

  **Форма вызова [`ketopt`](../../docs/core_catalog/bindings/seq.lm2#L3544):**

  ```lm2
  seq.klib\ketopt(input_s input_argc input_argv input_permute input_ostr input_longopts)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function имеет интерфейс, аналогичный GNU() getopt_long(). Каждый вызов анализирует одну опцию и возвращает имя опции.  s->arg указывает на argument опции, если он присутствует. function возвращает -1 при анализе всех argument командной строки. В этом случае s->ind — это index первого argument, не являющегося опцией.

  </details>

  **Реализация в заголовке:** [ketopt.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fketopt.h&lang=ru#line-56) · [LMX adapter: seq.lm2:3526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3526)

  Источник: [ketopt.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fketopt.h&lang=ru#line-36) · [LMX adapter: seq.lm2:3526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3526) · [ketopt.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fketopt.h&lang=ru#line-56) · [LMX adapter: seq.lm2:3526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3526)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_267113ae0eade2bf).

  <a id="reading-method-capi_267113ae0eade2bf"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.ketopt_permute`](../../docs/core_catalog/bindings/seq.lm2#L2696)

  **Форма вызова [`ketopt_permute`](../../docs/core_catalog/bindings/seq.lm2#L2696):**

  ```lm2
  seq.klib\ketopt_permute(input_argv input_j input_n)
  ```

  **Реализация в заголовке:** [ketopt.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fketopt.h&lang=ru#line-27) · [LMX adapter: seq.lm2:2689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2689)

  Источник: [ketopt.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fketopt.h&lang=ru#line-27) · [LMX adapter: seq.lm2:2689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2689)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_164756a04184d721).

  <a id="reading-method-capi_164756a04184d721"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.kf_betai`](../../docs/core_catalog/bindings/seq.lm2#L2575)

  **Форма вызова [`kf_betai`](../../docs/core_catalog/bindings/seq.lm2#L2575):**

  ```lm2
  seq.klib\kf_betai(input_a input_b input_x)
  ```

  **Реализация C:** [kmath.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-405)

  Источник: [kmath.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.h&lang=ru#line-32) · [LMX adapter: seq.lm2:2568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2568)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_066063310a7efb8e).

  <a id="reading-method-capi_066063310a7efb8e"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.kf_erfc`](../../docs/core_catalog/bindings/seq.lm2#L2602)

  дополнительная function ошибок {2}{\sqrt{\pi}} \int_x^{\infty} e^{-t^2} dt AS66, 2-й алгоритм, http://lib.stat.cmu.edu/apstat/66

  **Пример LMX:**

  ```lm2
  seq.klib\kf_erfc(0.0)
  ```

  Ожидаемый результат — `1.0`.

  **Форма вызова [`kf_erfc`](../../docs/core_catalog/bindings/seq.lm2#L2602):**

  ```lm2
  seq.klib\kf_erfc(input_x)
  ```

  **Реализация C:** [kmath.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-287)

  Источник: [kmath.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-283) · [kmath.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.h&lang=ru#line-29) · [LMX adapter: seq.lm2:2595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2595)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_1d8797c65cb29796).

  <a id="reading-method-capi_1d8797c65cb29796"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.kf_gammaq`](../../docs/core_catalog/bindings/seq.lm2#L2591)

  **Форма вызова [`kf_gammaq`](../../docs/core_catalog/bindings/seq.lm2#L2591):**

  ```lm2
  seq.klib\kf_gammaq(input_s input_z)
  ```

  **Реализация C:** [kmath.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-369)

  Источник: [kmath.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.h&lang=ru#line-31) · [LMX adapter: seq.lm2:2579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2579)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_1292d6a1fe0b9bfc).

  <a id="reading-method-capi_1292d6a1fe0b9bfc"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.kf_lgamma`](../../docs/core_catalog/bindings/seq.lm2#L2612)

  ****************** Специальные function * *******************

  **Форма вызова [`kf_lgamma`](../../docs/core_catalog/bindings/seq.lm2#L2612):**

  ```lm2
  seq.klib\kf_lgamma(input_z)
  ```

  <a id="worked-capi_f822c21eb8a00132"></a>
  **Пример на LMX · `kf_lgamma`**

  Измерим отклонение результата `kf_lgamma` от опорного значения `reference`.

  ```lm2
  double:
      observed := seq.klib\kf_lgamma(z), difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Логарифм гамма-function {\Gamma(z)} AS245, 2-й алгоритм, http://lib.stat.cmu.edu/apstat/245

  </details>

  **Реализация C:** [kmath.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-268)

  Источник: [kmath.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-264) · [kmath.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.h&lang=ru#line-24) · [LMX adapter: seq.lm2:2606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2606)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_f822c21eb8a00132).

  <a id="reading-method-capi_f822c21eb8a00132"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.kfree`](../../docs/core_catalog/bindings/seq.lm2#L3880)

  **Форма вызова [`kfree`](../../docs/core_catalog/bindings/seq.lm2#L3880):**

  ```lm2
  seq.klib\kfree(input_km input_ptr)
  ```

  **Реализация C:** [kalloc.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-80)

  Источник: [kalloc.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=ru#line-18) · [LMX adapter: seq.lm2:3875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3875)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_4c0805b572634c48).

  <a id="reading-method-capi_4c0805b572634c48"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.km_destroy`](../../docs/core_catalog/bindings/seq.lm2#L3888)

  **Форма вызова [`km_destroy`](../../docs/core_catalog/bindings/seq.lm2#L3888):**

  ```lm2
  seq.klib\km_destroy(input_km)
  ```

  **Реализация C:** [kalloc.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-50)

  Источник: [kalloc.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=ru#line-22) · [LMX adapter: seq.lm2:3884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3884)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_6c112a6e25587cc7).

  <a id="reading-method-capi_6c112a6e25587cc7"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.km_init`](../../docs/core_catalog/bindings/seq.lm2#L3821)

  **Форма вызова [`km_init`](../../docs/core_catalog/bindings/seq.lm2#L3821):**

  ```lm2
  seq.klib\km_init()
  ```

  **Реализация C:** [kalloc.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-48)

  Источник: [kalloc.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=ru#line-20) · [LMX adapter: seq.lm2:3816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3816)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_a7848bf20e3dea50).

  <a id="reading-method-capi_a7848bf20e3dea50"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.km_init2`](../../docs/core_catalog/bindings/seq.lm2#L3251)

  **Форма вызова [`km_init2`](../../docs/core_catalog/bindings/seq.lm2#L3251):**

  ```lm2
  seq.klib\km_init2(input_km_par input_min_core_size)
  ```

  **Реализация C:** [kalloc.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-38)

  Источник: [kalloc.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=ru#line-21) · [LMX adapter: seq.lm2:3244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3244)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_dbf9d7c0252d5a23).

  <a id="reading-method-capi_dbf9d7c0252d5a23"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.km_stat`](../../docs/core_catalog/bindings/seq.lm2#L2888)

  **Форма вызова [`km_stat`](../../docs/core_catalog/bindings/seq.lm2#L2888):**

  ```lm2
  seq.klib\km_stat(input__km input_s)
  ```

  **Реализация C:** [kalloc.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-197)

  Источник: [kalloc.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=ru#line-23) · [LMX adapter: seq.lm2:2882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2882)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_5690b54fd4babcc9).

  <a id="reading-method-capi_5690b54fd4babcc9"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.km_stat_print`](../../docs/core_catalog/bindings/seq.lm2#L2563)

  **Форма вызова [`km_stat_print`](../../docs/core_catalog/bindings/seq.lm2#L2563):**

  ```lm2
  seq.klib\km_stat_print(input_km)
  ```

  **Реализация C:** [kalloc.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-218)

  Источник: [kalloc.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=ru#line-24) · [LMX adapter: seq.lm2:2559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2559)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_6dd29116e31cbe03).

  <a id="reading-method-capi_6dd29116e31cbe03"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.kmalloc`](../../docs/core_catalog/bindings/seq.lm2#L3262)

  **Форма вызова [`kmalloc`](../../docs/core_catalog/bindings/seq.lm2#L3262):**

  ```lm2
  seq.klib\kmalloc(input_km input_size)
  ```

  **Реализация C:** [kalloc.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-128)

  Источник: [kalloc.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=ru#line-14) · [LMX adapter: seq.lm2:3255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3255)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_d8a4ee7ef195d3fc).

  <a id="reading-method-capi_d8a4ee7ef195d3fc"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.kmin_brent`](../../docs/core_catalog/bindings/seq.lm2#L3076)

  Эту function я скопировал где-то несколько лет назад с некоторыми своими модификациями, но забыл исходник.

  **Форма вызова [`kmin_brent`](../../docs/core_catalog/bindings/seq.lm2#L3076):**

  ```lm2
  seq.klib\kmin_brent(input_func input_a input_b input_data input_tol input_xmin)
  ```

  **Реализация C:** [kmath.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-88)

  Источник: [kmath.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-87) · [kmath.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.h&lang=ru#line-22) · [LMX adapter: seq.lm2:3061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3061)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_457bab0de5be9faa).

  <a id="reading-method-capi_457bab0de5be9faa"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.kmin_hj`](../../docs/core_catalog/bindings/seq.lm2#L3097)

  **Форма вызова [`kmin_hj`](../../docs/core_catalog/bindings/seq.lm2#L3097):**

  ```lm2
  seq.klib\kmin_hj(input_func input_n input_x input_data input_r input_eps input_max_calls)
  ```

  **Реализация C:** [kmath.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-46)

  Источник: [kmath.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.h&lang=ru#line-21) · [LMX adapter: seq.lm2:3081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3081)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_733be385083c2ea9).

  <a id="reading-method-capi_733be385083c2ea9"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.kn_format`](../../docs/core_catalog/bindings/seq.lm2#L3497)

  **Форма вызова [`kn_format`](../../docs/core_catalog/bindings/seq.lm2#L3497):**

  ```lm2
  seq.klib\kn_format(input_node input_root input_s)
  ```

  **Реализация C:** [knhx.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.c&lang=ru#line-145)

  Источник: [knhx.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.h&lang=ru#line-29) · [LMX adapter: seq.lm2:3489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3489)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_60b0e8fef4bd3302).

  <a id="reading-method-capi_60b0e8fef4bd3302"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.kn_parse`](../../docs/core_catalog/bindings/seq.lm2#L2790)

  **Форма вызова [`kn_parse`](../../docs/core_catalog/bindings/seq.lm2#L2790):**

  ```lm2
  seq.klib\kn_parse(input_nhx input__n input__error)
  ```

  **Реализация C:** [knhx.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.c&lang=ru#line-44)

  Источник: [knhx.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.h&lang=ru#line-28) · [LMX adapter: seq.lm2:2782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2782)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_69f6d1e03ed29dc4).

  <a id="reading-method-capi_69f6d1e03ed29dc4"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.knet_close`](../../docs/core_catalog/bindings/seq.lm2#L4099)

  **Форма вызова [`knet_close`](../../docs/core_catalog/bindings/seq.lm2#L4099):**

  ```lm2
  seq.klib\knet_close(input_fp)
  ```

  **Реализация C:** [knetfile.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=ru#line-572)

  Источник: [knetfile.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=ru#line-69) · [LMX adapter: seq.lm2:4094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4094)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_ebfedf6fb5774ca8).

  <a id="reading-method-capi_ebfedf6fb5774ca8"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.knet_dopen`](../../docs/core_catalog/bindings/seq.lm2#L2915)

  Это работает только с локальными файлами.

  **Форма вызова [`knet_dopen`](../../docs/core_catalog/bindings/seq.lm2#L2915):**

  ```lm2
  seq.klib\knet_dopen(input_fd input_mode)
  ```

  **Реализация C:** [knetfile.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=ru#line-495)

  Источник: [knetfile.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=ru#line-53) · [LMX adapter: seq.lm2:2907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2907) · [knetfile.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=ru#line-56) · [LMX adapter: seq.lm2:2907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2907)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_70284ead63756455).

  <a id="reading-method-capi_70284ead63756455"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.knet_open`](../../docs/core_catalog/bindings/seq.lm2#L2501)

  ***************** Общие процедуры * *******************

  **Форма вызова [`knet_open`](../../docs/core_catalog/bindings/seq.lm2#L2501):**

  ```lm2
  seq.klib\knet_open(input_fn input_mode)
  ```

  **Реализация C:** [knetfile.c:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=ru#line-451)

  Источник: [knetfile.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=ru#line-447) · [knetfile.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=ru#line-51) · [LMX adapter: seq.lm2:2494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2494)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_9f83cf5ffdc79db7).

  <a id="reading-method-capi_9f83cf5ffdc79db7"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.knet_read`](../../docs/core_catalog/bindings/seq.lm2#L3647)

  Если ->is_ready==0, эта процедура обновляет ->fd; в противном случае он просто читает из ->fd.

  **Форма вызова [`knet_read`](../../docs/core_catalog/bindings/seq.lm2#L3647):**

  ```lm2
  seq.klib\knet_read(input_fp input_buf input_len)
  ```

  **Реализация C:** [knetfile.c:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=ru#line-503)

  Источник: [knetfile.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=ru#line-58) · [LMX adapter: seq.lm2:3637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3637) · [knetfile.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=ru#line-62) · [LMX adapter: seq.lm2:3637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3637)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_1b4b6a2b89a8d2b4).

  <a id="reading-method-capi_1b4b6a2b89a8d2b4"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.knet_seek`](../../docs/core_catalog/bindings/seq.lm2#L3632)

  Эта процедура устанавливает только ->offset и ->is_ready=0. . Она не взаимодействует с сервером FTP.

  **Форма вызова [`knet_seek`](../../docs/core_catalog/bindings/seq.lm2#L3632):**

  ```lm2
  seq.klib\knet_seek(input_fp input_off input_whence)
  ```

  **Реализация C:** [knetfile.c:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=ru#line-531)

  Источник: [knetfile.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=ru#line-64) · [LMX adapter: seq.lm2:3622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3622) · [knetfile.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=ru#line-68) · [LMX adapter: seq.lm2:3622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3622)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_ff18aab6c6890b92).

  <a id="reading-method-capi_ff18aab6c6890b92"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.knet_win32_destroy`](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_d2635788711bcae8)

  **Форма вызова `knet_win32_destroy`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация C:** [knetfile.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=ru#line-139)

  Источник: [knetfile.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=ru#line-48) · [Описание LMX: base_klib.lmx:419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_klib.lmx&lang=ru#line-419)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_d2635788711bcae8).

  <a id="reading-method-capi_d2635788711bcae8"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.knet_win32_init`](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_55800a160677fdd8)

  **Форма вызова `knet_win32_init`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация C:** [knetfile.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=ru#line-134)

  Источник: [knetfile.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.h&lang=ru#line-47) · [Описание LMX: base_klib.lmx:421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_klib.lmx&lang=ru#line-421)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_55800a160677fdd8).

  <a id="reading-method-capi_55800a160677fdd8"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.kopen`](../../docs/core_catalog/bindings/seq.lm2#L2777)

  **Форма вызова [`kopen`](../../docs/core_catalog/bindings/seq.lm2#L2777):**

  ```lm2
  seq.klib\kopen(input_filename input_fd)
  ```

  **Реализация C:** [kopen.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkopen.c&lang=ru#line-236)

  Источник: [kopen.h:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fkopen.h&lang=ru#line-7) · [LMX adapter: seq.lm2:2770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2770)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_8b130bd833d3b248).

  <a id="reading-method-capi_8b130bd833d3b248"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.kr_jump_r`](../../docs/core_catalog/bindings/seq.lm2#L4126)

  **Форма вызова [`kr_jump_r`](../../docs/core_catalog/bindings/seq.lm2#L4126):**

  ```lm2
  seq.klib\kr_jump_r(input_r)
  ```

  **Реализация в заголовке:** [krng.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=ru#line-27) · [LMX adapter: seq.lm2:4122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4122)

  Источник: [krng.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=ru#line-27) · [LMX adapter: seq.lm2:4122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4122)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_5227200831c24753).

  <a id="reading-method-capi_5227200831c24753"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.kr_splitmix64`](../../docs/core_catalog/bindings/seq.lm2#L4203)

  **Форма вызова [`kr_splitmix64`](../../docs/core_catalog/bindings/seq.lm2#L4203):**

  ```lm2
  seq.klib\kr_splitmix64(input_x)
  ```

  **Реализация в заголовке:** [krng.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=ru#line-8) · [LMX adapter: seq.lm2:4198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4198)

  Источник: [krng.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=ru#line-8) · [LMX adapter: seq.lm2:4198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-4198)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_15e106d5859a0bf6).

  <a id="reading-method-capi_15e106d5859a0bf6"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.krealloc`](../../docs/core_catalog/bindings/seq.lm2#L3239)

  **Форма вызова [`krealloc`](../../docs/core_catalog/bindings/seq.lm2#L3239):**

  ```lm2
  seq.klib\krealloc(input_km input_ptr input_size)
  ```

  **Реализация C:** [kalloc.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-168)

  Источник: [kalloc.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=ru#line-15) · [LMX adapter: seq.lm2:3231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3231)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_f79ee37bb30d4da2).

  <a id="reading-method-capi_f79ee37bb30d4da2"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.krelocate`](../../docs/core_catalog/bindings/seq.lm2#L3227)

  **Форма вызова [`krelocate`](../../docs/core_catalog/bindings/seq.lm2#L3227):**

  ```lm2
  seq.klib\krelocate(input_km input_ap input_n_bytes)
  ```

  **Реализация C:** [kalloc.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-187)

  Источник: [kalloc.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.h&lang=ru#line-16) · [LMX adapter: seq.lm2:3219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3219)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_70387ab551504eea).

  <a id="reading-method-capi_70387ab551504eea"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.ksa_bwt`](../../docs/core_catalog/bindings/seq.lm2#L3780)

  **Форма вызова [`ksa_bwt`](../../docs/core_catalog/bindings/seq.lm2#L3780):**

  ```lm2
  seq.klib\ksa_bwt(input_text input_n input_k)
  ```

  **Реализация C:** [ksa.c:231 (SAIS_BWT)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fksa.c&lang=ru#line-231)

  Источник: [ksa.h:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fksa.h&lang=ru#line-10) · [LMX adapter: seq.lm2:3772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3772)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_1ef1fe81deae22a0).

  <a id="reading-method-capi_1ef1fe81deae22a0"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.ksa_bwt64`](../../docs/core_catalog/bindings/seq.lm2#L3767)

  **Форма вызова [`ksa_bwt64`](../../docs/core_catalog/bindings/seq.lm2#L3767):**

  ```lm2
  seq.klib\ksa_bwt64(input_text input_n input_k)
  ```

  **Реализация C:** [ksa.c:231 (SAIS_BWT)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fksa.c&lang=ru#line-231)

  Источник: [ksa.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fksa.h&lang=ru#line-12) · [LMX adapter: seq.lm2:3758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-3758)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_6a62bb59ad999d66).

  <a id="reading-method-capi_6a62bb59ad999d66"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.ksa_sa`](../../docs/core_catalog/bindings/seq.lm2#L2845)

  **Форма вызова [`ksa_sa`](../../docs/core_catalog/bindings/seq.lm2#L2845):**

  ```lm2
  seq.klib\ksa_sa(input_text input_suffix_array input_n input_k)
  ```

  **Реализация C:** [ksa.c:224 (SAIS_MAIN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fksa.c&lang=ru#line-224)

  Источник: [ksa.h:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fksa.h&lang=ru#line-9) · [LMX adapter: seq.lm2:2835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2835)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_ccdc0bc387d82b22).

  <a id="reading-method-capi_ccdc0bc387d82b22"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.ksa_sa64`](../../docs/core_catalog/bindings/seq.lm2#L2830)

  **Форма вызова [`ksa_sa64`](../../docs/core_catalog/bindings/seq.lm2#L2830):**

  ```lm2
  seq.klib\ksa_sa64(input_text input_suffix_array input_n input_k)
  ```

  **Реализация C:** [ksa.c:224 (SAIS_MAIN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fksa.c&lang=ru#line-224)

  Источник: [ksa.h:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fksa.h&lang=ru#line-11) · [LMX adapter: seq.lm2:2819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2819)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_0a4b483227fbe3ae).

  <a id="reading-method-capi_0a4b483227fbe3ae"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.kt_for`](../../docs/core_catalog/bindings/seq.lm2#L2959)

  **Форма вызова [`kt_for`](../../docs/core_catalog/bindings/seq.lm2#L2959):**

  ```lm2
  seq.klib\kt_for(input_n_threads input_func input_data input_n)
  ```

  **Реализация C:** [kthread.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.c&lang=ru#line-48)

  Источник: [kthread.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.h&lang=ru#line-8) · [LMX adapter: seq.lm2:2948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2948)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_82b9d4ab2138a4b3).

  <a id="reading-method-capi_82b9d4ab2138a4b3"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`seq.kt_pipeline`](../../docs/core_catalog/bindings/seq.lm2#L2975)

  **Форма вызова [`kt_pipeline`](../../docs/core_catalog/bindings/seq.lm2#L2975):**

  ```lm2
  seq.klib\kt_pipeline(input_n_threads input_func input_shared_data input_n_steps)
  ```

  **Реализация C:** [kthread.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.c&lang=ru#line-228)

  Источник: [kthread.h:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.h&lang=ru#line-9) · [LMX adapter: seq.lm2:2964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2964)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_8efff6fdce9faf4f).

  <a id="reading-method-capi_8efff6fdce9faf4f"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

<a id="example-capi_1d8797c65cb29796"></a>
#### Пример на LMX · `kf_erfc`

Для стандартного нормального распределения найдём вероятность оказаться выше среднего. В этой точке аргумент дополнительной функции ошибок `erfc` равен 0.

```lm2
UpperHalf:
    return: double
    run:
        double:
            offset := 0.0, tail := seq.klib\kf_erfc(offset)
        return: tail / 2.0
```

Значение `erfc(0)` равно 1. После деления на два получаем вероятность 0,5.

[`kf_erfc`](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_1d8797c65cb29796) · [Исходные данные](../../docs/core_catalog/bindings/base_klib.help.lm2#L42) · [Проверка вызова](../../docs/core_catalog/bindings/base_klib.help.lm2#L54)

**Практические примеры**

- [Собрать строку с числом и передать буфер](../../docs/core_catalog/bindings/help/base_klib.ru.md#scenario-more_data_klib_string)
