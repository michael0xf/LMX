# Буферы и задержки

Буферы и задержки — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

Кольцевой буфер разделяет запись и чтение потока. Скользящее окно сохраняет последние отсчёты, а линия задержки возвращает их с заданным смещением. Размер объекта определяет доступную историю.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L4768) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-buffers"></a>
## Буферы и задержки


<a id="family-dsp-cbuffer"></a>
### Кольцевые буферы

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_max_size`, `_max_read` | Вместимость кольца и максимальная длина непрерывного участка чтения в элементах. |
| `_v`, `_n` | Данные и число элементов: write копирует их в кольцо, read возвращает указатель на доступные элементы. |
| `_num_requested`, `_num_read` | Запрошенное число элементов и выходное фактически доступное число. |

- [`audio\dsp\cbuffercf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5658)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`cbuffercf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5658):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_copy(input__q)
  ```

  **Реализация C:** [cbuffer.proto.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-95)

  Источник: [liquid.h:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-913) · [Адаптер LMX: audio.lm2:5652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5652) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [Адаптер LMX: audio.lm2:5652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5652)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2a6e282033f8c7a1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:984 (liquid_dsp: cbuffercf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [Адаптер LMX: audio.lm2:5652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5652)

- [`audio\dsp\cbuffercf_create`](../../docs/core_catalog/bindings/audio.lm2#L33147)

  Создайте object кольцевого buffer определенной максимальной длины хранения.

  **Форма вызова [`cbuffercf_create`](../../docs/core_catalog/bindings/audio.lm2#L33147):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_create(input__max_size)
  ```

  **Реализация C:** [cbuffer.proto.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-59)

  Источник: [liquid.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-901) · [Адаптер LMX: audio.lm2:33141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33141) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [Адаптер LMX: audio.lm2:33141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33141)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8255bf0861e2800a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:984 (liquid_dsp: cbuffercf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [Адаптер LMX: audio.lm2:33141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33141)

- [`audio\dsp\cbuffercf_create_max`](../../docs/core_catalog/bindings/audio.lm2#L33124)

  Создайте object кольцевого buffer определенного максимального размера storage и укажите максимальное количество элементов, которые можно прочитать в любой момент времени.

  **Форма вызова [`cbuffercf_create_max`](../../docs/core_catalog/bindings/audio.lm2#L33124):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_create_max(input__max_size input__max_read)
  ```

  **Реализация C:** [cbuffer.proto.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-71)

  Источник: [liquid.h:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-905) · [Адаптер LMX: audio.lm2:33115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33115) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [Адаптер LMX: audio.lm2:33115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33115)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2b11b1844a8d2030).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:984 (liquid_dsp: cbuffercf_create_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [Адаптер LMX: audio.lm2:33115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33115)

- [`audio\dsp\cbuffercf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5668)

  Уничтожить object cbuffer, освободив всю внутреннюю memory.

  **Форма вызова [`cbuffercf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5668):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_destroy(input__q)
  ```

  **Реализация C:** [cbuffer.proto.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-114)

  Источник: [liquid.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-916) · [Адаптер LMX: audio.lm2:5662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5662) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [Адаптер LMX: audio.lm2:5662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5662)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_628a8035a81beefe).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:984 (liquid_dsp: cbuffercf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [Адаптер LMX: audio.lm2:5662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5662)

- [`audio\dsp\cbuffercf_is_empty`](../../docs/core_catalog/bindings/audio.lm2#L5674)

  flag возврата, указывающий, пуст ли buffer или нет.

  **Форма вызова [`cbuffercf_is_empty`](../../docs/core_catalog/bindings/audio.lm2#L5674):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_is_empty(input__q)
  ```

  **Реализация C:** [cbuffer.proto.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-164)

  Источник: [liquid.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-937) · [Адаптер LMX: audio.lm2:5662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5662) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [Адаптер LMX: audio.lm2:5662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5662)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d0204d5777fb3a45).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:984 (liquid_dsp: cbuffercf_is_empty)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [Адаптер LMX: audio.lm2:5662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5662)

- [`audio\dsp\cbuffercf_is_full`](../../docs/core_catalog/bindings/audio.lm2#L5680)

  flag возврата, указывающий, заполнен buffer или нет.

  **Форма вызова [`cbuffercf_is_full`](../../docs/core_catalog/bindings/audio.lm2#L5680):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_is_full(input__q)
  ```

  **Реализация C:** [cbuffer.proto.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-170)

  Источник: [liquid.h:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-940) · [Адаптер LMX: audio.lm2:5662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5662) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [Адаптер LMX: audio.lm2:5662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5662)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e4e8920738c82012).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:984 (liquid_dsp: cbuffercf_is_full)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [Адаптер LMX: audio.lm2:5662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5662)

- [`audio\dsp\cbuffercf_max_read`](../../docs/core_catalog/bindings/audio.lm2#L5702)

  Получите максимальное количество элементов, которые вы можете прочитать одновременно

  **Форма вызова [`cbuffercf_max_read`](../../docs/core_catalog/bindings/audio.lm2#L5702):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_max_read(input__q)
  ```

  **Реализация C:** [cbuffer.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-152)

  Источник: [liquid.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-931) · [Адаптер LMX: audio.lm2:5696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5696) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [Адаптер LMX: audio.lm2:5696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5696)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1f90305b1aab4716).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:984 (liquid_dsp: cbuffercf_max_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [Адаптер LMX: audio.lm2:5696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5696)

- [`audio\dsp\cbuffercf_max_size`](../../docs/core_catalog/bindings/audio.lm2#L5708)

  Получите максимальное количество элементов, которые может содержать buffer.

  **Форма вызова [`cbuffercf_max_size`](../../docs/core_catalog/bindings/audio.lm2#L5708):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_max_size(input__q)
  ```

  **Реализация C:** [cbuffer.proto.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-145)

  Источник: [liquid.h:928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-928) · [Адаптер LMX: audio.lm2:5696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5696) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [Адаптер LMX: audio.lm2:5696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5696)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a67cb9047bf79447).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:984 (liquid_dsp: cbuffercf_max_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [Адаптер LMX: audio.lm2:5696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5696)

- [`audio\dsp\cbuffercf_pop`](../../docs/core_catalog/bindings/audio.lm2#L11673)

  Удалите и верните один элемент из buffer, установив значение выходной выборки, на которую указывает _v.

  **Форма вызова [`cbuffercf_pop`](../../docs/core_catalog/bindings/audio.lm2#L11673):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_pop(input__q input__v)
  ```

  **Реализация C:** [cbuffer.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-230)

  Источник: [liquid.h:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-957) · [Адаптер LMX: audio.lm2:11665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11665) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [Адаптер LMX: audio.lm2:11665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11665)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d77e0cd99c35de6e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:984 (liquid_dsp: cbuffercf_pop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [Адаптер LMX: audio.lm2:11665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11665)

- [`audio\dsp\cbuffercf_print`](../../docs/core_catalog/bindings/audio.lm2#L5686)

  Распечатать свойства object cbuffer на стандартный вывод

  **Форма вызова [`cbuffercf_print`](../../docs/core_catalog/bindings/audio.lm2#L5686):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_print(input__q)
  ```

  **Реализация C:** [cbuffer.proto.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-122)

  Источник: [liquid.h:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-919) · [Адаптер LMX: audio.lm2:5662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5662) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [Адаптер LMX: audio.lm2:5662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5662)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_02bbb342ee0afb76).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:984 (liquid_dsp: cbuffercf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [Адаптер LMX: audio.lm2:5662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5662)

- [`audio\dsp\cbuffercf_push`](../../docs/core_catalog/bindings/audio.lm2#L11660)

  Записать один образец в buffer

  **Форма вызова [`cbuffercf_push`](../../docs/core_catalog/bindings/audio.lm2#L11660):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_push(input__q input__v)
  ```

  **Реализация C:** [cbuffer.proto.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-178)

  Источник: [liquid.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-943) · [Адаптер LMX: audio.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11652) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [Адаптер LMX: audio.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11652)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_db2a08d8b75b9abf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:984 (liquid_dsp: cbuffercf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [Адаптер LMX: audio.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11652)

- [`audio\dsp\cbuffercf_read`](../../docs/core_catalog/bindings/audio.lm2#L11719)

  Прочитайте содержимое buffer, вернув pointer на линеаризованный array; обратите внимание, что возвращаемый pointer действителен только до тех пор, пока не будет выполнена другая операция с object кольцевого buffer.

  **Форма вызова [`cbuffercf_read`](../../docs/core_catalog/bindings/audio.lm2#L11719):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_read(input__q input__num_requested input__v input__num_read)
  ```

  **Реализация C:** [cbuffer.proto.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-255)

  Источник: [liquid.h:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-964) · [Адаптер LMX: audio.lm2:11706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11706) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [Адаптер LMX: audio.lm2:11706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11706)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_188dad38f27b212f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:984 (liquid_dsp: cbuffercf_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [Адаптер LMX: audio.lm2:11706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11706)

- [`audio\dsp\cbuffercf_release`](../../docs/core_catalog/bindings/audio.lm2#L11701)

  Освободить _n выборок из buffer

  **Форма вызова [`cbuffercf_release`](../../docs/core_catalog/bindings/audio.lm2#L11701):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_release(input__q input__n)
  ```

  **Реализация C:** [cbuffer.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-279)

  Источник: [liquid.h:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-976) · [Адаптер LMX: audio.lm2:11693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11693) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [Адаптер LMX: audio.lm2:11693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11693)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6eec88032bbb1e13).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:984 (liquid_dsp: cbuffercf_release)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [Адаптер LMX: audio.lm2:11693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11693)

- [`audio\dsp\cbuffercf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5692)

  Очистить внутренний buffer

  **Форма вызова [`cbuffercf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5692):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_reset(input__q)
  ```

  **Реализация C:** [cbuffer.proto.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-130)

  Источник: [liquid.h:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-922) · [Адаптер LMX: audio.lm2:5662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5662) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [Адаптер LMX: audio.lm2:5662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5662)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dcd280480883817f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:984 (liquid_dsp: cbuffercf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [Адаптер LMX: audio.lm2:5662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5662)

- [`audio\dsp\cbuffercf_size`](../../docs/core_catalog/bindings/audio.lm2#L5714)

  Получить количество элементов, находящихся в настоящее время в buffer

  **Форма вызова [`cbuffercf_size`](../../docs/core_catalog/bindings/audio.lm2#L5714):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_size(input__q)
  ```

  **Реализация C:** [cbuffer.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-139)

  Источник: [liquid.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-925) · [Адаптер LMX: audio.lm2:5696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5696) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [Адаптер LMX: audio.lm2:5696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5696)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d3d401664772f1f1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:984 (liquid_dsp: cbuffercf_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [Адаптер LMX: audio.lm2:5696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5696)

- [`audio\dsp\cbuffercf_space_available`](../../docs/core_catalog/bindings/audio.lm2#L5720)

  Получить количество доступных слотов (max_size - размер)

  **Форма вызова [`cbuffercf_space_available`](../../docs/core_catalog/bindings/audio.lm2#L5720):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_space_available(input__q)
  ```

  **Реализация C:** [cbuffer.proto.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-158)

  Источник: [liquid.h:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-934) · [Адаптер LMX: audio.lm2:5696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5696) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [Адаптер LMX: audio.lm2:5696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5696)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_379f59a12c49c07f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:984 (liquid_dsp: cbuffercf_space_available)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [Адаптер LMX: audio.lm2:5696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5696)

- [`audio\dsp\cbuffercf_write`](../../docs/core_catalog/bindings/audio.lm2#L11688)

  Записать блок семплов в buffer

  **Форма вызова [`cbuffercf_write`](../../docs/core_catalog/bindings/audio.lm2#L11688):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_write(input__q input__v input__n)
  ```

  **Реализация C:** [cbuffer.proto.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-201)

  Источник: [liquid.h:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-949) · [Адаптер LMX: audio.lm2:11678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11678) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [Адаптер LMX: audio.lm2:11678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11678)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cedeb821ab3a0f84).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:984 (liquid_dsp: cbuffercf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [Адаптер LMX: audio.lm2:11678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11678)

- [`audio\dsp\cbufferf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5741)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`cbufferf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5741):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_copy(input__q)
  ```

  **Реализация C:** [cbuffer.proto.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-95)

  Источник: [liquid.h:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-913) · [Адаптер LMX: audio.lm2:5735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5735) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [Адаптер LMX: audio.lm2:5735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5735)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_90800434b2b57cd5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:983 (liquid_dsp: cbufferf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [Адаптер LMX: audio.lm2:5735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5735)

- [`audio\dsp\cbufferf_create`](../../docs/core_catalog/bindings/audio.lm2#L33157)

  Создайте object кольцевого buffer определенной максимальной длины хранения.

  **Форма вызова [`cbufferf_create`](../../docs/core_catalog/bindings/audio.lm2#L33157):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_create(input__max_size)
  ```

  **Реализация C:** [cbuffer.proto.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-59)

  Источник: [liquid.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-901) · [Адаптер LMX: audio.lm2:33151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33151) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [Адаптер LMX: audio.lm2:33151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33151)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_da09f298810cda04).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:983 (liquid_dsp: cbufferf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [Адаптер LMX: audio.lm2:33151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33151)

- [`audio\dsp\cbufferf_create_max`](../../docs/core_catalog/bindings/audio.lm2#L33137)

  Создайте object кольцевого buffer определенного максимального размера storage и укажите максимальное количество элементов, которые можно прочитать в любой момент времени.

  **Форма вызова [`cbufferf_create_max`](../../docs/core_catalog/bindings/audio.lm2#L33137):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_create_max(input__max_size input__max_read)
  ```

  **Реализация C:** [cbuffer.proto.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-71)

  Источник: [liquid.h:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-905) · [Адаптер LMX: audio.lm2:33128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33128) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [Адаптер LMX: audio.lm2:33128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33128)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fecbbde441e6261e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:983 (liquid_dsp: cbufferf_create_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [Адаптер LMX: audio.lm2:33128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33128)

- [`audio\dsp\cbufferf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5751)

  Уничтожить object cbuffer, освободив всю внутреннюю memory.

  **Форма вызова [`cbufferf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5751):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_destroy(input__q)
  ```

  **Реализация C:** [cbuffer.proto.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-114)

  Источник: [liquid.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-916) · [Адаптер LMX: audio.lm2:5745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5745) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [Адаптер LMX: audio.lm2:5745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5745)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b3fbbe64a1b778b3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:983 (liquid_dsp: cbufferf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [Адаптер LMX: audio.lm2:5745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5745)

- [`audio\dsp\cbufferf_is_empty`](../../docs/core_catalog/bindings/audio.lm2#L5757)

  flag возврата, указывающий, пуст ли buffer или нет.

  **Форма вызова [`cbufferf_is_empty`](../../docs/core_catalog/bindings/audio.lm2#L5757):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_is_empty(input__q)
  ```

  **Реализация C:** [cbuffer.proto.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-164)

  Источник: [liquid.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-937) · [Адаптер LMX: audio.lm2:5745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5745) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [Адаптер LMX: audio.lm2:5745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5745)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f6298fe374db60c0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:983 (liquid_dsp: cbufferf_is_empty)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [Адаптер LMX: audio.lm2:5745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5745)

- [`audio\dsp\cbufferf_is_full`](../../docs/core_catalog/bindings/audio.lm2#L5763)

  flag возврата, указывающий, заполнен buffer или нет.

  **Форма вызова [`cbufferf_is_full`](../../docs/core_catalog/bindings/audio.lm2#L5763):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_is_full(input__q)
  ```

  **Реализация C:** [cbuffer.proto.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-170)

  Источник: [liquid.h:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-940) · [Адаптер LMX: audio.lm2:5745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5745) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [Адаптер LMX: audio.lm2:5745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5745)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3610c56140dfc24e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:983 (liquid_dsp: cbufferf_is_full)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [Адаптер LMX: audio.lm2:5745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5745)

- [`audio\dsp\cbufferf_max_read`](../../docs/core_catalog/bindings/audio.lm2#L5785)

  Получите максимальное количество элементов, которые вы можете прочитать одновременно

  **Форма вызова [`cbufferf_max_read`](../../docs/core_catalog/bindings/audio.lm2#L5785):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_max_read(input__q)
  ```

  **Реализация C:** [cbuffer.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-152)

  Источник: [liquid.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-931) · [Адаптер LMX: audio.lm2:5779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5779) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [Адаптер LMX: audio.lm2:5779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5779)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_120c67f94a4437c6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:983 (liquid_dsp: cbufferf_max_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [Адаптер LMX: audio.lm2:5779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5779)

- [`audio\dsp\cbufferf_max_size`](../../docs/core_catalog/bindings/audio.lm2#L5791)

  Получите максимальное количество элементов, которые может содержать buffer.

  **Форма вызова [`cbufferf_max_size`](../../docs/core_catalog/bindings/audio.lm2#L5791):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_max_size(input__q)
  ```

  **Реализация C:** [cbuffer.proto.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-145)

  Источник: [liquid.h:928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-928) · [Адаптер LMX: audio.lm2:5779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5779) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [Адаптер LMX: audio.lm2:5779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5779)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ad107cc97fcffc2a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:983 (liquid_dsp: cbufferf_max_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [Адаптер LMX: audio.lm2:5779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5779)

- [`audio\dsp\cbufferf_pop`](../../docs/core_catalog/bindings/audio.lm2#L11745)

  Удалите и верните один элемент из buffer, установив значение выходной выборки, на которую указывает _v.

  **Форма вызова [`cbufferf_pop`](../../docs/core_catalog/bindings/audio.lm2#L11745):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_pop(input__q input__v)
  ```

  **Реализация C:** [cbuffer.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-230)

  Источник: [liquid.h:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-957) · [Адаптер LMX: audio.lm2:11737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11737) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [Адаптер LMX: audio.lm2:11737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11737)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a5299eb97983cc30).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:983 (liquid_dsp: cbufferf_pop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [Адаптер LMX: audio.lm2:11737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11737)

- [`audio\dsp\cbufferf_print`](../../docs/core_catalog/bindings/audio.lm2#L5769)

  Распечатать свойства object cbuffer на стандартный вывод

  **Форма вызова [`cbufferf_print`](../../docs/core_catalog/bindings/audio.lm2#L5769):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_print(input__q)
  ```

  **Реализация C:** [cbuffer.proto.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-122)

  Источник: [liquid.h:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-919) · [Адаптер LMX: audio.lm2:5745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5745) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [Адаптер LMX: audio.lm2:5745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5745)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8516436bc05db3fa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:983 (liquid_dsp: cbufferf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [Адаптер LMX: audio.lm2:5745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5745)

- [`audio\dsp\cbufferf_push`](../../docs/core_catalog/bindings/audio.lm2#L11732)

  Записать один образец в buffer

  **Форма вызова [`cbufferf_push`](../../docs/core_catalog/bindings/audio.lm2#L11732):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_push(input__q input__v)
  ```

  **Реализация C:** [cbuffer.proto.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-178)

  Источник: [liquid.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-943) · [Адаптер LMX: audio.lm2:11724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11724) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [Адаптер LMX: audio.lm2:11724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11724)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a3879c0752d35272).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:983 (liquid_dsp: cbufferf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [Адаптер LMX: audio.lm2:11724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11724)

- [`audio\dsp\cbufferf_read`](../../docs/core_catalog/bindings/audio.lm2#L11791)

  Прочитайте содержимое buffer, вернув pointer на линеаризованный array; обратите внимание, что возвращаемый pointer действителен только до тех пор, пока не будет выполнена другая операция с object кольцевого buffer.

  **Форма вызова [`cbufferf_read`](../../docs/core_catalog/bindings/audio.lm2#L11791):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_read(input__q input__num_requested input__v input__num_read)
  ```

  **Реализация C:** [cbuffer.proto.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-255)

  Источник: [liquid.h:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-964) · [Адаптер LMX: audio.lm2:11778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11778) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [Адаптер LMX: audio.lm2:11778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11778)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_12e696a17d98cc49).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:983 (liquid_dsp: cbufferf_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [Адаптер LMX: audio.lm2:11778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11778)

- [`audio\dsp\cbufferf_release`](../../docs/core_catalog/bindings/audio.lm2#L11773)

  Освободить _n выборок из buffer

  **Форма вызова [`cbufferf_release`](../../docs/core_catalog/bindings/audio.lm2#L11773):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_release(input__q input__n)
  ```

  **Реализация C:** [cbuffer.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-279)

  Источник: [liquid.h:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-976) · [Адаптер LMX: audio.lm2:11765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11765) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [Адаптер LMX: audio.lm2:11765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11765)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a239bbd9c2e33e2a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:983 (liquid_dsp: cbufferf_release)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [Адаптер LMX: audio.lm2:11765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11765)

- [`audio\dsp\cbufferf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5775)

  Очистить внутренний buffer

  **Форма вызова [`cbufferf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5775):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_reset(input__q)
  ```

  **Реализация C:** [cbuffer.proto.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-130)

  Источник: [liquid.h:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-922) · [Адаптер LMX: audio.lm2:5745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5745) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [Адаптер LMX: audio.lm2:5745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5745)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6ddd878fd940f3cb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:983 (liquid_dsp: cbufferf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [Адаптер LMX: audio.lm2:5745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5745)

- [`audio\dsp\cbufferf_size`](../../docs/core_catalog/bindings/audio.lm2#L5797)

  Получить количество элементов, находящихся в настоящее время в buffer

  **Форма вызова [`cbufferf_size`](../../docs/core_catalog/bindings/audio.lm2#L5797):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_size(input__q)
  ```

  <a id="worked-capi_a17d209e9a48d225"></a>
  **Пример на LMX · `cbufferf_size`**

  Сравним результат `cbufferf_size` с порогом 16, включая саму границу.

  ```lm2
  uint: measured := audio\dsp\liquid_dsp\cbufferf_size(_q)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [cbuffer.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-139)

  Источник: [liquid.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-925) · [Адаптер LMX: audio.lm2:5779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5779) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [Адаптер LMX: audio.lm2:5779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5779)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a17d209e9a48d225).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:983 (liquid_dsp: cbufferf_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [Адаптер LMX: audio.lm2:5779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5779)

- [`audio\dsp\cbufferf_space_available`](../../docs/core_catalog/bindings/audio.lm2#L5803)

  Получить количество доступных слотов (max_size - размер)

  **Форма вызова [`cbufferf_space_available`](../../docs/core_catalog/bindings/audio.lm2#L5803):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_space_available(input__q)
  ```

  **Реализация C:** [cbuffer.proto.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-158)

  Источник: [liquid.h:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-934) · [Адаптер LMX: audio.lm2:5779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5779) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [Адаптер LMX: audio.lm2:5779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5779)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ff4bda4d279bdfd9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:983 (liquid_dsp: cbufferf_space_available)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [Адаптер LMX: audio.lm2:5779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5779)

- [`audio\dsp\cbufferf_write`](../../docs/core_catalog/bindings/audio.lm2#L11760)

  Записать блок семплов в buffer

  **Форма вызова [`cbufferf_write`](../../docs/core_catalog/bindings/audio.lm2#L11760):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_write(input__q input__v input__n)
  ```

  **Реализация C:** [cbuffer.proto.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-201)

  Источник: [liquid.h:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-949) · [Адаптер LMX: audio.lm2:11750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11750) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [Адаптер LMX: audio.lm2:11750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11750)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7ced643a251dc0cb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:983 (liquid_dsp: cbufferf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [Адаптер LMX: audio.lm2:11750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11750)

<a id="family-dsp-fdelay"></a>
### Дробная задержка

| Аргументы | Назначение и использование |
| --- | --- |
| `_q`, `_q_orig` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y`, `_n` | Входные `_x` и выходные `_y` отсчёты; блочные формы обрабатывают `_n` элементов. |
| `_nmax`, `_delay`, `_delta` | Максимальная задержка, установленная задержка и её изменение в отсчётах. |
| `_m`, `_npfb` | Полудлина фильтра и число фаз, используемых для дробной задержки. |

- [`audio\dsp\fdelay_crcf_adjust_delay`](../../docs/core_catalog/bindings/audio.lm2#L13129)

  Отрегулируйте абсолютную задержку object (количество выборок) с помощью _delta, игнорируя номинальную задержку фильтра.

  **Форма вызова [`fdelay_crcf_adjust_delay`](../../docs/core_catalog/bindings/audio.lm2#L13129):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_adjust_delay(input__q input__delta)
  ```

  **Реализация C:** [fdelay.proto.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-172)

  Источник: [liquid.h:3526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3526) · [Адаптер LMX: audio.lm2:13120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13120) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [Адаптер LMX: audio.lm2:13120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13120)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5ac5b598a81cbfed).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3576 (liquid_dsp: fdelay_crcf_adjust_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [Адаптер LMX: audio.lm2:13120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13120)

- [`audio\dsp\fdelay_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6944)

  Скопируйте object задержки, включая все внутренние object и состояние.

  **Форма вызова [`fdelay_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6944):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_copy(input__q_orig)
  ```

  **Реализация C:** [fdelay.proto.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-86)

  Источник: [liquid.h:3505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3505) · [Адаптер LMX: audio.lm2:6937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6937) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [Адаптер LMX: audio.lm2:6937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6937)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fab8391c2151bc4d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3576 (liquid_dsp: fdelay_crcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [Адаптер LMX: audio.lm2:6937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6937)

- [`audio\dsp\fdelay_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L33388)

  Создайте object задержки с максимальным offset и спецификацией фильтра.

  **Форма вызова [`fdelay_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L33388):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_create(input__nmax input__m input__npfb)
  ```

  **Реализация C:** [fdelay.proto.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-47)

  Источник: [liquid.h:3492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3492) · [Адаптер LMX: audio.lm2:33378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33378) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [Адаптер LMX: audio.lm2:33378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33378)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f51c24385c68574b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3576 (liquid_dsp: fdelay_crcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [Адаптер LMX: audio.lm2:33378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33378)

- [`audio\dsp\fdelay_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L33412)

  Создайте object задержки с максимальным offset и parameter фильтра по умолчанию (_m = 8, _npfb = 64)

  **Форма вызова [`fdelay_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L33412):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_create_default(input__nmax)
  ```

  **Реализация C:** [fdelay.proto.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-80)

  Источник: [liquid.h:3500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3500) · [Адаптер LMX: audio.lm2:33406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33406) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [Адаптер LMX: audio.lm2:33406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33406)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c8a6acf20e95ca0f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3576 (liquid_dsp: fdelay_crcf_create_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [Адаптер LMX: audio.lm2:33406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33406)

- [`audio\dsp\fdelay_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6966)

  Уничтожить object задержки и освободить всю внутреннюю memory.

  **Форма вызова [`fdelay_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6966):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_destroy(input__q)
  ```

  **Реализация C:** [fdelay.proto.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-103)

  Источник: [liquid.h:3508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3508) · [Адаптер LMX: audio.lm2:6959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6959) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [Адаптер LMX: audio.lm2:6959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6959)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f102d26f05bf7e5e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3576 (liquid_dsp: fdelay_crcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [Адаптер LMX: audio.lm2:6959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6959)

- [`audio\dsp\fdelay_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13155)

  Выполнить векторное скалярное произведение внутреннего buffer и коэффициентов фильтра.

  **Форма вызова [`fdelay_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13155):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_execute(input__q input__y)
  ```

  **Реализация C:** [fdelay.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-230)

  Источник: [liquid.h:3553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3553) · [Адаптер LMX: audio.lm2:13147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13147) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [Адаптер LMX: audio.lm2:13147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13147)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_486487877a80f9ff).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3576 (liquid_dsp: fdelay_crcf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [Адаптер LMX: audio.lm2:13147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13147)

- [`audio\dsp\fdelay_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13188)

  Выполнить фильтр на блоке входных выборок; разрешена операция на месте (_x и _y могут указывать на одно и то же место в memory)

  **Форма вызова [`fdelay_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13188):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_execute_block(input__q input__x input__n input__y)
  ```

  **Реализация C:** [fdelay.proto.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-243)

  Источник: [liquid.h:3560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3560) · [Адаптер LMX: audio.lm2:13175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13175) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [Адаптер LMX: audio.lm2:13175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13175)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f951f40d1964f98f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3576 (liquid_dsp: fdelay_crcf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [Адаптер LMX: audio.lm2:13175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13175)

- [`audio\dsp\fdelay_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L6955)

  Получите текущую задержку от object (количество выборок), игнорируя номинальную задержку фильтра.

  **Форма вызова [`fdelay_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L6955):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_get_delay(input__q)
  ```

  **Реализация C:** [fdelay.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-131)

  Источник: [liquid.h:3517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3517) · [Адаптер LMX: audio.lm2:6948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6948) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [Адаптер LMX: audio.lm2:6948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6948)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f03f1bca5ec48ec5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3576 (liquid_dsp: fdelay_crcf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [Адаптер LMX: audio.lm2:6948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6948)

- [`audio\dsp\fdelay_crcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L6991)

  Получите номинальную задержку фильтра (количество выборок)

  **Форма вызова [`fdelay_crcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L6991):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_get_m(input__q)
  ```

  <a id="worked-capi_d75c3b8ef9f52252"></a>
  **Пример на LMX · `fdelay_crcf_get_m`**

  Сверим ответ `fdelay_crcf_get_m` с контрольным значением `expected` того же типа.

  ```lm2
  uint: observed := audio\dsp\liquid_dsp\fdelay_crcf_get_m(_q)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [fdelay.proto.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-182)

  Источник: [liquid.h:3533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3533) · [Адаптер LMX: audio.lm2:6984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6984) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [Адаптер LMX: audio.lm2:6984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6984)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d75c3b8ef9f52252).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3576 (liquid_dsp: fdelay_crcf_get_m)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [Адаптер LMX: audio.lm2:6984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6984)

- [`audio\dsp\fdelay_crcf_get_nmax`](../../docs/core_catalog/bindings/audio.lm2#L6998)

  Получить максимальную задержку, допустимую для object (количество выборок)

  **Форма вызова [`fdelay_crcf_get_nmax`](../../docs/core_catalog/bindings/audio.lm2#L6998):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_get_nmax(input__q)
  ```

  **Реализация C:** [fdelay.proto.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-177)

  Источник: [liquid.h:3530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3530) · [Адаптер LMX: audio.lm2:6984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6984) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [Адаптер LMX: audio.lm2:6984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6984)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_17b2035bf7e3eba8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3576 (liquid_dsp: fdelay_crcf_get_nmax)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [Адаптер LMX: audio.lm2:6984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6984)

- [`audio\dsp\fdelay_crcf_get_npfb`](../../docs/core_catalog/bindings/audio.lm2#L7005)

  Получить количество фильтров в банке многофазных фильтров.

  **Форма вызова [`fdelay_crcf_get_npfb`](../../docs/core_catalog/bindings/audio.lm2#L7005):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_get_npfb(input__q)
  ```

  **Реализация C:** [fdelay.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-187)

  Источник: [liquid.h:3536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3536) · [Адаптер LMX: audio.lm2:6984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6984) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [Адаптер LMX: audio.lm2:6984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6984)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d1466dbacfaa85e2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3576 (liquid_dsp: fdelay_crcf_get_npfb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [Адаптер LMX: audio.lm2:6984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6984)

- [`audio\dsp\fdelay_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L6973)

  Внутренние данные object задержки печати

  **Форма вызова [`fdelay_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L6973):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_print(input__q)
  ```

  **Реализация C:** [fdelay.proto.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-123)

  Источник: [liquid.h:3514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3514) · [Адаптер LMX: audio.lm2:6959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6959) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [Адаптер LMX: audio.lm2:6959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6959)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b8408300a7dd4c1e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3576 (liquid_dsp: fdelay_crcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [Адаптер LMX: audio.lm2:6959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6959)

- [`audio\dsp\fdelay_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L13142)

  Поместите образец во внутренний buffer object фильтра.

  **Форма вызова [`fdelay_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L13142):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_push(input__q input__x)
  ```

  **Реализация C:** [fdelay.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-195)

  Источник: [liquid.h:3539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3539) · [Адаптер LMX: audio.lm2:13134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13134) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [Адаптер LMX: audio.lm2:13134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13134)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c63465deb3518544).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3576 (liquid_dsp: fdelay_crcf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [Адаптер LMX: audio.lm2:13134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13134)

- [`audio\dsp\fdelay_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6980)

  Сбросить внутренние параметры object задержки

  **Форма вызова [`fdelay_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6980):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_reset(input__q)
  ```

  **Реализация C:** [fdelay.proto.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-112)

  Источник: [liquid.h:3511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3511) · [Адаптер LMX: audio.lm2:6959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6959) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [Адаптер LMX: audio.lm2:6959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6959)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_93bcc30acd3f7630).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3576 (liquid_dsp: fdelay_crcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [Адаптер LMX: audio.lm2:6959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6959)

- [`audio\dsp\fdelay_crcf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L13116)

  Установите абсолютную задержку object (количество выборок), игнорируя номинальную задержку фильтра.

  **Форма вызова [`fdelay_crcf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L13116):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_set_delay(input__q input__delay)
  ```

  **Реализация C:** [fdelay.proto.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-136)

  Источник: [liquid.h:3521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3521) · [Адаптер LMX: audio.lm2:13107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13107) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [Адаптер LMX: audio.lm2:13107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13107)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d835e6015a1e17db).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3576 (liquid_dsp: fdelay_crcf_set_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [Адаптер LMX: audio.lm2:13107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13107)

- [`audio\dsp\fdelay_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L13170)

  Запишите блок выборок во внутренний buffer object фильтра.

  **Форма вызова [`fdelay_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L13170):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_write(input__q input__x input__n)
  ```

  **Реализация C:** [fdelay.proto.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-213)

  Источник: [liquid.h:3545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3545) · [Адаптер LMX: audio.lm2:13160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13160) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [Адаптер LMX: audio.lm2:13160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13160)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_def0fe862d65d56f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3576 (liquid_dsp: fdelay_crcf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [Адаптер LMX: audio.lm2:13160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13160)

- [`audio\dsp\fdelay_rrrf_adjust_delay`](../../docs/core_catalog/bindings/audio.lm2#L13215)

  Отрегулируйте абсолютную задержку object (количество выборок) с помощью _delta, игнорируя номинальную задержку фильтра.

  **Форма вызова [`fdelay_rrrf_adjust_delay`](../../docs/core_catalog/bindings/audio.lm2#L13215):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_adjust_delay(input__q input__delta)
  ```

  **Реализация C:** [fdelay.proto.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-172)

  Источник: [liquid.h:3526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3526) · [Адаптер LMX: audio.lm2:13206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13206) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [Адаптер LMX: audio.lm2:13206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13206)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_906e61a0e3127316).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3571 (liquid_dsp: fdelay_rrrf_adjust_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [Адаптер LMX: audio.lm2:13206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13206)

- [`audio\dsp\fdelay_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7027)

  Скопируйте object задержки, включая все внутренние object и состояние.

  **Форма вызова [`fdelay_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7027):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_copy(input__q_orig)
  ```

  **Реализация C:** [fdelay.proto.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-86)

  Источник: [liquid.h:3505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3505) · [Адаптер LMX: audio.lm2:7020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7020) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [Адаптер LMX: audio.lm2:7020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7020)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1e4f8f5f55d1e8df).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3571 (liquid_dsp: fdelay_rrrf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [Адаптер LMX: audio.lm2:7020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7020)

- [`audio\dsp\fdelay_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L33402)

  Создайте object задержки с максимальным offset и спецификацией фильтра.

  **Форма вызова [`fdelay_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L33402):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_create(input__nmax input__m input__npfb)
  ```

  **Реализация C:** [fdelay.proto.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-47)

  Источник: [liquid.h:3492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3492) · [Адаптер LMX: audio.lm2:33392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33392) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [Адаптер LMX: audio.lm2:33392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33392)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_38cd6e91c0003ceb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3571 (liquid_dsp: fdelay_rrrf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [Адаптер LMX: audio.lm2:33392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33392)

- [`audio\dsp\fdelay_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L33422)

  Создайте object задержки с максимальным offset и parameter фильтра по умолчанию (_m = 8, _npfb = 64)

  **Форма вызова [`fdelay_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L33422):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_create_default(input__nmax)
  ```

  **Реализация C:** [fdelay.proto.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-80)

  Источник: [liquid.h:3500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3500) · [Адаптер LMX: audio.lm2:33416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33416) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [Адаптер LMX: audio.lm2:33416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33416)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f0ead471d42df2a3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3571 (liquid_dsp: fdelay_rrrf_create_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [Адаптер LMX: audio.lm2:33416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33416)

- [`audio\dsp\fdelay_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7049)

  Уничтожить object задержки и освободить всю внутреннюю memory.

  **Форма вызова [`fdelay_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7049):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_destroy(input__q)
  ```

  **Реализация C:** [fdelay.proto.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-103)

  Источник: [liquid.h:3508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3508) · [Адаптер LMX: audio.lm2:7042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7042) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [Адаптер LMX: audio.lm2:7042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7042)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dd4b689030d9c3a3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3571 (liquid_dsp: fdelay_rrrf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [Адаптер LMX: audio.lm2:7042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7042)

- [`audio\dsp\fdelay_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13240)

  Выполнить векторное скалярное произведение внутреннего buffer и коэффициентов фильтра.

  **Форма вызова [`fdelay_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13240):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_execute(input__q input__y)
  ```

  **Реализация C:** [fdelay.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-230)

  Источник: [liquid.h:3553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3553) · [Адаптер LMX: audio.lm2:13232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13232) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [Адаптер LMX: audio.lm2:13232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13232)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_67baa26218bf9e7b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3571 (liquid_dsp: fdelay_rrrf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [Адаптер LMX: audio.lm2:13232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13232)

- [`audio\dsp\fdelay_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13273)

  Выполнить фильтр на блоке входных выборок; разрешена операция на месте (_x и _y могут указывать на одно и то же место в memory)

  **Форма вызова [`fdelay_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13273):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  **Реализация C:** [fdelay.proto.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-243)

  Источник: [liquid.h:3560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3560) · [Адаптер LMX: audio.lm2:13260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13260) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [Адаптер LMX: audio.lm2:13260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13260)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1f02c330f3d9b44c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3571 (liquid_dsp: fdelay_rrrf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [Адаптер LMX: audio.lm2:13260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13260)

- [`audio\dsp\fdelay_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L7038)

  Получите текущую задержку от object (количество выборок), игнорируя номинальную задержку фильтра.

  **Форма вызова [`fdelay_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L7038):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_get_delay(input__q)
  ```

  **Реализация C:** [fdelay.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-131)

  Источник: [liquid.h:3517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3517) · [Адаптер LMX: audio.lm2:7031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7031) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [Адаптер LMX: audio.lm2:7031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7031)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dfbd77acb62a6490).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3571 (liquid_dsp: fdelay_rrrf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [Адаптер LMX: audio.lm2:7031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7031)

- [`audio\dsp\fdelay_rrrf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L7074)

  Получите номинальную задержку фильтра (количество выборок)

  **Форма вызова [`fdelay_rrrf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L7074):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_get_m(input__q)
  ```

  **Реализация C:** [fdelay.proto.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-182)

  Источник: [liquid.h:3533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3533) · [Адаптер LMX: audio.lm2:7067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7067) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [Адаптер LMX: audio.lm2:7067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7067)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0a1600dbb7f89d14).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3571 (liquid_dsp: fdelay_rrrf_get_m)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [Адаптер LMX: audio.lm2:7067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7067)

- [`audio\dsp\fdelay_rrrf_get_nmax`](../../docs/core_catalog/bindings/audio.lm2#L7081)

  Получить максимальную задержку, допустимую для object (количество выборок)

  **Форма вызова [`fdelay_rrrf_get_nmax`](../../docs/core_catalog/bindings/audio.lm2#L7081):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_get_nmax(input__q)
  ```

  **Реализация C:** [fdelay.proto.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-177)

  Источник: [liquid.h:3530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3530) · [Адаптер LMX: audio.lm2:7067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7067) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [Адаптер LMX: audio.lm2:7067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7067)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f5d3a19400269ecc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3571 (liquid_dsp: fdelay_rrrf_get_nmax)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [Адаптер LMX: audio.lm2:7067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7067)

- [`audio\dsp\fdelay_rrrf_get_npfb`](../../docs/core_catalog/bindings/audio.lm2#L7088)

  Получить количество фильтров в банке многофазных фильтров.

  **Форма вызова [`fdelay_rrrf_get_npfb`](../../docs/core_catalog/bindings/audio.lm2#L7088):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_get_npfb(input__q)
  ```

  **Реализация C:** [fdelay.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-187)

  Источник: [liquid.h:3536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3536) · [Адаптер LMX: audio.lm2:7067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7067) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [Адаптер LMX: audio.lm2:7067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7067)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cb3586be56b16ba8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3571 (liquid_dsp: fdelay_rrrf_get_npfb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [Адаптер LMX: audio.lm2:7067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7067)

- [`audio\dsp\fdelay_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7056)

  Внутренние данные object задержки печати

  **Форма вызова [`fdelay_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7056):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_print(input__q)
  ```

  **Реализация C:** [fdelay.proto.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-123)

  Источник: [liquid.h:3514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3514) · [Адаптер LMX: audio.lm2:7042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7042) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [Адаптер LMX: audio.lm2:7042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7042)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_75a9aecb875ebba8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3571 (liquid_dsp: fdelay_rrrf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [Адаптер LMX: audio.lm2:7042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7042)

- [`audio\dsp\fdelay_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L13227)

  Поместите образец во внутренний buffer object фильтра.

  **Форма вызова [`fdelay_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L13227):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_push(input__q input__x)
  ```

  **Реализация C:** [fdelay.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-195)

  Источник: [liquid.h:3539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3539) · [Адаптер LMX: audio.lm2:13219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13219) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [Адаптер LMX: audio.lm2:13219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13219)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2dc2ed487f7690db).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3571 (liquid_dsp: fdelay_rrrf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [Адаптер LMX: audio.lm2:13219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13219)

- [`audio\dsp\fdelay_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7063)

  Сбросить внутренние параметры object задержки

  **Форма вызова [`fdelay_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7063):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_reset(input__q)
  ```

  **Реализация C:** [fdelay.proto.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-112)

  Источник: [liquid.h:3511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3511) · [Адаптер LMX: audio.lm2:7042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7042) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [Адаптер LMX: audio.lm2:7042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7042)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_63900a02301f40f2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3571 (liquid_dsp: fdelay_rrrf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [Адаптер LMX: audio.lm2:7042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7042)

- [`audio\dsp\fdelay_rrrf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L13202)

  Установите абсолютную задержку object (количество выборок), игнорируя номинальную задержку фильтра.

  **Форма вызова [`fdelay_rrrf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L13202):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_set_delay(input__q input__delay)
  ```

  **Реализация C:** [fdelay.proto.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-136)

  Источник: [liquid.h:3521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3521) · [Адаптер LMX: audio.lm2:13193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13193) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [Адаптер LMX: audio.lm2:13193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13193)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b9aa3603e2c5e677).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3571 (liquid_dsp: fdelay_rrrf_set_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [Адаптер LMX: audio.lm2:13193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13193)

- [`audio\dsp\fdelay_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L13255)

  Запишите блок выборок во внутренний buffer object фильтра.

  **Форма вызова [`fdelay_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L13255):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_write(input__q input__x input__n)
  ```

  **Реализация C:** [fdelay.proto.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-213)

  Источник: [liquid.h:3545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3545) · [Адаптер LMX: audio.lm2:13245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13245) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [Адаптер LMX: audio.lm2:13245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13245)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_019149f6a123761f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:3571 (liquid_dsp: fdelay_rrrf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [Адаптер LMX: audio.lm2:13245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-13245)

<a id="family-dsp-wdelay"></a>
### Линии задержки

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_delay` | Задержка в числе отсчётов. |
| `_v` | Добавляемый отсчёт либо место для отсчёта, прочитанного после задержки. |

- [`audio\dsp\wdelaycf_copy`](../../docs/core_catalog/bindings/audio.lm2#L33787)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`wdelaycf_copy`](../../docs/core_catalog/bindings/audio.lm2#L33787):**

  ```lm2
  audio\dsp\liquid_dsp\wdelaycf_copy(input__q)
  ```

  **Реализация C:** [wdelay.proto.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=ru#line-87)

  Источник: [liquid.h:1100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1100) · [Адаптер LMX: audio.lm2:33781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33781) · [liquid.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1134) · [Адаптер LMX: audio.lm2:33781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33781)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f7aa33eba06c1ebc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1134 (liquid_dsp: wdelaycf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1134) · [Адаптер LMX: audio.lm2:33781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33781)

- [`audio\dsp\wdelaycf_create`](../../docs/core_catalog/bindings/audio.lm2#L32731)

  Создайте object buffer задержки с определенным количеством выборок задержки.

  **Форма вызова [`wdelaycf_create`](../../docs/core_catalog/bindings/audio.lm2#L32731):**

  ```lm2
  audio\dsp\liquid_dsp\wdelaycf_create(input__delay)
  ```

  **Реализация C:** [wdelay.proto.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=ru#line-40)

  Источник: [liquid.h:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1095) · [Адаптер LMX: audio.lm2:32725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32725) · [liquid.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1134) · [Адаптер LMX: audio.lm2:32725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32725)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a1c8cf3e32738713).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1134 (liquid_dsp: wdelaycf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1134) · [Адаптер LMX: audio.lm2:32725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32725)

- [`audio\dsp\wdelaycf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L33797)

  Уничтожить object buffer задержки, освободив внутреннюю memory

  **Форма вызова [`wdelaycf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L33797):**

  ```lm2
  audio\dsp\liquid_dsp\wdelaycf_destroy(input__q)
  ```

  **Реализация C:** [wdelay.proto.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=ru#line-106)

  Источник: [liquid.h:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1110) · [Адаптер LMX: audio.lm2:33791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33791) · [liquid.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1134) · [Адаптер LMX: audio.lm2:33791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33791)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_24b9f6abbff6764d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1134 (liquid_dsp: wdelaycf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1134) · [Адаптер LMX: audio.lm2:33791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33791)

- [`audio\dsp\wdelaycf_print`](../../docs/core_catalog/bindings/audio.lm2#L33803)

  Распечатать состояние object buffer задержки на стандартный вывод

  **Форма вызова [`wdelaycf_print`](../../docs/core_catalog/bindings/audio.lm2#L33803):**

  ```lm2
  audio\dsp\liquid_dsp\wdelaycf_print(input__q)
  ```

  **Реализация C:** [wdelay.proto.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=ru#line-117)

  Источник: [liquid.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1113) · [Адаптер LMX: audio.lm2:33791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33791) · [liquid.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1134) · [Адаптер LMX: audio.lm2:33791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33791)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e83d650f9bba56c9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1134 (liquid_dsp: wdelaycf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1134) · [Адаптер LMX: audio.lm2:33791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33791)

- [`audio\dsp\wdelaycf_push`](../../docs/core_catalog/bindings/audio.lm2#L28150)

  Поместите новый сэмпл в object buffer задержки.

  **Форма вызова [`wdelaycf_push`](../../docs/core_catalog/bindings/audio.lm2#L28150):**

  ```lm2
  audio\dsp\liquid_dsp\wdelaycf_push(input__q input__v)
  ```

  **Реализация C:** [wdelay.proto.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=ru#line-145)

  Источник: [liquid.h:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1126) · [Адаптер LMX: audio.lm2:28142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28142) · [liquid.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1134) · [Адаптер LMX: audio.lm2:28142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28142)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_685cc2201c76eb31).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1134 (liquid_dsp: wdelaycf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1134) · [Адаптер LMX: audio.lm2:28142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28142)

- [`audio\dsp\wdelaycf_read`](../../docs/core_catalog/bindings/audio.lm2#L28163)

  Считайте отложенную выборку в начале buffer и сохраните ее в выходном pointer.

  **Форма вызова [`wdelaycf_read`](../../docs/core_catalog/bindings/audio.lm2#L28163):**

  ```lm2
  audio\dsp\liquid_dsp\wdelaycf_read(input__q input__v)
  ```

  **Реализация C:** [wdelay.proto.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=ru#line-134)

  Источник: [liquid.h:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1119) · [Адаптер LMX: audio.lm2:28155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28155) · [liquid.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1134) · [Адаптер LMX: audio.lm2:28155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28155)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_40a656aca3639013).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1134 (liquid_dsp: wdelaycf_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1134) · [Адаптер LMX: audio.lm2:28155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28155)

- [`audio\dsp\wdelaycf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L28176)

  Воссоздать object buffer задержки, отрегулировав размер задержки, сохранив внутреннее состояние object.

  **Форма вызова [`wdelaycf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L28176):**

  ```lm2
  audio\dsp\liquid_dsp\wdelaycf_recreate(input__q input__delay)
  ```

  **Реализация C:** [wdelay.proto.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=ru#line-61)

  Источник: [liquid.h:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1103) · [Адаптер LMX: audio.lm2:28168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28168) · [liquid.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1134) · [Адаптер LMX: audio.lm2:28168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28168)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f92b5f2df3e96359).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1134 (liquid_dsp: wdelaycf_recreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1134) · [Адаптер LMX: audio.lm2:28168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28168)

- [`audio\dsp\wdelaycf_reset`](../../docs/core_catalog/bindings/audio.lm2#L33809)

  Сбросить внутреннее состояние object

  **Форма вызова [`wdelaycf_reset`](../../docs/core_catalog/bindings/audio.lm2#L33809):**

  ```lm2
  audio\dsp\liquid_dsp\wdelaycf_reset(input__q)
  ```

  **Реализация C:** [wdelay.proto.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=ru#line-124)

  Источник: [liquid.h:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1116) · [Адаптер LMX: audio.lm2:33791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33791) · [liquid.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1134) · [Адаптер LMX: audio.lm2:33791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33791)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d5f158aa41e2e271).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1134 (liquid_dsp: wdelaycf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1134) · [Адаптер LMX: audio.lm2:33791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33791)

- [`audio\dsp\wdelayf_copy`](../../docs/core_catalog/bindings/audio.lm2#L33830)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`wdelayf_copy`](../../docs/core_catalog/bindings/audio.lm2#L33830):**

  ```lm2
  audio\dsp\liquid_dsp\wdelayf_copy(input__q)
  ```

  <a id="worked-capi_c22740442f4b9d11"></a>
  **Пример на LMX · `wdelayf_copy`**

  Соберём входные данные для `wdelayf_copy` в одном описании метода.

  ```lm2
  ReadWdelayfCopy:
      audio\dsp\liquid_dsp\wdelayf: _q
      return: audio\dsp\liquid_dsp\wdelayf
      run:
          return: audio\dsp\liquid_dsp\wdelayf_copy(_q)
  ```

  При вызове `run` получим значение типа `wdelayf`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [wdelay.proto.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=ru#line-87)

  Источник: [liquid.h:1100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1100) · [Адаптер LMX: audio.lm2:33824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33824) · [liquid.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1133) · [Адаптер LMX: audio.lm2:33824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33824)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c22740442f4b9d11).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1133 (liquid_dsp: wdelayf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1133) · [Адаптер LMX: audio.lm2:33824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33824)

- [`audio\dsp\wdelayf_create`](../../docs/core_catalog/bindings/audio.lm2#L32741)

  Создайте object buffer задержки с определенным количеством выборок задержки.

  **Форма вызова [`wdelayf_create`](../../docs/core_catalog/bindings/audio.lm2#L32741):**

  ```lm2
  audio\dsp\liquid_dsp\wdelayf_create(input__delay)
  ```

  **Реализация C:** [wdelay.proto.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=ru#line-40)

  Источник: [liquid.h:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1095) · [Адаптер LMX: audio.lm2:32735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32735) · [liquid.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1133) · [Адаптер LMX: audio.lm2:32735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32735)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c8ed0d0658420081).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1133 (liquid_dsp: wdelayf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1133) · [Адаптер LMX: audio.lm2:32735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32735)

- [`audio\dsp\wdelayf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L33840)

  Уничтожить object buffer задержки, освободив внутреннюю memory

  **Форма вызова [`wdelayf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L33840):**

  ```lm2
  audio\dsp\liquid_dsp\wdelayf_destroy(input__q)
  ```

  **Реализация C:** [wdelay.proto.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=ru#line-106)

  Источник: [liquid.h:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1110) · [Адаптер LMX: audio.lm2:33834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33834) · [liquid.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1133) · [Адаптер LMX: audio.lm2:33834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6367d750c983815d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1133 (liquid_dsp: wdelayf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1133) · [Адаптер LMX: audio.lm2:33834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33834)

- [`audio\dsp\wdelayf_print`](../../docs/core_catalog/bindings/audio.lm2#L33846)

  Распечатать состояние object buffer задержки на стандартный вывод

  **Форма вызова [`wdelayf_print`](../../docs/core_catalog/bindings/audio.lm2#L33846):**

  ```lm2
  audio\dsp\liquid_dsp\wdelayf_print(input__q)
  ```

  **Реализация C:** [wdelay.proto.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=ru#line-117)

  Источник: [liquid.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1113) · [Адаптер LMX: audio.lm2:33834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33834) · [liquid.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1133) · [Адаптер LMX: audio.lm2:33834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5cdff32b94457a17).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1133 (liquid_dsp: wdelayf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1133) · [Адаптер LMX: audio.lm2:33834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33834)

- [`audio\dsp\wdelayf_push`](../../docs/core_catalog/bindings/audio.lm2#L28189)

  Поместите новый сэмпл в object buffer задержки.

  **Форма вызова [`wdelayf_push`](../../docs/core_catalog/bindings/audio.lm2#L28189):**

  ```lm2
  audio\dsp\liquid_dsp\wdelayf_push(input__q input__v)
  ```

  **Реализация C:** [wdelay.proto.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=ru#line-145)

  Источник: [liquid.h:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1126) · [Адаптер LMX: audio.lm2:28181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28181) · [liquid.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1133) · [Адаптер LMX: audio.lm2:28181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28181)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0054c82a72042ecc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1133 (liquid_dsp: wdelayf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1133) · [Адаптер LMX: audio.lm2:28181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28181)

- [`audio\dsp\wdelayf_read`](../../docs/core_catalog/bindings/audio.lm2#L28202)

  Считайте отложенную выборку в начале buffer и сохраните ее в выходном pointer.

  **Форма вызова [`wdelayf_read`](../../docs/core_catalog/bindings/audio.lm2#L28202):**

  ```lm2
  audio\dsp\liquid_dsp\wdelayf_read(input__q input__v)
  ```

  **Реализация C:** [wdelay.proto.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=ru#line-134)

  Источник: [liquid.h:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1119) · [Адаптер LMX: audio.lm2:28194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28194) · [liquid.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1133) · [Адаптер LMX: audio.lm2:28194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28194)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8ba5fcd6ffc256c3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1133 (liquid_dsp: wdelayf_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1133) · [Адаптер LMX: audio.lm2:28194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28194)

- [`audio\dsp\wdelayf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L28215)

  Воссоздать object buffer задержки, отрегулировав размер задержки, сохранив внутреннее состояние object.

  **Форма вызова [`wdelayf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L28215):**

  ```lm2
  audio\dsp\liquid_dsp\wdelayf_recreate(input__q input__delay)
  ```

  **Реализация C:** [wdelay.proto.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=ru#line-61)

  Источник: [liquid.h:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1103) · [Адаптер LMX: audio.lm2:28207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28207) · [liquid.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1133) · [Адаптер LMX: audio.lm2:28207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28207)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a268efebe1e21128).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1133 (liquid_dsp: wdelayf_recreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1133) · [Адаптер LMX: audio.lm2:28207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28207)

- [`audio\dsp\wdelayf_reset`](../../docs/core_catalog/bindings/audio.lm2#L33852)

  Сбросить внутреннее состояние object

  **Форма вызова [`wdelayf_reset`](../../docs/core_catalog/bindings/audio.lm2#L33852):**

  ```lm2
  audio\dsp\liquid_dsp\wdelayf_reset(input__q)
  ```

  **Реализация C:** [wdelay.proto.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=ru#line-124)

  Источник: [liquid.h:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1116) · [Адаптер LMX: audio.lm2:33834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33834) · [liquid.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1133) · [Адаптер LMX: audio.lm2:33834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33834)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_04346e2153b38eba).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:1133 (liquid_dsp: wdelayf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1133) · [Адаптер LMX: audio.lm2:33834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33834)

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
