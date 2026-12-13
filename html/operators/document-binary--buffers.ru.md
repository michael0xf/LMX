# Байтовые буферы

Байтовые буферы — библиотеки MPack и QCBOR.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\binary`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| MPack | [Справка](../../docs/core_catalog/bindings/archives_mpack.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L2788) | Чтение и запись MessagePack, теги и деревья. |
| QCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L8649) | Кодирование и декодирование CBOR с поддержкой семантических тегов. |

<a id="purpose-buffers"></a>
## Байтовые буферы

Буфер описывается адресом и длиной; срез меняет доступный диапазон. Операции UsefulBuf копируют и сравнивают байты, а функции загрузки и сохранения чисел учитывают порядок байтов формата.

### Диапазоны, срезы и копирование

| Аргументы | Назначение и использование |
| --- | --- |
| `pUOutBuf` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `UB`, `Dest`, `UBC`, `Src`, `UB1`, `UB2`, `pDest`, `ptr` | Диапазон UsefulBuf содержит адрес и длину. Dest — назначение копирования, Src — источник; UB1/UB2 сравнивают как байтовые диапазоны. |
| `uOffset`, `uAmount` | Смещение, длина среза или новая длина буфера в байтах. Realloc-варианты получают старую область, занятый объём и требуемую ёмкость. |
| `BytesToSearch`, `BytesToFind`, `szString`, `value`, `d`, `f`, `u32`, `u64` | Искомый/просматриваемый диапазон, строка либо скаляр для преобразования между числом и его битовым представлением. |

- [`document\binary\UsefulBufC_Unconst`](../../docs/core_catalog/bindings/document.lm2#L8947)

  Устаревшая function; вместо этого используйте UsefulBuf_Unconst()

  **Форма вызова [`UsefulBufC_Unconst`](../../docs/core_catalog/bindings/document.lm2#L8947):**

  ```lm2
  document\binary\qcbor\UsefulBufC_Unconst(input_UBC)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-697) · [Адаптер LMX: document.lm2:8941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8941)

  Источник: [UsefulBuf.h:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-696) · [Адаптер LMX: document.lm2:8941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8941) · [UsefulBuf.h:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-697) · [Адаптер LMX: document.lm2:8941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8941)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_dfdf32dc9e30824c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:697 (qcbor: UsefulBufC_Unconst)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-697) · [Адаптер LMX: document.lm2:8941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8941)

- [`document\binary\UsefulBufUtil_CopyDoubleToUint64`](../../docs/core_catalog/bindings/document.lm2#L8995)

  Скопируйте `double` в `uint64_t.`.

  **Результат:** `uint64_t` с bit double.

  Удобная function, позволяющая избежать каламбура type, предупреждений compiler и тому подобного. Оптимизатор обычно сводит это к простому присваиванию.  Это твердый угол C.

  **Форма вызова [`UsefulBufUtil_CopyDoubleToUint64`](../../docs/core_catalog/bindings/document.lm2#L8995):**

  ```lm2
  document\binary\qcbor\UsefulBufUtil_CopyDoubleToUint64(input_d)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:1953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1953) · [Адаптер LMX: document.lm2:8987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8987)

  Источник: [UsefulBuf.h:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-728) · [Адаптер LMX: document.lm2:8987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8987) · [UsefulBuf.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-739) · [Адаптер LMX: document.lm2:8987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8987)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_4b715c57f13a7bf5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:739 (qcbor: UsefulBufUtil_CopyDoubleToUint64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-739) · [Адаптер LMX: document.lm2:8987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8987)

- [`document\binary\UsefulBufUtil_CopyFloatToUint32`](../../docs/core_catalog/bindings/document.lm2#L9008)

  Скопируйте `float` в `uint32_t.`.

  **Результат:** `uint32_t` с bit float.

  Удобная function, позволяющая избежать каламбура type, предупреждений compiler и тому подобного. Оптимизатор обычно сводит это к простому присваиванию.  Это твердый угол C.

  **Форма вызова [`UsefulBufUtil_CopyFloatToUint32`](../../docs/core_catalog/bindings/document.lm2#L9008):**

  ```lm2
  document\binary\qcbor\UsefulBufUtil_CopyFloatToUint32(input_f)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:1946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1946) · [Адаптер LMX: document.lm2:9000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9000)

  Источник: [UsefulBuf.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-714) · [Адаптер LMX: document.lm2:9000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9000) · [UsefulBuf.h:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-725) · [Адаптер LMX: document.lm2:9000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9000)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_e16f6e2fe5fb164a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:725 (qcbor: UsefulBufUtil_CopyFloatToUint32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-725) · [Адаптер LMX: document.lm2:9000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9000)

- [`document\binary\UsefulBufUtil_CopyUint32ToFloat`](../../docs/core_catalog/bindings/document.lm2#L14605)

  Скопируйте `uint32_t` в `float.`.

  **Результат:** Значение в формате `float.`.

  Удобная function, позволяющая избежать каламбура type, предупреждений compiler и тому подобного. Оптимизатор обычно сводит это к простому присваиванию.  Это твердый угол C.

  **Форма вызова [`UsefulBufUtil_CopyUint32ToFloat`](../../docs/core_catalog/bindings/document.lm2#L14605):**

  ```lm2
  document\binary\qcbor\UsefulBufUtil_CopyUint32ToFloat(input_u32)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:1967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1967) · [Адаптер LMX: document.lm2:14597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14597)

  Источник: [UsefulBuf.h:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-742) · [Адаптер LMX: document.lm2:14597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14597) · [UsefulBuf.h:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-753) · [Адаптер LMX: document.lm2:14597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14597)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ea9a170f317f4156).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:753 (qcbor: UsefulBufUtil_CopyUint32ToFloat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-753) · [Адаптер LMX: document.lm2:14597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14597)

- [`document\binary\UsefulBufUtil_CopyUint64ToDouble`](../../docs/core_catalog/bindings/document.lm2#L14618)

  Скопируйте `uint64_t` в `double.`.

  **Результат:** Значение в формате `double.`.

  Удобная function, позволяющая избежать каламбура type, предупреждений compiler и тому подобного. Оптимизатор обычно сводит это к простому присваиванию.  Это твердый угол C.

  **Форма вызова [`UsefulBufUtil_CopyUint64ToDouble`](../../docs/core_catalog/bindings/document.lm2#L14618):**

  ```lm2
  document\binary\qcbor\UsefulBufUtil_CopyUint64ToDouble(input_u64)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:1960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1960) · [Адаптер LMX: document.lm2:14610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14610)

  Источник: [UsefulBuf.h:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-756) · [Адаптер LMX: document.lm2:14610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14610) · [UsefulBuf.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-767) · [Адаптер LMX: document.lm2:14610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14610)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_bd6d3460d6c03efb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:767 (qcbor: UsefulBufUtil_CopyUint64ToDouble)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-767) · [Адаптер LMX: document.lm2:14610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14610)

- [`document\binary\UsefulBuf_Compare`](../../docs/core_catalog/bindings/document.lm2#L8937)

  Сравните один `UsefulBufC` с другим.

  **Результат:** 0, положительное или отрицательное значение.

  Возвращает отрицательное значение, если `UB1` меньше, чем `UB2.` `UB1` , меньше, чем `UB2`, если он короче или первый byte, который не совпадает, меньше.

  Возвращает 0, если входные данные одинаковы.

  Возвращает положительное значение, если `UB2` меньше `UB1.`.

  Значение имеет только то, что результат будет положительным, отрицательным или 0. (Это не возвращает разницу между первым несовпадающим byte, например `memcmp`() ).

  **Форма вызова [`UsefulBuf_Compare`](../../docs/core_catalog/bindings/document.lm2#L8937):**

  ```lm2
  document\binary\qcbor\UsefulBuf_Compare(input_UB1 input_UB2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function — см. UsefulBuf.h.

  </details>

  **Реализация C:** [UsefulBuf.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-95)

  Источник: [UsefulBuf.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-92) · [UsefulBuf.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-606) · [Адаптер LMX: document.lm2:8925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8925)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c2ae643063f79042).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:626 (qcbor: UsefulBuf_Compare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-626) · [Адаптер LMX: document.lm2:8925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8925)

- [`document\binary\UsefulBuf_Const`](../../docs/core_catalog/bindings/document.lm2#L8970)

  Преобразуйте неконстантный `UsefulBuf` в константный `UsefulBufC`.

  **Результат:** Структура `UsefulBufC`.

  **Форма вызова [`UsefulBuf_Const`](../../docs/core_catalog/bindings/document.lm2#L8970):**

  ```lm2
  document\binary\qcbor\UsefulBuf_Const(input_UB)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:1818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1818) · [Адаптер LMX: document.lm2:8963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8963)

  Источник: [UsefulBuf.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-405) · [Адаптер LMX: document.lm2:8963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8963) · [UsefulBuf.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-412) · [Адаптер LMX: document.lm2:8963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8963)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_9bccb28bb47a3268).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:412 (qcbor: UsefulBuf_Const)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-412) · [Адаптер LMX: document.lm2:8963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8963)

- [`document\binary\UsefulBuf_Copy`](../../docs/core_catalog/bindings/document.lm2#L9075)

  Скопируйте один `UsefulBuf` в другой.

  **Результат:** Заполняется `UsefulBufC` в случае успеха, `NULLUsefulBufC` в случае неудачи.

  Это не удается, если `Src.len` больше, чем `Dest.len.`.

  Обратите внимание, что, как и в случае с `memcpy`(), pointer не проверяются, и это приведет к сбою, а не возврату `NULLUsefulBufC`, если они @c NULL или недействительны.

  Результаты не определены, если `Dest` и `Src` перекрываются.

  **Форма вызова [`UsefulBuf_Copy`](../../docs/core_catalog/bindings/document.lm2#L9075):**

  ```lm2
  document\binary\qcbor\UsefulBuf_Copy(input_Dest input_Src)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:1851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1851) · [Адаптер LMX: document.lm2:9064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9064)

  Источник: [UsefulBuf.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-526) · [Адаптер LMX: document.lm2:9064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9064) · [UsefulBuf.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-543) · [Адаптер LMX: document.lm2:9064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9064)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c8e093749f219639).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:543 (qcbor: UsefulBuf_Copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-543) · [Адаптер LMX: document.lm2:9064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9064)

- [`document\binary\UsefulBuf_CopyOffset`](../../docs/core_catalog/bindings/document.lm2#L9113)

  Скопируйте один `UsefulBuf` в другой со offset.

  **Результат:** pointer и длина копии или `NULLUsefulBufC`.

  Это не удается и возвращает `NULLUsefulBufC`, если размер `offset` превышает размер `Dest.`.

  Это не удается и возвращает `NULLUsefulBufC`, если длина `Src` плюс `uOffset` больше длины `Dest.`.

  Результаты не определены, если `Dest` и `Src` перекрываются.

  Предполагается, что в `Dest` есть действительные данные до @c uOffset. Возвращенный `UsefulBufC` начинается с начала @c Dest и переходит к `Src.len` @c + `uOffset.`.

  **Форма вызова [`UsefulBuf_CopyOffset`](../../docs/core_catalog/bindings/document.lm2#L9113):**

  ```lm2
  document\binary\qcbor\UsefulBuf_CopyOffset(input_Dest input_uOffset input_Src)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function — см. UsefulBuf.h.

  </details>

  **Реализация C:** [UsefulBuf.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-76)

  Источник: [UsefulBuf.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-73) · [UsefulBuf.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-502) · [Адаптер LMX: document.lm2:9098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9098)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3352a2a4d7e95321).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:523 (qcbor: UsefulBuf_CopyOffset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-523) · [Адаптер LMX: document.lm2:9098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9098)

- [`document\binary\UsefulBuf_CopyPtr`](../../docs/core_catalog/bindings/document.lm2#L9093)

  Скопируйте pointer в `UsefulBuf`.

  **Результат:** Заполняется `UsefulBufC` в случае успеха, `NULLUsefulBufC` в случае неудачи.

  Это не удается и возвращает `NULLUsefulBufC`, если `uLen` больше, чем `pDest`->len.

  Обратите внимание, что, как и в случае с `memcpy`(), pointer не проверяются, и это приведет к сбою, а не возврату 1, если они `NULL` или недействительны.

  **Форма вызова [`UsefulBuf_CopyPtr`](../../docs/core_catalog/bindings/document.lm2#L9093):**

  ```lm2
  document\binary\qcbor\UsefulBuf_CopyPtr(input_Dest input_ptr input_uLen)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:1869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1869) · [Адаптер LMX: document.lm2:9080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9080)

  Источник: [UsefulBuf.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-558) · [Адаптер LMX: document.lm2:9080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9080) · [UsefulBuf.h:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-574) · [Адаптер LMX: document.lm2:9080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9080)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_1f9d7b8469ffcbd8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:574 (qcbor: UsefulBuf_CopyPtr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-574) · [Адаптер LMX: document.lm2:9080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9080)

- [`document\binary\UsefulBuf_FindBytes`](../../docs/core_catalog/bindings/document.lm2#L8842)

  Найдите один `UsefulBufC` в другом.

  **Результат:** Позиция найденных byte или `SIZE_MAX`, если не найден.

  **Форма вызова [`UsefulBuf_FindBytes`](../../docs/core_catalog/bindings/document.lm2#L8842):**

  ```lm2
  document\binary\qcbor\UsefulBuf_FindBytes(input_BytesToSearch input_BytesToFind)
  ```

  <a id="worked-capi_23e430ef57d7f276"></a>
  **Пример на LMX · `UsefulBuf_FindBytes`**

  Сверим ответ `UsefulBuf_FindBytes` с контрольным значением `expected` того же типа.

  ```lm2
  size_t: observed := document\binary\qcbor\UsefulBuf_FindBytes(BytesToSearch BytesToFind)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function — см. UsefulBuf.h.

  </details>

  **Реализация C:** [UsefulBuf.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-137)

  Источник: [UsefulBuf.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-134) · [UsefulBuf.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-650) · [Адаптер LMX: document.lm2:8834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8834)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_23e430ef57d7f276).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:658 (qcbor: UsefulBuf_FindBytes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-658) · [Адаптер LMX: document.lm2:8834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8834)

- [`document\binary\UsefulBuf_FromSZ`](../../docs/core_catalog/bindings/document.lm2#L8982)

  Преобразуйте string, завершающуюся NULL, в `UsefulBufC`.

  **Результат:** Структура `UsefulBufC`.

  **Форма вызова [`UsefulBuf_FromSZ`](../../docs/core_catalog/bindings/document.lm2#L8982):**

  ```lm2
  document\binary\qcbor\UsefulBuf_FromSZ(input_szString)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  UsefulBufC.ptr указывает на string, поэтому необходимо сохранить ее lifetime.

  Завершающий символ \0 (NULL)  не включается в длину.

  </details>

  **Реализация в заголовке:** [UsefulBuf.h:1842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1842) · [Адаптер LMX: document.lm2:8975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8975)

  Источник: [UsefulBuf.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-487) · [Адаптер LMX: document.lm2:8975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8975) · [UsefulBuf.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-499) · [Адаптер LMX: document.lm2:8975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8975)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b643648dbec04c9d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:499 (qcbor: UsefulBuf_FromSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-499) · [Адаптер LMX: document.lm2:8975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8975)

- [`document\binary\UsefulBuf_Head`](../../docs/core_catalog/bindings/document.lm2#L9036)

  Возвращает усечение `UsefulBufC`.

  **Результат:** `UsefulBufC`, который является главой UB.

  **Форма вызова [`UsefulBuf_Head`](../../docs/core_catalog/bindings/document.lm2#L9036):**

  ```lm2
  document\binary\qcbor\UsefulBuf_Head(input_UB input_uAmount)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:1878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1878) · [Адаптер LMX: document.lm2:9027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9027)

  Источник: [UsefulBuf.h:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-579) · [Адаптер LMX: document.lm2:9027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9027) · [UsefulBuf.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-587) · [Адаптер LMX: document.lm2:9027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9027)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_92847b32252a79db).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:587 (qcbor: UsefulBuf_Head)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-587) · [Адаптер LMX: document.lm2:9027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9027)

- [`document\binary\UsefulBuf_OffsetToPointer`](../../docs/core_catalog/bindings/document.lm2#L9059)

  Преобразуйте offset в pointer с проверкой границ.

  **Результат:** `NULL`, если `uOffset` выходит за пределы диапазона, в противном случае pointer на buffer.

  **Форма вызова [`UsefulBuf_OffsetToPointer`](../../docs/core_catalog/bindings/document.lm2#L9059):**

  ```lm2
  document\binary\qcbor\UsefulBuf_OffsetToPointer(input_UB input_uOffset)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:1933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1933) · [Адаптер LMX: document.lm2:9050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9050)

  Источник: [UsefulBuf.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-672) · [Адаптер LMX: document.lm2:9050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9050) · [UsefulBuf.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-680) · [Адаптер LMX: document.lm2:9050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9050)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_76db48a509829d46).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:680 (qcbor: UsefulBuf_OffsetToPointer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-680) · [Адаптер LMX: document.lm2:9050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9050)

- [`document\binary\UsefulBuf_PointerToOffset`](../../docs/core_catalog/bindings/document.lm2#L9022)

  Преобразуйте pointer в offset с проверкой границ.

  **Результат:** SIZE_MAX, если `p` выходит за пределы диапазона, в противном случае offset byte.

  **Форма вызова [`UsefulBuf_PointerToOffset`](../../docs/core_catalog/bindings/document.lm2#L9022):**

  ```lm2
  document\binary\qcbor\UsefulBuf_PointerToOffset(input_UB input_p)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:1910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1910) · [Адаптер LMX: document.lm2:9013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9013)

  Источник: [UsefulBuf.h:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-661) · [Адаптер LMX: document.lm2:9013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9013) · [UsefulBuf.h:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-669) · [Адаптер LMX: document.lm2:9013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9013)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_725fdb1a84fd8a09).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:669 (qcbor: UsefulBuf_PointerToOffset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-669) · [Адаптер LMX: document.lm2:9013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9013)

- [`document\binary\UsefulBuf_Set`](../../docs/core_catalog/bindings/document.lm2#L9127)

  Установите для всех byte в `UsefulBuf` значение, например 0.

  **Форма вызова [`UsefulBuf_Set`](../../docs/core_catalog/bindings/document.lm2#L9127):**

  ```lm2
  document\binary\qcbor\UsefulBuf_Set(input_pDest input_value)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:1857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1857) · [Адаптер LMX: document.lm2:9118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9118)

  Источник: [UsefulBuf.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-546) · [Адаптер LMX: document.lm2:9118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9118) · [UsefulBuf.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-555) · [Адаптер LMX: document.lm2:9118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9118)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_4e760c14a9b7c179).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:555 (qcbor: UsefulBuf_Set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-555) · [Адаптер LMX: document.lm2:9118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9118)

- [`document\binary\UsefulBuf_Tail`](../../docs/core_catalog/bindings/document.lm2#L9046)

  Возвращает byte с конца `UsefulBufC`.

  **Результат:** `UsefulBufC`, который является хвостом `UB` или `NULLUsefulBufC`, если `uAmount` больше, чем длина `UsefulBufC`.

  Если `UB.ptr` — это `NULL`, но `UB.len` не равен нулю, то результатом будет `UsefulBufC` с `NULL` `ptr`  и `len` с длиной хвоста.

  **Форма вызова [`UsefulBuf_Tail`](../../docs/core_catalog/bindings/document.lm2#L9046):**

  ```lm2
  document\binary\qcbor\UsefulBuf_Tail(input_UB input_uAmount)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:1892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1892) · [Адаптер LMX: document.lm2:9027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9027)

  Источник: [UsefulBuf.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-590) · [Адаптер LMX: document.lm2:9027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9027) · [UsefulBuf.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-603) · [Адаптер LMX: document.lm2:9027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9027)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_bd2e1d39eaa3fdf9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:603 (qcbor: UsefulBuf_Tail)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-603) · [Адаптер LMX: document.lm2:9027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9027)

- [`document\binary\UsefulBuf_Unconst`](../../docs/core_catalog/bindings/document.lm2#L8958)

  Преобразуйте константный `UsefulBufC` в неконстантный `UsefulBuf`.

  **Результат:** Неконстантная структура `UsefulBuf`.

  Использование этого не является необходимым для предполагаемого режима использования @ref UsefulBufC и `UsefulBuf`.  В этом режиме `UsefulBuf` создается для описания buffer, в который не было помещено никаких данных. Затем в него помещаются данные.  Затем создается `UsefulBufC` для описания части с данными в ней. Это происходит от неконстантного к константному, поэтому эта function не нужна.

  Если предупреждение -Wcast-qual включено, эту function можно использовать, чтобы избежать этого предупреждения.

  **Форма вызова [`UsefulBuf_Unconst`](../../docs/core_catalog/bindings/document.lm2#L8958):**

  ```lm2
  document\binary\qcbor\UsefulBuf_Unconst(input_UBC)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:1827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1827) · [Адаптер LMX: document.lm2:8941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8941)

  Источник: [UsefulBuf.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-415) · [Адаптер LMX: document.lm2:8941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8941) · [UsefulBuf.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-432) · [Адаптер LMX: document.lm2:8941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8941)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_69cbcf69bbae1829).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:432 (qcbor: UsefulBuf_Unconst)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-432) · [Адаптер LMX: document.lm2:8941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8941)

- [`document\binary\UsefulOutBuf_CopyOut`](../../docs/core_catalog/bindings/document.lm2#L13704)

  Копирует действительные данные в предоставленный buffer.

  **Результат:** pointer и длина скопированных данных или `NULLUsefulBufC`, если они не помещаются в buffer `Dest` или было введено состояние ошибки.

  Это то же самое, что и UsefulOutBuf_OutUBuf(), за исключением того, что данные копируются в `Dest.`.

  **Форма вызова [`UsefulOutBuf_CopyOut`](../../docs/core_catalog/bindings/document.lm2#L13704):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_CopyOut(input_pUOutBuf input_Dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function — см. UsefulBuf.h.

  Скопируйте данные, накопленные в output buffer.

  </details>

  **Реализация C:** [UsefulBuf.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-407)

  Источник: [UsefulBuf.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-402) · [UsefulBuf.h:1379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1379) · [Адаптер LMX: document.lm2:13694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13694)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_d9d6ac398d215cb9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1392 (qcbor: UsefulOutBuf_CopyOut)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1392) · [Адаптер LMX: document.lm2:13694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13694)

### Память и вспомогательные буферы

| Аргументы | Назначение и использование |
| --- | --- |
| `pUInBuf`, `pUOutBuf` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `uLen`, `UB`, `Storage` | Диапазон UsefulBuf содержит адрес и длину. Dest — назначение копирования, Src — источник; UB1/UB2 сравнивают как байтовые диапазоны. |
| `uOffset`, `uStart`, `uPos`, `uNewLen`, `used_size`, `new_size`, `old_ptr` | Смещение, длина среза или новая длина буфера в байтах. Realloc-варианты получают старую область, занятый объём и требуемую ёмкость. |
| `s1`, `s2` | Искомый/просматриваемый диапазон, строка либо скаляр для преобразования между числом и его битовым представлением. |
| `track`, `n`, `type`, `read`, `count`, `cancel` | Track хранит незавершённые контейнеры MessagePack; type/count описывают ожидаемое содержимое, cancel выбирает отмену при завершении. |

- [`document\binary\UsefulInputBuf_BytesAvailable`](../../docs/core_catalog/bindings/document.lm2#L13617)

  Проверьте, есть ли неизрасходованные byte.

  **Результат:** 1, если после курсора доступны byte `uLen`, и 0, если нет.

  **Форма вызова [`UsefulInputBuf_BytesAvailable`](../../docs/core_catalog/bindings/document.lm2#L13617):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_BytesAvailable(input_pUInBuf input_uLen)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2345) · [Адаптер LMX: document.lm2:13608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13608)

  Источник: [UsefulBuf.h:1527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1527) · [Адаптер LMX: document.lm2:13608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13608) · [UsefulBuf.h:1535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1535) · [Адаптер LMX: document.lm2:13608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13608)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_8aa3c2ed845bd439).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1535 (qcbor: UsefulInputBuf_BytesAvailable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1535) · [Адаптер LMX: document.lm2:13608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13608)

- [`document\binary\UsefulInputBuf_BytesUnconsumed`](../../docs/core_catalog/bindings/document.lm2#L14426)

  Возвращает количество byte от курсора до конца buffer (неизрасходованные byte).

  **Результат:** Количество неизрасходованных byte или 0 в случае ошибки.

  Возвращает 0, если курсор недействителен или поврежден

  **Форма вызова [`UsefulInputBuf_BytesUnconsumed`](../../docs/core_catalog/bindings/document.lm2#L14426):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_BytesUnconsumed(input_pUInBuf)
  ```

  <a id="worked-capi_1ff3f3cbafe681ee"></a>
  **Пример на LMX · `UsefulInputBuf_BytesUnconsumed`**

  Сравним результат `UsefulInputBuf_BytesUnconsumed` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := document\binary\qcbor\UsefulInputBuf_BytesUnconsumed(pUInBuf)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обнаружена structure UsefulInputBuf.

  </details>

  **Реализация в заголовке:** [UsefulBuf.h:2319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2319) · [Адаптер LMX: document.lm2:14419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14419)

  Источник: [UsefulBuf.h:1513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1513) · [Адаптер LMX: document.lm2:14419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14419) · [UsefulBuf.h:1524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1524) · [Адаптер LMX: document.lm2:14419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14419)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_1ff3f3cbafe681ee).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1524 (qcbor: UsefulInputBuf_BytesUnconsumed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1524) · [Адаптер LMX: document.lm2:14419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14419)

- [`document\binary\UsefulInputBuf_Init`](../../docs/core_catalog/bindings/document.lm2#L13589)

  Перед использованием инициализируйте structure `UsefulInputBuf`.

  **Форма вызова [`UsefulInputBuf_Init`](../../docs/core_catalog/bindings/document.lm2#L13589):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_Init(input_pUInBuf input_UB)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2289) · [Адаптер LMX: document.lm2:13582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13582)

  Источник: [UsefulBuf.h:1477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1477) · [Адаптер LMX: document.lm2:13582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13582) · [UsefulBuf.h:1483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1483) · [Адаптер LMX: document.lm2:13582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13582)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_090b7ece90da8e86).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1483 (qcbor: UsefulInputBuf_Init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1483) · [Адаптер LMX: document.lm2:13582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13582)

- [`document\binary\UsefulInputBuf_OffsetToPointer`](../../docs/core_catalog/bindings/document.lm2#L13676)

  Преобразуйте offset в pointer с проверкой границ.

  **Результат:** `NULL`, если `uOffset` выходит за пределы диапазона, в противном случае pointer на buffer.

  **Форма вызова [`UsefulInputBuf_OffsetToPointer`](../../docs/core_catalog/bindings/document.lm2#L13676):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_OffsetToPointer(input_pUInBuf input_uOffset)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2357) · [Адаптер LMX: document.lm2:13667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13667)

  Источник: [UsefulBuf.h:1549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1549) · [Адаптер LMX: document.lm2:13667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13667) · [UsefulBuf.h:1557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1557) · [Адаптер LMX: document.lm2:13667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13667)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_295e955ec2ea11c5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1557 (qcbor: UsefulInputBuf_OffsetToPointer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1557) · [Адаптер LMX: document.lm2:13667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13667)

- [`document\binary\UsefulInputBuf_PointerToOffset`](../../docs/core_catalog/bindings/document.lm2#L13603)

  Преобразуйте pointer в offset с проверкой границ.

  **Результат:** SIZE_MAX, если `p` выходит за пределы диапазона, в противном случае offset byte.

  **Форма вызова [`UsefulInputBuf_PointerToOffset`](../../docs/core_catalog/bindings/document.lm2#L13603):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_PointerToOffset(input_pUInBuf input_p)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2351) · [Адаптер LMX: document.lm2:13594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13594)

  Источник: [UsefulBuf.h:1538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1538) · [Адаптер LMX: document.lm2:13594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13594) · [UsefulBuf.h:1546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1546) · [Адаптер LMX: document.lm2:13594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13594)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f66f3cde0c13c06d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1546 (qcbor: UsefulInputBuf_PointerToOffset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1546) · [Адаптер LMX: document.lm2:13594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13594)

- [`document\binary\UsefulInputBuf_Seek`](../../docs/core_catalog/bindings/document.lm2#L13689)

  Устанавливает текущую позицию во input buffer.

  **Форма вызова [`UsefulInputBuf_Seek`](../../docs/core_catalog/bindings/document.lm2#L13689):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_Seek(input_pUInBuf input_uPos)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2309) · [Адаптер LMX: document.lm2:13680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13680)

  Источник: [UsefulBuf.h:1498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1498) · [Адаптер LMX: document.lm2:13680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13680) · [UsefulBuf.h:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1510) · [Адаптер LMX: document.lm2:13680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13680)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_7c0917e9544d7865).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1510 (qcbor: UsefulInputBuf_Seek)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1510) · [Адаптер LMX: document.lm2:13680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13680)

- [`document\binary\UsefulInputBuf_SetBufferLength`](../../docs/core_catalog/bindings/document.lm2#L13633)

  Изменяет длину input buffer (используйте с осторожностью).

  **Форма вызова [`UsefulInputBuf_SetBufferLength`](../../docs/core_catalog/bindings/document.lm2#L13633):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_SetBufferLength(input_pUInBuf input_uNewLen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  UsefulInputBuf method, который может нарушить безопасность анализа input buffer.

  </details>

  **Реализация в заголовке:** [UsefulBuf.h:2550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2550) · [Адаптер LMX: document.lm2:13621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13621)

  Источник: [UsefulBuf.h:1742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1742) · [Адаптер LMX: document.lm2:13621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13621) · [UsefulBuf.h:1764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1764) · [Адаптер LMX: document.lm2:13621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13621)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_95c7ba6872b8f74d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1764 (qcbor: UsefulInputBuf_SetBufferLength)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1764) · [Адаптер LMX: document.lm2:13621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13621)

- [`document\binary\UsefulInputBuf_Tell`](../../docs/core_catalog/bindings/document.lm2#L14441)

  Возвращает текущую позицию во input buffer.

  **Результат:** integer положение курсора.

  Позиция, из которой будут возвращены следующие byte.

  **Форма вызова [`UsefulInputBuf_Tell`](../../docs/core_catalog/bindings/document.lm2#L14441):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_Tell(input_pUInBuf)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2297) · [Адаптер LMX: document.lm2:14419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14419)

  Источник: [UsefulBuf.h:1486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1486) · [Адаптер LMX: document.lm2:14419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14419) · [UsefulBuf.h:1495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1495) · [Адаптер LMX: document.lm2:14419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14419)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_417b88f3c419c22d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1495 (qcbor: UsefulInputBuf_Tell)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1495) · [Адаптер LMX: document.lm2:14419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14419)

- [`document\binary\UsefulOutBuf_Init`](../../docs/core_catalog/bindings/document.lm2#L13718)

  Инициализируйте и предоставьте фактический output buffer.

  **Форма вызова [`UsefulOutBuf_Init`](../../docs/core_catalog/bindings/document.lm2#L13718):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_Init(input_pUOutBuf input_Storage)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function — см. UsefulBuf.h.

  Рецензенты кода: этот FUNCTION делает POINTER MATH

  </details>

  **Реализация C:** [UsefulBuf.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-162)

  Источник: [UsefulBuf.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-157) · [UsefulBuf.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-879) · [Адаптер LMX: document.lm2:13708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13708)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_06369861423ea7f4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:895 (qcbor: UsefulOutBuf_Init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-895) · [Адаптер LMX: document.lm2:13708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13708)

- [`document\binary\UsefulOutBuf_OutUBuf`](../../docs/core_catalog/bindings/document.lm2#L14530)

  Возвращает результирующие действительные данные в UsefulOutBuf.

  **Результат:** Действительные данные в `UsefulOutBuf` или

  **Форма вызова [`UsefulOutBuf_OutUBuf`](../../docs/core_catalog/bindings/document.lm2#L14530):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_OutUBuf(input_pUOutBuf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NULLUsefulBufC, если при добавлении данных произошла ошибка.

  storage возвращаемых данных является parameter `Storage`, передаваемый в UsefulOutBuf_Init(). См. также UsefulOutBuf_CopyOut().

  Это можно вызывать в любое время и много раз, чтобы получить промежуточные результаты. Он не меняет данные и не сбрасывает текущую позицию, поэтому можно добавить дополнительные данные.

  Открытая function — см. UsefulBuf.h.

  </details>

  **Реализация C:** [UsefulBuf.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-387)

  Источник: [UsefulBuf.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-384) · [UsefulBuf.h:1361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1361) · [Адаптер LMX: document.lm2:14523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14523)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_810db30a2202313c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1376 (qcbor: UsefulOutBuf_OutUBuf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1376) · [Адаптер LMX: document.lm2:14523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14523)

- [`document\binary\UsefulOutBuf_Reset`](../../docs/core_catalog/bindings/document.lm2#L14592)

  Сбросьте `UsefulOutBuf` для повторного использования.

  **Форма вызова [`UsefulOutBuf_Reset`](../../docs/core_catalog/bindings/document.lm2#L14592):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_Reset(input_pUOutBuf)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:1978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1978) · [Адаптер LMX: document.lm2:14585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14585)

  Источник: [UsefulBuf.h:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-909) · [Адаптер LMX: document.lm2:14585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14585) · [UsefulBuf.h:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-922) · [Адаптер LMX: document.lm2:14585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14585)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_cd1f87281ac2aeb8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:922 (qcbor: UsefulOutBuf_Reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-922) · [Адаптер LMX: document.lm2:14585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14585)

- [`document\binary\UsefulOutBuf_RetrieveOutputStorage`](../../docs/core_catalog/bindings/document.lm2#L14519)

  Получите buffer хранения, переданный в UsefulOutBuf_Init().

  **Результат:** buffer хранения вывода передается в UsefulOutBuf_Init().

  Это не дает никакой информации о том, сколько было закодировано или о состоянии ошибки. Он просто возвращает точный `UsefulOutBuf`, указанный в UsefulOutBuf_Init().

  **Форма вызова [`UsefulOutBuf_RetrieveOutputStorage`](../../docs/core_catalog/bindings/document.lm2#L14519):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_RetrieveOutputStorage(input_pUOutBuf)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2281) · [Адаптер LMX: document.lm2:14498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14498)

  Источник: [UsefulBuf.h:1411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1411) · [Адаптер LMX: document.lm2:14498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14498) · [UsefulBuf.h:1422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1422) · [Адаптер LMX: document.lm2:14498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14498)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_7a331a9f0c70b06c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1422 (qcbor: UsefulOutBuf_RetrieveOutputStorage)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1422) · [Адаптер LMX: document.lm2:14498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14498)

- [`document\binary\UsefulOutBuf_RoomLeft`](../../docs/core_catalog/bindings/document.lm2#L14581)

  Возвращает количество неиспользованных byte, использованных в output buffer.

  **Результат:** Количество неиспользуемых byte или ноль.

  Из-за стратегии обработки ошибок и проверок в UsefulOutBuf_InsertUsefulBuf() обычно в этом нет необходимости.

  **Форма вызова [`UsefulOutBuf_RoomLeft`](../../docs/core_catalog/bindings/document.lm2#L14581):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_RoomLeft(input_pUOutBuf)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2248) · [Адаптер LMX: document.lm2:14564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14564)

  Источник: [UsefulBuf.h:1272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1272) · [Адаптер LMX: document.lm2:14564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14564) · [UsefulBuf.h:1283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1283) · [Адаптер LMX: document.lm2:14564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14564)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_6c47d7af4008f724).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1283 (qcbor: UsefulOutBuf_RoomLeft)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1283) · [Адаптер LMX: document.lm2:14564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14564)

- [`document\binary\UsefulOutBuf_SubString`](../../docs/core_catalog/bindings/document.lm2#L13787)

  Возвращает подстроку выходных данных.

  **Форма вызова [`UsefulOutBuf_SubString`](../../docs/core_catalog/bindings/document.lm2#L13787):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_SubString(input_pUOutBuf input_uStart input_uLen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function — см. UsefulBuf.h.

  Рецензенты кода: этот FUNCTION делает POINTER MATH

  </details>

  **Реализация C:** [UsefulBuf.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-422)

  Источник: [UsefulBuf.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-417) · [UsefulBuf.h:1395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1395) · [Адаптер LMX: document.lm2:13776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13776)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_51f10a6b22e2793d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1406 (qcbor: UsefulOutBuf_SubString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1406) · [Адаптер LMX: document.lm2:13776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13776)

- [`document\binary\UsefulOutBuf_WillItFit`](../../docs/core_catalog/bindings/document.lm2#L13904)

  Возвращает 1, если некоторое количество byte помещается в `UsefulOutBuf`.

  **Результат:** 1, если byte `uLen` подходят, 0 — если нет.

  Из-за стратегии обработки ошибок и проверок в UsefulOutBuf_InsertUsefulBuf() обычно в этом нет необходимости.

  **Форма вызова [`UsefulOutBuf_WillItFit`](../../docs/core_catalog/bindings/document.lm2#L13904):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_WillItFit(input_pUOutBuf input_uLen)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2254) · [Адаптер LMX: document.lm2:13894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13894)

  Источник: [UsefulBuf.h:1286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1286) · [Адаптер LMX: document.lm2:13894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13894) · [UsefulBuf.h:1298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1298) · [Адаптер LMX: document.lm2:13894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13894)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_03a3139762255a69).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1298 (qcbor: UsefulOutBuf_WillItFit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1298) · [Адаптер LMX: document.lm2:13894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13894)

- [`document\binary\mpack_memcmp`](../../docs/core_catalog/bindings/document.lm2#L3101)

  Если у нас нет этих function stdlib, нам нужно определить их самостоятельно. В любом случае мы даем им имена в нижнем регистре, чтобы сделать код немного удобнее.

  **Форма вызова [`mpack_memcmp`](../../docs/core_catalog/bindings/document.lm2#L3101):**

  ```lm2
  document\binary\mpack\mpack_memcmp(input_s1 input_s2 input_n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Нижеприведенное адаптировано из викибука C:
  https://en.wikibooks.org/wiki/C_Programming/Strings

  </details>

  **Реализация C:** [mpack-platform.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-143)

  Источник: [mpack-platform.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-139) · [mpack-platform.h:1744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=ru#line-1744) · [Адаптер LMX: document.lm2:3091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3091)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_7f3c487420302135).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_memcpy`](../../docs/core_catalog/bindings/document.lm2#L5752)

  **Форма вызова [`mpack_memcpy`](../../docs/core_catalog/bindings/document.lm2#L5752):**

  ```lm2
  document\binary\mpack\mpack_memcpy(input_s1 input_s2 input_n)
  ```

  **Реализация C:** [mpack-platform.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-157)

  Источник: [mpack-platform.h:1756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=ru#line-1756) · [Адаптер LMX: document.lm2:5743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5743)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_c28efe8fadb386c2).

  **По теме:** [DevDocs: memcpy (связанная операция C)](https://devdocs.io/c/string/byte/memcpy) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_memmove`](../../docs/core_catalog/bindings/document.lm2#L3546)

  **Форма вызова [`mpack_memmove`](../../docs/core_catalog/bindings/document.lm2#L3546):**

  ```lm2
  document\binary\mpack\mpack_memmove(input_s1 input_s2 input_n)
  ```

  **Реализация C:** [mpack-platform.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-167)

  Источник: [mpack-platform.h:1762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=ru#line-1762) · [Адаптер LMX: document.lm2:3537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3537)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_2fcbb0bef9570f2f).

  **По теме:** [DevDocs: memmove (связанная операция C)](https://devdocs.io/c/string/byte/memmove) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_memset`](../../docs/core_catalog/bindings/document.lm2#L3560)

  **Форма вызова [`mpack_memset`](../../docs/core_catalog/bindings/document.lm2#L3560):**

  ```lm2
  document\binary\mpack\mpack_memset(input_s input_c input_n)
  ```

  **Реализация C:** [mpack-platform.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-183)

  Источник: [mpack-platform.h:1768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=ru#line-1768) · [Адаптер LMX: document.lm2:3551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3551)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_be280d428c24c804).

  **По теме:** [DevDocs: memset (связанная операция C)](https://devdocs.io/c/string/byte/memset) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_realloc`](../../docs/core_catalog/bindings/document.lm2#L3573)

  **Форма вызова [`mpack_realloc`](../../docs/core_catalog/bindings/document.lm2#L3573):**

  ```lm2
  document\binary\mpack\mpack_realloc(input_old_ptr input_used_size input_new_size)
  ```

  **Реализация C:** [mpack-platform.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-204)

  **Реализация в заголовке:** [mpack-platform.h:1817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=ru#line-1817) · [Адаптер LMX: document.lm2:3565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3565)

  Источник: [mpack-platform.h:1822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=ru#line-1822) · [Адаптер LMX: document.lm2:3565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3565)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_64891af5a8ecc44f).

  **По теме:** [DevDocs: realloc (связанная операция C)](https://devdocs.io/c/memory/realloc) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_strlen`](../../docs/core_catalog/bindings/document.lm2#L2916)

  **Форма вызова [`mpack_strlen`](../../docs/core_catalog/bindings/document.lm2#L2916):**

  ```lm2
  document\binary\mpack\mpack_strlen(input_s)
  ```

  **Реализация C:** [mpack-platform.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-193)

  Источник: [mpack-platform.h:1774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=ru#line-1774) · [Адаптер LMX: document.lm2:2911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2911)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_7c2f294203b31359).

  **По теме:** [DevDocs: strlen (связанная операция C)](https://devdocs.io/c/string/byte/strlen) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_track_bytes`](../../docs/core_catalog/bindings/document.lm2#L4949)

  **Форма вызова [`mpack_track_bytes`](../../docs/core_catalog/bindings/document.lm2#L4949):**

  ```lm2
  document\binary\mpack\mpack_track_bytes(input_track input_read input_count)
  ```

  **Реализация C:** [mpack-common.c:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-528)

  Источник: [mpack-common.h:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1146) · [Адаптер LMX: document.lm2:4940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4940)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_d0cb2a3da6325197).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:1146 (mpack: mpack_track_bytes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1146) · [Адаптер LMX: document.lm2:4940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4940)

- [`document\binary\mpack_track_check_empty`](../../docs/core_catalog/bindings/document.lm2#L6898)

  **Форма вызова [`mpack_track_check_empty`](../../docs/core_catalog/bindings/document.lm2#L6898):**

  ```lm2
  document\binary\mpack\mpack_track_check_empty(input_track)
  ```

  **Реализация C:** [mpack-common.c:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-581)

  Источник: [mpack-common.h:1148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1148) · [Адаптер LMX: document.lm2:6893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6893)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_ef1a84815bd8789d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:1148 (mpack: mpack_track_check_empty)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1148) · [Адаптер LMX: document.lm2:6893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6893)

- [`document\binary\mpack_track_destroy`](../../docs/core_catalog/bindings/document.lm2#L4918)

  **Форма вызова [`mpack_track_destroy`](../../docs/core_catalog/bindings/document.lm2#L4918):**

  ```lm2
  document\binary\mpack\mpack_track_destroy(input_track input_cancel)
  ```

  **Реализация C:** [mpack-common.c:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-589)

  Источник: [mpack-common.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1149) · [Адаптер LMX: document.lm2:4910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4910)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_b59c1ad5c7ee956e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:1149 (mpack: mpack_track_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1149) · [Адаптер LMX: document.lm2:4910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4910)

- [`document\binary\mpack_track_element`](../../docs/core_catalog/bindings/document.lm2#L4929)

  **Форма вызова [`mpack_track_element`](../../docs/core_catalog/bindings/document.lm2#L4929):**

  ```lm2
  document\binary\mpack\mpack_track_element(input_track input_read)
  ```

  **Реализация C:** [mpack-common.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-508)

  Источник: [mpack-common.h:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1144) · [Адаптер LMX: document.lm2:4922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4922)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_6cbd3aa6c8fd97ca).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:1144 (mpack: mpack_track_element)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1144) · [Адаптер LMX: document.lm2:4922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4922)

- [`document\binary\mpack_track_grow`](../../docs/core_catalog/bindings/document.lm2#L6903)

  **Форма вызова [`mpack_track_grow`](../../docs/core_catalog/bindings/document.lm2#L6903):**

  ```lm2
  document\binary\mpack\mpack_track_grow(input_track)
  ```

  **Реализация C:** [mpack-common.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-376)

  Источник: [mpack-common.h:1139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1139) · [Адаптер LMX: document.lm2:6893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6893)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_366c92f569ac4c7e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:1139 (mpack: mpack_track_grow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1139) · [Адаптер LMX: document.lm2:6893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6893)

- [`document\binary\mpack_track_init`](../../docs/core_catalog/bindings/document.lm2#L6910)

  кажется разумным числом. мы растем за счет удвоения, и его длина должна быть равна максимальной глубине сообщения.

  **Форма вызова [`mpack_track_init`](../../docs/core_catalog/bindings/document.lm2#L6910):**

  ```lm2
  document\binary\mpack\mpack_track_init(input_track)
  ```

  **Реализация C:** [mpack-common.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-367)

  Источник: [mpack-common.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-362) · [mpack-common.h:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1138) · [Адаптер LMX: document.lm2:6893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6893)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_08a69a416692ac63).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:1138 (mpack: mpack_track_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1138) · [Адаптер LMX: document.lm2:6893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6893)

- [`document\binary\mpack_track_pop`](../../docs/core_catalog/bindings/document.lm2#L4878)

  **Форма вызова [`mpack_track_pop`](../../docs/core_catalog/bindings/document.lm2#L4878):**

  ```lm2
  document\binary\mpack\mpack_track_pop(input_track input_type)
  ```

  **Реализация C:** [mpack-common.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-475)

  Источник: [mpack-common.h:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1142) · [Адаптер LMX: document.lm2:4871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4871)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_459b045256e82eab).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:1142 (mpack: mpack_track_pop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1142) · [Адаптер LMX: document.lm2:4871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4871)

- [`document\binary\mpack_track_pop_builder`](../../docs/core_catalog/bindings/document.lm2#L4884)

  **Форма вызова [`mpack_track_pop_builder`](../../docs/core_catalog/bindings/document.lm2#L4884):**

  ```lm2
  document\binary\mpack\mpack_track_pop_builder(input_track input_type)
  ```

  **Реализация C:** [mpack-common.c:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-479)

  Источник: [mpack-common.h:1143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1143) · [Адаптер LMX: document.lm2:4871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4871)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_6bccdaa52911a72f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:1143 (mpack: mpack_track_pop_builder)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1143) · [Адаптер LMX: document.lm2:4871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4871)

- [`document\binary\mpack_track_push`](../../docs/core_catalog/bindings/document.lm2#L4905)

  **Форма вызова [`mpack_track_push`](../../docs/core_catalog/bindings/document.lm2#L4905):**

  ```lm2
  document\binary\mpack\mpack_track_push(input_track input_type input_count)
  ```

  **Реализация C:** [mpack-common.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-392)

  Источник: [mpack-common.h:1140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1140) · [Адаптер LMX: document.lm2:4896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4896)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_d6ad49a0c43b82f4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:1140 (mpack: mpack_track_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1140) · [Адаптер LMX: document.lm2:4896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4896)

- [`document\binary\mpack_track_push_builder`](../../docs/core_catalog/bindings/document.lm2#L4891)

  TODO дедупликация этого

  **Форма вызова [`mpack_track_push_builder`](../../docs/core_catalog/bindings/document.lm2#L4891):**

  ```lm2
  document\binary\mpack\mpack_track_push_builder(input_track input_type)
  ```

  **Реализация C:** [mpack-common.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-413)

  Источник: [mpack-common.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-412) · [mpack-common.h:1141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1141) · [Адаптер LMX: document.lm2:4871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4871)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_d5d14000b42250bf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:1141 (mpack: mpack_track_push_builder)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1141) · [Адаптер LMX: document.lm2:4871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4871)

- [`document\binary\mpack_track_str_bytes_all`](../../docs/core_catalog/bindings/document.lm2#L4956)

  **Форма вызова [`mpack_track_str_bytes_all`](../../docs/core_catalog/bindings/document.lm2#L4956):**

  ```lm2
  document\binary\mpack\mpack_track_str_bytes_all(input_track input_read input_count)
  ```

  **Реализация C:** [mpack-common.c:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-561)

  Источник: [mpack-common.h:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1147) · [Адаптер LMX: document.lm2:4940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4940)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_dae94e1509d9dc7f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:1147 (mpack: mpack_track_str_bytes_all)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1147) · [Адаптер LMX: document.lm2:4940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4940)

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)
