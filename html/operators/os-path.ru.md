# Пути файловой системы

Пути файловой системы — библиотеки cwalk, gb, tinydir и whereami.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `os\path`.

Путь можно разобрать на корень, каталог и имя, соединить с другой частью или нормализовать. Строковое преобразование пути и чтение состояния файловой системы — отдельные операции: для второго нужен доступ к реальному файлу или каталогу.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L6593) | Память, строки, контейнеры, файлы и системные службы. |
| whereami | [Справка](../../docs/core_catalog/bindings/extras_whereami.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/extras_whereami.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L6809) | Определение пути текущего исполняемого файла или модуля средствами выбранной платформы. |
| tinydir | [Справка](../../docs/core_catalog/bindings/systems_tinydir.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_tinydir.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L6676) | Перечисление файлов и каталогов и чтение их свойств. |
| cwalk | [Справка](../../docs/core_catalog/bindings/text_paths_cwalk.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/text_paths_cwalk.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/os.lm2#L6178) | Обработка корней, разделителей и сегментов . и .. независимо от файловой системы и без открытия файлов. |

## Содержание

- [Части пути](#purpose-parts)
- [Соединение и нормализация](#purpose-compose)
- [Проверка и сравнение путей](#purpose-comparison)

<a id="purpose-parts"></a>
## Части пути

Разбор выделяет корень, каталог, имя и расширение без чтения содержимого файла.

| Аргументы | Назначение и применение |
| --- | --- |
| `path` | Исходная строка пути с завершающим NUL. Разбор cwalk возвращает части этой строки без открытия файла; исходная память должна оставаться доступной, пока используются указатели на её части. |
| `new_basename`, `new_extension`, `new_root`, `value` | Строка, которой заменяется имя, расширение, корень либо выбранный сегмент. Результат преобразования целого пути записывается в buffer. |
| `buffer`, `buffer_size` | Выходной буфер и его ёмкость в байтах, включая место для NUL. Функции change возвращают полную требуемую длину без NUL, даже при усечении; для полного результата требуется возвращённая длина + 1 байт. |
| `basename`, `extension`, `length` | basename и extension получают указатель внутрь path, length — длину найденной части в байтах. Расширение cwalk начинается с точки; используйте его выходы только при true. get_dirname и get_root возвращают через length длину начальной части пути. Найденная часть не обязательно заканчивается NUL на своей границе. |
| `segment` | Структура обхода cwalk: get_first_segment/get_last_segment заполняют её по path, get_next_segment/get_previous_segment изменяют текущую позицию. get_segment_type читает выбранный сегмент; change_segment берёт из него исходный путь и заменяемую часть. |

- [`os\path\cwk_path_change_basename`](../../docs/core_catalog/bindings/os.lm2#L6364)

  Изменяет базовое имя пути к файлу.

  **Результат:** Возвращает размер, который имел бы полный новый путь, если бы он не был усечен.

  **Форма вызова [`cwk_path_change_basename`](../../docs/core_catalog/bindings/os.lm2#L6364):**

  ```lm2
  os\path\cwalk\cwk_path_change_basename(input_path input_new_basename input_buffer input_buffer_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function изменяет базовое имя пути к файлу. Эта function не будет записывать больше, чем может содержать указанный buffer. Однако сгенерированная string всегда заканчивается нулем, даже если записан не весь путь. function возвращает общее количество символов, которое будет иметь полный buffer, даже если он не был записан полностью. Путь может быть тем же адресом memory, что и buffer.

  </details>

  **Реализация C:** [cwalk.c:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-972)

  Источник: [cwalk.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-231) · [Адаптер LMX: os.lm2:6352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6352) · [cwalk.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-249) · [Адаптер LMX: os.lm2:6352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6352)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_cwalk.ru.md#method-capi_69c121dbf7dbe341).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:249 (cwalk: cwk_path_change_basename)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-249) · [Адаптер LMX: os.lm2:6352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6352)

- [`os\path\cwk_path_change_extension`](../../docs/core_catalog/bindings/os.lm2#L6380)

  Изменяет расширение пути к файлу.

  **Результат:** Возвращает общий размер вывода, если бы он не был усечен.

  **Форма вызова [`cwk_path_change_extension`](../../docs/core_catalog/bindings/os.lm2#L6380):**

  ```lm2
  os\path\cwalk\cwk_path_change_extension(input_path input_new_extension input_buffer input_buffer_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function изменяет расширение имени файла. function добавит расширение, если базовое имя не имеет расширения, или будет использовать расширение в качестве базового имени, если путь не имеет базового имени. Эта function не будет записывать больше, чем может содержать указанный buffer. Однако сгенерированная string всегда заканчивается нулем, даже если записан не весь путь. function возвращает общее количество символов, которое будет иметь полный buffer, даже если он не был записан полностью. Путь может быть тем же адресом memory, что и buffer.

  </details>

  **Реализация C:** [cwalk.c:1075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-1075)

  Источник: [cwalk.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-294) · [Адаптер LMX: os.lm2:6368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6368) · [cwalk.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-315) · [Адаптер LMX: os.lm2:6368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6368)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_cwalk.ru.md#method-capi_a8bd7373d7c02b53).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:315 (cwalk: cwk_path_change_extension)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-315) · [Адаптер LMX: os.lm2:6368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6368)

  <a id="scenario-data_path_extension"></a>
  **Сменить расширение выходного файла**

  Имя выходного файла получим из имени входного, заменив расширение. Затем отдельно выделим новое расширение, чтобы проверить его без повторного разбора пути вручную.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/os.lm2"
  include: "../bindings/extensions/cwalk.lm2"

  PathExtension:
      return: int
      run:
          []char:
              sourcePath := "archive/report.csv\0"
              newExtension := ".json\0"
          @char:
              output := Standard\malloc(128)
              extension := 0
          size_t: length := 0
          Standard\assert(output != 0)
          os\path\cwk_path_set_style(CwalkNative\CWK_STYLE_UNIX())
          Standard\assert(os\path\cwk_path_change_extension(@sourcePath[0], @newExtension[0], output, 128) < 128)
          Standard\assert(Standard\strcmp(output, "archive/report.json") = 0)
          Standard\assert(os\path\cwk_path_get_extension(output, @extension, @length))
          Standard\assert(length = 5 && Standard\memcmp(extension, ".json", length) = 0)
          Standard\puts(output)
          Standard\free(output)
          return: 0
  ```

  archive/report.csv превращается в archive/report.json; выделенное расширение — .json длиной 5 байт. Оно указывает внутрь общего буфера и отдельно не освобождается.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_path_extension.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_path_extension.lm3&lang=ru&ref=main#line-1)

- [`os\path\cwk_path_change_root`](../../docs/core_catalog/bindings/os.lm2#L6396)

  Изменяет корень пути.

  **Результат:** Возвращает общее количество символов нового пути.

  **Форма вызова [`cwk_path_change_root`](../../docs/core_catalog/bindings/os.lm2#L6396):**

  ```lm2
  os\path\cwalk\cwk_path_change_root(input_path input_new_root input_buffer input_buffer_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function изменяет корень пути. Это не нормализует результат.
  Результат будет записан в buffer, который может быть усечен, если buffer недостаточно велик для хранения полного пути. Однако усеченный результат всегда будет завершаться нулем. Возвращаемое значение — это количество символов, которое занял бы результирующий путь, если бы он не был усечен (за исключением символа, завершающегося нулем).

  </details>

  **Реализация C:** [cwalk.c:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-895)

  Источник: [cwalk.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-171) · [Адаптер LMX: os.lm2:6384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6384) · [cwalk.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-188) · [Адаптер LMX: os.lm2:6384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6384)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_cwalk.ru.md#method-capi_723ee1a29966d7d8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:188 (cwalk: cwk_path_change_root)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-188) · [Адаптер LMX: os.lm2:6384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6384)

- [`os\path\cwk_path_change_segment`](../../docs/core_catalog/bindings/os.lm2#L6487)

  Изменяет содержимое сегмента.

  **Результат:** Возвращает общий размер, который был бы записан, если бы выходные данные не были усечены.

  **Форма вызова [`cwk_path_change_segment`](../../docs/core_catalog/bindings/os.lm2#L6487):**

  ```lm2
  os\path\cwalk\cwk_path_change_segment(input_segment input_value input_buffer input_buffer_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function заменяет содержимое сегмента отправленным значением и выводит весь новый путь к отправленному buffer. Результату может потребоваться меньше или больше места, чем раньше, если длина нового значения отличается от исходной длины. Вывод усекается, если новый путь превышает размер отправленного buffer, но он всегда завершается нулем. Источник сегмента и отправленный buffer могут быть одинаковыми.

  </details>

  **Реализация C:** [cwalk.c:1361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-1361)

  Источник: [cwalk.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-426) · [Адаптер LMX: os.lm2:6474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6474) · [cwalk.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-443) · [Адаптер LMX: os.lm2:6474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6474)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_cwalk.ru.md#method-capi_8ee943a741172dff).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:443 (cwalk: cwk_path_change_segment)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-443) · [Адаптер LMX: os.lm2:6474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6474)

- [`os\path\cwk_path_get_basename`](../../docs/core_catalog/bindings/os.lm2#L6284)

  Получает базовое имя пути к файлу.

  **Форма вызова [`cwk_path_get_basename`](../../docs/core_catalog/bindings/os.lm2#L6284):**

  ```lm2
  os\path\cwalk\cwk_path_get_basename(input_path input_basename input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function получает базовое имя пути к файлу. pointer на начало базового имени будет возвращен через parameter basename. Этот pointer будет расположен на первой букве после разделителя. Длина пути к файлу будет возвращена через parameter длины. Длина будет равна нулю, а базовое имя — NULL, если базовое имя недоступно.

  </details>

  **Реализация C:** [cwalk.c:947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-947)

  Источник: [cwalk.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-213) · [Адаптер LMX: os.lm2:6275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6275) · [cwalk.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-228) · [Адаптер LMX: os.lm2:6275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6275)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_cwalk.ru.md#method-capi_f6ccd4486c2de713).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:228 (cwalk: cwk_path_get_basename)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-228) · [Адаптер LMX: os.lm2:6275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6275)

- [`os\path\cwk_path_get_dirname`](../../docs/core_catalog/bindings/os.lm2#L6440)

  Получает имя пути к файлу.

  **Форма вызова [`cwk_path_get_dirname`](../../docs/core_catalog/bindings/os.lm2#L6440):**

  ```lm2
  os\path\cwalk\cwk_path_get_dirname(input_path input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function определяет имя каталога пути к файлу и возвращает длину, до которой символ считается его частью. Если имя каталога не найдено, длина будет равна нулю. Начало имени каталога всегда равно отправленному pointer пути.

  </details>

  **Реализация C:** [cwalk.c:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-1021)

  Источник: [cwalk.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-252) · [Адаптер LMX: os.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6433) · [cwalk.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-263) · [Адаптер LMX: os.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_cwalk.ru.md#method-capi_1c7dbb91c503421f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:263 (cwalk: cwk_path_get_dirname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-263) · [Адаптер LMX: os.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6433)

- [`os\path\cwk_path_get_extension`](../../docs/core_catalog/bindings/os.lm2#L6299)

  Получает расширение пути к файлу.

  **Результат:** Возвращает true, если расширение найдено, или false в противном случае.

  **Форма вызова [`cwk_path_get_extension`](../../docs/core_catalog/bindings/os.lm2#L6299):**

  ```lm2
  os\path\cwalk\cwk_path_get_extension(input_path input_extension input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function извлекает часть расширения пути к файлу. pointer на начало расширения будет возвращен через parameter расширения, если расширение найдено и возвращается true. Этот pointer будет расположен на точке. Длина имени расширения будет возвращена через parameter длины. Если расширение не найдено, оба parameter не будут затронуты и будет возвращено значение false.

  </details>

  **Реализация C:** [cwalk.c:1038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-1038)

  Источник: [cwalk.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-265) · [Адаптер LMX: os.lm2:6288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6288) · [cwalk.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-280) · [Адаптер LMX: os.lm2:6288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6288)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_cwalk.ru.md#method-capi_490390dac14bebc0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:280 (cwalk: cwk_path_get_extension)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-280) · [Адаптер LMX: os.lm2:6288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6288)

- [`os\path\cwk_path_get_first_segment`](../../docs/core_catalog/bindings/os.lm2#L6461)

  Получает первый сегмент пути.

  **Результат:** Возвращает true, если сегмент есть, или false, если его нет.

  **Форма вызова [`cwk_path_get_first_segment`](../../docs/core_catalog/bindings/os.lm2#L6461):**

  ```lm2
  os\path\cwalk\cwk_path_get_first_segment(input_path input_segment)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function находит первый сегмент пути. Позиция сегмента устанавливается по первому символу после разделителя, а длина учитывает все символы до следующего разделителя (исключая разделитель).

  </details>

  **Реализация C:** [cwalk.c:1227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-1227)

  Источник: [cwalk.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-357) · [Адаптер LMX: os.lm2:6452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6452) · [cwalk.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-368) · [Адаптер LMX: os.lm2:6452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6452)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_cwalk.ru.md#method-capi_a3ed9c04ac6e8da5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:368 (cwalk: cwk_path_get_first_segment)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-368) · [Адаптер LMX: os.lm2:6452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6452)

- [`os\path\cwk_path_get_last_segment`](../../docs/core_catalog/bindings/os.lm2#L6469)

  Получает последний сегмент пути.

  **Результат:** Возвращает true, если сегмент есть, или false, если его нет.

  **Форма вызова [`cwk_path_get_last_segment`](../../docs/core_catalog/bindings/os.lm2#L6469):**

  ```lm2
  os\path\cwalk\cwk_path_get_last_segment(input_path input_segment)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function получает последний сегмент пути. Эта function может возвращать значение false, если путь не содержит сегментов, и в этом случае отправленный parameter сегмента не изменяется. Позиция сегмента устанавливается по первому символу после разделителя, а длина учитывает все символы до конца пути (исключая разделитель).

  </details>

  **Реализация C:** [cwalk.c:1242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-1242)

  Источник: [cwalk.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-371) · [Адаптер LMX: os.lm2:6452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6452) · [cwalk.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-384) · [Адаптер LMX: os.lm2:6452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6452)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_cwalk.ru.md#method-capi_d21933e8977a4e19).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:384 (cwalk: cwk_path_get_last_segment)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-384) · [Адаптер LMX: os.lm2:6452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6452)

- [`os\path\cwk_path_get_next_segment`](../../docs/core_catalog/bindings/os.lm2#L6522)

  Переход к следующему сегменту.

  **Результат:** Возвращает true, если был найден другой сегмент, или false в противном случае.

  **Форма вызова [`cwk_path_get_next_segment`](../../docs/core_catalog/bindings/os.lm2#L6522):**

  ```lm2
  os\path\cwalk\cwk_path_get_next_segment(input_segment)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function перемещает текущий сегмент к следующему сегменту. Если сегментов больше не осталось, отправленная structure сегмента останется неизменной и будет возвращено значение false.

  </details>

  **Реализация C:** [cwalk.c:1261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-1261)

  Источник: [cwalk.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-387) · [Адаптер LMX: os.lm2:6515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6515) · [cwalk.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-397) · [Адаптер LMX: os.lm2:6515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6515)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_cwalk.ru.md#method-capi_6cdac48814727d0f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:397 (cwalk: cwk_path_get_next_segment)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-397) · [Адаптер LMX: os.lm2:6515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6515)

- [`os\path\cwk_path_get_previous_segment`](../../docs/core_catalog/bindings/os.lm2#L6529)

  Переход к предыдущему сегменту.

  **Результат:** Возвращает true, если перед этим сегментом есть сегмент, или false в противном случае.

  **Форма вызова [`cwk_path_get_previous_segment`](../../docs/core_catalog/bindings/os.lm2#L6529):**

  ```lm2
  os\path\cwalk\cwk_path_get_previous_segment(input_segment)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function перемещает текущий сегмент к предыдущему сегменту. Если текущий сегмент является первым, отправленная structure сегмента останется неизменной и будет возвращено значение false.

  </details>

  **Реализация C:** [cwalk.c:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-1299)

  Источник: [cwalk.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-399) · [Адаптер LMX: os.lm2:6515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6515) · [cwalk.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-410) · [Адаптер LMX: os.lm2:6515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6515)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_cwalk.ru.md#method-capi_a367a53e0140b6f9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:410 (cwalk: cwk_path_get_previous_segment)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-410) · [Адаптер LMX: os.lm2:6515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6515)

- [`os\path\cwk_path_get_root`](../../docs/core_catalog/bindings/os.lm2#L6447)

  Определяет корень пути.

  **Форма вызова [`cwk_path_get_root`](../../docs/core_catalog/bindings/os.lm2#L6447):**

  ```lm2
  os\path\cwalk\cwk_path_get_root(input_path input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function определяет корень пути, находя его длину. Корень всегда начинается с указанного пути. Если путь не имеет корня, длина будет равна нулю.

  </details>

  **Реализация C:** [cwalk.c:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-884)

  Источник: [cwalk.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-159) · [Адаптер LMX: os.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6433) · [cwalk.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-169) · [Адаптер LMX: os.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_cwalk.ru.md#method-capi_ca73545fb5618350).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:169 (cwalk: cwk_path_get_root)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-169) · [Адаптер LMX: os.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6433)

- [`os\path\cwk_path_get_segment_type`](../../docs/core_catalog/bindings/os.lm2#L6510)

  Получает type отправленного сегмента пути.

  **Результат:** Возвращает type сегмента.

  **Форма вызова [`cwk_path_get_segment_type`](../../docs/core_catalog/bindings/os.lm2#L6510):**

  ```lm2
  os\path\cwalk\cwk_path_get_segment_type(input_segment)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function проверяет содержимое сегмента и определяет его type. В настоящее время существует три type CWK_NORMAL, CWK_CURRENT  и CWK_BACK. Сегмент CWK_NORMAL — это обычная папка или запись в файле. CWK_CURRENT — это "./", а CWK_BACK — это сегмент "../".

  </details>

  **Реализация C:** [cwalk.c:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-1330)

  Источник: [cwalk.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-412) · [Адаптер LMX: os.lm2:6503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6503) · [cwalk.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-423) · [Адаптер LMX: os.lm2:6503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6503)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_cwalk.ru.md#method-capi_ba6c3f7205f18531).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:423 (cwalk: cwk_path_get_segment_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-423) · [Адаптер LMX: os.lm2:6503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6503)

- [`os\path\cwk_path_has_extension`](../../docs/core_catalog/bindings/os.lm2#L6211)

  Определяет, имеет ли путь к файлу расширение.

  **Результат:** Возвращает true, если путь имеет расширение, или false в противном случае.

  **Форма вызова [`cwk_path_has_extension`](../../docs/core_catalog/bindings/os.lm2#L6211):**

  ```lm2
  os\path\cwalk\cwk_path_has_extension(input_path)
  ```

  <a id="worked-capi_3b21db6a7aba0a1a"></a>
  **Пример на LMX · `cwk_path_has_extension`**

  Сохраним ответ `cwk_path_has_extension` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := os\path\cwalk\cwk_path_has_extension(path)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function определяет, имеет ли путь к отправленному файлу расширение.
  Это будет иметь значение true, если последний сегмент пути содержит точку.

  </details>

  **Реализация C:** [cwalk.c:1066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-1066)

  Источник: [cwalk.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-283) · [Адаптер LMX: os.lm2:6204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6204) · [cwalk.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-292) · [Адаптер LMX: os.lm2:6204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6204)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_cwalk.ru.md#method-capi_3b21db6a7aba0a1a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:292 (cwalk: cwk_path_has_extension)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-292) · [Адаптер LMX: os.lm2:6204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6204)

- [`os\path\path_extension`](../../docs/core_catalog/bindings/os.lm2#L6618)

  **Форма вызова [`gb_path_extension`](../../docs/core_catalog/bindings/os.lm2#L6618):**

  ```lm2
  os\path\gb\path_extension(input_path)
  ```

  **Реализация в заголовке:** [gb.h:8107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8107) · [Адаптер LMX: os.lm2:6608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6608)

  Источник: [gb.h:2076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2076) · [Адаптер LMX: os.lm2:6608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6608)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_59646a54d139ce76).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2076 (gb: gb_path_extension)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2076) · [Адаптер LMX: os.lm2:6608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6608)

- [`os\path\path_is_root`](../../docs/core_catalog/bindings/os.lm2#L6637)

  **Форма вызова [`gb_path_is_root`](../../docs/core_catalog/bindings/os.lm2#L6637):**

  ```lm2
  os\path\gb\path_is_root(input_path)
  ```

  **Реализация в заголовке:** [gb.h:8089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8089) · [Адаптер LMX: os.lm2:6622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6622)

  Источник: [gb.h:2074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2074) · [Адаптер LMX: os.lm2:6622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6622)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_250eecade7aaaa9f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2074 (gb: gb_path_is_root)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2074) · [Адаптер LMX: os.lm2:6622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6622)

<a id="purpose-compose"></a>
## Соединение и нормализация

Соединение учитывает корень пути, а нормализация упрощает его текстовые компоненты.

| Аргументы | Назначение и применение |
| --- | --- |
| `base`, `base_directory`, `path` | Для get_absolute base задаёт базовый путь, а path — присоединяемый путь. Для get_relative base_directory задаёт каталог, относительно которого выражается целевой path. normalize и проверки is_absolute/is_relative получают только path. |
| `path_a`, `path_b`, `paths` | join соединяет две строки path_a и path_b; join_multiple получает массив строк paths, заканчивающийся указателем NULL. Все строки путей имеют завершающий NUL. |
| `buffer`, `buffer_size` | Выходной буфер и его ёмкость в байтах с местом для NUL. Возвращаемое значение — длина полного результата без NUL; сравнивайте её с buffer_size, чтобы обнаружить усечение. Для размещения всего результата нужно на один байт больше возвращённой длины. |

- [`os\path\cwk_path_get_absolute`](../../docs/core_catalog/bindings/os.lm2#L6332)

  Генерирует абсолютный путь на основе базы.

  **Результат:** Возвращает общее количество символов нового абсолютного пути.

  **Форма вызова [`cwk_path_get_absolute`](../../docs/core_catalog/bindings/os.lm2#L6332):**

  ```lm2
  os\path\cwalk\cwk_path_get_absolute(input_base input_path input_buffer input_buffer_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function генерирует абсолютный путь на основе базового пути и другого пути. Гарантированно возвращается абсолютный путь. Если второй отправленный путь является абсолютным, он переопределит базовый путь. Результат будет записан в buffer, который может быть усечен, если buffer недостаточно велик для хранения полного пути. Однако усеченный результат всегда будет завершаться нулем. Возвращаемое значение — это количество символов, которое занял бы результирующий путь, если бы он не был усечен (за исключением символа, завершающегося нулем).

  </details>

  **Реализация C:** [cwalk.c:681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-681)

  Источник: [cwalk.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-74) · [Адаптер LMX: os.lm2:6320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6320) · [cwalk.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-93) · [Адаптер LMX: os.lm2:6320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6320)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_cwalk.ru.md#method-capi_216201e0298dc98c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:93 (cwalk: cwk_path_get_absolute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-93) · [Адаптер LMX: os.lm2:6320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6320)

- [`os\path\cwk_path_get_relative`](../../docs/core_catalog/bindings/os.lm2#L6316)

  Генерирует относительный путь на основе базы.

  **Результат:** Возвращает общее количество символов полного пути.

  **Форма вызова [`cwk_path_get_relative`](../../docs/core_catalog/bindings/os.lm2#L6316):**

  ```lm2
  os\path\cwalk\cwk_path_get_relative(input_base_directory input_path input_buffer input_buffer_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function генерирует относительный путь на основе базового пути и другого пути. Он определяет, как добраться до отправленного пути, начиная с базового каталога. Результат будет записан в buffer, который может быть усечен, если buffer недостаточно велик для хранения полного пути. Однако усеченный результат всегда будет завершаться нулем. Возвращаемое значение — это количество символов, которое занял бы результирующий путь, если бы он не был усечен (за исключением символа, завершающегося нулем).

  </details>

  **Реализация C:** [cwalk.c:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-753)

  Источник: [cwalk.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-96) · [Адаптер LMX: os.lm2:6304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6304) · [cwalk.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-114) · [Адаптер LMX: os.lm2:6304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6304)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_cwalk.ru.md#method-capi_8bdafbb7f8f05bcb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:114 (cwalk: cwk_path_get_relative)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-114) · [Адаптер LMX: os.lm2:6304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6304)

  <a id="scenario-data_path_relative"></a>
  **Построить относительную ссылку**

  Найдём путь от каталога страницы к изображению в соседнем каталоге. Затем восстановим абсолютный адрес по этой ссылке: обратное преобразование проверит выбранную точку отсчёта.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/os.lm2"
  include: "../bindings/extensions/cwalk.lm2"

  PathRelative:
      return: int
      run:
          []char:
              basePath := "/srv/site/pages\0"
              imagePath := "/srv/site/assets/logo.svg\0"
          @char:
              relative := Standard\malloc(128)
              restored := Standard\malloc(128)
          Standard\assert(relative != 0 && restored != 0)
          os\path\cwk_path_set_style(CwalkNative\CWK_STYLE_UNIX())
          Standard\assert(os\path\cwk_path_get_relative(@basePath[0], @imagePath[0], relative, 128) < 128)
          Standard\assert(Standard\strcmp(relative, "../assets/logo.svg") = 0)
          Standard\assert(os\path\cwk_path_get_absolute(@basePath[0], relative, restored, 128) < 128)
          Standard\assert(Standard\strcmp(restored, "/srv/site/assets/logo.svg") = 0)
          Standard\assert(Standard\strcmp(relative "../assets/logo.svg") = 0)
          Standard\puts("link: ../assets/logo.svg")
          Standard\free(restored)
          Standard\free(relative)
          return: 0
  ```

  От /srv/site/pages до изображения нужна ссылка ../assets/logo.svg. Её разрешение относительно каталога страницы возвращает /srv/site/assets/logo.svg.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_path_relative.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_path_relative.lm3&lang=ru&ref=main#line-1)

- [`os\path\cwk_path_is_absolute`](../../docs/core_catalog/bindings/os.lm2#L6218)

  Определите, является ли путь абсолютным или нет.

  **Результат:** Возвращает true, если путь абсолютный, или false в противном случае.

  **Форма вызова [`cwk_path_is_absolute`](../../docs/core_catalog/bindings/os.lm2#L6218):**

  ```lm2
  os\path\cwalk\cwk_path_is_absolute(input_path)
  ```

  <a id="worked-capi_57429dc8c975e83d"></a>
  **Пример на LMX · `cwk_path_is_absolute`**

  Сохраним ответ `cwk_path_is_absolute` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := os\path\cwalk\cwk_path_is_absolute(path)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function проверяет, является ли путь абсолютным путем или нет. Путь считается абсолютным, если его корень заканчивается разделителем.

  </details>

  **Реализация C:** [cwalk.c:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-929)

  Источник: [cwalk.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-191) · [Адаптер LMX: os.lm2:6204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6204) · [cwalk.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-200) · [Адаптер LMX: os.lm2:6204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6204)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_cwalk.ru.md#method-capi_57429dc8c975e83d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:200 (cwalk: cwk_path_is_absolute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-200) · [Адаптер LMX: os.lm2:6204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6204)

- [`os\path\cwk_path_is_relative`](../../docs/core_catalog/bindings/os.lm2#L6225)

  Определите, является ли путь относительным или нет.

  **Результат:** Возвращает true, если путь относительный, или false в противном случае.

  **Форма вызова [`cwk_path_is_relative`](../../docs/core_catalog/bindings/os.lm2#L6225):**

  ```lm2
  os\path\cwalk\cwk_path_is_relative(input_path)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function проверяет, является ли путь относительным или нет. Путь считается относительным, если корень не заканчивается разделителем.

  </details>

  **Реализация C:** [cwalk.c:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-941)

  Источник: [cwalk.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-202) · [Адаптер LMX: os.lm2:6204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6204) · [cwalk.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-211) · [Адаптер LMX: os.lm2:6204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6204)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_cwalk.ru.md#method-capi_373e6cb7184a409a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:211 (cwalk: cwk_path_is_relative)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-211) · [Адаптер LMX: os.lm2:6204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6204)

- [`os\path\cwk_path_join`](../../docs/core_catalog/bindings/os.lm2#L6348)

  Соединяет два пути вместе.

  **Результат:** Возвращает общее количество символов полного объединенного пути.

  **Форма вызова [`cwk_path_join`](../../docs/core_catalog/bindings/os.lm2#L6348):**

  ```lm2
  os\path\cwalk\cwk_path_join(input_path_a input_path_b input_buffer input_buffer_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function генерирует новый путь путем объединения двух отправленных путей. Он удалит разделители double и, в отличие от cwk_path_get_absolute, позволяет использовать два относительных пути для объединения. Результат будет записан в buffer, который может быть усечен, если buffer недостаточно велик для хранения полного пути. Однако усеченный результат всегда будет завершаться нулем. Возвращаемое значение — это количество символов, которое занял бы результирующий путь, если бы он не был усечен (исключая символ, завершающийся нулем).

  </details>

  **Реализация C:** [cwalk.c:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-860)

  Источник: [cwalk.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-117) · [Адаптер LMX: os.lm2:6336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6336) · [cwalk.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-135) · [Адаптер LMX: os.lm2:6336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6336)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_cwalk.ru.md#method-capi_56b69d2109e12f89).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:135 (cwalk: cwk_path_join)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-135) · [Адаптер LMX: os.lm2:6336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6336)

- [`os\path\cwk_path_join_multiple`](../../docs/core_catalog/bindings/os.lm2#L6412)

  Объединяет несколько путей вместе.

  **Результат:** Возвращает общее количество символов полного объединенного пути.

  **Форма вызова [`cwk_path_join_multiple`](../../docs/core_catalog/bindings/os.lm2#L6412):**

  ```lm2
  os\path\cwalk\cwk_path_join_multiple(input_paths input_buffer input_buffer_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function генерирует новый путь, объединяя несколько путей вместе. Он удалит разделители double и, в отличие от cwk_path_get_absolute, позволяет использовать несколько относительных путей для объединения. Последний путь отправленного array string должен быть установлен как NULL. Результат будет записан в buffer, который может быть усечен, если buffer недостаточно велик для хранения полного пути. Однако усеченный результат всегда будет завершаться нулем. Возвращаемое значение — это количество символов, которое занял бы результирующий путь, если бы он не был усечен (исключая символ, завершающийся нулем).

  </details>

  **Реализация C:** [cwalk.c:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-876)

  Источник: [cwalk.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-138) · [Адаптер LMX: os.lm2:6401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6401) · [cwalk.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-156) · [Адаптер LMX: os.lm2:6401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6401)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_cwalk.ru.md#method-capi_981e5c75a2c15d7d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:156 (cwalk: cwk_path_join_multiple)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-156) · [Адаптер LMX: os.lm2:6401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6401)

- [`os\path\cwk_path_normalize`](../../docs/core_catalog/bindings/os.lm2#L6428)

  Создает нормализованную версию пути.

  **Результат:** Размер полного нормализованного пути, если он не был усечен.

  **Форма вызова [`cwk_path_normalize`](../../docs/core_catalog/bindings/os.lm2#L6428):**

  ```lm2
  os\path\cwalk\cwk_path_normalize(input_path input_buffer input_buffer_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function создает нормализованную версию пути в указанном buffer. Эта function не будет записывать больше, чем может содержать указанный buffer. Однако сгенерированная string всегда заканчивается нулем, даже если записан не весь путь. function возвращает общее количество символов, которое будет иметь полный buffer, даже если он не был записан полностью. Путь может быть тем же адресом memory, что и buffer.

  Для нормализованного пути будет справедливо следующее:
  1) "../"  будет решена.
  2) "./"  будет удален.
  Разделители 3) double  будут закреплены одним разделителем.
  4) суффиксы-разделители будут удалены.

  </details>

  **Реализация C:** [cwalk.c:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-1146)

  Источник: [cwalk.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-318) · [Адаптер LMX: os.lm2:6417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6417) · [cwalk.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-340) · [Адаптер LMX: os.lm2:6417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6417)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_cwalk.ru.md#method-capi_1470bbef0221734d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:340 (cwalk: cwk_path_normalize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-340) · [Адаптер LMX: os.lm2:6417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6417)

  <a id="scenario-data_path_normalize"></a>
  **Убрать лишние переходы в пути**

  Выберем Unix-правила разделителей и уберём из пути текущий каталог и переход назад. Это строковое преобразование: существование файла для него не требуется.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/os.lm2"
  include: "../bindings/extensions/cwalk.lm2"

  PathNormalize:
      return: int
      run:
          []char: sourcePath := "/home/ana/./notes/../report.txt\0"
          @char: normalized := Standard\malloc(128)
          Standard\assert(normalized != 0)
          os\path\cwk_path_set_style(CwalkNative\CWK_STYLE_UNIX())
          size_t: length := os\path\cwk_path_normalize(@sourcePath[0], normalized, 128)
          Standard\assert(length < 128 && length = Standard\strlen(normalized))
          Standard\assert(Standard\strcmp(normalized, "/home/ana/report.txt") = 0)
          Standard\puts(normalized)
          Standard\free(normalized)
          return: 0
  ```

  Путь /home/ana/./notes/../report.txt становится /home/ana/report.txt. Проверяем длину результата и освобождаем буфер.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_path_normalize.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_path_normalize.lm3&lang=ru&ref=main#line-1)

- [`os\path\path_is_absolute`](../../docs/core_catalog/bindings/os.lm2#L6627)

  **Форма вызова [`gb_path_is_absolute`](../../docs/core_catalog/bindings/os.lm2#L6627):**

  ```lm2
  os\path\gb\path_is_absolute(input_path)
  ```

  **Реализация в заголовке:** [gb.h:8074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8074) · [Адаптер LMX: os.lm2:6622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6622)

  Источник: [gb.h:2072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2072) · [Адаптер LMX: os.lm2:6622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6622)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_c9b0aa026bb86e6c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2072 (gb: gb_path_is_absolute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2072) · [Адаптер LMX: os.lm2:6622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6622)

- [`os\path\path_is_relative`](../../docs/core_catalog/bindings/os.lm2#L6632)

  **Форма вызова [`gb_path_is_relative`](../../docs/core_catalog/bindings/os.lm2#L6632):**

  ```lm2
  os\path\gb\path_is_relative(input_path)
  ```

  **Реализация в заголовке:** [gb.h:8087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8087) · [Адаптер LMX: os.lm2:6622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6622)

  Источник: [gb.h:2073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2073) · [Адаптер LMX: os.lm2:6622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6622)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_a69b55a5b09feb5f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2073 (gb: gb_path_is_relative)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2073) · [Адаптер LMX: os.lm2:6622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6622)

<a id="example-capi_1470bbef0221734d"></a>
### Пример на LMX · `cwk_path_normalize`

Выберем правила Unix. Для строки C `/a/./b/../c` подготовим отдельный выходной буфер на восемь байтов.

```lm2
SimplifyPath:
    const: @char: path
    @char: buffer
    return: size_t
    run:
        size_t: capacity := 8
        return: os\path\cwalk\cwk_path_normalize(path buffer capacity)
```

Компонент `.` оставляет текущий каталог, а `..` отменяет переход в `b`. Получаем `/a/c` длиной 4 байта без завершающего нуля.

[`cwk_path_normalize`](../../docs/core_catalog/bindings/help/text_paths_cwalk.ru.md#method-capi_1470bbef0221734d) · [Исходные данные](../../docs/core_catalog/bindings/text_paths_cwalk.help.lm2#L75) · [Проверка вызова](../../docs/core_catalog/bindings/text_paths_cwalk.help.lm2#L98)

**Практические примеры**

- [Сменить расширение выходного файла](../../docs/core_catalog/bindings/help/text_paths_cwalk.ru.md#scenario-data_path_extension)
- [Убрать лишние переходы в пути](../../docs/core_catalog/bindings/help/text_paths_cwalk.ru.md#scenario-data_path_normalize)
- [Построить относительную ссылку](../../docs/core_catalog/bindings/help/text_paths_cwalk.ru.md#scenario-data_path_relative)

<a id="purpose-comparison"></a>
## Проверка и сравнение путей

Эта группа объединяет сравнение пути с запросами состояния реального файла или каталога.

| Аргументы | Назначение и применение |
| --- | --- |
| `path_base`, `path_other` | Два пути для cwk_path_get_intersection; результат задаёт длину совпадающей начальной части path_base в байтах. |
| `path`, `str`, `style` | path — строка анализируемого пути. cwk_path_is_separator проверяет символ по адресу str внутри строки с завершающим NUL. style выбирает правила CWK_STYLE_UNIX или CWK_STYLE_WINDOWS; get_style вызывается без аргументов, guess_style определяет стиль по path. |
| `a` | Распределитель gb для результата gb_path_get_full_name. Возвращённая строка принадлежит вызывающему и освобождается через этот же распределитель. |
| `dir`, `path` | tinydir_open/tinydir_open_sorted открывают каталог path и заполняют dir. tinydir_next передвигает обычный обход, пока dir.has_next установлен; tinydir_close освобождает ресурсы dir. |
| `file` | Выходная запись tinydir_file: file_open заполняет её по path, readfile — для текущего элемента dir, readfile_n — для выбранного индекса. |
| `i` | Индекс от 0 до dir.n_files − 1 для каталога, открытого через tinydir_open_sorted. readfile_n получает запись с этим индексом; open_subdir_n открывает выбранный подкаталог в том же dir. |
| `out`, `capacity` | Буфер whereami и его ёмкость в байтах. Первый вызов с out = NULL и capacity = 0 получает длину пути; выделите длина + 1 байт, повторите вызов и самостоятельно запишите NUL после пути. whereami не добавляет NUL. Возвращается длина без NUL либо -1 при ошибке. |
| `dirname_length` | Необязательный выходной указатель whereami для длины каталога в полученном пути. Заполняется только при достаточной capacity; NULL означает, что эта длина не нужна. |

- [`os\path\cwk_path_get_intersection`](../../docs/core_catalog/bindings/os.lm2#L6189)

  Находит общие части в двух путях.

  **Результат:** Возвращает количество символов, которые являются общими в базовом пути.

  **Форма вызова [`cwk_path_get_intersection`](../../docs/core_catalog/bindings/os.lm2#L6189):**

  ```lm2
  os\path\cwalk\cwk_path_get_intersection(input_path_base input_path_other)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function находит общие части в двух путях и возвращает числовые символы из начала базового пути, которые равны другому пути.

  </details>

  **Реализация C:** [cwalk.c:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-1158)

  Источник: [cwalk.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-343) · [Адаптер LMX: os.lm2:6181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6181) · [cwalk.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-354) · [Адаптер LMX: os.lm2:6181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6181)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_cwalk.ru.md#method-capi_4a01ef7cfcfaeab9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:354 (cwalk: cwk_path_get_intersection)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-354) · [Адаптер LMX: os.lm2:6181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6181)

- [`os\path\cwk_path_get_style`](../../docs/core_catalog/bindings/os.lm2#L6498)

  Получает конфигурацию стиля пути.

  **Результат:** Возвращает текущую конфигурацию стиля пути.

  **Форма вызова [`cwk_path_get_style`](../../docs/core_catalog/bindings/os.lm2#L6498):**

  ```lm2
  os\path\cwalk\cwk_path_get_style()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function получает конфигурацию стиля, которая в настоящее время используется для путей. Эта конфигурация определяет, как анализируются и генерируются пути.

  </details>

  **Реализация C:** [cwalk.c:1475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-1475)

  Источник: [cwalk.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-484) · [Адаптер LMX: os.lm2:6491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6491) · [cwalk.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-492) · [Адаптер LMX: os.lm2:6491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6491)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_cwalk.ru.md#method-capi_825eaee5cbc088aa).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:492 (cwalk: cwk_path_get_style)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-492) · [Адаптер LMX: os.lm2:6491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6491)

- [`os\path\cwk_path_guess_style`](../../docs/core_catalog/bindings/os.lm2#L6200)

  Угадывает стиль пути.

  **Результат:** Возвращает стиль, который, скорее всего, используется для пути.

  **Форма вызова [`cwk_path_guess_style`](../../docs/core_catalog/bindings/os.lm2#L6200):**

  ```lm2
  os\path\cwalk\cwk_path_guess_style(input_path)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function угадывает стиль пути на основе отправленной string пути. При догадке будут учитываться корень и type косых черт, содержащихся в пути, и возвращаться стиль, который с большей вероятностью используется в пути.

  </details>

  **Реализация C:** [cwalk.c:1414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-1414)

  Источник: [cwalk.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-459) · [Адаптер LMX: os.lm2:6193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6193) · [cwalk.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-469) · [Адаптер LMX: os.lm2:6193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6193)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_cwalk.ru.md#method-capi_3c35b8300cc05418).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:469 (cwalk: cwk_path_guess_style)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-469) · [Адаптер LMX: os.lm2:6193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6193)

- [`os\path\cwk_path_is_separator`](../../docs/core_catalog/bindings/os.lm2#L6236)

  Проверяет, указывает ли отправленный pointer на разделитель.

  **Результат:** Возвращает true, если это разделитель, или false в противном случае.

  **Форма вызова [`cwk_path_is_separator`](../../docs/core_catalog/bindings/os.lm2#L6236):**

  ```lm2
  os\path\cwalk\cwk_path_is_separator(input_str)
  ```

  <a id="worked-capi_670ea66024d36ce0"></a>
  **Пример на LMX · `cwk_path_is_separator`**

  Сохраним ответ `cwk_path_is_separator` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := os\path\cwalk\cwk_path_is_separator(str)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function просто проверяет, указывает ли отправленный pointer на разделитель, который должен заканчиваться нулем (но не обязательно после разделителя). function вернет true, если это разделитель, или false в противном случае.

  </details>

  **Реализация C:** [cwalk.c:1344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-1344)

  Источник: [cwalk.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-446) · [Адаптер LMX: os.lm2:6229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6229) · [cwalk.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-457) · [Адаптер LMX: os.lm2:6229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6229)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_cwalk.ru.md#method-capi_670ea66024d36ce0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:457 (cwalk: cwk_path_is_separator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-457) · [Адаптер LMX: os.lm2:6229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6229)

- [`os\path\cwk_path_set_style`](../../docs/core_catalog/bindings/os.lm2#L6258)

  Настраивает, какой стиль пути используется.

  **Форма вызова [`cwk_path_set_style`](../../docs/core_catalog/bindings/os.lm2#L6258):**

  ```lm2
  os\path\cwalk\cwk_path_set_style(input_style)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function определяет, какой стиль пути используется. В настоящее время поддерживаются следующие стили.

  CWK_STYLE_WINDOWS: используйте обратную косую черту в качестве разделителя и тома для корня.
  CWK_STYLE_UNIX: используйте косую черту в качестве разделителя и косую черту для корня.

  </details>

  **Реализация C:** [cwalk.c:1467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-1467)

  Источник: [cwalk.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-471) · [Адаптер LMX: os.lm2:6253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6253) · [cwalk.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-482) · [Адаптер LMX: os.lm2:6253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6253)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_cwalk.ru.md#method-capi_037b944d5b838ad2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:482 (cwalk: cwk_path_set_style)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-482) · [Адаптер LMX: os.lm2:6253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6253)

- [`os\path\path_base_name`](../../docs/core_catalog/bindings/os.lm2#L6613)

  **Форма вызова [`gb_path_base_name`](../../docs/core_catalog/bindings/os.lm2#L6613):**

  ```lm2
  os\path\gb\path_base_name(input_path)
  ```

  **Реализация в заголовке:** [gb.h:8100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8100) · [Адаптер LMX: os.lm2:6608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6608)

  Источник: [gb.h:2075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2075) · [Адаптер LMX: os.lm2:6608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6608)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_cef96ba1ccdeae90).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2075 (gb: gb_path_base_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2075) · [Адаптер LMX: os.lm2:6608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6608)

- [`os\path\path_get_full_name`](../../docs/core_catalog/bindings/os.lm2#L6661)

  **Форма вызова [`gb_path_get_full_name`](../../docs/core_catalog/bindings/os.lm2#L6661):**

  ```lm2
  os\path\gb\path_get_full_name(input_a input_path)
  ```

  **Реализация в заголовке:** [gb.h:8120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8120) · [Адаптер LMX: os.lm2:6654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6654)

  Источник: [gb.h:2077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2077) · [Адаптер LMX: os.lm2:6654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6654)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_cf6a39c5d0630973).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Исходник C: gb.h:2077 (gb: gb_path_get_full_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2077) · [Адаптер LMX: os.lm2:6654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6654)

- [`os\path\tinydir_close`](../../docs/core_catalog/bindings/os.lm2#L6766)

  **Фрагмент исходного примера:**

  ```c
                  }
                  printf("\n");
          }

  bail:
          tinydir_close(&dir);
          return 0;
  }
  ```

  Укажите доступный локальный каталог. Программа читает сведения о файлах. Лицензия примера — BSD-2-Clause.

  **Форма вызова [`tinydir_close`](../../docs/core_catalog/bindings/os.lm2#L6766):**

  ```lm2
  os\path\tinydir\tinydir_close(input_dir)
  ```

  **Реализация в заголовке:** [tinydir.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-424) · [Адаптер LMX: os.lm2:6762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6762)

  Источник: [tinydir.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-242) · [Адаптер LMX: os.lm2:6762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6762) · [random_access_sample.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinydir%2Fsamples%2Frandom_access_sample.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinydir.ru.md#method-capi_2585a83e8ccbd515).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Исходник C: tinydir.h:242 (tinydir: tinydir_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-242) · [Адаптер LMX: os.lm2:6762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6762)

- [`os\path\tinydir_file_open`](../../docs/core_catalog/bindings/os.lm2#L6748)

  **Фрагмент исходного примера:**

  ```c
  if (argc != 2)
  {
          fprintf(stderr, "Usage: test filename\n");
          return 1;
  }
  if (tinydir_file_open(&file, argv[1]) == -1)
  {
          perror("Error opening file");
          return 1;
  }
  printf("Path: %s\nName: %s\nExtension: %s\nIs dir? %s\nIs regular file? %s\n",
             file.path, file.name, file.extension,
             file.is_dir?"yes":"no", file.is_reg?"yes":"no");
  ```

  Укажите доступный локальный каталог. Программа читает сведения о файлах. Лицензия примера — BSD-2-Clause.

  **Форма вызова [`tinydir_file_open`](../../docs/core_catalog/bindings/os.lm2#L6748):**

  ```lm2
  os\path\tinydir\tinydir_file_open(input_file input_path)
  ```

  **Реализация в заголовке:** [tinydir.h:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-640) · [Адаптер LMX: os.lm2:6740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6740)

  Источник: [tinydir.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-254) · [Адаптер LMX: os.lm2:6740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6740) · [file_open_sample.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinydir%2Fsamples%2Ffile_open_sample.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinydir.ru.md#method-capi_e12a950a0a52ddda).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Исходник C: tinydir.h:254 (tinydir: tinydir_file_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-254) · [Адаптер LMX: os.lm2:6740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6740)

  <a id="scenario-more_systems_tinydir_file"></a>
  **Выделить имя и расширение существующего файла**

  Создадим небольшой файл report.csv и запросим его описание через tinydir. Проверка касается реального файла в рабочем каталоге.

  ```lm3
  include: "../bindings/os.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsTinydirFile:
      return: int
      run:
          @Standard\File: output := Standard\fopen("report.csv" "wb")
          Standard\assert(output != 0)
          Standard\assert(Standard\fputs("name,value\n" output) >= 0)
          Standard\assert(Standard\fclose(output) = 0)
          os\path\tinydir\tinydir_file: file
          Standard\assert(os\path\tinydir\tinydir_file_open(@file "report.csv") = 0)
          Standard\assert(file\is_reg != 0 && file\is_dir = 0)
          Standard\assert(Standard\strcmp(file\name "report.csv") = 0 && Standard\strcmp(file\extension "csv") = 0)
          Standard\assert(Standard\remove("report.csv") = 0)
          Standard\puts("file = report.csv; extension = csv")
          return: 0
  ```

  Описание различает обычный файл и каталог, возвращает имя report.csv и расширение csv. После проверки временный файл удаляется.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tinydir_file.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tinydir_file.lm3&lang=ru&ref=main#line-1)

- [`os\path\tinydir_next`](../../docs/core_catalog/bindings/os.lm2#L6758)

  **Фрагмент исходного примера:**

  ```c
                  {
                          printf("/");
                  }
                  printf("\n");

                  if (tinydir_next(&dir) == -1)
                  {
                          perror("Error getting next file");
                          goto bail;
                  }
          }

  bail:
  ```

  Укажите доступный локальный каталог. Программа читает сведения о файлах. Лицензия примера — BSD-2-Clause.

  **Форма вызова [`tinydir_next`](../../docs/core_catalog/bindings/os.lm2#L6758):**

  ```lm2
  os\path\tinydir\tinydir_next(input_dir)
  ```

  **Реализация в заголовке:** [tinydir.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-457) · [Адаптер LMX: os.lm2:6753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6753)

  Источник: [tinydir.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-245) · [Адаптер LMX: os.lm2:6753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6753) · [iterate_sample.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinydir%2Fsamples%2Fiterate_sample.c&lang=ru#line-29)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinydir.ru.md#method-capi_9bd6fd5a2929cd21).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Исходник C: tinydir.h:245 (tinydir: tinydir_next)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-245) · [Адаптер LMX: os.lm2:6753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6753)

- [`os\path\tinydir_open`](../../docs/core_catalog/bindings/os.lm2#L6717)

  декларации

  **Фрагмент исходного примера:**

  ```c
  #include <tinydir.h>

  int main(void)
  {
          tinydir_dir dir;
          if (tinydir_open(&dir, ".") == -1)
          {
                  perror("Error opening file");
                  goto bail;
          }

          while (dir.has_next)
          {
  ```

  Укажите доступный локальный каталог. Программа читает сведения о файлах. Лицензия примера — BSD-2-Clause.

  **Форма вызова [`tinydir_open`](../../docs/core_catalog/bindings/os.lm2#L6717):**

  ```lm2
  os\path\tinydir\tinydir_open(input_dir input_path)
  ```

  **Реализация в заголовке:** [tinydir.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-270) · [Адаптер LMX: os.lm2:6709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6709)

  Источник: [tinydir.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-235) · [Адаптер LMX: os.lm2:6709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6709) · [tinydir.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-238) · [Адаптер LMX: os.lm2:6709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6709)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinydir.ru.md#method-capi_a1cfc64ca51a6dae).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Исходник C: tinydir.h:238 (tinydir: tinydir_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-238) · [Адаптер LMX: os.lm2:6709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6709)

- [`os\path\tinydir_open_sorted`](../../docs/core_catalog/bindings/os.lm2#L6723)

  **Фрагмент исходного примера:**

  ```c

  int main(int argc, char *argv[])
  {
          tinydir_dir dir;
          size_t i;
          if (tinydir_open_sorted(&dir, argc >= 2 ? argv[1] : ".") == -1)
          {
                  perror("Error opening file");
                  goto bail;
          }

          for (i = 0; i < dir.n_files; i++)
          {
  ```

  Укажите доступный локальный каталог. Программа читает сведения о файлах. Лицензия примера — BSD-2-Clause.

  **Форма вызова [`tinydir_open_sorted`](../../docs/core_catalog/bindings/os.lm2#L6723):**

  ```lm2
  os\path\tinydir\tinydir_open_sorted(input_dir input_path)
  ```

  **Реализация в заголовке:** [tinydir.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-361) · [Адаптер LMX: os.lm2:6709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6709)

  Источник: [tinydir.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-240) · [Адаптер LMX: os.lm2:6709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6709) · [random_access_sample.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinydir%2Fsamples%2Frandom_access_sample.c&lang=ru#line-8)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinydir.ru.md#method-capi_01d45144eb37c616).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Исходник C: tinydir.h:240 (tinydir: tinydir_open_sorted)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-240) · [Адаптер LMX: os.lm2:6709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6709)

- [`os\path\tinydir_open_subdir_n`](../../docs/core_catalog/bindings/os.lm2#L6735)

  **Форма вызова [`tinydir_open_subdir_n`](../../docs/core_catalog/bindings/os.lm2#L6735):**

  ```lm2
  os\path\tinydir\tinydir_open_subdir_n(input_dir input_i)
  ```

  **Реализация в заголовке:** [tinydir.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-614) · [Адаптер LMX: os.lm2:6728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6728)

  Источник: [tinydir.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-251) · [Адаптер LMX: os.lm2:6728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6728)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinydir.ru.md#method-capi_816347a61128c803).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Исходник C: tinydir.h:251 (tinydir: tinydir_open_subdir_n)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-251) · [Адаптер LMX: os.lm2:6728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6728)

- [`os\path\tinydir_readfile`](../../docs/core_catalog/bindings/os.lm2#L6688)

  **Фрагмент исходного примера:**

  ```c
  }

  while (dir.has_next)
  {
          tinydir_file file;
          if (tinydir_readfile(&dir, &file) == -1)
          {
                  perror("Error getting file");
                  goto bail;
          }

          printf("%s", file.name);
          if (file.is_dir)
  ```

  Укажите доступный локальный каталог. Программа читает сведения о файлах. Лицензия примера — BSD-2-Clause.

  **Форма вызова [`tinydir_readfile`](../../docs/core_catalog/bindings/os.lm2#L6688):**

  ```lm2
  os\path\tinydir\tinydir_readfile(input_dir input_file)
  ```

  **Реализация в заголовке:** [tinydir.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-504) · [Адаптер LMX: os.lm2:6679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6679)

  Источник: [tinydir.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-247) · [Адаптер LMX: os.lm2:6679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6679) · [iterate_sample.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinydir%2Fsamples%2Fiterate_sample.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinydir.ru.md#method-capi_9bd92f3e865d3c91).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Исходник C: tinydir.h:247 (tinydir: tinydir_readfile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-247) · [Адаптер LMX: os.lm2:6679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6679)

- [`os\path\tinydir_readfile_n`](../../docs/core_catalog/bindings/os.lm2#L6704)

  **Фрагмент исходного примера:**

  ```c
  }

  for (i = 0; i < dir.n_files; i++)
  {
          tinydir_file file;
          if (tinydir_readfile_n(&dir, &file, i) == -1)
          {
                  perror("Error getting file");
                  goto bail;
          }

          printf("%s", file.name);
          if (file.is_dir)
  ```

  Укажите доступный локальный каталог. Программа читает сведения о файлах. Лицензия примера — BSD-2-Clause.

  **Форма вызова [`tinydir_readfile_n`](../../docs/core_catalog/bindings/os.lm2#L6704):**

  ```lm2
  os\path\tinydir\tinydir_readfile_n(input_dir input_file input_i)
  ```

  **Реализация в заголовке:** [tinydir.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-594) · [Адаптер LMX: os.lm2:6693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6693)

  Источник: [tinydir.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-249) · [Адаптер LMX: os.lm2:6693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6693) · [random_access_sample.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinydir%2Fsamples%2Frandom_access_sample.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_tinydir.ru.md#method-capi_07a7326bf829b13b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Исходник C: tinydir.h:249 (tinydir: tinydir_readfile_n)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-249) · [Адаптер LMX: os.lm2:6693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6693)

- [`os\path\wai_getExecutablePath`](../../docs/core_catalog/bindings/os.lm2#L6821)

  **Фрагмент исходного примера:**

  ```c
  char* path = NULL;
  int length, dirname_length;

  printf("library loaded\n");

  length = wai_getExecutablePath(NULL, 0, &dirname_length);
  if (length > 0)
  {
    path = (char*)malloc(length + 1);
    wai_getExecutablePath(path, length, &dirname_length);
    path[length] = '\0';

    printf("executable path: %s\n", path);
  ```

  Лицензия примера — MIT.

  **Форма вызова [`wai_getExecutablePath`](../../docs/core_catalog/bindings/os.lm2#L6821):**

  ```lm2
  os\path\whereami\wai_getExecutablePath(input_out input_capacity input_dirname_length)
  ```

  <details>
  <summary>Реализация C — варианты исходников (6)</summary>

  - [whereami.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=ru#line-152)
  - [whereami.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=ru#line-203)
  - [whereami.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=ru#line-391)
  - [whereami.c:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=ru#line-499)
  - [whereami.c:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=ru#line-607)
  - [whereami.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=ru#line-712)

  </details>

  Источник: [whereami.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.h&lang=ru#line-41) · [Адаптер LMX: os.lm2:6812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6812) · [library.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fwhereami%2Fexample%2Flibrary.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_whereami.ru.md#method-capi_5f8b741ff264264e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Исполняемый файл](https://ru.wikipedia.org/wiki/%D0%98%D1%81%D0%BF%D0%BE%D0%BB%D0%BD%D1%8F%D0%B5%D0%BC%D1%8B%D0%B9_%D1%84%D0%B0%D0%B9%D0%BB) · [Исходник C: whereami.h:41 (whereami: wai_getExecutablePath)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.h&lang=ru#line-41) · [Адаптер LMX: os.lm2:6812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6812)

  <a id="scenario-more_systems_executable_directory"></a>
  **Получить каталог выполняемой программы**

  Сначала запросим длину пути исполняемого файла, затем выделим буфер с дополнительным байтом для завершающего нуля.

  ```lm3
  include: "../bindings/os.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsExecutableDirectory:
      return: int
      run:
          int:
              length := os\path\whereami\wai_getExecutablePath(0 0 0)
              directoryEnd := 0
          Standard\assert(length > 0)
          @char: path := Standard\malloc(length + 1)
          Standard\assert(path != 0)
          Standard\assert(os\path\whereami\wai_getExecutablePath(path length @directoryEnd) = length)
          path[length] := 0
          Standard\assert(path[0] = 47 && directoryEnd > 0 && directoryEnd < length)
          Standard\assert(path[directoryEnd] = 47)
          @Standard\File: file := Standard\fopen(path "rb")
          Standard\assert(file != 0)
          Standard\assert(Standard\fclose(file) = 0)
          Standard\free(path)
          Standard\puts("executable path and directory boundary found")
          return: 0
  ```

  Повторный запрос заполняет абсолютный путь и смещение конца каталога. Проверим разделитель и существование файла, не привязываясь к имени временного каталога.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_executable_directory.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_executable_directory.lm3&lang=ru&ref=main#line-1)

- [`os\path\wai_getModulePath`](../../docs/core_catalog/bindings/os.lm2#L6828)

  **Фрагмент исходного примера:**

  ```c
    printf("  dirname: %s\n", path);
    printf("  basename: %s\n", path + dirname_length + 1);
    free(path);
  }

  length = wai_getModulePath(NULL, 0, &dirname_length);
  if (length > 0)
  {
    path = (char*)malloc(length + 1);
    wai_getModulePath(path, length, &dirname_length);
    path[length] = '\0';

    printf("module path: %s\n", path);
  ```

  Лицензия примера — MIT.

  **Форма вызова [`wai_getModulePath`](../../docs/core_catalog/bindings/os.lm2#L6828):**

  ```lm2
  os\path\whereami\wai_getModulePath(input_out input_capacity input_dirname_length)
  ```

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [whereami.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=ru#line-158)
  - [whereami.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=ru#line-265)
  - [whereami.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=ru#line-442)
  - [whereami.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=ru#line-548)
  - [whereami.c:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=ru#line-764)

  </details>

  Источник: [whereami.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.h&lang=ru#line-63) · [Адаптер LMX: os.lm2:6812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6812) · [library.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fwhereami%2Fexample%2Flibrary.c&lang=ru#line-30)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_whereami.ru.md#method-capi_41dbd56714810e95).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Исполняемый файл](https://ru.wikipedia.org/wiki/%D0%98%D1%81%D0%BF%D0%BE%D0%BB%D0%BD%D1%8F%D0%B5%D0%BC%D1%8B%D0%B9_%D1%84%D0%B0%D0%B9%D0%BB) · [Исходник C: whereami.h:63 (whereami: wai_getModulePath)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.h&lang=ru#line-63) · [Адаптер LMX: os.lm2:6812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6812)

<a id="example-capi_5f8b741ff264264e"></a>
### Пример на LMX · `wai_getExecutablePath`

Узнаем, сколько байтов нужно для пути к запущенной программе. Укажем нулевую ёмкость и пустые указатели для пути и длины каталога.

```lm2
PathBufferSize:
    @char: destination
    @int: directoryLength
    return: int
    run:
        int:
            capacity := 0
            length := os\path\whereami\wai_getExecutablePath(destination capacity directoryLength)
        if: length < 0
            return: length
        return: length + 1
```

К положительной длине добавляем один байт, чтобы самим записать в конце нуль. При ошибке сохраняем отрицательный код.

[`wai_getExecutablePath`](../../docs/core_catalog/bindings/help/extras_whereami.ru.md#method-capi_5f8b741ff264264e) · [Исходные данные](../../docs/core_catalog/bindings/extras_whereami.help.lm2#L65) · [Проверка вызова](../../docs/core_catalog/bindings/extras_whereami.help.lm2#L83)

**Практические примеры**

- [Получить каталог выполняемой программы](../../docs/core_catalog/bindings/help/extras_whereami.ru.md#scenario-more_systems_executable_directory)

<a id="example-capi_a1cfc64ca51a6dae"></a>
### Пример на LMX · `tinydir_open`

Передадим в TinyDir пустую строку C вместо пути и отдельное место под описание каталога.

```lm2
EmptyDirectoryName:
    @os\path\tinydir\tinydir_dir: directory
    const: @char: path
    return: int
    run:
        return: os\path\tinydir\tinydir_open(directory path)
```

Результат −1 означает отказ. Описание каталога ещё нельзя использовать для чтения файлов.

[`tinydir_open`](../../docs/core_catalog/bindings/help/systems_tinydir.ru.md#method-capi_a1cfc64ca51a6dae) · [Исходные данные](../../docs/core_catalog/bindings/systems_tinydir.help.lm2#L59) · [Проверка вызова](../../docs/core_catalog/bindings/systems_tinydir.help.lm2#L74)

**Практические примеры**

- [Выделить имя и расширение существующего файла](../../docs/core_catalog/bindings/help/systems_tinydir.ru.md#scenario-more_systems_tinydir_file)
