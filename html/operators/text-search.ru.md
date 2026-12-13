# Поиск в тексте

Поиск в тексте — библиотеки Apache APR-util и libdivsufsort.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `text\search`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L9027) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libdivsufsort | [Справка](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L9100) | Построение суффиксных массивов и поиск по точным массивам индексов для строк байтов. |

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

- [`text\search\strmatch_precompile`](../../docs/core_catalog/bindings/text.lm2#L9077)

  Предварительно скомпилируйте шаблон для сопоставления с помощью алгоритма Бойера-Мура-Хорспула.

  **Результат:** pointer на скомпилированный шаблон или NULL, если компиляция не удалась.

  **Форма вызова [`apr_strmatch_precompile`](../../docs/core_catalog/bindings/text.lm2#L9077):**

  ```lm2
  text\search\apr_util\strmatch_precompile(input_p input_s input_case_sensitive)
  ```

  <a id="worked-capi_3e7359a2f60634b1"></a>
  **Пример на LMX · `apr_strmatch_precompile`**

  Сохраним адрес, возвращённый `strmatch_precompile`, и проверим его перед обращением к данным.

  ```lm2
  const: @text\search\apr_util\apr_strmatch_pattern: address := text\search\apr_util\strmatch_precompile(p s case_sensitive)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [apr_strmatch.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fstrmatch%2Fapr_strmatch.c&lang=ru#line-82)

  Источник: [apr_strmatch.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_strmatch.h&lang=ru#line-67) · [Адаптер LMX: text.lm2:9066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9066) · [apr_strmatch.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_strmatch.h&lang=ru#line-74) · [Адаптер LMX: text.lm2:9066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9066)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_3e7359a2f60634b1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

<a id="purpose-search"></a>
## Поиск совпадений

Поиск по суффиксному массиву использует заранее построенный индекс исходной строки. Результат сообщает диапазон совпадений в этом индексе; простое сопоставление APR работает непосредственно с диапазоном текста.

| Аргументы | Назначение и использование |
| --- | --- |
| `T`, `Tsize`, `SA`, `SAsize`, `left`, `P`, `Psize`, `c` | Исходный текст и suffix array с их размерами, шаблон P с длиной или один символ c. Left получает начало диапазона совпадений в индексе. |

- [`text\search\strmatch`](../../docs/core_catalog/bindings/text.lm2#L9093)

  Поиск предварительно скомпилированного шаблона в string

  **Результат:** pointer на первый instance шаблона в s или NULL, если не найден.

  **Форма вызова [`apr_strmatch`](../../docs/core_catalog/bindings/text.lm2#L9093):**

  ```lm2
  text\search\apr_util\strmatch(input_pattern input_s input_slen)
  ```

  <a id="worked-capi_43bcca599d1a80e1"></a>
  **Пример на LMX · `apr_strmatch`**

  Сохраним адрес, возвращённый `strmatch`, и проверим его перед обращением к данным.

  ```lm2
  const: @char: address := text\search\apr_util\strmatch(pattern s slen)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  Источник: [apr_strmatch.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_strmatch.h&lang=ru#line-53) · [Адаптер LMX: text.lm2:9082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9082) · [apr_strmatch.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_strmatch.h&lang=ru#line-61) · [Адаптер LMX: text.lm2:9082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9082)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_43bcca599d1a80e1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`text\search\sa_search`](../../docs/core_catalog/bindings/text.lm2#L9376)

  Найдите шаблон P в string T.

  **Результат:** Количество совпадений, если ошибок не произошло, в противном случае -1.

  **Форма вызова [`sa_search`](../../docs/core_catalog/bindings/text.lm2#L9376):**

  ```lm2
  text\search\libdivsufsort\sa_search(input_T input_Tsize input_P input_Psize input_SA input_SAsize input_left)
  ```

  **Реализация C:** [utils.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-259)

  Источник: [utils.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-257) · [divsufsort.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=ru#line-143) · [Адаптер LMX: text.lm2:9356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9356)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_c8c7c525f1a33517).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\sa_search64`](../../docs/core_catalog/bindings/text.lm2#L9328)

  Найдите шаблон P в string T.

  **Результат:** Количество совпадений, если ошибок не произошло, в противном случае -1.

  **Форма вызова [`sa_search64`](../../docs/core_catalog/bindings/text.lm2#L9328):**

  ```lm2
  text\search\libdivsufsort\sa_search64(input_T input_Tsize input_P input_Psize input_SA input_SAsize input_left)
  ```

  **Реализация C:** [utils.c:259 (sa_search)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-259)

  Источник: [divsufsort64.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-143) · [Адаптер LMX: text.lm2:9308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9308) · [divsufsort64.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-156) · [Адаптер LMX: text.lm2:9308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9308)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_83779f30125c1d5e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\sa_simplesearch`](../../docs/core_catalog/bindings/text.lm2#L9351)

  Найдите символ c в string T.

  **Результат:** Количество совпадений, если ошибок не произошло, в противном случае -1.

  **Форма вызова [`sa_simplesearch`](../../docs/core_catalog/bindings/text.lm2#L9351):**

  ```lm2
  text\search\libdivsufsort\sa_simplesearch(input_T input_Tsize input_SA input_SAsize input_c input_left)
  ```

  **Реализация C:** [utils.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-329)

  Источник: [utils.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-327) · [divsufsort.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=ru#line-161) · [Адаптер LMX: text.lm2:9333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9333)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_c2391992e9bd7f39).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\sa_simplesearch64`](../../docs/core_catalog/bindings/text.lm2#L9303)

  Найдите символ c в string T.

  **Результат:** Количество совпадений, если ошибок не произошло, в противном случае -1.

  **Форма вызова [`sa_simplesearch64`](../../docs/core_catalog/bindings/text.lm2#L9303):**

  ```lm2
  text\search\libdivsufsort\sa_simplesearch64(input_T input_Tsize input_SA input_SAsize input_c input_left)
  ```

  **Реализация C:** [utils.c:329 (sa_simplesearch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-329)

  Источник: [divsufsort64.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-161) · [Адаптер LMX: text.lm2:9285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9285) · [divsufsort64.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-173) · [Адаптер LMX: text.lm2:9285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9285)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_f6362690546d82d9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)

<a id="example-capi_c8c7c525f1a33517"></a>
### Пример на LMX · `sa_search`

Найдём `ana` в слове `banana`. Массив суффиксов `[5, 3, 1, 0, 4, 2]` перечисляет начала хвостов слова в алфавитном порядке. Подготовим место под начало найденного диапазона в массиве.

```lm2
CountOccurrences:
    const: @text\search\libdivsufsort\sauchar_t: original
    const: @text\search\libdivsufsort\sauchar_t: pattern
    const: @text\search\libdivsufsort\saidx_t: suffixes
    @text\search\libdivsufsort\saidx_t: firstMatch
    return: text\search\libdivsufsort\saidx_t
    run:
        text\search\libdivsufsort\saidx_t: textSize := 6
        text\search\libdivsufsort\saidx_t: patternSize := 3
        text\search\libdivsufsort\saidx_t: count := 6
        return: text\search\libdivsufsort\sa_search(original textSize pattern patternSize suffixes count firstMatch)
```

Функция вернёт 2. Вхождения начинаются на позициях 1 и 3 в исходном слове и имеют общую букву.

[`sa_search`](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_c8c7c525f1a33517) · [Исходные данные](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.help.lm2#L92) · [Проверка вызова](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.help.lm2#L119)

**Практические примеры**

- [Найти повторения через суффиксный массив](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#scenario-more_data_divsufsort_search)

<a id="purpose-resources"></a>
## Результаты и ресурсы

Суффиксный массив упорядочивает начала суффиксов. Преобразование Барроуза — Уилера и обратное преобразование используют связанные индексы; варианты 64 рассчитаны на 64-битные позиции.

| Аргументы | Назначение и использование |
| --- | --- |
| `T`, `n`, `U`, `SA`, `A`, `idx`, `verbose` | Исходная строка T, результат U и рабочий индекс SA/A. N задаёт длину; idx хранит первичную позицию BWT, нужную для обратного преобразования. |

- [`text\search\bw_transform`](../../docs/core_catalog/bindings/text.lm2#L9261)

  Создает преобразованную string Берроуза-Уиллера для заданной string и array суффиксов.

  **Результат:** 0, если ошибок не произошло, -1 или -2 в противном случае.

  **Форма вызова [`bw_transform`](../../docs/core_catalog/bindings/text.lm2#L9261):**

  ```lm2
  text\search\libdivsufsort\bw_transform(input_T input_U input_SA input_n input_idx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Преобразование Берроуза-Уиллера.

  </details>

  **Реализация C:** [utils.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-53)

  Источник: [utils.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-51) · [divsufsort.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=ru#line-101) · [Адаптер LMX: text.lm2:9246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9246)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_af48fd6d7626511a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\bw_transform64`](../../docs/core_catalog/bindings/text.lm2#L9204)

  Создает преобразованную string Берроуза-Уиллера для заданной string и array суффиксов.

  **Результат:** 0, если ошибок не произошло, -1 или -2 в противном случае.

  **Форма вызова [`bw_transform64`](../../docs/core_catalog/bindings/text.lm2#L9204):**

  ```lm2
  text\search\libdivsufsort\bw_transform64(input_T input_U input_SA input_n input_idx)
  ```

  **Реализация C:** [utils.c:53 (bw_transform)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-53)

  Источник: [divsufsort64.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-101) · [Адаптер LMX: text.lm2:9189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9189) · [divsufsort64.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-112) · [Адаптер LMX: text.lm2:9189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9189)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_2957d5a498a53626).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\divbwt`](../../docs/core_catalog/bindings/text.lm2#L9241)

  Создает преобразованную string Берроуза-Уиллера для заданной string.

  **Результат:** Основной index, если ошибок не произошло, -1 или -2 в противном случае.

  **Форма вызова [`divbwt`](../../docs/core_catalog/bindings/text.lm2#L9241):**

  ```lm2
  text\search\libdivsufsort\divbwt(input_T input_U input_A input_n)
  ```

  **Реализация C:** [divsufsort.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=ru#line-361)

  Источник: [divsufsort.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=ru#line-80) · [Адаптер LMX: text.lm2:9228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9228) · [divsufsort.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=ru#line-90) · [Адаптер LMX: text.lm2:9228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9228)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_1a7b6b762be13f3c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\divbwt64`](../../docs/core_catalog/bindings/text.lm2#L9184)

  Создает преобразованную string Берроуза-Уиллера для заданной string.

  **Результат:** Основной index, если ошибок не произошло, -1 или -2 в противном случае.

  **Форма вызова [`divbwt64`](../../docs/core_catalog/bindings/text.lm2#L9184):**

  ```lm2
  text\search\libdivsufsort\divbwt64(input_T input_U input_A input_n)
  ```

  **Реализация C:** [divsufsort.c:361 (divbwt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=ru#line-361)

  Источник: [divsufsort64.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-80) · [Адаптер LMX: text.lm2:9171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9171) · [divsufsort64.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-90) · [Адаптер LMX: text.lm2:9171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9171)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_9648ae06163225a7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\divsufsort`](../../docs/core_catalog/bindings/text.lm2#L9166)

  Создает array суффиксов заданной string.

  **Результат:** 0, если ошибок не произошло, -1 или -2 в противном случае.

  **Форма вызова [`divsufsort`](../../docs/core_catalog/bindings/text.lm2#L9166):**

  ```lm2
  text\search\libdivsufsort\divsufsort(input_T input_SA input_n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  - function -

  </details>

  **Реализация C:** [divsufsort.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=ru#line-332)

  Источник: [divsufsort.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=ru#line-329) · [divsufsort.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=ru#line-69) · [Адаптер LMX: text.lm2:9155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9155)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_f6d85bd795f8a2c5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)

  <a id="scenario-more_data_divsufsort_search"></a>
  **Найти повторения через суффиксный массив**

  Суффиксный массив сортирует все окончания строки по алфавиту и хранит их начальные позиции. Построим его для banana и найдём диапазон окончаний, начинающихся с ana.

  ```lm3
  include: "../bindings/text.lm2"
  include: "../bindings/standard.lm2"

  DivsufsortSearch:
      return: int
      run:
          []char: sourceText := "banana\0"
          [6]int32_t:
              expected := [5, 3, 1, 0, 4, 2]
              suffixes
          int32_t: first := -1
          Standard\assert(text\search\divsufsort((cast: (const: @text\search\libdivsufsort\sauchar_t) @sourceText[0]), @suffixes[0], 6) = 0)
          Standard\assert(text\search\sufcheck((cast: (const: @text\search\libdivsufsort\sauchar_t) @sourceText[0]), @suffixes[0], 6, 0) = 0)
          Standard\assert(Standard\memcmp(@suffixes[0], @expected[0], 6 * sizeof(expected[0])) = 0)
          Standard\assert(text\search\sa_search((cast: (const: @text\search\libdivsufsort\sauchar_t) @sourceText[0]), 6, (cast: (const: @text\search\libdivsufsort\sauchar_t) "ana"), 3, @suffixes[0], 6, @first) = 2)
          Standard\assert(first = 1 && suffixes[first] = 3 && suffixes[first + 1] = 1)
          Standard\puts("banana: ana occurs at positions 1 and 3")
          return: 0
  ```

  Проверим полный порядок 5, 3, 1, 0, 4, 2 и два совпадения ana на позициях 1 и 3 исходной строки. Поиск возвращает диапазон внутри суффиксного массива.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_divsufsort_search.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_divsufsort_search.lm3&lang=ru&ref=main#line-1)

- [`text\search\divsufsort64`](../../docs/core_catalog/bindings/text.lm2#L9150)

  Создает array суффиксов заданной string.

  **Результат:** 0, если ошибок не произошло, -1 или -2 в противном случае.

  **Форма вызова [`divsufsort64`](../../docs/core_catalog/bindings/text.lm2#L9150):**

  ```lm2
  text\search\libdivsufsort\divsufsort64(input_T input_SA input_n)
  ```

  **Реализация C:** [divsufsort.c:332 (divsufsort)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=ru#line-332)

  Источник: [divsufsort64.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-69) · [Адаптер LMX: text.lm2:9139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9139) · [divsufsort64.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-78) · [Адаптер LMX: text.lm2:9139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9139)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_f5d2f2b48925b702).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\divsufsort64_version`](../../docs/core_catalog/bindings/text.lm2#L9387)

  Возвращает версию библиотеки divsufsort.

  **Результат:** string номера версии.

  **Форма вызова [`divsufsort64_version`](../../docs/core_catalog/bindings/text.lm2#L9387):**

  ```lm2
  text\search\libdivsufsort\divsufsort64_version()
  ```

  **Реализация C:** [divsufsort.c:396 (divsufsort_version)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=ru#line-396)

  Источник: [divsufsort64.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-92) · [Адаптер LMX: text.lm2:9380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9380) · [divsufsort64.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-98) · [Адаптер LMX: text.lm2:9380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9380)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_0866815a9cada866).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\divsufsort_version`](../../docs/core_catalog/bindings/text.lm2#L9394)

  Возвращает версию библиотеки divsufsort.

  **Результат:** string номера версии.

  **Форма вызова [`divsufsort_version`](../../docs/core_catalog/bindings/text.lm2#L9394):**

  ```lm2
  text\search\libdivsufsort\divsufsort_version()
  ```

  <a id="worked-capi_9125061f60b06864"></a>
  **Пример на LMX · `divsufsort_version`**

  Сохраним адрес, возвращённый `divsufsort_version`, и проверим его перед обращением к данным.

  ```lm2
  const: @char: address := text\search\libdivsufsort\divsufsort_version()
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [divsufsort.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=ru#line-396)

  Источник: [divsufsort.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=ru#line-92) · [Адаптер LMX: text.lm2:9380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9380) · [divsufsort.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=ru#line-98) · [Адаптер LMX: text.lm2:9380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9380)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_9125061f60b06864).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\inverse_bw_transform`](../../docs/core_catalog/bindings/text.lm2#L9280)

  Inverse BW — преобразует заданную string BWTed.

  **Результат:** 0, если ошибок не произошло, -1 или -2 в противном случае.

  **Форма вызова [`inverse_bw_transform`](../../docs/core_catalog/bindings/text.lm2#L9280):**

  ```lm2
  text\search\libdivsufsort\inverse_bw_transform(input_T input_U input_A input_n input_idx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратное преобразование Берроуза-Уиллера.

  </details>

  **Реализация C:** [utils.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-112)

  Источник: [utils.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-110) · [divsufsort.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=ru#line-116) · [Адаптер LMX: text.lm2:9266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9266)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_4738d10ac93df67e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\inverse_bw_transform64`](../../docs/core_catalog/bindings/text.lm2#L9223)

  Inverse BW — преобразует заданную string BWTed.

  **Результат:** 0, если ошибок не произошло, -1 или -2 в противном случае.

  **Форма вызова [`inverse_bw_transform64`](../../docs/core_catalog/bindings/text.lm2#L9223):**

  ```lm2
  text\search\libdivsufsort\inverse_bw_transform64(input_T input_U input_A input_n input_idx)
  ```

  **Реализация C:** [utils.c:112 (inverse_bw_transform)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-112)

  Источник: [divsufsort64.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-116) · [Адаптер LMX: text.lm2:9209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9209) · [divsufsort64.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-127) · [Адаптер LMX: text.lm2:9209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9209)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_4f695560a8afe151).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\sufcheck`](../../docs/core_catalog/bindings/text.lm2#L9134)

  Проверяет правильность данного array суффиксов.

  **Результат:** 0, если ошибок не произошло.

  **Форма вызова [`sufcheck`](../../docs/core_catalog/bindings/text.lm2#L9134):**

  ```lm2
  text\search\libdivsufsort\sufcheck(input_T input_SA input_n input_verbose)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Проверяет array суффиксов SA string T.

  </details>

  **Реализация C:** [utils.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-161)

  Источник: [utils.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-159) · [divsufsort.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=ru#line-131) · [Адаптер LMX: text.lm2:9121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9121)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_7ac751ca212a143e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)

- [`text\search\sufcheck64`](../../docs/core_catalog/bindings/text.lm2#L9116)

  Проверяет правильность данного array суффиксов.

  **Результат:** 0, если ошибок не произошло.

  **Форма вызова [`sufcheck64`](../../docs/core_catalog/bindings/text.lm2#L9116):**

  ```lm2
  text\search\libdivsufsort\sufcheck64(input_T input_SA input_n input_verbose)
  ```

  **Реализация C:** [utils.c:161 (sufcheck)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-161)

  Источник: [divsufsort64.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-131) · [Адаптер LMX: text.lm2:9103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9103) · [divsufsort64.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-141) · [Адаптер LMX: text.lm2:9103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9103)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_4307fdc3ed19ce63).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Суффиксный массив](https://ru.wikipedia.org/wiki/%D0%A1%D1%83%D1%84%D1%84%D0%B8%D0%BA%D1%81%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Репозиторий: libdivsufsort](https://github.com/y-256/libdivsufsort)

[Все группы операторов](../operators.ru.md)
