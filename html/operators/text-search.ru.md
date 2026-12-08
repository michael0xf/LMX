# Поиск в тексте

Поиск в тексте — библиотеки Apache APR-util и libdivsufsort.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `text\search`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L9006) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libdivsufsort | [Справка](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L9073) | Построение суффиксных массивов и поиск по точным массивам индексов для строк байтов. |

## Содержание

- [Подготовка поискового шаблона](#purpose-patterns)
- [Поиск совпадений](#purpose-search)
- [Результаты и ресурсы](#purpose-resources)

<a id="purpose-patterns"></a>
## Подготовка поискового шаблона

Повторный поиск можно ускорить предварительной подготовкой шаблона. APR сохраняет подготовленное представление в переданном пуле и затем применяет его к разным входным диапазонам.

| Аргументы | Назначение и использование |
| --- | --- |
| `p`, `s`, `case_sensitive` | Пул памяти APR, искомый строковый шаблон и признак сравнения с учётом регистра. Подготовленный шаблон живёт в переданном пуле. |

- [`text\search\strmatch_precompile`](../../docs/core_catalog/bindings/text.lm2#L9050)

  Предварительно скомпилируйте шаблон для сопоставления с помощью алгоритма Бойера-Мура-Хорспула.

  **Результат:** pointer на скомпилированный шаблон или NULL, если компиляция не удалась.

  **Форма вызова [`apr_strmatch_precompile`](../../docs/core_catalog/bindings/text.lm2#L9050):**

  ```lm2
  text\search\apr_util\strmatch_precompile(input_p input_s input_case_sensitive)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_strmatch.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fstrmatch%2Fapr_strmatch.c&lang=ru#line-82)

  Источник: [apr_strmatch.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_strmatch.h#L67) · [apr_strmatch.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_strmatch.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_3e7359a2f60634b1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

<a id="purpose-search"></a>
## Поиск совпадений

Поиск по суффиксному массиву использует заранее построенный индекс исходной строки. Результат сообщает диапазон совпадений в этом индексе; простое сопоставление APR работает непосредственно с диапазоном текста.

| Аргументы | Назначение и использование |
| --- | --- |
| `T`, `Tsize`, `SA`, `SAsize`, `left`, `P`, `Psize`, `c` | Исходный текст и suffix array с их размерами, шаблон P с длиной или один символ c. Left получает начало диапазона совпадений в индексе. |

- [`text\search\strmatch`](../../docs/core_catalog/bindings/text.lm2#L9066)

  Поиск предварительно скомпилированного шаблона в string

  **Результат:** pointer на первый instance шаблона в s или NULL, если не найден.

  **Форма вызова [`apr_strmatch`](../../docs/core_catalog/bindings/text.lm2#L9066):**

  ```lm2
  text\search\apr_util\strmatch(input_pattern input_s input_slen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_strmatch.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_strmatch.h#L53) · [apr_strmatch.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_strmatch.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_43bcca599d1a80e1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`text\search\sa_search`](../../docs/core_catalog/bindings/text.lm2#L9377)

  Найдите шаблон P в string T.

  **Результат:** Количество совпадений, если ошибок не произошло, в противном случае -1.

  **Форма вызова [`sa_search`](../../docs/core_catalog/bindings/text.lm2#L9377):**

  ```lm2
  text\search\libdivsufsort\sa_search(input_T input_Tsize input_P input_Psize input_SA input_SAsize input_left)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utils.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-259)

  Источник: [utils.c:257](https://github.com/y-256/libdivsufsort/blob/5f60d6f026c30fb4ac296f696b3c8b0eb71bd428/lib/utils.c#L257) · [divsufsort.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_c8c7c525f1a33517).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\sa_search64`](../../docs/core_catalog/bindings/text.lm2#L9331)

  Найдите шаблон P в string T.

  **Результат:** Количество совпадений, если ошибок не произошло, в противном случае -1.

  **Форма вызова [`sa_search64`](../../docs/core_catalog/bindings/text.lm2#L9331):**

  ```lm2
  text\search\libdivsufsort\sa_search64(input_T input_Tsize input_P input_Psize input_SA input_SAsize input_left)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utils.c:259 (sa_search)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-259)

  Источник: [divsufsort64.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L143) · [divsufsort64.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_83779f30125c1d5e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\sa_simplesearch`](../../docs/core_catalog/bindings/text.lm2#L9353)

  Найдите символ c в string T.

  **Результат:** Количество совпадений, если ошибок не произошло, в противном случае -1.

  **Форма вызова [`sa_simplesearch`](../../docs/core_catalog/bindings/text.lm2#L9353):**

  ```lm2
  text\search\libdivsufsort\sa_simplesearch(input_T input_Tsize input_SA input_SAsize input_c input_left)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utils.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-329)

  Источник: [utils.c:327](https://github.com/y-256/libdivsufsort/blob/5f60d6f026c30fb4ac296f696b3c8b0eb71bd428/lib/utils.c#L327) · [divsufsort.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_c2391992e9bd7f39).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\sa_simplesearch64`](../../docs/core_catalog/bindings/text.lm2#L9307)

  Найдите символ c в string T.

  **Результат:** Количество совпадений, если ошибок не произошло, в противном случае -1.

  **Форма вызова [`sa_simplesearch64`](../../docs/core_catalog/bindings/text.lm2#L9307):**

  ```lm2
  text\search\libdivsufsort\sa_simplesearch64(input_T input_Tsize input_SA input_SAsize input_c input_left)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utils.c:329 (sa_simplesearch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-329)

  Источник: [divsufsort64.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L161) · [divsufsort64.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L173)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_f6362690546d82d9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)

<a id="example-capi_c8c7c525f1a33517"></a>
### Шаблон вызова: `text\search\sa_search`

Поиск ana в banana через суффиксный массив: два вхождения.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @text\search\libdivsufsort\const_sauchar_t: T
        text\search\libdivsufsort\saidx_t: Tsize
        @text\search\libdivsufsort\const_sauchar_t: P
        text\search\libdivsufsort\saidx_t: Psize
        @text\search\libdivsufsort\const_saidx_t: SA
        text\search\libdivsufsort\saidx_t: SAsize
        @text\search\libdivsufsort\saidx_t: left
        return: text\search\libdivsufsort\saidx_t
        run:
            return: text\search\sa_search(T Tsize P Psize SA SAsize left)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `T` | A readable six-byte text buffer containing banana. |
| `Tsize` | `6` — Text byte count. |
| `P` | A readable three-byte pattern containing ana. |
| `Psize` | `3` — Pattern byte count. |
| `SA` | A readable native saidx_t array [5,3,1,0,4,2], the suffix array of banana. |
| `SAsize` | `6` — Suffix-array entry count. |
| `left` | A writable native saidx_t output slot for the left search boundary. |

Условия этого примера:

- Use the 32-bit index API and the same byte ordering used to construct this suffix array; lengths exclude terminators.
- Text, pattern and suffix array are borrowed; the left output remains caller-owned.

Проверка ожидает нативный результат: `2`.

Проверка наблюдает результат и выходные данные:

| Наблюдение | Ожидается |
| --- | --- |
| The matching interval starts at suffix-array index 1. | `1` |

[Пример LMX](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.help.lm2#L80) · [Проверка LMX](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.help.lm2#L105)

Статус исполнения проверок: `NOT_RUN`.

<a id="purpose-resources"></a>
## Результаты и ресурсы

Суффиксный массив упорядочивает начала суффиксов. Преобразование Барроуза — Уилера и обратное преобразование используют связанные индексы; варианты 64 рассчитаны на 64-битные позиции.

| Аргументы | Назначение и использование |
| --- | --- |
| `T`, `n`, `U`, `SA`, `A`, `idx`, `verbose` | Исходная строка T, результат U и рабочий индекс SA/A. N задаёт длину; idx хранит первичную позицию BWT, нужную для обратного преобразования. |

- [`text\search\bw_transform`](../../docs/core_catalog/bindings/text.lm2#L9265)

  Создает преобразованную string Берроуза-Уиллера для заданной string и array суффиксов.

  **Результат:** 0, если ошибок не произошло, -1 или -2 в противном случае.

  **Форма вызова [`bw_transform`](../../docs/core_catalog/bindings/text.lm2#L9265):**

  ```lm2
  text\search\libdivsufsort\bw_transform(input_T input_U input_SA input_n input_idx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utils.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-53)

  Источник: [utils.c:51](https://github.com/y-256/libdivsufsort/blob/5f60d6f026c30fb4ac296f696b3c8b0eb71bd428/lib/utils.c#L51) · [divsufsort.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_af48fd6d7626511a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\bw_transform64`](../../docs/core_catalog/bindings/text.lm2#L9207)

  Создает преобразованную string Берроуза-Уиллера для заданной string и array суффиксов.

  **Результат:** 0, если ошибок не произошло, -1 или -2 в противном случае.

  **Форма вызова [`bw_transform64`](../../docs/core_catalog/bindings/text.lm2#L9207):**

  ```lm2
  text\search\libdivsufsort\bw_transform64(input_T input_U input_SA input_n input_idx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utils.c:53 (bw_transform)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-53)

  Источник: [divsufsort64.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L101) · [divsufsort64.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L112)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_2957d5a498a53626).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\divbwt`](../../docs/core_catalog/bindings/text.lm2#L9245)

  Создает преобразованную string Берроуза-Уиллера для заданной string.

  **Результат:** Основной index, если ошибок не произошло, -1 или -2 в противном случае.

  **Форма вызова [`divbwt`](../../docs/core_catalog/bindings/text.lm2#L9245):**

  ```lm2
  text\search\libdivsufsort\divbwt(input_T input_U input_A input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [divsufsort.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=ru#line-361)

  Источник: [divsufsort.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L80) · [divsufsort.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_1a7b6b762be13f3c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\divbwt64`](../../docs/core_catalog/bindings/text.lm2#L9187)

  Создает преобразованную string Берроуза-Уиллера для заданной string.

  **Результат:** Основной index, если ошибок не произошло, -1 или -2 в противном случае.

  **Форма вызова [`divbwt64`](../../docs/core_catalog/bindings/text.lm2#L9187):**

  ```lm2
  text\search\libdivsufsort\divbwt64(input_T input_U input_A input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [divsufsort.c:361 (divbwt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=ru#line-361)

  Источник: [divsufsort64.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L80) · [divsufsort64.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_9648ae06163225a7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\divsufsort`](../../docs/core_catalog/bindings/text.lm2#L9169)

  Создает array суффиксов заданной string.

  **Результат:** 0, если ошибок не произошло, -1 или -2 в противном случае.

  **Форма вызова [`divsufsort`](../../docs/core_catalog/bindings/text.lm2#L9169):**

  ```lm2
  text\search\libdivsufsort\divsufsort(input_T input_SA input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [divsufsort.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=ru#line-332)

  Источник: [divsufsort.c:329](https://github.com/y-256/libdivsufsort/blob/5f60d6f026c30fb4ac296f696b3c8b0eb71bd428/lib/divsufsort.c#L329) · [divsufsort.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_f6d85bd795f8a2c5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\divsufsort64`](../../docs/core_catalog/bindings/text.lm2#L9153)

  Создает array суффиксов заданной string.

  **Результат:** 0, если ошибок не произошло, -1 или -2 в противном случае.

  **Форма вызова [`divsufsort64`](../../docs/core_catalog/bindings/text.lm2#L9153):**

  ```lm2
  text\search\libdivsufsort\divsufsort64(input_T input_SA input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [divsufsort.c:332 (divsufsort)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=ru#line-332)

  Источник: [divsufsort64.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L69) · [divsufsort64.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_f5d2f2b48925b702).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\divsufsort64_version`](../../docs/core_catalog/bindings/text.lm2#L9388)

  Возвращает версию библиотеки divsufsort.

  **Результат:** string номера версии.

  **Форма вызова [`divsufsort64_version`](../../docs/core_catalog/bindings/text.lm2#L9388):**

  ```lm2
  text\search\libdivsufsort\divsufsort64_version()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [divsufsort.c:396 (divsufsort_version)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=ru#line-396)

  Источник: [divsufsort64.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L92) · [divsufsort64.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_0866815a9cada866).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\divsufsort_version`](../../docs/core_catalog/bindings/text.lm2#L9395)

  Возвращает версию библиотеки divsufsort.

  **Результат:** string номера версии.

  **Форма вызова [`divsufsort_version`](../../docs/core_catalog/bindings/text.lm2#L9395):**

  ```lm2
  text\search\libdivsufsort\divsufsort_version()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [divsufsort.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=ru#line-396)

  Источник: [divsufsort.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L92) · [divsufsort.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_9125061f60b06864).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\inverse_bw_transform`](../../docs/core_catalog/bindings/text.lm2#L9285)

  Inverse BW — преобразует заданную string BWTed.

  **Результат:** 0, если ошибок не произошло, -1 или -2 в противном случае.

  **Форма вызова [`inverse_bw_transform`](../../docs/core_catalog/bindings/text.lm2#L9285):**

  ```lm2
  text\search\libdivsufsort\inverse_bw_transform(input_T input_U input_A input_n input_idx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utils.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-112)

  Источник: [utils.c:110](https://github.com/y-256/libdivsufsort/blob/5f60d6f026c30fb4ac296f696b3c8b0eb71bd428/lib/utils.c#L110) · [divsufsort.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_4738d10ac93df67e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\inverse_bw_transform64`](../../docs/core_catalog/bindings/text.lm2#L9227)

  Inverse BW — преобразует заданную string BWTed.

  **Результат:** 0, если ошибок не произошло, -1 или -2 в противном случае.

  **Форма вызова [`inverse_bw_transform64`](../../docs/core_catalog/bindings/text.lm2#L9227):**

  ```lm2
  text\search\libdivsufsort\inverse_bw_transform64(input_T input_U input_A input_n input_idx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utils.c:112 (inverse_bw_transform)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-112)

  Источник: [divsufsort64.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L116) · [divsufsort64.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_4f695560a8afe151).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\sufcheck`](../../docs/core_catalog/bindings/text.lm2#L9137)

  Проверяет правильность данного array суффиксов.

  **Результат:** 0, если ошибок не произошло.

  **Форма вызова [`sufcheck`](../../docs/core_catalog/bindings/text.lm2#L9137):**

  ```lm2
  text\search\libdivsufsort\sufcheck(input_T input_SA input_n input_verbose)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utils.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-161)

  Источник: [utils.c:159](https://github.com/y-256/libdivsufsort/blob/5f60d6f026c30fb4ac296f696b3c8b0eb71bd428/lib/utils.c#L159) · [divsufsort.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_7ac751ca212a143e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\sufcheck64`](../../docs/core_catalog/bindings/text.lm2#L9119)

  Проверяет правильность данного array суффиксов.

  **Результат:** 0, если ошибок не произошло.

  **Форма вызова [`sufcheck64`](../../docs/core_catalog/bindings/text.lm2#L9119):**

  ```lm2
  text\search\libdivsufsort\sufcheck64(input_T input_SA input_n input_verbose)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utils.c:161 (sufcheck)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-161)

  Источник: [divsufsort64.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L131) · [divsufsort64.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_4307fdc3ed19ce63).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)

[Все группы операторов](../operators.ru.md)
