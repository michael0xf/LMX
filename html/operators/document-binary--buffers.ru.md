# Байтовые буферы

Байтовые буферы — библиотеки MPack и QCBOR.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `document.binary`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| MPack | [Справка](../../docs/core_catalog/bindings/archives_mpack.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L2756) | Чтение и запись MessagePack, теги и деревья. |
| QCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L8508) | Кодирование и декодирование CBOR с поддержкой семантических тегов. |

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

- [`document.binary\UsefulBufC_Unconst`](../../docs/core_catalog/bindings/document.lm2#L8779)

  Устаревшая function; вместо этого используйте UsefulBuf_Unconst()

  **Форма вызова [`UsefulBufC_Unconst`](../../docs/core_catalog/bindings/document.lm2#L8779):**

  ```lm2
  document.binary\qcbor\UsefulBufC_Unconst(input_UBC)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-697) · [LMX adapter: document.lm2:8773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8773)

  Источник: [UsefulBuf.h:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-696) · [LMX adapter: document.lm2:8773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8773) · [UsefulBuf.h:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-697) · [LMX adapter: document.lm2:8773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8773)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_dfdf32dc9e30824c).

  <a id="reading-method-capi_dfdf32dc9e30824c"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulBufUtil_CopyDoubleToUint64`](../../docs/core_catalog/bindings/document.lm2#L8827)

  Скопируйте `double` в `uint64_t.`.

  **Результат:** `uint64_t` с bit double.

  Удобная function, позволяющая избежать каламбура type, предупреждений compiler и тому подобного. Оптимизатор обычно сводит это к простому присваиванию.  Это твердый угол C.

  **Форма вызова [`UsefulBufUtil_CopyDoubleToUint64`](../../docs/core_catalog/bindings/document.lm2#L8827):**

  ```lm2
  document.binary\qcbor\UsefulBufUtil_CopyDoubleToUint64(input_d)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:1953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1953) · [LMX adapter: document.lm2:8819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8819)

  Источник: [UsefulBuf.h:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-728) · [LMX adapter: document.lm2:8819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8819) · [UsefulBuf.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-739) · [LMX adapter: document.lm2:8819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8819)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_4b715c57f13a7bf5).

  <a id="reading-method-capi_4b715c57f13a7bf5"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\UsefulBufUtil_CopyFloatToUint32`](../../docs/core_catalog/bindings/document.lm2#L8840)

  Скопируйте `float` в `uint32_t.`.

  **Результат:** `uint32_t` с bit float.

  Удобная function, позволяющая избежать каламбура type, предупреждений compiler и тому подобного. Оптимизатор обычно сводит это к простому присваиванию.  Это твердый угол C.

  **Форма вызова [`UsefulBufUtil_CopyFloatToUint32`](../../docs/core_catalog/bindings/document.lm2#L8840):**

  ```lm2
  document.binary\qcbor\UsefulBufUtil_CopyFloatToUint32(input_f)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:1946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1946) · [LMX adapter: document.lm2:8832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8832)

  Источник: [UsefulBuf.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-714) · [LMX adapter: document.lm2:8832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8832) · [UsefulBuf.h:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-725) · [LMX adapter: document.lm2:8832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8832)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_e16f6e2fe5fb164a).

  <a id="reading-method-capi_e16f6e2fe5fb164a"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\UsefulBufUtil_CopyUint32ToFloat`](../../docs/core_catalog/bindings/document.lm2#L14437)

  Скопируйте `uint32_t` в `float.`.

  **Результат:** Значение в формате `float.`.

  Удобная function, позволяющая избежать каламбура type, предупреждений compiler и тому подобного. Оптимизатор обычно сводит это к простому присваиванию.  Это твердый угол C.

  **Форма вызова [`UsefulBufUtil_CopyUint32ToFloat`](../../docs/core_catalog/bindings/document.lm2#L14437):**

  ```lm2
  document.binary\qcbor\UsefulBufUtil_CopyUint32ToFloat(input_u32)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:1967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1967) · [LMX adapter: document.lm2:14429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14429)

  Источник: [UsefulBuf.h:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-742) · [LMX adapter: document.lm2:14429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14429) · [UsefulBuf.h:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-753) · [LMX adapter: document.lm2:14429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14429)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ea9a170f317f4156).

  <a id="reading-method-capi_ea9a170f317f4156"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\UsefulBufUtil_CopyUint64ToDouble`](../../docs/core_catalog/bindings/document.lm2#L14450)

  Скопируйте `uint64_t` в `double.`.

  **Результат:** Значение в формате `double.`.

  Удобная function, позволяющая избежать каламбура type, предупреждений compiler и тому подобного. Оптимизатор обычно сводит это к простому присваиванию.  Это твердый угол C.

  **Форма вызова [`UsefulBufUtil_CopyUint64ToDouble`](../../docs/core_catalog/bindings/document.lm2#L14450):**

  ```lm2
  document.binary\qcbor\UsefulBufUtil_CopyUint64ToDouble(input_u64)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:1960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1960) · [LMX adapter: document.lm2:14442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14442)

  Источник: [UsefulBuf.h:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-756) · [LMX adapter: document.lm2:14442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14442) · [UsefulBuf.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-767) · [LMX adapter: document.lm2:14442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14442)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_bd6d3460d6c03efb).

  <a id="reading-method-capi_bd6d3460d6c03efb"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\UsefulBuf_Compare`](../../docs/core_catalog/bindings/document.lm2#L8769)

  Сравните один `UsefulBufC` с другим.

  **Результат:** 0, положительное или отрицательное значение.

  Возвращает отрицательное значение, если `UB1` меньше, чем `UB2.` `UB1` , меньше, чем `UB2`, если он короче или первый byte, который не совпадает, меньше.

  Возвращает 0, если входные данные одинаковы.

  Возвращает положительное значение, если `UB2` меньше `UB1.`.

  Значение имеет только то, что результат будет положительным, отрицательным или 0. (Это не возвращает разницу между первым несовпадающим byte, например `memcmp`() ).

  **Форма вызова [`UsefulBuf_Compare`](../../docs/core_catalog/bindings/document.lm2#L8769):**

  ```lm2
  document.binary\qcbor\UsefulBuf_Compare(input_UB1 input_UB2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function — см. UsefulBuf.h.

  </details>

  **Реализация C:** [UsefulBuf.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-95)

  Источник: [UsefulBuf.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-92) · [UsefulBuf.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-606) · [LMX adapter: document.lm2:8757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8757)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c2ae643063f79042).

  <a id="reading-method-capi_c2ae643063f79042"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulBuf_Const`](../../docs/core_catalog/bindings/document.lm2#L8802)

  Преобразуйте неконстантный `UsefulBuf` в константный `UsefulBufC`.

  **Результат:** Структура `UsefulBufC`.

  **Форма вызова [`UsefulBuf_Const`](../../docs/core_catalog/bindings/document.lm2#L8802):**

  ```lm2
  document.binary\qcbor\UsefulBuf_Const(input_UB)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:1818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1818) · [LMX adapter: document.lm2:8795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8795)

  Источник: [UsefulBuf.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-405) · [LMX adapter: document.lm2:8795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8795) · [UsefulBuf.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-412) · [LMX adapter: document.lm2:8795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8795)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_9bccb28bb47a3268).

  <a id="reading-method-capi_9bccb28bb47a3268"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulBuf_Copy`](../../docs/core_catalog/bindings/document.lm2#L8907)

  Скопируйте один `UsefulBuf` в другой.

  **Результат:** Заполняется `UsefulBufC` в случае успеха, `NULLUsefulBufC` в случае неудачи.

  Это не удается, если `Src.len` больше, чем `Dest.len.`.

  Обратите внимание, что, как и в случае с `memcpy`(), pointer не проверяются, и это приведет к сбою, а не возврату `NULLUsefulBufC`, если они @c NULL или недействительны.

  Результаты не определены, если `Dest` и `Src` перекрываются.

  **Форма вызова [`UsefulBuf_Copy`](../../docs/core_catalog/bindings/document.lm2#L8907):**

  ```lm2
  document.binary\qcbor\UsefulBuf_Copy(input_Dest input_Src)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:1851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1851) · [LMX adapter: document.lm2:8896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8896)

  Источник: [UsefulBuf.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-526) · [LMX adapter: document.lm2:8896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8896) · [UsefulBuf.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-543) · [LMX adapter: document.lm2:8896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8896)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c8e093749f219639).

  <a id="reading-method-capi_c8e093749f219639"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulBuf_CopyOffset`](../../docs/core_catalog/bindings/document.lm2#L8945)

  Скопируйте один `UsefulBuf` в другой со offset.

  **Результат:** pointer и длина копии или `NULLUsefulBufC`.

  Это не удается и возвращает `NULLUsefulBufC`, если размер `offset` превышает размер `Dest.`.

  Это не удается и возвращает `NULLUsefulBufC`, если длина `Src` плюс `uOffset` больше длины `Dest.`.

  Результаты не определены, если `Dest` и `Src` перекрываются.

  Предполагается, что в `Dest` есть действительные данные до @c uOffset. Возвращенный `UsefulBufC` начинается с начала @c Dest и переходит к `Src.len` @c + `uOffset.`.

  **Форма вызова [`UsefulBuf_CopyOffset`](../../docs/core_catalog/bindings/document.lm2#L8945):**

  ```lm2
  document.binary\qcbor\UsefulBuf_CopyOffset(input_Dest input_uOffset input_Src)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function — см. UsefulBuf.h.

  </details>

  **Реализация C:** [UsefulBuf.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-76)

  Источник: [UsefulBuf.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-73) · [UsefulBuf.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-502) · [LMX adapter: document.lm2:8930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8930)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3352a2a4d7e95321).

  <a id="reading-method-capi_3352a2a4d7e95321"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulBuf_CopyPtr`](../../docs/core_catalog/bindings/document.lm2#L8925)

  Скопируйте pointer в `UsefulBuf`.

  **Результат:** Заполняется `UsefulBufC` в случае успеха, `NULLUsefulBufC` в случае неудачи.

  Это не удается и возвращает `NULLUsefulBufC`, если `uLen` больше, чем `pDest`->len.

  Обратите внимание, что, как и в случае с `memcpy`(), pointer не проверяются, и это приведет к сбою, а не возврату 1, если они `NULL` или недействительны.

  **Форма вызова [`UsefulBuf_CopyPtr`](../../docs/core_catalog/bindings/document.lm2#L8925):**

  ```lm2
  document.binary\qcbor\UsefulBuf_CopyPtr(input_Dest input_ptr input_uLen)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:1869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1869) · [LMX adapter: document.lm2:8912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8912)

  Источник: [UsefulBuf.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-558) · [LMX adapter: document.lm2:8912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8912) · [UsefulBuf.h:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-574) · [LMX adapter: document.lm2:8912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8912)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_1f9d7b8469ffcbd8).

  <a id="reading-method-capi_1f9d7b8469ffcbd8"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulBuf_FindBytes`](../../docs/core_catalog/bindings/document.lm2#L8698)

  Найдите один `UsefulBufC` в другом.

  **Результат:** Позиция найденных byte или `SIZE_MAX`, если не найден.

  **Форма вызова [`UsefulBuf_FindBytes`](../../docs/core_catalog/bindings/document.lm2#L8698):**

  ```lm2
  document.binary\qcbor\UsefulBuf_FindBytes(input_BytesToSearch input_BytesToFind)
  ```

  <a id="worked-capi_23e430ef57d7f276"></a>
  **Пример на LMX · `UsefulBuf_FindBytes`**

  Сверим ответ `UsefulBuf_FindBytes` с контрольным значением `expected` того же типа.

  ```lm2
  observed :size_t document.binary\qcbor\UsefulBuf_FindBytes(BytesToSearch BytesToFind)
  matches :int (observed = expected)
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function — см. UsefulBuf.h.

  </details>

  **Реализация C:** [UsefulBuf.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-137)

  Источник: [UsefulBuf.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-134) · [UsefulBuf.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-650) · [LMX adapter: document.lm2:8690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8690)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_23e430ef57d7f276).

  <a id="reading-method-capi_23e430ef57d7f276"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulBuf_FromSZ`](../../docs/core_catalog/bindings/document.lm2#L8814)

  Преобразуйте string, завершающуюся NULL, в `UsefulBufC`.

  **Результат:** Структура `UsefulBufC`.

  **Форма вызова [`UsefulBuf_FromSZ`](../../docs/core_catalog/bindings/document.lm2#L8814):**

  ```lm2
  document.binary\qcbor\UsefulBuf_FromSZ(input_szString)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  UsefulBufC.ptr указывает на string, поэтому необходимо сохранить ее lifetime.

  Завершающий символ \0 (NULL)  не включается в длину.

  </details>

  **Реализация в заголовке:** [UsefulBuf.h:1842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1842) · [LMX adapter: document.lm2:8807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8807)

  Источник: [UsefulBuf.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-487) · [LMX adapter: document.lm2:8807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8807) · [UsefulBuf.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-499) · [LMX adapter: document.lm2:8807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8807)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b643648dbec04c9d).

  <a id="reading-method-capi_b643648dbec04c9d"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulBuf_Head`](../../docs/core_catalog/bindings/document.lm2#L8868)

  Возвращает усечение `UsefulBufC`.

  **Результат:** `UsefulBufC`, который является главой UB.

  **Форма вызова [`UsefulBuf_Head`](../../docs/core_catalog/bindings/document.lm2#L8868):**

  ```lm2
  document.binary\qcbor\UsefulBuf_Head(input_UB input_uAmount)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:1878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1878) · [LMX adapter: document.lm2:8859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8859)

  Источник: [UsefulBuf.h:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-579) · [LMX adapter: document.lm2:8859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8859) · [UsefulBuf.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-587) · [LMX adapter: document.lm2:8859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8859)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_92847b32252a79db).

  <a id="reading-method-capi_92847b32252a79db"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulBuf_OffsetToPointer`](../../docs/core_catalog/bindings/document.lm2#L8891)

  Преобразуйте offset в pointer с проверкой границ.

  **Результат:** `NULL`, если `uOffset` выходит за пределы диапазона, в противном случае pointer на buffer.

  **Форма вызова [`UsefulBuf_OffsetToPointer`](../../docs/core_catalog/bindings/document.lm2#L8891):**

  ```lm2
  document.binary\qcbor\UsefulBuf_OffsetToPointer(input_UB input_uOffset)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:1933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1933) · [LMX adapter: document.lm2:8882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8882)

  Источник: [UsefulBuf.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-672) · [LMX adapter: document.lm2:8882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8882) · [UsefulBuf.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-680) · [LMX adapter: document.lm2:8882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8882)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_76db48a509829d46).

  <a id="reading-method-capi_76db48a509829d46"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulBuf_PointerToOffset`](../../docs/core_catalog/bindings/document.lm2#L8854)

  Преобразуйте pointer в offset с проверкой границ.

  **Результат:** SIZE_MAX, если `p` выходит за пределы диапазона, в противном случае offset byte.

  **Форма вызова [`UsefulBuf_PointerToOffset`](../../docs/core_catalog/bindings/document.lm2#L8854):**

  ```lm2
  document.binary\qcbor\UsefulBuf_PointerToOffset(input_UB input_p)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:1910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1910) · [LMX adapter: document.lm2:8845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8845)

  Источник: [UsefulBuf.h:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-661) · [LMX adapter: document.lm2:8845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8845) · [UsefulBuf.h:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-669) · [LMX adapter: document.lm2:8845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8845)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_725fdb1a84fd8a09).

  <a id="reading-method-capi_725fdb1a84fd8a09"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulBuf_Set`](../../docs/core_catalog/bindings/document.lm2#L8959)

  Установите для всех byte в `UsefulBuf` значение, например 0.

  **Форма вызова [`UsefulBuf_Set`](../../docs/core_catalog/bindings/document.lm2#L8959):**

  ```lm2
  document.binary\qcbor\UsefulBuf_Set(input_pDest input_value)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:1857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1857) · [LMX adapter: document.lm2:8950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8950)

  Источник: [UsefulBuf.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-546) · [LMX adapter: document.lm2:8950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8950) · [UsefulBuf.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-555) · [LMX adapter: document.lm2:8950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8950)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_4e760c14a9b7c179).

  <a id="reading-method-capi_4e760c14a9b7c179"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulBuf_Tail`](../../docs/core_catalog/bindings/document.lm2#L8878)

  Возвращает byte с конца `UsefulBufC`.

  **Результат:** `UsefulBufC`, который является хвостом `UB` или `NULLUsefulBufC`, если `uAmount` больше, чем длина `UsefulBufC`.

  Если `UB.ptr` — это `NULL`, но `UB.len` не равен нулю, то результатом будет `UsefulBufC` с `NULL` `ptr`  и `len` с длиной хвоста.

  **Форма вызова [`UsefulBuf_Tail`](../../docs/core_catalog/bindings/document.lm2#L8878):**

  ```lm2
  document.binary\qcbor\UsefulBuf_Tail(input_UB input_uAmount)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:1892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1892) · [LMX adapter: document.lm2:8859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8859)

  Источник: [UsefulBuf.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-590) · [LMX adapter: document.lm2:8859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8859) · [UsefulBuf.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-603) · [LMX adapter: document.lm2:8859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8859)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_bd2e1d39eaa3fdf9).

  <a id="reading-method-capi_bd2e1d39eaa3fdf9"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulBuf_Unconst`](../../docs/core_catalog/bindings/document.lm2#L8790)

  Преобразуйте константный `UsefulBufC` в неконстантный `UsefulBuf`.

  **Результат:** Неконстантная структура `UsefulBuf`.

  Использование этого не является необходимым для предполагаемого режима использования @ref UsefulBufC и `UsefulBuf`.  В этом режиме `UsefulBuf` создается для описания buffer, в который не было помещено никаких данных. Затем в него помещаются данные.  Затем создается `UsefulBufC` для описания части с данными в ней. Это происходит от неконстантного к константному, поэтому эта function не нужна.

  Если предупреждение -Wcast-qual включено, эту function можно использовать, чтобы избежать этого предупреждения.

  **Форма вызова [`UsefulBuf_Unconst`](../../docs/core_catalog/bindings/document.lm2#L8790):**

  ```lm2
  document.binary\qcbor\UsefulBuf_Unconst(input_UBC)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:1827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1827) · [LMX adapter: document.lm2:8773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8773)

  Источник: [UsefulBuf.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-415) · [LMX adapter: document.lm2:8773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8773) · [UsefulBuf.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-432) · [LMX adapter: document.lm2:8773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8773)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_69cbcf69bbae1829).

  <a id="reading-method-capi_69cbcf69bbae1829"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulOutBuf_CopyOut`](../../docs/core_catalog/bindings/document.lm2#L13536)

  Копирует действительные данные в предоставленный buffer.

  **Результат:** pointer и длина скопированных данных или `NULLUsefulBufC`, если они не помещаются в buffer `Dest` или было введено состояние ошибки.

  Это то же самое, что и UsefulOutBuf_OutUBuf(), за исключением того, что данные копируются в `Dest.`.

  **Форма вызова [`UsefulOutBuf_CopyOut`](../../docs/core_catalog/bindings/document.lm2#L13536):**

  ```lm2
  document.binary\qcbor\UsefulOutBuf_CopyOut(input_pUOutBuf input_Dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function — см. UsefulBuf.h.

  Скопируйте данные, накопленные в output buffer.

  </details>

  **Реализация C:** [UsefulBuf.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-407)

  Источник: [UsefulBuf.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-402) · [UsefulBuf.h:1379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1379) · [LMX adapter: document.lm2:13526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13526)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_d9d6ac398d215cb9).

  <a id="reading-method-capi_d9d6ac398d215cb9"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

### Память и вспомогательные буферы

| Аргументы | Назначение и использование |
| --- | --- |
| `pUInBuf`, `pUOutBuf` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `uLen`, `UB`, `Storage` | Диапазон UsefulBuf содержит адрес и длину. Dest — назначение копирования, Src — источник; UB1/UB2 сравнивают как байтовые диапазоны. |
| `uOffset`, `uStart`, `uPos`, `uNewLen`, `used_size`, `new_size`, `old_ptr` | Смещение, длина среза или новая длина буфера в байтах. Realloc-варианты получают старую область, занятый объём и требуемую ёмкость. |
| `s1`, `s2` | Искомый/просматриваемый диапазон, строка либо скаляр для преобразования между числом и его битовым представлением. |
| `track`, `n`, `type`, `read`, `count`, `cancel` | Track хранит незавершённые контейнеры MessagePack; type/count описывают ожидаемое содержимое, cancel выбирает отмену при завершении. |

- [`document.binary\UsefulInputBuf_BytesAvailable`](../../docs/core_catalog/bindings/document.lm2#L13449)

  Проверьте, есть ли неизрасходованные byte.

  **Результат:** 1, если после курсора доступны byte `uLen`, и 0, если нет.

  **Форма вызова [`UsefulInputBuf_BytesAvailable`](../../docs/core_catalog/bindings/document.lm2#L13449):**

  ```lm2
  document.binary\qcbor\UsefulInputBuf_BytesAvailable(input_pUInBuf input_uLen)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2345) · [LMX adapter: document.lm2:13440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13440)

  Источник: [UsefulBuf.h:1527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1527) · [LMX adapter: document.lm2:13440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13440) · [UsefulBuf.h:1535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1535) · [LMX adapter: document.lm2:13440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13440)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_8aa3c2ed845bd439).

  <a id="reading-method-capi_8aa3c2ed845bd439"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulInputBuf_BytesUnconsumed`](../../docs/core_catalog/bindings/document.lm2#L14258)

  Возвращает количество byte от курсора до конца buffer (неизрасходованные byte).

  **Результат:** Количество неизрасходованных byte или 0 в случае ошибки.

  Возвращает 0, если курсор недействителен или поврежден

  **Форма вызова [`UsefulInputBuf_BytesUnconsumed`](../../docs/core_catalog/bindings/document.lm2#L14258):**

  ```lm2
  document.binary\qcbor\UsefulInputBuf_BytesUnconsumed(input_pUInBuf)
  ```

  <a id="worked-capi_1ff3f3cbafe681ee"></a>
  **Пример на LMX · `UsefulInputBuf_BytesUnconsumed`**

  Сравним результат `UsefulInputBuf_BytesUnconsumed` с порогом 16, включая саму границу.

  ```lm2
  measured :size_t document.binary\qcbor\UsefulInputBuf_BytesUnconsumed(pUInBuf)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обнаружена structure UsefulInputBuf.

  </details>

  **Реализация в заголовке:** [UsefulBuf.h:2319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2319) · [LMX adapter: document.lm2:14251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14251)

  Источник: [UsefulBuf.h:1513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1513) · [LMX adapter: document.lm2:14251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14251) · [UsefulBuf.h:1524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1524) · [LMX adapter: document.lm2:14251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14251)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_1ff3f3cbafe681ee).

  <a id="reading-method-capi_1ff3f3cbafe681ee"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulInputBuf_Init`](../../docs/core_catalog/bindings/document.lm2#L13421)

  Перед использованием инициализируйте structure `UsefulInputBuf`.

  **Форма вызова [`UsefulInputBuf_Init`](../../docs/core_catalog/bindings/document.lm2#L13421):**

  ```lm2
  document.binary\qcbor\UsefulInputBuf_Init(input_pUInBuf input_UB)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2289) · [LMX adapter: document.lm2:13414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13414)

  Источник: [UsefulBuf.h:1477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1477) · [LMX adapter: document.lm2:13414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13414) · [UsefulBuf.h:1483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1483) · [LMX adapter: document.lm2:13414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13414)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_090b7ece90da8e86).

  <a id="reading-method-capi_090b7ece90da8e86"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulInputBuf_OffsetToPointer`](../../docs/core_catalog/bindings/document.lm2#L13508)

  Преобразуйте offset в pointer с проверкой границ.

  **Результат:** `NULL`, если `uOffset` выходит за пределы диапазона, в противном случае pointer на buffer.

  **Форма вызова [`UsefulInputBuf_OffsetToPointer`](../../docs/core_catalog/bindings/document.lm2#L13508):**

  ```lm2
  document.binary\qcbor\UsefulInputBuf_OffsetToPointer(input_pUInBuf input_uOffset)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2357) · [LMX adapter: document.lm2:13499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13499)

  Источник: [UsefulBuf.h:1549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1549) · [LMX adapter: document.lm2:13499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13499) · [UsefulBuf.h:1557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1557) · [LMX adapter: document.lm2:13499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13499)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_295e955ec2ea11c5).

  <a id="reading-method-capi_295e955ec2ea11c5"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulInputBuf_PointerToOffset`](../../docs/core_catalog/bindings/document.lm2#L13435)

  Преобразуйте pointer в offset с проверкой границ.

  **Результат:** SIZE_MAX, если `p` выходит за пределы диапазона, в противном случае offset byte.

  **Форма вызова [`UsefulInputBuf_PointerToOffset`](../../docs/core_catalog/bindings/document.lm2#L13435):**

  ```lm2
  document.binary\qcbor\UsefulInputBuf_PointerToOffset(input_pUInBuf input_p)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2351) · [LMX adapter: document.lm2:13426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13426)

  Источник: [UsefulBuf.h:1538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1538) · [LMX adapter: document.lm2:13426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13426) · [UsefulBuf.h:1546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1546) · [LMX adapter: document.lm2:13426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13426)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f66f3cde0c13c06d).

  <a id="reading-method-capi_f66f3cde0c13c06d"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulInputBuf_Seek`](../../docs/core_catalog/bindings/document.lm2#L13521)

  Устанавливает текущую позицию во input buffer.

  **Форма вызова [`UsefulInputBuf_Seek`](../../docs/core_catalog/bindings/document.lm2#L13521):**

  ```lm2
  document.binary\qcbor\UsefulInputBuf_Seek(input_pUInBuf input_uPos)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2309) · [LMX adapter: document.lm2:13512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13512)

  Источник: [UsefulBuf.h:1498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1498) · [LMX adapter: document.lm2:13512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13512) · [UsefulBuf.h:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1510) · [LMX adapter: document.lm2:13512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13512)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_7c0917e9544d7865).

  <a id="reading-method-capi_7c0917e9544d7865"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulInputBuf_SetBufferLength`](../../docs/core_catalog/bindings/document.lm2#L13465)

  Изменяет длину input buffer (используйте с осторожностью).

  **Форма вызова [`UsefulInputBuf_SetBufferLength`](../../docs/core_catalog/bindings/document.lm2#L13465):**

  ```lm2
  document.binary\qcbor\UsefulInputBuf_SetBufferLength(input_pUInBuf input_uNewLen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  UsefulInputBuf method, который может нарушить безопасность анализа input buffer.

  </details>

  **Реализация в заголовке:** [UsefulBuf.h:2550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2550) · [LMX adapter: document.lm2:13453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13453)

  Источник: [UsefulBuf.h:1742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1742) · [LMX adapter: document.lm2:13453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13453) · [UsefulBuf.h:1764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1764) · [LMX adapter: document.lm2:13453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13453)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_95c7ba6872b8f74d).

  <a id="reading-method-capi_95c7ba6872b8f74d"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulInputBuf_Tell`](../../docs/core_catalog/bindings/document.lm2#L14273)

  Возвращает текущую позицию во input buffer.

  **Результат:** integer положение курсора.

  Позиция, из которой будут возвращены следующие byte.

  **Форма вызова [`UsefulInputBuf_Tell`](../../docs/core_catalog/bindings/document.lm2#L14273):**

  ```lm2
  document.binary\qcbor\UsefulInputBuf_Tell(input_pUInBuf)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2297) · [LMX adapter: document.lm2:14251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14251)

  Источник: [UsefulBuf.h:1486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1486) · [LMX adapter: document.lm2:14251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14251) · [UsefulBuf.h:1495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1495) · [LMX adapter: document.lm2:14251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14251)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_417b88f3c419c22d).

  <a id="reading-method-capi_417b88f3c419c22d"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulOutBuf_Init`](../../docs/core_catalog/bindings/document.lm2#L13550)

  Инициализируйте и предоставьте фактический output buffer.

  **Форма вызова [`UsefulOutBuf_Init`](../../docs/core_catalog/bindings/document.lm2#L13550):**

  ```lm2
  document.binary\qcbor\UsefulOutBuf_Init(input_pUOutBuf input_Storage)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function — см. UsefulBuf.h.

  Рецензенты кода: этот FUNCTION делает POINTER MATH

  </details>

  **Реализация C:** [UsefulBuf.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-162)

  Источник: [UsefulBuf.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-157) · [UsefulBuf.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-879) · [LMX adapter: document.lm2:13540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13540)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_06369861423ea7f4).

  <a id="reading-method-capi_06369861423ea7f4"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulOutBuf_OutUBuf`](../../docs/core_catalog/bindings/document.lm2#L14362)

  Возвращает результирующие действительные данные в UsefulOutBuf.

  **Результат:** Действительные данные в `UsefulOutBuf` или

  **Форма вызова [`UsefulOutBuf_OutUBuf`](../../docs/core_catalog/bindings/document.lm2#L14362):**

  ```lm2
  document.binary\qcbor\UsefulOutBuf_OutUBuf(input_pUOutBuf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NULLUsefulBufC, если при добавлении данных произошла ошибка.

  storage возвращаемых данных является parameter `Storage`, передаваемый в UsefulOutBuf_Init(). См. также UsefulOutBuf_CopyOut().

  Это можно вызывать в любое время и много раз, чтобы получить промежуточные результаты. Он не меняет данные и не сбрасывает текущую позицию, поэтому можно добавить дополнительные данные.

  Открытая function — см. UsefulBuf.h.

  </details>

  **Реализация C:** [UsefulBuf.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-387)

  Источник: [UsefulBuf.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-384) · [UsefulBuf.h:1361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1361) · [LMX adapter: document.lm2:14355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14355)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_810db30a2202313c).

  <a id="reading-method-capi_810db30a2202313c"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulOutBuf_Reset`](../../docs/core_catalog/bindings/document.lm2#L14424)

  Сбросьте `UsefulOutBuf` для повторного использования.

  **Форма вызова [`UsefulOutBuf_Reset`](../../docs/core_catalog/bindings/document.lm2#L14424):**

  ```lm2
  document.binary\qcbor\UsefulOutBuf_Reset(input_pUOutBuf)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:1978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1978) · [LMX adapter: document.lm2:14417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14417)

  Источник: [UsefulBuf.h:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-909) · [LMX adapter: document.lm2:14417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14417) · [UsefulBuf.h:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-922) · [LMX adapter: document.lm2:14417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14417)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_cd1f87281ac2aeb8).

  <a id="reading-method-capi_cd1f87281ac2aeb8"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulOutBuf_RetrieveOutputStorage`](../../docs/core_catalog/bindings/document.lm2#L14351)

  Получите buffer хранения, переданный в UsefulOutBuf_Init().

  **Результат:** buffer хранения вывода передается в UsefulOutBuf_Init().

  Это не дает никакой информации о том, сколько было закодировано или о состоянии ошибки. Он просто возвращает точный `UsefulOutBuf`, указанный в UsefulOutBuf_Init().

  **Форма вызова [`UsefulOutBuf_RetrieveOutputStorage`](../../docs/core_catalog/bindings/document.lm2#L14351):**

  ```lm2
  document.binary\qcbor\UsefulOutBuf_RetrieveOutputStorage(input_pUOutBuf)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2281) · [LMX adapter: document.lm2:14330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14330)

  Источник: [UsefulBuf.h:1411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1411) · [LMX adapter: document.lm2:14330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14330) · [UsefulBuf.h:1422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1422) · [LMX adapter: document.lm2:14330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14330)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_7a331a9f0c70b06c).

  <a id="reading-method-capi_7a331a9f0c70b06c"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulOutBuf_RoomLeft`](../../docs/core_catalog/bindings/document.lm2#L14413)

  Возвращает количество неиспользованных byte, использованных в output buffer.

  **Результат:** Количество неиспользуемых byte или ноль.

  Из-за стратегии обработки ошибок и проверок в UsefulOutBuf_InsertUsefulBuf() обычно в этом нет необходимости.

  **Форма вызова [`UsefulOutBuf_RoomLeft`](../../docs/core_catalog/bindings/document.lm2#L14413):**

  ```lm2
  document.binary\qcbor\UsefulOutBuf_RoomLeft(input_pUOutBuf)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2248) · [LMX adapter: document.lm2:14396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14396)

  Источник: [UsefulBuf.h:1272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1272) · [LMX adapter: document.lm2:14396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14396) · [UsefulBuf.h:1283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1283) · [LMX adapter: document.lm2:14396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14396)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_6c47d7af4008f724).

  <a id="reading-method-capi_6c47d7af4008f724"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulOutBuf_SubString`](../../docs/core_catalog/bindings/document.lm2#L13619)

  Возвращает подстроку выходных данных.

  **Форма вызова [`UsefulOutBuf_SubString`](../../docs/core_catalog/bindings/document.lm2#L13619):**

  ```lm2
  document.binary\qcbor\UsefulOutBuf_SubString(input_pUOutBuf input_uStart input_uLen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function — см. UsefulBuf.h.

  Рецензенты кода: этот FUNCTION делает POINTER MATH

  </details>

  **Реализация C:** [UsefulBuf.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-422)

  Источник: [UsefulBuf.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-417) · [UsefulBuf.h:1395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1395) · [LMX adapter: document.lm2:13608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13608)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_51f10a6b22e2793d).

  <a id="reading-method-capi_51f10a6b22e2793d"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\UsefulOutBuf_WillItFit`](../../docs/core_catalog/bindings/document.lm2#L13736)

  Возвращает 1, если некоторое количество byte помещается в `UsefulOutBuf`.

  **Результат:** 1, если byte `uLen` подходят, 0 — если нет.

  Из-за стратегии обработки ошибок и проверок в UsefulOutBuf_InsertUsefulBuf() обычно в этом нет необходимости.

  **Форма вызова [`UsefulOutBuf_WillItFit`](../../docs/core_catalog/bindings/document.lm2#L13736):**

  ```lm2
  document.binary\qcbor\UsefulOutBuf_WillItFit(input_pUOutBuf input_uLen)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2254) · [LMX adapter: document.lm2:13726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13726)

  Источник: [UsefulBuf.h:1286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1286) · [LMX adapter: document.lm2:13726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13726) · [UsefulBuf.h:1298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1298) · [LMX adapter: document.lm2:13726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13726)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_03a3139762255a69).

  <a id="reading-method-capi_03a3139762255a69"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\mpack_memcmp`](../../docs/core_catalog/bindings/document.lm2#L3056)

  Если у нас нет этих function stdlib, нам нужно определить их самостоятельно. В любом случае мы даем им имена в нижнем регистре, чтобы сделать код немного удобнее.

  **Форма вызова [`mpack_memcmp`](../../docs/core_catalog/bindings/document.lm2#L3056):**

  ```lm2
  document.binary\mpack\mpack_memcmp(input_s1 input_s2 input_n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Нижеприведенное адаптировано из викибука C:
  https://en.wikibooks.org/wiki/C_Programming/Strings

  </details>

  **Реализация C:** [mpack-platform.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-143)

  Источник: [mpack-platform.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-139) · [mpack-platform.h:1744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=ru#line-1744) · [LMX adapter: document.lm2:3046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3046)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_7f3c487420302135).

  <a id="reading-method-capi_7f3c487420302135"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\mpack_memcpy`](../../docs/core_catalog/bindings/document.lm2#L5707)

  **Форма вызова [`mpack_memcpy`](../../docs/core_catalog/bindings/document.lm2#L5707):**

  ```lm2
  document.binary\mpack\mpack_memcpy(input_s1 input_s2 input_n)
  ```

  **Реализация C:** [mpack-platform.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-157)

  Источник: [mpack-platform.h:1756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=ru#line-1756) · [LMX adapter: document.lm2:5698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5698)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_c28efe8fadb386c2).

  <a id="reading-method-capi_c28efe8fadb386c2"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\mpack_memmove`](../../docs/core_catalog/bindings/document.lm2#L3501)

  **Форма вызова [`mpack_memmove`](../../docs/core_catalog/bindings/document.lm2#L3501):**

  ```lm2
  document.binary\mpack\mpack_memmove(input_s1 input_s2 input_n)
  ```

  **Реализация C:** [mpack-platform.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-167)

  Источник: [mpack-platform.h:1762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=ru#line-1762) · [LMX adapter: document.lm2:3492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3492)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_2fcbb0bef9570f2f).

  <a id="reading-method-capi_2fcbb0bef9570f2f"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\mpack_memset`](../../docs/core_catalog/bindings/document.lm2#L3515)

  **Форма вызова [`mpack_memset`](../../docs/core_catalog/bindings/document.lm2#L3515):**

  ```lm2
  document.binary\mpack\mpack_memset(input_s input_c input_n)
  ```

  **Реализация C:** [mpack-platform.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-183)

  Источник: [mpack-platform.h:1768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=ru#line-1768) · [LMX adapter: document.lm2:3506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3506)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_be280d428c24c804).

  <a id="reading-method-capi_be280d428c24c804"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\mpack_realloc`](../../docs/core_catalog/bindings/document.lm2#L3528)

  **Форма вызова [`mpack_realloc`](../../docs/core_catalog/bindings/document.lm2#L3528):**

  ```lm2
  document.binary\mpack\mpack_realloc(input_old_ptr input_used_size input_new_size)
  ```

  **Реализация C:** [mpack-platform.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-204)

  **Реализация в заголовке:** [mpack-platform.h:1817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=ru#line-1817) · [LMX adapter: document.lm2:3520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3520)

  Источник: [mpack-platform.h:1822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=ru#line-1822) · [LMX adapter: document.lm2:3520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3520)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_64891af5a8ecc44f).

  <a id="reading-method-capi_64891af5a8ecc44f"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\mpack_strlen`](../../docs/core_catalog/bindings/document.lm2#L2883)

  **Форма вызова [`mpack_strlen`](../../docs/core_catalog/bindings/document.lm2#L2883):**

  ```lm2
  document.binary\mpack\mpack_strlen(input_s)
  ```

  **Реализация C:** [mpack-platform.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-193)

  Источник: [mpack-platform.h:1774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=ru#line-1774) · [LMX adapter: document.lm2:2878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2878)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_7c2f294203b31359).

  <a id="reading-method-capi_7c2f294203b31359"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\mpack_track_bytes`](../../docs/core_catalog/bindings/document.lm2#L4904)

  **Форма вызова [`mpack_track_bytes`](../../docs/core_catalog/bindings/document.lm2#L4904):**

  ```lm2
  document.binary\mpack\mpack_track_bytes(input_track input_read input_count)
  ```

  **Реализация C:** [mpack-common.c:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-528)

  Источник: [mpack-common.h:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1146) · [LMX adapter: document.lm2:4895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4895)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_d0cb2a3da6325197).

  <a id="reading-method-capi_d0cb2a3da6325197"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\mpack_track_check_empty`](../../docs/core_catalog/bindings/document.lm2#L6577)

  **Форма вызова [`mpack_track_check_empty`](../../docs/core_catalog/bindings/document.lm2#L6577):**

  ```lm2
  document.binary\mpack\mpack_track_check_empty(input_track)
  ```

  **Реализация C:** [mpack-common.c:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-581)

  Источник: [mpack-common.h:1148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1148) · [LMX adapter: document.lm2:6572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6572)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_ef1a84815bd8789d).

  <a id="reading-method-capi_ef1a84815bd8789d"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\mpack_track_destroy`](../../docs/core_catalog/bindings/document.lm2#L4873)

  **Форма вызова [`mpack_track_destroy`](../../docs/core_catalog/bindings/document.lm2#L4873):**

  ```lm2
  document.binary\mpack\mpack_track_destroy(input_track input_cancel)
  ```

  **Реализация C:** [mpack-common.c:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-589)

  Источник: [mpack-common.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1149) · [LMX adapter: document.lm2:4865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4865)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_b59c1ad5c7ee956e).

  <a id="reading-method-capi_b59c1ad5c7ee956e"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\mpack_track_element`](../../docs/core_catalog/bindings/document.lm2#L4884)

  **Форма вызова [`mpack_track_element`](../../docs/core_catalog/bindings/document.lm2#L4884):**

  ```lm2
  document.binary\mpack\mpack_track_element(input_track input_read)
  ```

  **Реализация C:** [mpack-common.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-508)

  Источник: [mpack-common.h:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1144) · [LMX adapter: document.lm2:4877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4877)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_6cbd3aa6c8fd97ca).

  <a id="reading-method-capi_6cbd3aa6c8fd97ca"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\mpack_track_grow`](../../docs/core_catalog/bindings/document.lm2#L6582)

  **Форма вызова [`mpack_track_grow`](../../docs/core_catalog/bindings/document.lm2#L6582):**

  ```lm2
  document.binary\mpack\mpack_track_grow(input_track)
  ```

  **Реализация C:** [mpack-common.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-376)

  Источник: [mpack-common.h:1139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1139) · [LMX adapter: document.lm2:6572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6572)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_366c92f569ac4c7e).

  <a id="reading-method-capi_366c92f569ac4c7e"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\mpack_track_init`](../../docs/core_catalog/bindings/document.lm2#L6589)

  кажется разумным числом. мы растем за счет удвоения, и его длина должна быть равна максимальной глубине сообщения.

  **Форма вызова [`mpack_track_init`](../../docs/core_catalog/bindings/document.lm2#L6589):**

  ```lm2
  document.binary\mpack\mpack_track_init(input_track)
  ```

  **Реализация C:** [mpack-common.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-367)

  Источник: [mpack-common.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-362) · [mpack-common.h:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1138) · [LMX adapter: document.lm2:6572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6572)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_08a69a416692ac63).

  <a id="reading-method-capi_08a69a416692ac63"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\mpack_track_pop`](../../docs/core_catalog/bindings/document.lm2#L4833)

  **Форма вызова [`mpack_track_pop`](../../docs/core_catalog/bindings/document.lm2#L4833):**

  ```lm2
  document.binary\mpack\mpack_track_pop(input_track input_type)
  ```

  **Реализация C:** [mpack-common.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-475)

  Источник: [mpack-common.h:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1142) · [LMX adapter: document.lm2:4826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4826)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_459b045256e82eab).

  <a id="reading-method-capi_459b045256e82eab"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\mpack_track_pop_builder`](../../docs/core_catalog/bindings/document.lm2#L4839)

  **Форма вызова [`mpack_track_pop_builder`](../../docs/core_catalog/bindings/document.lm2#L4839):**

  ```lm2
  document.binary\mpack\mpack_track_pop_builder(input_track input_type)
  ```

  **Реализация C:** [mpack-common.c:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-479)

  Источник: [mpack-common.h:1143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1143) · [LMX adapter: document.lm2:4826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4826)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_6bccdaa52911a72f).

  <a id="reading-method-capi_6bccdaa52911a72f"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\mpack_track_push`](../../docs/core_catalog/bindings/document.lm2#L4860)

  **Форма вызова [`mpack_track_push`](../../docs/core_catalog/bindings/document.lm2#L4860):**

  ```lm2
  document.binary\mpack\mpack_track_push(input_track input_type input_count)
  ```

  **Реализация C:** [mpack-common.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-392)

  Источник: [mpack-common.h:1140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1140) · [LMX adapter: document.lm2:4851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4851)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_d6ad49a0c43b82f4).

  <a id="reading-method-capi_d6ad49a0c43b82f4"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\mpack_track_push_builder`](../../docs/core_catalog/bindings/document.lm2#L4846)

  TODO дедупликация этого

  **Форма вызова [`mpack_track_push_builder`](../../docs/core_catalog/bindings/document.lm2#L4846):**

  ```lm2
  document.binary\mpack\mpack_track_push_builder(input_track input_type)
  ```

  **Реализация C:** [mpack-common.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-413)

  Источник: [mpack-common.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-412) · [mpack-common.h:1141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1141) · [LMX adapter: document.lm2:4826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4826)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_d5d14000b42250bf).

  <a id="reading-method-capi_d5d14000b42250bf"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\mpack_track_str_bytes_all`](../../docs/core_catalog/bindings/document.lm2#L4911)

  **Форма вызова [`mpack_track_str_bytes_all`](../../docs/core_catalog/bindings/document.lm2#L4911):**

  ```lm2
  document.binary\mpack\mpack_track_str_bytes_all(input_track input_read input_count)
  ```

  **Реализация C:** [mpack-common.c:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-561)

  Источник: [mpack-common.h:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1147) · [LMX adapter: document.lm2:4895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4895)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_dae94e1509d9dc7f).

  <a id="reading-method-capi_dae94e1509d9dc7f"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)
