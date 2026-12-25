# Поиск в тексте

Поиск в тексте — библиотеки Apache APR-util и libdivsufsort.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `text.search`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L8795) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libdivsufsort | [Справка](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L8863) | Построение суффиксных массивов и поиск по точным массивам индексов для строк байтов. |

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

- [`text.search\strmatch_precompile`](../../docs/core_catalog/bindings/text.lm2#L8840)

  Предварительно скомпилируйте шаблон для сопоставления с помощью алгоритма Бойера-Мура-Хорспула.

  **Результат:** pointer на скомпилированный шаблон или NULL, если компиляция не удалась.

  **Форма вызова [`apr_strmatch_precompile`](../../docs/core_catalog/bindings/text.lm2#L8840):**

  ```lm2
  text.search\apr_util\strmatch_precompile(input_p input_s input_case_sensitive)
  ```

  <a id="worked-capi_3e7359a2f60634b1"></a>
  **Пример на LMX · `apr_strmatch_precompile`**

  Сохраним адрес, возвращённый `strmatch_precompile`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@text.search\apr_util\apr_strmatch_pattern text.search\apr_util\strmatch_precompile(p s case_sensitive)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [apr_strmatch.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fstrmatch%2Fapr_strmatch.c&lang=ru#line-82)

  Источник: [apr_strmatch.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_strmatch.h&lang=ru#line-67) · [LMX adapter: text.lm2:8829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8829) · [apr_strmatch.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_strmatch.h&lang=ru#line-74) · [LMX adapter: text.lm2:8829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8829)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_3e7359a2f60634b1).

  <a id="reading-method-capi_3e7359a2f60634b1"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

<a id="purpose-search"></a>
## Поиск совпадений

Поиск по суффиксному массиву использует заранее построенный индекс исходной строки. Результат сообщает диапазон совпадений в этом индексе; простое сопоставление APR работает непосредственно с диапазоном текста.

| Аргументы | Назначение и использование |
| --- | --- |
| `T`, `Tsize`, `SA`, `SAsize`, `left`, `P`, `Psize`, `c` | Исходный текст и suffix array с их размерами, шаблон P с длиной или один символ c. Left получает начало диапазона совпадений в индексе. |

- [`text.search\strmatch`](../../docs/core_catalog/bindings/text.lm2#L8856)

  Поиск предварительно скомпилированного шаблона в string

  **Результат:** pointer на первый instance шаблона в s или NULL, если не найден.

  **Форма вызова [`apr_strmatch`](../../docs/core_catalog/bindings/text.lm2#L8856):**

  ```lm2
  text.search\apr_util\strmatch(input_pattern input_s input_slen)
  ```

  <a id="worked-capi_43bcca599d1a80e1"></a>
  **Пример на LMX · `apr_strmatch`**

  Сохраним адрес, возвращённый `strmatch`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@char text.search\apr_util\strmatch(pattern s slen)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  Источник: [apr_strmatch.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_strmatch.h&lang=ru#line-53) · [LMX adapter: text.lm2:8845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8845) · [apr_strmatch.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_strmatch.h&lang=ru#line-61) · [LMX adapter: text.lm2:8845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8845)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_43bcca599d1a80e1).

  <a id="reading-method-capi_43bcca599d1a80e1"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.search\sa_search`](../../docs/core_catalog/bindings/text.lm2#L9140)

  Найдите шаблон P в string T.

  **Результат:** Количество совпадений, если ошибок не произошло, в противном случае -1.

  **Форма вызова [`sa_search`](../../docs/core_catalog/bindings/text.lm2#L9140):**

  ```lm2
  text.search\libdivsufsort\sa_search(input_T input_Tsize input_P input_Psize input_SA input_SAsize input_left)
  ```

  **Реализация C:** [utils.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-259)

  Источник: [utils.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-257) · [divsufsort.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=ru#line-143) · [LMX adapter: text.lm2:9120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9120)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_c8c7c525f1a33517).

  <a id="reading-method-capi_c8c7c525f1a33517"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`text.search\sa_search64`](../../docs/core_catalog/bindings/text.lm2#L9092)

  Найдите шаблон P в string T.

  **Результат:** Количество совпадений, если ошибок не произошло, в противном случае -1.

  **Форма вызова [`sa_search64`](../../docs/core_catalog/bindings/text.lm2#L9092):**

  ```lm2
  text.search\libdivsufsort\sa_search64(input_T input_Tsize input_P input_Psize input_SA input_SAsize input_left)
  ```

  **Реализация C:** [utils.c:259 (sa_search)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-259)

  Источник: [divsufsort64.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-143) · [LMX adapter: text.lm2:9072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9072) · [divsufsort64.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-156) · [LMX adapter: text.lm2:9072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9072)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_83779f30125c1d5e).

  <a id="reading-method-capi_83779f30125c1d5e"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`text.search\sa_simplesearch`](../../docs/core_catalog/bindings/text.lm2#L9115)

  Найдите символ c в string T.

  **Результат:** Количество совпадений, если ошибок не произошло, в противном случае -1.

  **Форма вызова [`sa_simplesearch`](../../docs/core_catalog/bindings/text.lm2#L9115):**

  ```lm2
  text.search\libdivsufsort\sa_simplesearch(input_T input_Tsize input_SA input_SAsize input_c input_left)
  ```

  **Реализация C:** [utils.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-329)

  Источник: [utils.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-327) · [divsufsort.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=ru#line-161) · [LMX adapter: text.lm2:9097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9097)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_c2391992e9bd7f39).

  <a id="reading-method-capi_c2391992e9bd7f39"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`text.search\sa_simplesearch64`](../../docs/core_catalog/bindings/text.lm2#L9067)

  Найдите символ c в string T.

  **Результат:** Количество совпадений, если ошибок не произошло, в противном случае -1.

  **Форма вызова [`sa_simplesearch64`](../../docs/core_catalog/bindings/text.lm2#L9067):**

  ```lm2
  text.search\libdivsufsort\sa_simplesearch64(input_T input_Tsize input_SA input_SAsize input_c input_left)
  ```

  **Реализация C:** [utils.c:329 (sa_simplesearch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-329)

  Источник: [divsufsort64.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-161) · [LMX adapter: text.lm2:9049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9049) · [divsufsort64.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-173) · [LMX adapter: text.lm2:9049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9049)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_f6362690546d82d9).

  <a id="reading-method-capi_f6362690546d82d9"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

<a id="example-capi_c8c7c525f1a33517"></a>
### Пример на LMX · `sa_search`

Найдём `ana` в слове `banana`. Массив суффиксов `[5, 3, 1, 0, 4, 2]` перечисляет начала хвостов слова в алфавитном порядке. Подготовим место под начало найденного диапазона в массиве.

```lm2
CountOccurrences:
    const: original :@text.search\libdivsufsort\sauchar_t
    const: pattern :@text.search\libdivsufsort\sauchar_t
    const: suffixes :@text.search\libdivsufsort\saidx_t
    firstMatch :@text.search\libdivsufsort\saidx_t
    return: text.search\libdivsufsort\saidx_t
    run:
        textSize :text.search\libdivsufsort\saidx_t 6
        patternSize :text.search\libdivsufsort\saidx_t 3
        count :text.search\libdivsufsort\saidx_t 6
        return: text.search\libdivsufsort\sa_search(original textSize pattern patternSize suffixes count firstMatch)
```

Функция вернёт 2. Вхождения начинаются на позициях 1 и 3 в исходном слове и имеют общую букву.

[`sa_search`](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_c8c7c525f1a33517) · [Исходные данные](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.help.lm2#L80) · [Проверка вызова](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.help.lm2#L105)

**Практические примеры**

- [Найти повторения через суффиксный массив](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#scenario-more_data_divsufsort_search)

<a id="purpose-resources"></a>
## Результаты и ресурсы

Суффиксный массив упорядочивает начала суффиксов. Преобразование Барроуза — Уилера и обратное преобразование используют связанные индексы; варианты 64 рассчитаны на 64-битные позиции.

| Аргументы | Назначение и использование |
| --- | --- |
| `T`, `n`, `U`, `SA`, `A`, `idx`, `verbose` | Исходная строка T, результат U и рабочий индекс SA/A. N задаёт длину; idx хранит первичную позицию BWT, нужную для обратного преобразования. |

- [`text.search\bw_transform`](../../docs/core_catalog/bindings/text.lm2#L9025)

  Создает преобразованную string Берроуза-Уиллера для заданной string и array суффиксов.

  **Результат:** 0, если ошибок не произошло, -1 или -2 в противном случае.

  **Форма вызова [`bw_transform`](../../docs/core_catalog/bindings/text.lm2#L9025):**

  ```lm2
  text.search\libdivsufsort\bw_transform(input_T input_U input_SA input_n input_idx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Преобразование Берроуза-Уиллера.

  </details>

  **Реализация C:** [utils.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-53)

  Источник: [utils.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-51) · [divsufsort.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=ru#line-101) · [LMX adapter: text.lm2:9010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9010)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_af48fd6d7626511a).

  <a id="reading-method-capi_af48fd6d7626511a"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`text.search\bw_transform64`](../../docs/core_catalog/bindings/text.lm2#L8968)

  Создает преобразованную string Берроуза-Уиллера для заданной string и array суффиксов.

  **Результат:** 0, если ошибок не произошло, -1 или -2 в противном случае.

  **Форма вызова [`bw_transform64`](../../docs/core_catalog/bindings/text.lm2#L8968):**

  ```lm2
  text.search\libdivsufsort\bw_transform64(input_T input_U input_SA input_n input_idx)
  ```

  **Реализация C:** [utils.c:53 (bw_transform)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-53)

  Источник: [divsufsort64.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-101) · [LMX adapter: text.lm2:8953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8953) · [divsufsort64.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-112) · [LMX adapter: text.lm2:8953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8953)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_2957d5a498a53626).

  <a id="reading-method-capi_2957d5a498a53626"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`text.search\divbwt`](../../docs/core_catalog/bindings/text.lm2#L9005)

  Создает преобразованную string Берроуза-Уиллера для заданной string.

  **Результат:** Основной index, если ошибок не произошло, -1 или -2 в противном случае.

  **Форма вызова [`divbwt`](../../docs/core_catalog/bindings/text.lm2#L9005):**

  ```lm2
  text.search\libdivsufsort\divbwt(input_T input_U input_A input_n)
  ```

  **Реализация C:** [divsufsort.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=ru#line-361)

  Источник: [divsufsort.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=ru#line-80) · [LMX adapter: text.lm2:8992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8992) · [divsufsort.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=ru#line-90) · [LMX adapter: text.lm2:8992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8992)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_1a7b6b762be13f3c).

  <a id="reading-method-capi_1a7b6b762be13f3c"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`text.search\divbwt64`](../../docs/core_catalog/bindings/text.lm2#L8948)

  Создает преобразованную string Берроуза-Уиллера для заданной string.

  **Результат:** Основной index, если ошибок не произошло, -1 или -2 в противном случае.

  **Форма вызова [`divbwt64`](../../docs/core_catalog/bindings/text.lm2#L8948):**

  ```lm2
  text.search\libdivsufsort\divbwt64(input_T input_U input_A input_n)
  ```

  **Реализация C:** [divsufsort.c:361 (divbwt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=ru#line-361)

  Источник: [divsufsort64.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-80) · [LMX adapter: text.lm2:8935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8935) · [divsufsort64.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-90) · [LMX adapter: text.lm2:8935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8935)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_9648ae06163225a7).

  <a id="reading-method-capi_9648ae06163225a7"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`text.search\divsufsort`](../../docs/core_catalog/bindings/text.lm2#L8930)

  Создает array суффиксов заданной string.

  **Результат:** 0, если ошибок не произошло, -1 или -2 в противном случае.

  **Форма вызова [`divsufsort`](../../docs/core_catalog/bindings/text.lm2#L8930):**

  ```lm2
  text.search\libdivsufsort\divsufsort(input_T input_SA input_n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  - function -

  </details>

  **Реализация C:** [divsufsort.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=ru#line-332)

  Источник: [divsufsort.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=ru#line-329) · [divsufsort.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=ru#line-69) · [LMX adapter: text.lm2:8919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8919)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_f6d85bd795f8a2c5).

  <a id="reading-method-capi_f6d85bd795f8a2c5"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

  <a id="scenario-more_data_divsufsort_search"></a>
  **Найти повторения через суффиксный массив**

  Суффиксный массив сортирует все окончания строки по алфавиту и хранит их начальные позиции. Построим его для banana и найдём диапазон окончаний, начинающихся с ana.

  ```lm3
  include: "../bindings/text.lm2"
  include: "../bindings/standard.lm2"

  DivsufsortSearch:
      return: int
      run:
          sourceText :[]char "banana\0"
          [6]int32_t:
              expected := [5, 3, 1, 0, 4, 2]
              suffixes
          first :int32_t -1
          standard.assert(text.search\divsufsort((cast: (const: @(text.search\libdivsufsort\sauchar_t)) @sourceText[0]), @suffixes[0], 6) = 0)
          standard.assert(text.search\sufcheck((cast: (const: @(text.search\libdivsufsort\sauchar_t)) @sourceText[0]), @suffixes[0], 6, 0) = 0)
          standard.assert(standard.memcmp(@suffixes[0], @expected[0], 6 * sizeof(expected[0])) = 0)
          standard.assert(text.search\sa_search((cast: (const: @(text.search\libdivsufsort\sauchar_t)) @sourceText[0]), 6, (cast: (const: @(text.search\libdivsufsort\sauchar_t)) "ana"), 3, @suffixes[0], 6, @first) = 2)
          standard.assert(first = 1 && suffixes[first] = 3 && suffixes[first + 1] = 1)
          standard.puts("banana: ana occurs at positions 1 and 3")
          return: 0
  ```

  Проверим полный порядок 5, 3, 1, 0, 4, 2 и два совпадения ana на позициях 1 и 3 исходной строки. Поиск возвращает диапазон внутри суффиксного массива.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_divsufsort_search.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_divsufsort_search.lm3&lang=ru&ref=main#line-1)

- [`text.search\divsufsort64`](../../docs/core_catalog/bindings/text.lm2#L8914)

  Создает array суффиксов заданной string.

  **Результат:** 0, если ошибок не произошло, -1 или -2 в противном случае.

  **Форма вызова [`divsufsort64`](../../docs/core_catalog/bindings/text.lm2#L8914):**

  ```lm2
  text.search\libdivsufsort\divsufsort64(input_T input_SA input_n)
  ```

  **Реализация C:** [divsufsort.c:332 (divsufsort)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=ru#line-332)

  Источник: [divsufsort64.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-69) · [LMX adapter: text.lm2:8903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8903) · [divsufsort64.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-78) · [LMX adapter: text.lm2:8903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8903)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_f5d2f2b48925b702).

  <a id="reading-method-capi_f5d2f2b48925b702"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`text.search\divsufsort64_version`](../../docs/core_catalog/bindings/text.lm2#L9151)

  Возвращает версию библиотеки divsufsort.

  **Результат:** string номера версии.

  **Форма вызова [`divsufsort64_version`](../../docs/core_catalog/bindings/text.lm2#L9151):**

  ```lm2
  text.search\libdivsufsort\divsufsort64_version()
  ```

  **Реализация C:** [divsufsort.c:396 (divsufsort_version)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=ru#line-396)

  Источник: [divsufsort64.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-92) · [LMX adapter: text.lm2:9144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9144) · [divsufsort64.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-98) · [LMX adapter: text.lm2:9144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9144)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_0866815a9cada866).

  <a id="reading-method-capi_0866815a9cada866"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`text.search\divsufsort_version`](../../docs/core_catalog/bindings/text.lm2#L9158)

  Возвращает версию библиотеки divsufsort.

  **Результат:** string номера версии.

  **Форма вызова [`divsufsort_version`](../../docs/core_catalog/bindings/text.lm2#L9158):**

  ```lm2
  text.search\libdivsufsort\divsufsort_version()
  ```

  <a id="worked-capi_9125061f60b06864"></a>
  **Пример на LMX · `divsufsort_version`**

  Сохраним адрес, возвращённый `divsufsort_version`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@char text.search\libdivsufsort\divsufsort_version()
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [divsufsort.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=ru#line-396)

  Источник: [divsufsort.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=ru#line-92) · [LMX adapter: text.lm2:9144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9144) · [divsufsort.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=ru#line-98) · [LMX adapter: text.lm2:9144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9144)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_9125061f60b06864).

  <a id="reading-method-capi_9125061f60b06864"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`text.search\inverse_bw_transform`](../../docs/core_catalog/bindings/text.lm2#L9044)

  Inverse BW — преобразует заданную string BWTed.

  **Результат:** 0, если ошибок не произошло, -1 или -2 в противном случае.

  **Форма вызова [`inverse_bw_transform`](../../docs/core_catalog/bindings/text.lm2#L9044):**

  ```lm2
  text.search\libdivsufsort\inverse_bw_transform(input_T input_U input_A input_n input_idx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратное преобразование Берроуза-Уиллера.

  </details>

  **Реализация C:** [utils.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-112)

  Источник: [utils.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-110) · [divsufsort.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=ru#line-116) · [LMX adapter: text.lm2:9030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9030)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_4738d10ac93df67e).

  <a id="reading-method-capi_4738d10ac93df67e"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`text.search\inverse_bw_transform64`](../../docs/core_catalog/bindings/text.lm2#L8987)

  Inverse BW — преобразует заданную string BWTed.

  **Результат:** 0, если ошибок не произошло, -1 или -2 в противном случае.

  **Форма вызова [`inverse_bw_transform64`](../../docs/core_catalog/bindings/text.lm2#L8987):**

  ```lm2
  text.search\libdivsufsort\inverse_bw_transform64(input_T input_U input_A input_n input_idx)
  ```

  **Реализация C:** [utils.c:112 (inverse_bw_transform)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-112)

  Источник: [divsufsort64.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-116) · [LMX adapter: text.lm2:8973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8973) · [divsufsort64.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-127) · [LMX adapter: text.lm2:8973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8973)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_4f695560a8afe151).

  <a id="reading-method-capi_4f695560a8afe151"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`text.search\sufcheck`](../../docs/core_catalog/bindings/text.lm2#L8898)

  Проверяет правильность данного array суффиксов.

  **Результат:** 0, если ошибок не произошло.

  **Форма вызова [`sufcheck`](../../docs/core_catalog/bindings/text.lm2#L8898):**

  ```lm2
  text.search\libdivsufsort\sufcheck(input_T input_SA input_n input_verbose)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Проверяет array суффиксов SA string T.

  </details>

  **Реализация C:** [utils.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-161)

  Источник: [utils.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-159) · [divsufsort.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=ru#line-131) · [LMX adapter: text.lm2:8885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8885)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_7ac751ca212a143e).

  <a id="reading-method-capi_7ac751ca212a143e"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`text.search\sufcheck64`](../../docs/core_catalog/bindings/text.lm2#L8880)

  Проверяет правильность данного array суффиксов.

  **Результат:** 0, если ошибок не произошло.

  **Форма вызова [`sufcheck64`](../../docs/core_catalog/bindings/text.lm2#L8880):**

  ```lm2
  text.search\libdivsufsort\sufcheck64(input_T input_SA input_n input_verbose)
  ```

  **Реализация C:** [utils.c:161 (sufcheck)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=ru#line-161)

  Источник: [divsufsort64.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-131) · [LMX adapter: text.lm2:8867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8867) · [divsufsort64.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=ru#line-141) · [LMX adapter: text.lm2:8867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8867)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#method-capi_4307fdc3ed19ce63).

  <a id="reading-method-capi_4307fdc3ed19ce63"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md)
