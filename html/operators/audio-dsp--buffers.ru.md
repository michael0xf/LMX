# Буферы и задержки

Буферы и задержки — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `audio.dsp`.

Кольцевой буфер разделяет запись и чтение потока. Скользящее окно сохраняет последние отсчёты, а линия задержки возвращает их с заданным смещением. Размер объекта определяет доступную историю.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4719) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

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

- [`audio.dsp\cbuffercf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5596)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`cbuffercf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5596):**

  ```lm2
  audio.dsp\liquid_dsp\cbuffercf_copy(input__q)
  ```

  **Реализация C:** [cbuffer.proto.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-95)

  Источник: [liquid.h:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-913) · [LMX adapter: audio.lm2:5590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5590) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [LMX adapter: audio.lm2:5590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5590)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2a6e282033f8c7a1).

  <a id="reading-method-capi_2a6e282033f8c7a1"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cbuffercf_create`](../../docs/core_catalog/bindings/audio.lm2#L30835)

  Создайте object кольцевого buffer определенной максимальной длины хранения.

  **Форма вызова [`cbuffercf_create`](../../docs/core_catalog/bindings/audio.lm2#L30835):**

  ```lm2
  audio.dsp\liquid_dsp\cbuffercf_create(input__max_size)
  ```

  **Реализация C:** [cbuffer.proto.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-59)

  Источник: [liquid.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-901) · [LMX adapter: audio.lm2:30829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30829) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [LMX adapter: audio.lm2:30829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30829)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8255bf0861e2800a).

  <a id="reading-method-capi_8255bf0861e2800a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cbuffercf_create_max`](../../docs/core_catalog/bindings/audio.lm2#L30813)

  Создайте object кольцевого buffer определенного максимального размера storage и укажите максимальное количество элементов, которые можно прочитать в любой момент времени.

  **Форма вызова [`cbuffercf_create_max`](../../docs/core_catalog/bindings/audio.lm2#L30813):**

  ```lm2
  audio.dsp\liquid_dsp\cbuffercf_create_max(input__max_size input__max_read)
  ```

  **Реализация C:** [cbuffer.proto.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-71)

  Источник: [liquid.h:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-905) · [LMX adapter: audio.lm2:30805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30805) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [LMX adapter: audio.lm2:30805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30805)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2b11b1844a8d2030).

  <a id="reading-method-capi_2b11b1844a8d2030"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cbuffercf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5606)

  Уничтожить object cbuffer, освободив всю внутреннюю memory.

  **Форма вызова [`cbuffercf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5606):**

  ```lm2
  audio.dsp\liquid_dsp\cbuffercf_destroy(input__q)
  ```

  **Реализация C:** [cbuffer.proto.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-114)

  Источник: [liquid.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-916) · [LMX adapter: audio.lm2:5600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5600) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [LMX adapter: audio.lm2:5600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5600)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_628a8035a81beefe).

  <a id="reading-method-capi_628a8035a81beefe"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cbuffercf_is_empty`](../../docs/core_catalog/bindings/audio.lm2#L5612)

  flag возврата, указывающий, пуст ли buffer или нет.

  **Форма вызова [`cbuffercf_is_empty`](../../docs/core_catalog/bindings/audio.lm2#L5612):**

  ```lm2
  audio.dsp\liquid_dsp\cbuffercf_is_empty(input__q)
  ```

  **Реализация C:** [cbuffer.proto.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-164)

  Источник: [liquid.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-937) · [LMX adapter: audio.lm2:5600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5600) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [LMX adapter: audio.lm2:5600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5600)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d0204d5777fb3a45).

  <a id="reading-method-capi_d0204d5777fb3a45"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cbuffercf_is_full`](../../docs/core_catalog/bindings/audio.lm2#L5618)

  flag возврата, указывающий, заполнен buffer или нет.

  **Форма вызова [`cbuffercf_is_full`](../../docs/core_catalog/bindings/audio.lm2#L5618):**

  ```lm2
  audio.dsp\liquid_dsp\cbuffercf_is_full(input__q)
  ```

  **Реализация C:** [cbuffer.proto.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-170)

  Источник: [liquid.h:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-940) · [LMX adapter: audio.lm2:5600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5600) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [LMX adapter: audio.lm2:5600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5600)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e4e8920738c82012).

  <a id="reading-method-capi_e4e8920738c82012"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cbuffercf_max_read`](../../docs/core_catalog/bindings/audio.lm2#L5640)

  Получите максимальное количество элементов, которые вы можете прочитать одновременно

  **Форма вызова [`cbuffercf_max_read`](../../docs/core_catalog/bindings/audio.lm2#L5640):**

  ```lm2
  audio.dsp\liquid_dsp\cbuffercf_max_read(input__q)
  ```

  **Реализация C:** [cbuffer.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-152)

  Источник: [liquid.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-931) · [LMX adapter: audio.lm2:5634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5634) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [LMX adapter: audio.lm2:5634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5634)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1f90305b1aab4716).

  <a id="reading-method-capi_1f90305b1aab4716"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cbuffercf_max_size`](../../docs/core_catalog/bindings/audio.lm2#L5646)

  Получите максимальное количество элементов, которые может содержать buffer.

  **Форма вызова [`cbuffercf_max_size`](../../docs/core_catalog/bindings/audio.lm2#L5646):**

  ```lm2
  audio.dsp\liquid_dsp\cbuffercf_max_size(input__q)
  ```

  **Реализация C:** [cbuffer.proto.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-145)

  Источник: [liquid.h:928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-928) · [LMX adapter: audio.lm2:5634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5634) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [LMX adapter: audio.lm2:5634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5634)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a67cb9047bf79447).

  <a id="reading-method-capi_a67cb9047bf79447"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cbuffercf_pop`](../../docs/core_catalog/bindings/audio.lm2#L10507)

  Удалите и верните один элемент из buffer, установив значение выходной выборки, на которую указывает _v.

  **Форма вызова [`cbuffercf_pop`](../../docs/core_catalog/bindings/audio.lm2#L10507):**

  ```lm2
  audio.dsp\liquid_dsp\cbuffercf_pop(input__q input__v)
  ```

  **Реализация C:** [cbuffer.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-230)

  Источник: [liquid.h:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-957) · [LMX adapter: audio.lm2:10499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10499) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [LMX adapter: audio.lm2:10499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10499)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d77e0cd99c35de6e).

  <a id="reading-method-capi_d77e0cd99c35de6e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cbuffercf_print`](../../docs/core_catalog/bindings/audio.lm2#L5624)

  Распечатать свойства object cbuffer на стандартный вывод

  **Форма вызова [`cbuffercf_print`](../../docs/core_catalog/bindings/audio.lm2#L5624):**

  ```lm2
  audio.dsp\liquid_dsp\cbuffercf_print(input__q)
  ```

  **Реализация C:** [cbuffer.proto.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-122)

  Источник: [liquid.h:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-919) · [LMX adapter: audio.lm2:5600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5600) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [LMX adapter: audio.lm2:5600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5600)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_02bbb342ee0afb76).

  <a id="reading-method-capi_02bbb342ee0afb76"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cbuffercf_push`](../../docs/core_catalog/bindings/audio.lm2#L10494)

  Записать один образец в buffer

  **Форма вызова [`cbuffercf_push`](../../docs/core_catalog/bindings/audio.lm2#L10494):**

  ```lm2
  audio.dsp\liquid_dsp\cbuffercf_push(input__q input__v)
  ```

  **Реализация C:** [cbuffer.proto.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-178)

  Источник: [liquid.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-943) · [LMX adapter: audio.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10486) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [LMX adapter: audio.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10486)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_db2a08d8b75b9abf).

  <a id="reading-method-capi_db2a08d8b75b9abf"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cbuffercf_read`](../../docs/core_catalog/bindings/audio.lm2#L10553)

  Прочитайте содержимое buffer, вернув pointer на линеаризованный array; обратите внимание, что возвращаемый pointer действителен только до тех пор, пока не будет выполнена другая операция с object кольцевого buffer.

  **Форма вызова [`cbuffercf_read`](../../docs/core_catalog/bindings/audio.lm2#L10553):**

  ```lm2
  audio.dsp\liquid_dsp\cbuffercf_read(input__q input__num_requested input__v input__num_read)
  ```

  **Реализация C:** [cbuffer.proto.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-255)

  Источник: [liquid.h:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-964) · [LMX adapter: audio.lm2:10540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10540) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [LMX adapter: audio.lm2:10540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10540)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_188dad38f27b212f).

  <a id="reading-method-capi_188dad38f27b212f"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cbuffercf_release`](../../docs/core_catalog/bindings/audio.lm2#L10535)

  Освободить _n выборок из buffer

  **Форма вызова [`cbuffercf_release`](../../docs/core_catalog/bindings/audio.lm2#L10535):**

  ```lm2
  audio.dsp\liquid_dsp\cbuffercf_release(input__q input__n)
  ```

  **Реализация C:** [cbuffer.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-279)

  Источник: [liquid.h:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-976) · [LMX adapter: audio.lm2:10527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10527) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [LMX adapter: audio.lm2:10527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10527)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6eec88032bbb1e13).

  <a id="reading-method-capi_6eec88032bbb1e13"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cbuffercf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5630)

  Очистить внутренний buffer

  **Форма вызова [`cbuffercf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5630):**

  ```lm2
  audio.dsp\liquid_dsp\cbuffercf_reset(input__q)
  ```

  **Реализация C:** [cbuffer.proto.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-130)

  Источник: [liquid.h:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-922) · [LMX adapter: audio.lm2:5600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5600) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [LMX adapter: audio.lm2:5600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5600)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dcd280480883817f).

  <a id="reading-method-capi_dcd280480883817f"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cbuffercf_size`](../../docs/core_catalog/bindings/audio.lm2#L5652)

  Получить количество элементов, находящихся в настоящее время в buffer

  **Форма вызова [`cbuffercf_size`](../../docs/core_catalog/bindings/audio.lm2#L5652):**

  ```lm2
  audio.dsp\liquid_dsp\cbuffercf_size(input__q)
  ```

  **Реализация C:** [cbuffer.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-139)

  Источник: [liquid.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-925) · [LMX adapter: audio.lm2:5634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5634) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [LMX adapter: audio.lm2:5634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5634)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d3d401664772f1f1).

  <a id="reading-method-capi_d3d401664772f1f1"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cbuffercf_space_available`](../../docs/core_catalog/bindings/audio.lm2#L5658)

  Получить количество доступных слотов (max_size - размер)

  **Форма вызова [`cbuffercf_space_available`](../../docs/core_catalog/bindings/audio.lm2#L5658):**

  ```lm2
  audio.dsp\liquid_dsp\cbuffercf_space_available(input__q)
  ```

  **Реализация C:** [cbuffer.proto.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-158)

  Источник: [liquid.h:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-934) · [LMX adapter: audio.lm2:5634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5634) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [LMX adapter: audio.lm2:5634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5634)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_379f59a12c49c07f).

  <a id="reading-method-capi_379f59a12c49c07f"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cbuffercf_write`](../../docs/core_catalog/bindings/audio.lm2#L10522)

  Записать блок семплов в buffer

  **Форма вызова [`cbuffercf_write`](../../docs/core_catalog/bindings/audio.lm2#L10522):**

  ```lm2
  audio.dsp\liquid_dsp\cbuffercf_write(input__q input__v input__n)
  ```

  **Реализация C:** [cbuffer.proto.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-201)

  Источник: [liquid.h:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-949) · [LMX adapter: audio.lm2:10512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10512) · [liquid.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-984) · [LMX adapter: audio.lm2:10512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10512)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cedeb821ab3a0f84).

  <a id="reading-method-capi_cedeb821ab3a0f84"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cbufferf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5669)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`cbufferf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5669):**

  ```lm2
  audio.dsp\liquid_dsp\cbufferf_copy(input__q)
  ```

  **Реализация C:** [cbuffer.proto.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-95)

  Источник: [liquid.h:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-913) · [LMX adapter: audio.lm2:5663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5663) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [LMX adapter: audio.lm2:5663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5663)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_90800434b2b57cd5).

  <a id="reading-method-capi_90800434b2b57cd5"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cbufferf_create`](../../docs/core_catalog/bindings/audio.lm2#L30845)

  Создайте object кольцевого buffer определенной максимальной длины хранения.

  **Форма вызова [`cbufferf_create`](../../docs/core_catalog/bindings/audio.lm2#L30845):**

  ```lm2
  audio.dsp\liquid_dsp\cbufferf_create(input__max_size)
  ```

  **Реализация C:** [cbuffer.proto.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-59)

  Источник: [liquid.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-901) · [LMX adapter: audio.lm2:30839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30839) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [LMX adapter: audio.lm2:30839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30839)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_da09f298810cda04).

  <a id="reading-method-capi_da09f298810cda04"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cbufferf_create_max`](../../docs/core_catalog/bindings/audio.lm2#L30825)

  Создайте object кольцевого buffer определенного максимального размера storage и укажите максимальное количество элементов, которые можно прочитать в любой момент времени.

  **Форма вызова [`cbufferf_create_max`](../../docs/core_catalog/bindings/audio.lm2#L30825):**

  ```lm2
  audio.dsp\liquid_dsp\cbufferf_create_max(input__max_size input__max_read)
  ```

  **Реализация C:** [cbuffer.proto.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-71)

  Источник: [liquid.h:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-905) · [LMX adapter: audio.lm2:30817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30817) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [LMX adapter: audio.lm2:30817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30817)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fecbbde441e6261e).

  <a id="reading-method-capi_fecbbde441e6261e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cbufferf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5679)

  Уничтожить object cbuffer, освободив всю внутреннюю memory.

  **Форма вызова [`cbufferf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5679):**

  ```lm2
  audio.dsp\liquid_dsp\cbufferf_destroy(input__q)
  ```

  **Реализация C:** [cbuffer.proto.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-114)

  Источник: [liquid.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-916) · [LMX adapter: audio.lm2:5673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5673) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [LMX adapter: audio.lm2:5673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5673)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b3fbbe64a1b778b3).

  <a id="reading-method-capi_b3fbbe64a1b778b3"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cbufferf_is_empty`](../../docs/core_catalog/bindings/audio.lm2#L5685)

  flag возврата, указывающий, пуст ли buffer или нет.

  **Форма вызова [`cbufferf_is_empty`](../../docs/core_catalog/bindings/audio.lm2#L5685):**

  ```lm2
  audio.dsp\liquid_dsp\cbufferf_is_empty(input__q)
  ```

  **Реализация C:** [cbuffer.proto.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-164)

  Источник: [liquid.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-937) · [LMX adapter: audio.lm2:5673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5673) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [LMX adapter: audio.lm2:5673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5673)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f6298fe374db60c0).

  <a id="reading-method-capi_f6298fe374db60c0"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cbufferf_is_full`](../../docs/core_catalog/bindings/audio.lm2#L5691)

  flag возврата, указывающий, заполнен buffer или нет.

  **Форма вызова [`cbufferf_is_full`](../../docs/core_catalog/bindings/audio.lm2#L5691):**

  ```lm2
  audio.dsp\liquid_dsp\cbufferf_is_full(input__q)
  ```

  **Реализация C:** [cbuffer.proto.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-170)

  Источник: [liquid.h:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-940) · [LMX adapter: audio.lm2:5673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5673) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [LMX adapter: audio.lm2:5673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5673)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3610c56140dfc24e).

  <a id="reading-method-capi_3610c56140dfc24e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cbufferf_max_read`](../../docs/core_catalog/bindings/audio.lm2#L5713)

  Получите максимальное количество элементов, которые вы можете прочитать одновременно

  **Форма вызова [`cbufferf_max_read`](../../docs/core_catalog/bindings/audio.lm2#L5713):**

  ```lm2
  audio.dsp\liquid_dsp\cbufferf_max_read(input__q)
  ```

  **Реализация C:** [cbuffer.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-152)

  Источник: [liquid.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-931) · [LMX adapter: audio.lm2:5707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5707) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [LMX adapter: audio.lm2:5707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5707)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_120c67f94a4437c6).

  <a id="reading-method-capi_120c67f94a4437c6"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cbufferf_max_size`](../../docs/core_catalog/bindings/audio.lm2#L5719)

  Получите максимальное количество элементов, которые может содержать buffer.

  **Форма вызова [`cbufferf_max_size`](../../docs/core_catalog/bindings/audio.lm2#L5719):**

  ```lm2
  audio.dsp\liquid_dsp\cbufferf_max_size(input__q)
  ```

  **Реализация C:** [cbuffer.proto.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-145)

  Источник: [liquid.h:928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-928) · [LMX adapter: audio.lm2:5707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5707) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [LMX adapter: audio.lm2:5707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5707)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ad107cc97fcffc2a).

  <a id="reading-method-capi_ad107cc97fcffc2a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cbufferf_pop`](../../docs/core_catalog/bindings/audio.lm2#L10579)

  Удалите и верните один элемент из buffer, установив значение выходной выборки, на которую указывает _v.

  **Форма вызова [`cbufferf_pop`](../../docs/core_catalog/bindings/audio.lm2#L10579):**

  ```lm2
  audio.dsp\liquid_dsp\cbufferf_pop(input__q input__v)
  ```

  **Реализация C:** [cbuffer.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-230)

  Источник: [liquid.h:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-957) · [LMX adapter: audio.lm2:10571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10571) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [LMX adapter: audio.lm2:10571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10571)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a5299eb97983cc30).

  <a id="reading-method-capi_a5299eb97983cc30"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cbufferf_print`](../../docs/core_catalog/bindings/audio.lm2#L5697)

  Распечатать свойства object cbuffer на стандартный вывод

  **Форма вызова [`cbufferf_print`](../../docs/core_catalog/bindings/audio.lm2#L5697):**

  ```lm2
  audio.dsp\liquid_dsp\cbufferf_print(input__q)
  ```

  **Реализация C:** [cbuffer.proto.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-122)

  Источник: [liquid.h:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-919) · [LMX adapter: audio.lm2:5673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5673) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [LMX adapter: audio.lm2:5673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5673)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8516436bc05db3fa).

  <a id="reading-method-capi_8516436bc05db3fa"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cbufferf_push`](../../docs/core_catalog/bindings/audio.lm2#L10566)

  Записать один образец в buffer

  **Форма вызова [`cbufferf_push`](../../docs/core_catalog/bindings/audio.lm2#L10566):**

  ```lm2
  audio.dsp\liquid_dsp\cbufferf_push(input__q input__v)
  ```

  **Реализация C:** [cbuffer.proto.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-178)

  Источник: [liquid.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-943) · [LMX adapter: audio.lm2:10558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10558) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [LMX adapter: audio.lm2:10558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10558)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a3879c0752d35272).

  <a id="reading-method-capi_a3879c0752d35272"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cbufferf_read`](../../docs/core_catalog/bindings/audio.lm2#L10625)

  Прочитайте содержимое buffer, вернув pointer на линеаризованный array; обратите внимание, что возвращаемый pointer действителен только до тех пор, пока не будет выполнена другая операция с object кольцевого buffer.

  **Форма вызова [`cbufferf_read`](../../docs/core_catalog/bindings/audio.lm2#L10625):**

  ```lm2
  audio.dsp\liquid_dsp\cbufferf_read(input__q input__num_requested input__v input__num_read)
  ```

  **Реализация C:** [cbuffer.proto.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-255)

  Источник: [liquid.h:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-964) · [LMX adapter: audio.lm2:10612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10612) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [LMX adapter: audio.lm2:10612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10612)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_12e696a17d98cc49).

  <a id="reading-method-capi_12e696a17d98cc49"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cbufferf_release`](../../docs/core_catalog/bindings/audio.lm2#L10607)

  Освободить _n выборок из buffer

  **Форма вызова [`cbufferf_release`](../../docs/core_catalog/bindings/audio.lm2#L10607):**

  ```lm2
  audio.dsp\liquid_dsp\cbufferf_release(input__q input__n)
  ```

  **Реализация C:** [cbuffer.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-279)

  Источник: [liquid.h:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-976) · [LMX adapter: audio.lm2:10599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10599) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [LMX adapter: audio.lm2:10599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10599)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a239bbd9c2e33e2a).

  <a id="reading-method-capi_a239bbd9c2e33e2a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cbufferf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5703)

  Очистить внутренний buffer

  **Форма вызова [`cbufferf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5703):**

  ```lm2
  audio.dsp\liquid_dsp\cbufferf_reset(input__q)
  ```

  **Реализация C:** [cbuffer.proto.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-130)

  Источник: [liquid.h:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-922) · [LMX adapter: audio.lm2:5673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5673) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [LMX adapter: audio.lm2:5673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5673)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6ddd878fd940f3cb).

  <a id="reading-method-capi_6ddd878fd940f3cb"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cbufferf_size`](../../docs/core_catalog/bindings/audio.lm2#L5725)

  Получить количество элементов, находящихся в настоящее время в buffer

  **Форма вызова [`cbufferf_size`](../../docs/core_catalog/bindings/audio.lm2#L5725):**

  ```lm2
  audio.dsp\liquid_dsp\cbufferf_size(input__q)
  ```

  <a id="worked-capi_a17d209e9a48d225"></a>
  **Пример на LMX · `cbufferf_size`**

  Сравним результат `cbufferf_size` с порогом 16, включая саму границу.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\cbufferf_size(_q)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [cbuffer.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-139)

  Источник: [liquid.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-925) · [LMX adapter: audio.lm2:5707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5707) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [LMX adapter: audio.lm2:5707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5707)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a17d209e9a48d225).

  <a id="reading-method-capi_a17d209e9a48d225"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cbufferf_space_available`](../../docs/core_catalog/bindings/audio.lm2#L5731)

  Получить количество доступных слотов (max_size - размер)

  **Форма вызова [`cbufferf_space_available`](../../docs/core_catalog/bindings/audio.lm2#L5731):**

  ```lm2
  audio.dsp\liquid_dsp\cbufferf_space_available(input__q)
  ```

  **Реализация C:** [cbuffer.proto.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-158)

  Источник: [liquid.h:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-934) · [LMX adapter: audio.lm2:5707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5707) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [LMX adapter: audio.lm2:5707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5707)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ff4bda4d279bdfd9).

  <a id="reading-method-capi_ff4bda4d279bdfd9"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\cbufferf_write`](../../docs/core_catalog/bindings/audio.lm2#L10594)

  Записать блок семплов в buffer

  **Форма вызова [`cbufferf_write`](../../docs/core_catalog/bindings/audio.lm2#L10594):**

  ```lm2
  audio.dsp\liquid_dsp\cbufferf_write(input__q input__v input__n)
  ```

  **Реализация C:** [cbuffer.proto.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fcbuffer.proto.c&lang=ru#line-201)

  Источник: [liquid.h:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-949) · [LMX adapter: audio.lm2:10584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10584) · [liquid.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-983) · [LMX adapter: audio.lm2:10584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10584)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7ced643a251dc0cb).

  <a id="reading-method-capi_7ced643a251dc0cb"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

<a id="family-dsp-fdelay"></a>
### Дробная задержка

| Аргументы | Назначение и использование |
| --- | --- |
| `_q`, `_q_orig` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y`, `_n` | Входные `_x` и выходные `_y` отсчёты; блочные формы обрабатывают `_n` элементов. |
| `_nmax`, `_delay`, `_delta` | Максимальная задержка, установленная задержка и её изменение в отсчётах. |
| `_m`, `_npfb` | Полудлина фильтра и число фаз, используемых для дробной задержки. |

- [`audio.dsp\fdelay_crcf_adjust_delay`](../../docs/core_catalog/bindings/audio.lm2#L11935)

  Отрегулируйте абсолютную задержку object (количество выборок) с помощью _delta, игнорируя номинальную задержку фильтра.

  **Форма вызова [`fdelay_crcf_adjust_delay`](../../docs/core_catalog/bindings/audio.lm2#L11935):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_crcf_adjust_delay(input__q input__delta)
  ```

  **Реализация C:** [fdelay.proto.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-172)

  Источник: [liquid.h:3526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3526) · [LMX adapter: audio.lm2:11926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11926) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [LMX adapter: audio.lm2:11926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11926)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5ac5b598a81cbfed).

  <a id="reading-method-capi_5ac5b598a81cbfed"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\fdelay_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6659)

  Скопируйте object задержки, включая все внутренние object и состояние.

  **Форма вызова [`fdelay_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6659):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_crcf_copy(input__q_orig)
  ```

  **Реализация C:** [fdelay.proto.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-86)

  Источник: [liquid.h:3505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3505) · [LMX adapter: audio.lm2:6652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6652) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [LMX adapter: audio.lm2:6652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6652)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fab8391c2151bc4d).

  <a id="reading-method-capi_fab8391c2151bc4d"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\fdelay_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L31070)

  Создайте object задержки с максимальным offset и спецификацией фильтра.

  **Форма вызова [`fdelay_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L31070):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_crcf_create(input__nmax input__m input__npfb)
  ```

  **Реализация C:** [fdelay.proto.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-47)

  Источник: [liquid.h:3492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3492) · [LMX adapter: audio.lm2:31062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31062) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [LMX adapter: audio.lm2:31062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31062)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f51c24385c68574b).

  <a id="reading-method-capi_f51c24385c68574b"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\fdelay_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31092)

  Создайте object задержки с максимальным offset и parameter фильтра по умолчанию (_m = 8, _npfb = 64)

  **Форма вызова [`fdelay_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31092):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_crcf_create_default(input__nmax)
  ```

  **Реализация C:** [fdelay.proto.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-80)

  Источник: [liquid.h:3500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3500) · [LMX adapter: audio.lm2:31086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31086) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [LMX adapter: audio.lm2:31086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31086)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c8a6acf20e95ca0f).

  <a id="reading-method-capi_c8a6acf20e95ca0f"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\fdelay_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6681)

  Уничтожить object задержки и освободить всю внутреннюю memory.

  **Форма вызова [`fdelay_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6681):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_crcf_destroy(input__q)
  ```

  **Реализация C:** [fdelay.proto.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-103)

  Источник: [liquid.h:3508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3508) · [LMX adapter: audio.lm2:6674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6674) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [LMX adapter: audio.lm2:6674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6674)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f102d26f05bf7e5e).

  <a id="reading-method-capi_f102d26f05bf7e5e"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\fdelay_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11961)

  Выполнить векторное скалярное произведение внутреннего buffer и коэффициентов фильтра.

  **Форма вызова [`fdelay_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11961):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_crcf_execute(input__q input__y)
  ```

  **Реализация C:** [fdelay.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-230)

  Источник: [liquid.h:3553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3553) · [LMX adapter: audio.lm2:11953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11953) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [LMX adapter: audio.lm2:11953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11953)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_486487877a80f9ff).

  <a id="reading-method-capi_486487877a80f9ff"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\fdelay_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L11994)

  Выполнить фильтр на блоке входных выборок; разрешена операция на месте (_x и _y могут указывать на одно и то же место в memory)

  **Форма вызова [`fdelay_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L11994):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_crcf_execute_block(input__q input__x input__n input__y)
  ```

  **Реализация C:** [fdelay.proto.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-243)

  Источник: [liquid.h:3560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3560) · [LMX adapter: audio.lm2:11981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11981) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [LMX adapter: audio.lm2:11981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11981)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f951f40d1964f98f).

  <a id="reading-method-capi_f951f40d1964f98f"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\fdelay_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L6670)

  Получите текущую задержку от object (количество выборок), игнорируя номинальную задержку фильтра.

  **Форма вызова [`fdelay_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L6670):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_crcf_get_delay(input__q)
  ```

  **Реализация C:** [fdelay.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-131)

  Источник: [liquid.h:3517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3517) · [LMX adapter: audio.lm2:6663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6663) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [LMX adapter: audio.lm2:6663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6663)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f03f1bca5ec48ec5).

  <a id="reading-method-capi_f03f1bca5ec48ec5"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\fdelay_crcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L6706)

  Получите номинальную задержку фильтра (количество выборок)

  **Форма вызова [`fdelay_crcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L6706):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_crcf_get_m(input__q)
  ```

  <a id="worked-capi_d75c3b8ef9f52252"></a>
  **Пример на LMX · `fdelay_crcf_get_m`**

  Сверим ответ `fdelay_crcf_get_m` с контрольным значением `expected` того же типа.

  ```lm2
  observed :uint audio.dsp\liquid_dsp\fdelay_crcf_get_m(_q)
  matches :int (observed = expected)
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [fdelay.proto.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-182)

  Источник: [liquid.h:3533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3533) · [LMX adapter: audio.lm2:6699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6699) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [LMX adapter: audio.lm2:6699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6699)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d75c3b8ef9f52252).

  <a id="reading-method-capi_d75c3b8ef9f52252"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\fdelay_crcf_get_nmax`](../../docs/core_catalog/bindings/audio.lm2#L6713)

  Получить максимальную задержку, допустимую для object (количество выборок)

  **Форма вызова [`fdelay_crcf_get_nmax`](../../docs/core_catalog/bindings/audio.lm2#L6713):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_crcf_get_nmax(input__q)
  ```

  **Реализация C:** [fdelay.proto.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-177)

  Источник: [liquid.h:3530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3530) · [LMX adapter: audio.lm2:6699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6699) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [LMX adapter: audio.lm2:6699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6699)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_17b2035bf7e3eba8).

  <a id="reading-method-capi_17b2035bf7e3eba8"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\fdelay_crcf_get_npfb`](../../docs/core_catalog/bindings/audio.lm2#L6720)

  Получить количество фильтров в банке многофазных фильтров.

  **Форма вызова [`fdelay_crcf_get_npfb`](../../docs/core_catalog/bindings/audio.lm2#L6720):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_crcf_get_npfb(input__q)
  ```

  **Реализация C:** [fdelay.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-187)

  Источник: [liquid.h:3536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3536) · [LMX adapter: audio.lm2:6699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6699) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [LMX adapter: audio.lm2:6699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6699)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d1466dbacfaa85e2).

  <a id="reading-method-capi_d1466dbacfaa85e2"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\fdelay_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L6688)

  Внутренние данные object задержки печати

  **Форма вызова [`fdelay_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L6688):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_crcf_print(input__q)
  ```

  **Реализация C:** [fdelay.proto.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-123)

  Источник: [liquid.h:3514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3514) · [LMX adapter: audio.lm2:6674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6674) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [LMX adapter: audio.lm2:6674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6674)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b8408300a7dd4c1e).

  <a id="reading-method-capi_b8408300a7dd4c1e"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\fdelay_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L11948)

  Поместите образец во внутренний buffer object фильтра.

  **Форма вызова [`fdelay_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L11948):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_crcf_push(input__q input__x)
  ```

  **Реализация C:** [fdelay.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-195)

  Источник: [liquid.h:3539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3539) · [LMX adapter: audio.lm2:11940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11940) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [LMX adapter: audio.lm2:11940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11940)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c63465deb3518544).

  <a id="reading-method-capi_c63465deb3518544"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\fdelay_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6695)

  Сбросить внутренние параметры object задержки

  **Форма вызова [`fdelay_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6695):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_crcf_reset(input__q)
  ```

  **Реализация C:** [fdelay.proto.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-112)

  Источник: [liquid.h:3511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3511) · [LMX adapter: audio.lm2:6674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6674) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [LMX adapter: audio.lm2:6674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6674)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_93bcc30acd3f7630).

  <a id="reading-method-capi_93bcc30acd3f7630"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\fdelay_crcf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L11922)

  Установите абсолютную задержку object (количество выборок), игнорируя номинальную задержку фильтра.

  **Форма вызова [`fdelay_crcf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L11922):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_crcf_set_delay(input__q input__delay)
  ```

  **Реализация C:** [fdelay.proto.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-136)

  Источник: [liquid.h:3521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3521) · [LMX adapter: audio.lm2:11913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11913) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [LMX adapter: audio.lm2:11913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11913)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d835e6015a1e17db).

  <a id="reading-method-capi_d835e6015a1e17db"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\fdelay_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L11976)

  Запишите блок выборок во внутренний buffer object фильтра.

  **Форма вызова [`fdelay_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L11976):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_crcf_write(input__q input__x input__n)
  ```

  **Реализация C:** [fdelay.proto.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-213)

  Источник: [liquid.h:3545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3545) · [LMX adapter: audio.lm2:11966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11966) · [liquid.h:3576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3576) · [LMX adapter: audio.lm2:11966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11966)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_def0fe862d65d56f).

  <a id="reading-method-capi_def0fe862d65d56f"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`audio.dsp\fdelay_rrrf_adjust_delay`](../../docs/core_catalog/bindings/audio.lm2#L12021)

  Отрегулируйте абсолютную задержку object (количество выборок) с помощью _delta, игнорируя номинальную задержку фильтра.

  **Форма вызова [`fdelay_rrrf_adjust_delay`](../../docs/core_catalog/bindings/audio.lm2#L12021):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_rrrf_adjust_delay(input__q input__delta)
  ```

  **Реализация C:** [fdelay.proto.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-172)

  Источник: [liquid.h:3526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3526) · [LMX adapter: audio.lm2:12012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12012) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [LMX adapter: audio.lm2:12012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12012)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_906e61a0e3127316).

  <a id="reading-method-capi_906e61a0e3127316"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fdelay_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6732)

  Скопируйте object задержки, включая все внутренние object и состояние.

  **Форма вызова [`fdelay_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6732):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_rrrf_copy(input__q_orig)
  ```

  **Реализация C:** [fdelay.proto.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-86)

  Источник: [liquid.h:3505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3505) · [LMX adapter: audio.lm2:6725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6725) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [LMX adapter: audio.lm2:6725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6725)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1e4f8f5f55d1e8df).

  <a id="reading-method-capi_1e4f8f5f55d1e8df"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fdelay_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L31082)

  Создайте object задержки с максимальным offset и спецификацией фильтра.

  **Форма вызова [`fdelay_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L31082):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_rrrf_create(input__nmax input__m input__npfb)
  ```

  **Реализация C:** [fdelay.proto.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-47)

  Источник: [liquid.h:3492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3492) · [LMX adapter: audio.lm2:31074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31074) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [LMX adapter: audio.lm2:31074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31074)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_38cd6e91c0003ceb).

  <a id="reading-method-capi_38cd6e91c0003ceb"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fdelay_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31102)

  Создайте object задержки с максимальным offset и parameter фильтра по умолчанию (_m = 8, _npfb = 64)

  **Форма вызова [`fdelay_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31102):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_rrrf_create_default(input__nmax)
  ```

  **Реализация C:** [fdelay.proto.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-80)

  Источник: [liquid.h:3500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3500) · [LMX adapter: audio.lm2:31096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31096) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [LMX adapter: audio.lm2:31096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31096)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f0ead471d42df2a3).

  <a id="reading-method-capi_f0ead471d42df2a3"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fdelay_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6754)

  Уничтожить object задержки и освободить всю внутреннюю memory.

  **Форма вызова [`fdelay_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6754):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_rrrf_destroy(input__q)
  ```

  **Реализация C:** [fdelay.proto.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-103)

  Источник: [liquid.h:3508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3508) · [LMX adapter: audio.lm2:6747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6747) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [LMX adapter: audio.lm2:6747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6747)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dd4b689030d9c3a3).

  <a id="reading-method-capi_dd4b689030d9c3a3"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fdelay_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12046)

  Выполнить векторное скалярное произведение внутреннего buffer и коэффициентов фильтра.

  **Форма вызова [`fdelay_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12046):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_rrrf_execute(input__q input__y)
  ```

  **Реализация C:** [fdelay.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-230)

  Источник: [liquid.h:3553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3553) · [LMX adapter: audio.lm2:12038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12038) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [LMX adapter: audio.lm2:12038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12038)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_67baa26218bf9e7b).

  <a id="reading-method-capi_67baa26218bf9e7b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fdelay_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12079)

  Выполнить фильтр на блоке входных выборок; разрешена операция на месте (_x и _y могут указывать на одно и то же место в memory)

  **Форма вызова [`fdelay_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12079):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  **Реализация C:** [fdelay.proto.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-243)

  Источник: [liquid.h:3560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3560) · [LMX adapter: audio.lm2:12066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12066) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [LMX adapter: audio.lm2:12066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12066)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1f02c330f3d9b44c).

  <a id="reading-method-capi_1f02c330f3d9b44c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fdelay_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L6743)

  Получите текущую задержку от object (количество выборок), игнорируя номинальную задержку фильтра.

  **Форма вызова [`fdelay_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L6743):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_rrrf_get_delay(input__q)
  ```

  **Реализация C:** [fdelay.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-131)

  Источник: [liquid.h:3517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3517) · [LMX adapter: audio.lm2:6736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6736) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [LMX adapter: audio.lm2:6736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6736)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dfbd77acb62a6490).

  <a id="reading-method-capi_dfbd77acb62a6490"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fdelay_rrrf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L6779)

  Получите номинальную задержку фильтра (количество выборок)

  **Форма вызова [`fdelay_rrrf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L6779):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_rrrf_get_m(input__q)
  ```

  **Реализация C:** [fdelay.proto.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-182)

  Источник: [liquid.h:3533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3533) · [LMX adapter: audio.lm2:6772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6772) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [LMX adapter: audio.lm2:6772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6772)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0a1600dbb7f89d14).

  <a id="reading-method-capi_0a1600dbb7f89d14"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fdelay_rrrf_get_nmax`](../../docs/core_catalog/bindings/audio.lm2#L6786)

  Получить максимальную задержку, допустимую для object (количество выборок)

  **Форма вызова [`fdelay_rrrf_get_nmax`](../../docs/core_catalog/bindings/audio.lm2#L6786):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_rrrf_get_nmax(input__q)
  ```

  **Реализация C:** [fdelay.proto.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-177)

  Источник: [liquid.h:3530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3530) · [LMX adapter: audio.lm2:6772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6772) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [LMX adapter: audio.lm2:6772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6772)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f5d3a19400269ecc).

  <a id="reading-method-capi_f5d3a19400269ecc"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fdelay_rrrf_get_npfb`](../../docs/core_catalog/bindings/audio.lm2#L6793)

  Получить количество фильтров в банке многофазных фильтров.

  **Форма вызова [`fdelay_rrrf_get_npfb`](../../docs/core_catalog/bindings/audio.lm2#L6793):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_rrrf_get_npfb(input__q)
  ```

  **Реализация C:** [fdelay.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-187)

  Источник: [liquid.h:3536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3536) · [LMX adapter: audio.lm2:6772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6772) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [LMX adapter: audio.lm2:6772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6772)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cb3586be56b16ba8).

  <a id="reading-method-capi_cb3586be56b16ba8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fdelay_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6761)

  Внутренние данные object задержки печати

  **Форма вызова [`fdelay_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6761):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_rrrf_print(input__q)
  ```

  **Реализация C:** [fdelay.proto.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-123)

  Источник: [liquid.h:3514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3514) · [LMX adapter: audio.lm2:6747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6747) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [LMX adapter: audio.lm2:6747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6747)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_75a9aecb875ebba8).

  <a id="reading-method-capi_75a9aecb875ebba8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fdelay_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L12033)

  Поместите образец во внутренний buffer object фильтра.

  **Форма вызова [`fdelay_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L12033):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_rrrf_push(input__q input__x)
  ```

  **Реализация C:** [fdelay.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-195)

  Источник: [liquid.h:3539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3539) · [LMX adapter: audio.lm2:12025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12025) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [LMX adapter: audio.lm2:12025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12025)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2dc2ed487f7690db).

  <a id="reading-method-capi_2dc2ed487f7690db"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fdelay_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6768)

  Сбросить внутренние параметры object задержки

  **Форма вызова [`fdelay_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6768):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_rrrf_reset(input__q)
  ```

  **Реализация C:** [fdelay.proto.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-112)

  Источник: [liquid.h:3511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3511) · [LMX adapter: audio.lm2:6747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6747) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [LMX adapter: audio.lm2:6747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-6747)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_63900a02301f40f2).

  <a id="reading-method-capi_63900a02301f40f2"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fdelay_rrrf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L12008)

  Установите абсолютную задержку object (количество выборок), игнорируя номинальную задержку фильтра.

  **Форма вызова [`fdelay_rrrf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L12008):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_rrrf_set_delay(input__q input__delay)
  ```

  **Реализация C:** [fdelay.proto.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-136)

  Источник: [liquid.h:3521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3521) · [LMX adapter: audio.lm2:11999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11999) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [LMX adapter: audio.lm2:11999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11999)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b9aa3603e2c5e677).

  <a id="reading-method-capi_b9aa3603e2c5e677"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\fdelay_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L12061)

  Запишите блок выборок во внутренний buffer object фильтра.

  **Форма вызова [`fdelay_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L12061):**

  ```lm2
  audio.dsp\liquid_dsp\fdelay_rrrf_write(input__q input__x input__n)
  ```

  **Реализация C:** [fdelay.proto.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffdelay.proto.c&lang=ru#line-213)

  Источник: [liquid.h:3545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3545) · [LMX adapter: audio.lm2:12051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12051) · [liquid.h:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-3571) · [LMX adapter: audio.lm2:12051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-12051)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_019149f6a123761f).

  <a id="reading-method-capi_019149f6a123761f"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

<a id="family-dsp-wdelay"></a>
### Линии задержки

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_delay` | Задержка в числе отсчётов. |
| `_v` | Добавляемый отсчёт либо место для отсчёта, прочитанного после задержки. |

- [`audio.dsp\wdelaycf_copy`](../../docs/core_catalog/bindings/audio.lm2#L31430)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`wdelaycf_copy`](../../docs/core_catalog/bindings/audio.lm2#L31430):**

  ```lm2
  audio.dsp\liquid_dsp\wdelaycf_copy(input__q)
  ```

  **Реализация C:** [wdelay.proto.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=ru#line-87)

  Источник: [liquid.h:1100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1100) · [LMX adapter: audio.lm2:31424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31424) · [liquid.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1134) · [LMX adapter: audio.lm2:31424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31424)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f7aa33eba06c1ebc).

  <a id="reading-method-capi_f7aa33eba06c1ebc"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\wdelaycf_create`](../../docs/core_catalog/bindings/audio.lm2#L30440)

  Создайте object buffer задержки с определенным количеством выборок задержки.

  **Форма вызова [`wdelaycf_create`](../../docs/core_catalog/bindings/audio.lm2#L30440):**

  ```lm2
  audio.dsp\liquid_dsp\wdelaycf_create(input__delay)
  ```

  **Реализация C:** [wdelay.proto.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=ru#line-40)

  Источник: [liquid.h:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1095) · [LMX adapter: audio.lm2:30434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30434) · [liquid.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1134) · [LMX adapter: audio.lm2:30434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30434)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a1c8cf3e32738713).

  <a id="reading-method-capi_a1c8cf3e32738713"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\wdelaycf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31440)

  Уничтожить object buffer задержки, освободив внутреннюю memory

  **Форма вызова [`wdelaycf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31440):**

  ```lm2
  audio.dsp\liquid_dsp\wdelaycf_destroy(input__q)
  ```

  **Реализация C:** [wdelay.proto.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=ru#line-106)

  Источник: [liquid.h:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1110) · [LMX adapter: audio.lm2:31434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31434) · [liquid.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1134) · [LMX adapter: audio.lm2:31434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31434)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_24b9f6abbff6764d).

  <a id="reading-method-capi_24b9f6abbff6764d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\wdelaycf_print`](../../docs/core_catalog/bindings/audio.lm2#L31446)

  Распечатать состояние object buffer задержки на стандартный вывод

  **Форма вызова [`wdelaycf_print`](../../docs/core_catalog/bindings/audio.lm2#L31446):**

  ```lm2
  audio.dsp\liquid_dsp\wdelaycf_print(input__q)
  ```

  **Реализация C:** [wdelay.proto.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=ru#line-117)

  Источник: [liquid.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1113) · [LMX adapter: audio.lm2:31434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31434) · [liquid.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1134) · [LMX adapter: audio.lm2:31434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31434)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e83d650f9bba56c9).

  <a id="reading-method-capi_e83d650f9bba56c9"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\wdelaycf_push`](../../docs/core_catalog/bindings/audio.lm2#L26447)

  Поместите новый сэмпл в object buffer задержки.

  **Форма вызова [`wdelaycf_push`](../../docs/core_catalog/bindings/audio.lm2#L26447):**

  ```lm2
  audio.dsp\liquid_dsp\wdelaycf_push(input__q input__v)
  ```

  **Реализация C:** [wdelay.proto.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=ru#line-145)

  Источник: [liquid.h:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1126) · [LMX adapter: audio.lm2:26439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26439) · [liquid.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1134) · [LMX adapter: audio.lm2:26439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26439)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_685cc2201c76eb31).

  <a id="reading-method-capi_685cc2201c76eb31"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\wdelaycf_read`](../../docs/core_catalog/bindings/audio.lm2#L26460)

  Считайте отложенную выборку в начале buffer и сохраните ее в выходном pointer.

  **Форма вызова [`wdelaycf_read`](../../docs/core_catalog/bindings/audio.lm2#L26460):**

  ```lm2
  audio.dsp\liquid_dsp\wdelaycf_read(input__q input__v)
  ```

  **Реализация C:** [wdelay.proto.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=ru#line-134)

  Источник: [liquid.h:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1119) · [LMX adapter: audio.lm2:26452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26452) · [liquid.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1134) · [LMX adapter: audio.lm2:26452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26452)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_40a656aca3639013).

  <a id="reading-method-capi_40a656aca3639013"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\wdelaycf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L26473)

  Воссоздать object buffer задержки, отрегулировав размер задержки, сохранив внутреннее состояние object.

  **Форма вызова [`wdelaycf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L26473):**

  ```lm2
  audio.dsp\liquid_dsp\wdelaycf_recreate(input__q input__delay)
  ```

  **Реализация C:** [wdelay.proto.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=ru#line-61)

  Источник: [liquid.h:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1103) · [LMX adapter: audio.lm2:26465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26465) · [liquid.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1134) · [LMX adapter: audio.lm2:26465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26465)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f92b5f2df3e96359).

  <a id="reading-method-capi_f92b5f2df3e96359"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\wdelaycf_reset`](../../docs/core_catalog/bindings/audio.lm2#L31452)

  Сбросить внутреннее состояние object

  **Форма вызова [`wdelaycf_reset`](../../docs/core_catalog/bindings/audio.lm2#L31452):**

  ```lm2
  audio.dsp\liquid_dsp\wdelaycf_reset(input__q)
  ```

  **Реализация C:** [wdelay.proto.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=ru#line-124)

  Источник: [liquid.h:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1116) · [LMX adapter: audio.lm2:31434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31434) · [liquid.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1134) · [LMX adapter: audio.lm2:31434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31434)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d5f158aa41e2e271).

  <a id="reading-method-capi_d5f158aa41e2e271"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\wdelayf_copy`](../../docs/core_catalog/bindings/audio.lm2#L31463)

  Копирует объект вместе с его состоянием и вложенными объектами.

  **Форма вызова [`wdelayf_copy`](../../docs/core_catalog/bindings/audio.lm2#L31463):**

  ```lm2
  audio.dsp\liquid_dsp\wdelayf_copy(input__q)
  ```

  <a id="worked-capi_c22740442f4b9d11"></a>
  **Пример на LMX · `wdelayf_copy`**

  Соберём входные данные для `wdelayf_copy` в одном описании метода.

  ```lm2
  ReadWdelayfCopy:
      _q :audio.dsp\liquid_dsp\wdelayf
      return: audio.dsp\liquid_dsp\wdelayf
      run:
          return: audio.dsp\liquid_dsp\wdelayf_copy(_q)
  ```

  При вызове `run` получим значение типа `wdelayf`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [wdelay.proto.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=ru#line-87)

  Источник: [liquid.h:1100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1100) · [LMX adapter: audio.lm2:31457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31457) · [liquid.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1133) · [LMX adapter: audio.lm2:31457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31457)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c22740442f4b9d11).

  <a id="reading-method-capi_c22740442f4b9d11"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\wdelayf_create`](../../docs/core_catalog/bindings/audio.lm2#L30450)

  Создайте object buffer задержки с определенным количеством выборок задержки.

  **Форма вызова [`wdelayf_create`](../../docs/core_catalog/bindings/audio.lm2#L30450):**

  ```lm2
  audio.dsp\liquid_dsp\wdelayf_create(input__delay)
  ```

  **Реализация C:** [wdelay.proto.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=ru#line-40)

  Источник: [liquid.h:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1095) · [LMX adapter: audio.lm2:30444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30444) · [liquid.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1133) · [LMX adapter: audio.lm2:30444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30444)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c8ed0d0658420081).

  <a id="reading-method-capi_c8ed0d0658420081"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\wdelayf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31473)

  Уничтожить object buffer задержки, освободив внутреннюю memory

  **Форма вызова [`wdelayf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31473):**

  ```lm2
  audio.dsp\liquid_dsp\wdelayf_destroy(input__q)
  ```

  **Реализация C:** [wdelay.proto.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=ru#line-106)

  Источник: [liquid.h:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1110) · [LMX adapter: audio.lm2:31467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31467) · [liquid.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1133) · [LMX adapter: audio.lm2:31467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31467)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6367d750c983815d).

  <a id="reading-method-capi_6367d750c983815d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\wdelayf_print`](../../docs/core_catalog/bindings/audio.lm2#L31479)

  Распечатать состояние object buffer задержки на стандартный вывод

  **Форма вызова [`wdelayf_print`](../../docs/core_catalog/bindings/audio.lm2#L31479):**

  ```lm2
  audio.dsp\liquid_dsp\wdelayf_print(input__q)
  ```

  **Реализация C:** [wdelay.proto.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=ru#line-117)

  Источник: [liquid.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1113) · [LMX adapter: audio.lm2:31467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31467) · [liquid.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1133) · [LMX adapter: audio.lm2:31467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31467)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5cdff32b94457a17).

  <a id="reading-method-capi_5cdff32b94457a17"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\wdelayf_push`](../../docs/core_catalog/bindings/audio.lm2#L26486)

  Поместите новый сэмпл в object buffer задержки.

  **Форма вызова [`wdelayf_push`](../../docs/core_catalog/bindings/audio.lm2#L26486):**

  ```lm2
  audio.dsp\liquid_dsp\wdelayf_push(input__q input__v)
  ```

  **Реализация C:** [wdelay.proto.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=ru#line-145)

  Источник: [liquid.h:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1126) · [LMX adapter: audio.lm2:26478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26478) · [liquid.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1133) · [LMX adapter: audio.lm2:26478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26478)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0054c82a72042ecc).

  <a id="reading-method-capi_0054c82a72042ecc"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\wdelayf_read`](../../docs/core_catalog/bindings/audio.lm2#L26499)

  Считайте отложенную выборку в начале buffer и сохраните ее в выходном pointer.

  **Форма вызова [`wdelayf_read`](../../docs/core_catalog/bindings/audio.lm2#L26499):**

  ```lm2
  audio.dsp\liquid_dsp\wdelayf_read(input__q input__v)
  ```

  **Реализация C:** [wdelay.proto.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=ru#line-134)

  Источник: [liquid.h:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1119) · [LMX adapter: audio.lm2:26491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26491) · [liquid.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1133) · [LMX adapter: audio.lm2:26491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26491)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8ba5fcd6ffc256c3).

  <a id="reading-method-capi_8ba5fcd6ffc256c3"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\wdelayf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L26512)

  Воссоздать object buffer задержки, отрегулировав размер задержки, сохранив внутреннее состояние object.

  **Форма вызова [`wdelayf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L26512):**

  ```lm2
  audio.dsp\liquid_dsp\wdelayf_recreate(input__q input__delay)
  ```

  **Реализация C:** [wdelay.proto.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=ru#line-61)

  Источник: [liquid.h:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1103) · [LMX adapter: audio.lm2:26504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26504) · [liquid.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1133) · [LMX adapter: audio.lm2:26504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-26504)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a268efebe1e21128).

  <a id="reading-method-capi_a268efebe1e21128"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\wdelayf_reset`](../../docs/core_catalog/bindings/audio.lm2#L31485)

  Сбросить внутреннее состояние object

  **Форма вызова [`wdelayf_reset`](../../docs/core_catalog/bindings/audio.lm2#L31485):**

  ```lm2
  audio.dsp\liquid_dsp\wdelayf_reset(input__q)
  ```

  **Реализация C:** [wdelay.proto.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwdelay.proto.c&lang=ru#line-124)

  Источник: [liquid.h:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1116) · [LMX adapter: audio.lm2:31467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31467) · [liquid.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-1133) · [LMX adapter: audio.lm2:31467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31467)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_04346e2153b38eba).

  <a id="reading-method-capi_04346e2153b38eba"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
