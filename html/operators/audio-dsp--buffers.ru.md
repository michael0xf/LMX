# Буферы и задержки

Буферы и задержки — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

Кольцевой буфер разделяет запись и чтение потока. Скользящее окно сохраняет последние отсчёты, а линия задержки возвращает их с заданным смещением. Размер объекта определяет доступную историю.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L3835) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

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

- [`audio\dsp\cbuffercf_copy`](../../docs/core_catalog/bindings/audio.lm2#L4515)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_copy(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:913](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L913) · [liquid.h:984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L984)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2a6e282033f8c7a1).

- [`audio\dsp\cbuffercf_create`](../../docs/core_catalog/bindings/audio.lm2#L30296)

  Создайте object кольцевого buffer определенной максимальной длины хранения.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_create(_max_size := input__max_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:901](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L901) · [liquid.h:984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L984)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8255bf0861e2800a).

- [`audio\dsp\cbuffercf_create_max`](../../docs/core_catalog/bindings/audio.lm2#L30273)

  Создайте object кольцевого buffer определенного максимального размера storage и укажите максимальное количество элементов, которые можно прочитать в любой момент времени.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_create_max(_max_size := input__max_size; _max_read := input__max_read)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:905](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L905) · [liquid.h:984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L984)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2b11b1844a8d2030).

- [`audio\dsp\cbuffercf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L4525)

  Уничтожить object cbuffer, освободив всю внутреннюю memory.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_destroy(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:916](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L916) · [liquid.h:984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L984)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_628a8035a81beefe).

- [`audio\dsp\cbuffercf_is_empty`](../../docs/core_catalog/bindings/audio.lm2#L4531)

  flag возврата, указывающий, пуст ли buffer или нет.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_is_empty(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:937](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L937) · [liquid.h:984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L984)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d0204d5777fb3a45).

- [`audio\dsp\cbuffercf_is_full`](../../docs/core_catalog/bindings/audio.lm2#L4537)

  flag возврата, указывающий, заполнен buffer или нет.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_is_full(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:940](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L940) · [liquid.h:984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L984)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e4e8920738c82012).

- [`audio\dsp\cbuffercf_max_read`](../../docs/core_catalog/bindings/audio.lm2#L4559)

  Получите максимальное количество элементов, которые вы можете прочитать одновременно

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_max_read(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:931](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L931) · [liquid.h:984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L984)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1f90305b1aab4716).

- [`audio\dsp\cbuffercf_max_size`](../../docs/core_catalog/bindings/audio.lm2#L4565)

  Получите максимальное количество элементов, которые может содержать buffer.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_max_size(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:928](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L928) · [liquid.h:984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L984)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a67cb9047bf79447).

- [`audio\dsp\cbuffercf_pop`](../../docs/core_catalog/bindings/audio.lm2#L12843)

  Удалите и верните один элемент из buffer, установив значение выходной выборки, на которую указывает _v.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_pop(_q := input__q; _v := input__v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:957](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L957) · [liquid.h:984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L984)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d77e0cd99c35de6e).

- [`audio\dsp\cbuffercf_print`](../../docs/core_catalog/bindings/audio.lm2#L4543)

  Распечатать свойства object cbuffer на стандартный вывод

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_print(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:919](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L919) · [liquid.h:984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L984)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_02bbb342ee0afb76).

- [`audio\dsp\cbuffercf_push`](../../docs/core_catalog/bindings/audio.lm2#L12830)

  Записать один образец в buffer

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_push(_q := input__q; _v := input__v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:943](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L943) · [liquid.h:984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L984)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_db2a08d8b75b9abf).

- [`audio\dsp\cbuffercf_read`](../../docs/core_catalog/bindings/audio.lm2#L12889)

  Прочитайте содержимое buffer, вернув pointer на линеаризованный array; обратите внимание, что возвращаемый pointer действителен только до тех пор, пока не будет выполнена другая операция с object кольцевого buffer.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_read(_q := input__q; _num_requested := input__num_requested; _v := input__v; _num_read := input__num_read)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:964](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L964) · [liquid.h:984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L984)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_188dad38f27b212f).

- [`audio\dsp\cbuffercf_release`](../../docs/core_catalog/bindings/audio.lm2#L12871)

  Освободить _n выборок из buffer

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_release(_q := input__q; _n := input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:976](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L976) · [liquid.h:984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L984)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6eec88032bbb1e13).

- [`audio\dsp\cbuffercf_reset`](../../docs/core_catalog/bindings/audio.lm2#L4549)

  Очистить внутренний buffer

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_reset(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:922](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L922) · [liquid.h:984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L984)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dcd280480883817f).

- [`audio\dsp\cbuffercf_size`](../../docs/core_catalog/bindings/audio.lm2#L4571)

  Получить количество элементов, находящихся в настоящее время в buffer

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_size(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:925](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L925) · [liquid.h:984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L984)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d3d401664772f1f1).

- [`audio\dsp\cbuffercf_space_available`](../../docs/core_catalog/bindings/audio.lm2#L4577)

  Получить количество доступных слотов (max_size - размер)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_space_available(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:934](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L934) · [liquid.h:984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L984)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_379f59a12c49c07f).

- [`audio\dsp\cbuffercf_write`](../../docs/core_catalog/bindings/audio.lm2#L12858)

  Записать блок семплов в buffer

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_write(_q := input__q; _v := input__v; _n := input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:949](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L949) · [liquid.h:984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L984)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cedeb821ab3a0f84).

- [`audio\dsp\cbufferf_copy`](../../docs/core_catalog/bindings/audio.lm2#L4588)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_copy(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:913](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L913) · [liquid.h:983](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L983)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_90800434b2b57cd5).

- [`audio\dsp\cbufferf_create`](../../docs/core_catalog/bindings/audio.lm2#L30306)

  Создайте object кольцевого buffer определенной максимальной длины хранения.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_create(_max_size := input__max_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:901](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L901) · [liquid.h:983](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L983)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_da09f298810cda04).

- [`audio\dsp\cbufferf_create_max`](../../docs/core_catalog/bindings/audio.lm2#L30286)

  Создайте object кольцевого buffer определенного максимального размера storage и укажите максимальное количество элементов, которые можно прочитать в любой момент времени.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_create_max(_max_size := input__max_size; _max_read := input__max_read)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:905](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L905) · [liquid.h:983](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L983)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fecbbde441e6261e).

- [`audio\dsp\cbufferf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L4598)

  Уничтожить object cbuffer, освободив всю внутреннюю memory.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_destroy(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:916](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L916) · [liquid.h:983](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L983)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b3fbbe64a1b778b3).

- [`audio\dsp\cbufferf_is_empty`](../../docs/core_catalog/bindings/audio.lm2#L4604)

  flag возврата, указывающий, пуст ли buffer или нет.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_is_empty(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:937](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L937) · [liquid.h:983](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L983)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f6298fe374db60c0).

- [`audio\dsp\cbufferf_is_full`](../../docs/core_catalog/bindings/audio.lm2#L4610)

  flag возврата, указывающий, заполнен buffer или нет.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_is_full(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:940](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L940) · [liquid.h:983](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L983)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3610c56140dfc24e).

- [`audio\dsp\cbufferf_max_read`](../../docs/core_catalog/bindings/audio.lm2#L4632)

  Получите максимальное количество элементов, которые вы можете прочитать одновременно

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_max_read(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:931](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L931) · [liquid.h:983](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L983)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_120c67f94a4437c6).

- [`audio\dsp\cbufferf_max_size`](../../docs/core_catalog/bindings/audio.lm2#L4638)

  Получите максимальное количество элементов, которые может содержать buffer.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_max_size(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:928](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L928) · [liquid.h:983](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L983)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ad107cc97fcffc2a).

- [`audio\dsp\cbufferf_pop`](../../docs/core_catalog/bindings/audio.lm2#L12915)

  Удалите и верните один элемент из buffer, установив значение выходной выборки, на которую указывает _v.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_pop(_q := input__q; _v := input__v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:957](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L957) · [liquid.h:983](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L983)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a5299eb97983cc30).

- [`audio\dsp\cbufferf_print`](../../docs/core_catalog/bindings/audio.lm2#L4616)

  Распечатать свойства object cbuffer на стандартный вывод

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_print(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:919](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L919) · [liquid.h:983](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L983)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8516436bc05db3fa).

- [`audio\dsp\cbufferf_push`](../../docs/core_catalog/bindings/audio.lm2#L12902)

  Записать один образец в buffer

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_push(_q := input__q; _v := input__v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:943](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L943) · [liquid.h:983](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L983)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a3879c0752d35272).

- [`audio\dsp\cbufferf_read`](../../docs/core_catalog/bindings/audio.lm2#L12961)

  Прочитайте содержимое buffer, вернув pointer на линеаризованный array; обратите внимание, что возвращаемый pointer действителен только до тех пор, пока не будет выполнена другая операция с object кольцевого buffer.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_read(_q := input__q; _num_requested := input__num_requested; _v := input__v; _num_read := input__num_read)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:964](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L964) · [liquid.h:983](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L983)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_12e696a17d98cc49).

- [`audio\dsp\cbufferf_release`](../../docs/core_catalog/bindings/audio.lm2#L12943)

  Освободить _n выборок из buffer

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_release(_q := input__q; _n := input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:976](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L976) · [liquid.h:983](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L983)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a239bbd9c2e33e2a).

- [`audio\dsp\cbufferf_reset`](../../docs/core_catalog/bindings/audio.lm2#L4622)

  Очистить внутренний buffer

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_reset(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:922](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L922) · [liquid.h:983](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L983)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6ddd878fd940f3cb).

- [`audio\dsp\cbufferf_size`](../../docs/core_catalog/bindings/audio.lm2#L4644)

  Получить количество элементов, находящихся в настоящее время в buffer

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_size(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:925](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L925) · [liquid.h:983](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L983)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a17d209e9a48d225).

- [`audio\dsp\cbufferf_space_available`](../../docs/core_catalog/bindings/audio.lm2#L4650)

  Получить количество доступных слотов (max_size - размер)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_space_available(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:934](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L934) · [liquid.h:983](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L983)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ff4bda4d279bdfd9).

- [`audio\dsp\cbufferf_write`](../../docs/core_catalog/bindings/audio.lm2#L12930)

  Записать блок семплов в buffer

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_write(_q := input__q; _v := input__v; _n := input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:949](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L949) · [liquid.h:983](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L983)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7ced643a251dc0cb).

<a id="family-dsp-fdelay"></a>
### Дробная задержка

| Аргументы | Назначение и использование |
| --- | --- |
| `_q`, `_q_orig` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y`, `_n` | Входные `_x` и выходные `_y` отсчёты; блочные формы обрабатывают `_n` элементов. |
| `_nmax`, `_delay`, `_delta` | Максимальная задержка, установленная задержка и её изменение в отсчётах. |
| `_m`, `_npfb` | Полудлина фильтра и число фаз, используемых для дробной задержки. |

- [`audio\dsp\fdelay_crcf_adjust_delay`](../../docs/core_catalog/bindings/audio.lm2#L14308)

  Отрегулируйте абсолютную задержку object (количество выборок) с помощью _delta, игнорируя номинальную задержку фильтра.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_adjust_delay(_q := input__q; _delta := input__delta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3526](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3526) · [liquid.h:3576](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3576)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5ac5b598a81cbfed).

- [`audio\dsp\fdelay_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5502)

  Скопируйте object задержки, включая все внутренние object и состояние.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_copy(_q_orig := input__q_orig)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3505](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3505) · [liquid.h:3576](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3576)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fab8391c2151bc4d).

- [`audio\dsp\fdelay_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L30537)

  Создайте object задержки с максимальным offset и спецификацией фильтра.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_create(_nmax := input__nmax; _m := input__m; _npfb := input__npfb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3492](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3492) · [liquid.h:3576](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3576)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f51c24385c68574b).

- [`audio\dsp\fdelay_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30561)

  Создайте object задержки с максимальным offset и parameter фильтра по умолчанию (_m = 8, _npfb = 64)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_create_default(_nmax := input__nmax)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3500](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3500) · [liquid.h:3576](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3576)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c8a6acf20e95ca0f).

- [`audio\dsp\fdelay_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5522)

  Уничтожить object задержки и освободить всю внутреннюю memory.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_destroy(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3508](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3508) · [liquid.h:3576](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3576)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f102d26f05bf7e5e).

- [`audio\dsp\fdelay_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14321)

  Выполнить векторное скалярное произведение внутреннего buffer и коэффициентов фильтра.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_execute(_q := input__q; _y := input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3553](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3553) · [liquid.h:3576](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3576)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_486487877a80f9ff).

- [`audio\dsp\fdelay_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14354)

  Выполнить фильтр на блоке входных выборок; разрешена операция на месте (_x и _y могут указывать на одно и то же место в memory)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_execute_block(_q := input__q; _x := input__x; _n := input__n; _y := input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3560](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3560) · [liquid.h:3576](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3576)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f951f40d1964f98f).

- [`audio\dsp\fdelay_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L5512)

  Получите текущую задержку от object (количество выборок), игнорируя номинальную задержку фильтра.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_get_delay(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3517](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3517) · [liquid.h:3576](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3576)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f03f1bca5ec48ec5).

- [`audio\dsp\fdelay_crcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L5544)

  Получите номинальную задержку фильтра (количество выборок)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_get_m(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3533](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3533) · [liquid.h:3576](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3576)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d75c3b8ef9f52252).

- [`audio\dsp\fdelay_crcf_get_nmax`](../../docs/core_catalog/bindings/audio.lm2#L5550)

  Получить максимальную задержку, допустимую для object (количество выборок)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_get_nmax(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3530](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3530) · [liquid.h:3576](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3576)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_17b2035bf7e3eba8).

- [`audio\dsp\fdelay_crcf_get_npfb`](../../docs/core_catalog/bindings/audio.lm2#L5556)

  Получить количество фильтров в банке многофазных фильтров.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_get_npfb(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3536](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3536) · [liquid.h:3576](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3576)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d1466dbacfaa85e2).

- [`audio\dsp\fdelay_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L5528)

  Внутренние данные object задержки печати

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_print(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3514](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3514) · [liquid.h:3576](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3576)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b8408300a7dd4c1e).

- [`audio\dsp\fdelay_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L14283)

  Поместите образец во внутренний buffer object фильтра.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_push(_q := input__q; _x := input__x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3539](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3539) · [liquid.h:3576](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3576)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c63465deb3518544).

- [`audio\dsp\fdelay_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5534)

  Сбросить внутренние параметры object задержки

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_reset(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3511](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3511) · [liquid.h:3576](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3576)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_93bcc30acd3f7630).

- [`audio\dsp\fdelay_crcf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L14296)

  Установите абсолютную задержку object (количество выборок), игнорируя номинальную задержку фильтра.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_set_delay(_q := input__q; _delay := input__delay)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3521](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3521) · [liquid.h:3576](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3576)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d835e6015a1e17db).

- [`audio\dsp\fdelay_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L14336)

  Запишите блок выборок во внутренний buffer object фильтра.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_write(_q := input__q; _x := input__x; _n := input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3545](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3545) · [liquid.h:3576](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3576)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_def0fe862d65d56f).

- [`audio\dsp\fdelay_rrrf_adjust_delay`](../../docs/core_catalog/bindings/audio.lm2#L14379)

  Отрегулируйте абсолютную задержку object (количество выборок) с помощью _delta, игнорируя номинальную задержку фильтра.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_adjust_delay(_q := input__q; _delta := input__delta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3526](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3526) · [liquid.h:3571](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3571)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_906e61a0e3127316).

- [`audio\dsp\fdelay_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5567)

  Скопируйте object задержки, включая все внутренние object и состояние.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_copy(_q_orig := input__q_orig)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3505](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3505) · [liquid.h:3571](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3571)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1e4f8f5f55d1e8df).

- [`audio\dsp\fdelay_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L30551)

  Создайте object задержки с максимальным offset и спецификацией фильтра.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_create(_nmax := input__nmax; _m := input__m; _npfb := input__npfb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3492](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3492) · [liquid.h:3571](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3571)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_38cd6e91c0003ceb).

- [`audio\dsp\fdelay_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30571)

  Создайте object задержки с максимальным offset и parameter фильтра по умолчанию (_m = 8, _npfb = 64)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_create_default(_nmax := input__nmax)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3500](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3500) · [liquid.h:3571](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3571)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f0ead471d42df2a3).

- [`audio\dsp\fdelay_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5587)

  Уничтожить object задержки и освободить всю внутреннюю memory.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_destroy(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3508](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3508) · [liquid.h:3571](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3571)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dd4b689030d9c3a3).

- [`audio\dsp\fdelay_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14404)

  Выполнить векторное скалярное произведение внутреннего buffer и коэффициентов фильтра.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_execute(_q := input__q; _y := input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3553](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3553) · [liquid.h:3571](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3571)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_67baa26218bf9e7b).

- [`audio\dsp\fdelay_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14437)

  Выполнить фильтр на блоке входных выборок; разрешена операция на месте (_x и _y могут указывать на одно и то же место в memory)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_execute_block(_q := input__q; _x := input__x; _n := input__n; _y := input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3560](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3560) · [liquid.h:3571](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3571)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1f02c330f3d9b44c).

- [`audio\dsp\fdelay_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L5577)

  Получите текущую задержку от object (количество выборок), игнорируя номинальную задержку фильтра.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_get_delay(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3517](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3517) · [liquid.h:3571](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3571)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dfbd77acb62a6490).

- [`audio\dsp\fdelay_rrrf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L5609)

  Получите номинальную задержку фильтра (количество выборок)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_get_m(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3533](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3533) · [liquid.h:3571](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3571)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0a1600dbb7f89d14).

- [`audio\dsp\fdelay_rrrf_get_nmax`](../../docs/core_catalog/bindings/audio.lm2#L5615)

  Получить максимальную задержку, допустимую для object (количество выборок)

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_get_nmax(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3530](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3530) · [liquid.h:3571](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3571)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f5d3a19400269ecc).

- [`audio\dsp\fdelay_rrrf_get_npfb`](../../docs/core_catalog/bindings/audio.lm2#L5621)

  Получить количество фильтров в банке многофазных фильтров.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_get_npfb(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3536](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3536) · [liquid.h:3571](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3571)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cb3586be56b16ba8).

- [`audio\dsp\fdelay_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L5593)

  Внутренние данные object задержки печати

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_print(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3514](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3514) · [liquid.h:3571](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3571)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_75a9aecb875ebba8).

- [`audio\dsp\fdelay_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L14391)

  Поместите образец во внутренний buffer object фильтра.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_push(_q := input__q; _x := input__x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3539](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3539) · [liquid.h:3571](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3571)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2dc2ed487f7690db).

- [`audio\dsp\fdelay_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5599)

  Сбросить внутренние параметры object задержки

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_reset(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3511](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3511) · [liquid.h:3571](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3571)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_63900a02301f40f2).

- [`audio\dsp\fdelay_rrrf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L14367)

  Установите абсолютную задержку object (количество выборок), игнорируя номинальную задержку фильтра.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_set_delay(_q := input__q; _delay := input__delay)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3521](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3521) · [liquid.h:3571](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3571)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b9aa3603e2c5e677).

- [`audio\dsp\fdelay_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L14419)

  Запишите блок выборок во внутренний buffer object фильтра.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_write(_q := input__q; _x := input__x; _n := input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3545](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3545) · [liquid.h:3571](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3571)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_019149f6a123761f).

<a id="family-dsp-wdelay"></a>
### Линии задержки

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_delay` | Задержка в числе отсчётов. |
| `_v` | Добавляемый отсчёт либо место для отсчёта, прочитанного после задержки. |

- [`audio\dsp\wdelaycf_copy`](../../docs/core_catalog/bindings/audio.lm2#L11286)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\wdelaycf_copy(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1100](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1100) · [liquid.h:1134](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1134)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f7aa33eba06c1ebc).

- [`audio\dsp\wdelaycf_create`](../../docs/core_catalog/bindings/audio.lm2#L29881)

  Создайте object buffer задержки с определенным количеством выборок задержки.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\wdelaycf_create(_delay := input__delay)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1095](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1095) · [liquid.h:1134](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1134)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a1c8cf3e32738713).

- [`audio\dsp\wdelaycf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L11296)

  Уничтожить object buffer задержки, освободив внутреннюю memory

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\wdelaycf_destroy(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1110](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1110) · [liquid.h:1134](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1134)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_24b9f6abbff6764d).

- [`audio\dsp\wdelaycf_print`](../../docs/core_catalog/bindings/audio.lm2#L11302)

  Распечатать состояние object buffer задержки на стандартный вывод

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\wdelaycf_print(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1113](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1113) · [liquid.h:1134](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1134)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e83d650f9bba56c9).

- [`audio\dsp\wdelaycf_push`](../../docs/core_catalog/bindings/audio.lm2#L22476)

  Поместите новый сэмпл в object buffer задержки.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\wdelaycf_push(_q := input__q; _v := input__v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1126](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1126) · [liquid.h:1134](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1134)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_685cc2201c76eb31).

- [`audio\dsp\wdelaycf_read`](../../docs/core_catalog/bindings/audio.lm2#L22489)

  Считайте отложенную выборку в начале buffer и сохраните ее в выходном pointer.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\wdelaycf_read(_q := input__q; _v := input__v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1119](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1119) · [liquid.h:1134](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1134)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_40a656aca3639013).

- [`audio\dsp\wdelaycf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L22502)

  Воссоздать object buffer задержки, отрегулировав размер задержки, сохранив внутреннее состояние object.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\wdelaycf_recreate(_q := input__q; _delay := input__delay)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1103](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1103) · [liquid.h:1134](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1134)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f92b5f2df3e96359).

- [`audio\dsp\wdelaycf_reset`](../../docs/core_catalog/bindings/audio.lm2#L11308)

  Сбросить внутреннее состояние object

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\wdelaycf_reset(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1116](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1116) · [liquid.h:1134](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1134)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d5f158aa41e2e271).

- [`audio\dsp\wdelayf_copy`](../../docs/core_catalog/bindings/audio.lm2#L11319)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\wdelayf_copy(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1100](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1100) · [liquid.h:1133](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1133)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c22740442f4b9d11).

- [`audio\dsp\wdelayf_create`](../../docs/core_catalog/bindings/audio.lm2#L29891)

  Создайте object buffer задержки с определенным количеством выборок задержки.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\wdelayf_create(_delay := input__delay)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1095](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1095) · [liquid.h:1133](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1133)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c8ed0d0658420081).

- [`audio\dsp\wdelayf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L11329)

  Уничтожить object buffer задержки, освободив внутреннюю memory

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\wdelayf_destroy(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1110](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1110) · [liquid.h:1133](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1133)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6367d750c983815d).

- [`audio\dsp\wdelayf_print`](../../docs/core_catalog/bindings/audio.lm2#L11335)

  Распечатать состояние object buffer задержки на стандартный вывод

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\wdelayf_print(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1113](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1113) · [liquid.h:1133](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1133)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5cdff32b94457a17).

- [`audio\dsp\wdelayf_push`](../../docs/core_catalog/bindings/audio.lm2#L22515)

  Поместите новый сэмпл в object buffer задержки.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\wdelayf_push(_q := input__q; _v := input__v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1126](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1126) · [liquid.h:1133](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1133)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0054c82a72042ecc).

- [`audio\dsp\wdelayf_read`](../../docs/core_catalog/bindings/audio.lm2#L22528)

  Считайте отложенную выборку в начале buffer и сохраните ее в выходном pointer.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\wdelayf_read(_q := input__q; _v := input__v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1119](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1119) · [liquid.h:1133](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1133)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8ba5fcd6ffc256c3).

- [`audio\dsp\wdelayf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L22541)

  Воссоздать object buffer задержки, отрегулировав размер задержки, сохранив внутреннее состояние object.

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\wdelayf_recreate(_q := input__q; _delay := input__delay)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1103](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1103) · [liquid.h:1133](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1133)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a268efebe1e21128).

- [`audio\dsp\wdelayf_reset`](../../docs/core_catalog/bindings/audio.lm2#L11341)

  Сбросить внутреннее состояние object

  **Форма вызова:**

  ```lm2
  audio\dsp\liquid_dsp\wdelayf_reset(_q := input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:1116](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1116) · [liquid.h:1133](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1133)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_04346e2153b38eba).

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
