# Фильтры — 2

Фильтры — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

IIR-фильтр использует обратную связь и сохраняет внутреннее состояние. Варианты SOS представляют его каскадом секций второго порядка; фильтры порядковых статистик выбирают результат из окна отсчётов. Подготовьте объект один раз для последовательной обработки потока.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L3835) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-filters"></a>
## Фильтры

Проектирование фильтров и обработка последовательностей отсчётов.


<a id="family-dsp-iirdecim"></a>
### Децимация с IIR-фильтром

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y`, `_n` | Один выходной отсчёт требует M входных. В `execute_block` `_n` — число выходных: вход `_n×M`, выход `_n`. |
| `_b`, `_nb`, `_a`, `_na` | Коэффициенты числителя и знаменателя IIR с отдельными длинами `_nb` и `_na`. |
| `_M` | Целочисленный коэффициент изменения частоты. |
| `_ftype` | Тип прототипа; в импульсных фильтрах `_k` — отсчётов на символ, `_m` — задержка в символах, `_beta` — roll-off, `_dt`/`_mu` — дробное смещение отсчёта. |
| `_fc`, `_f0`, `_as`, `_ap` | Частота/полоса нормированы к частоте дискретизации; подавление `_as`/`_As` и неравномерность `_ap` задаются в dB. |

- [`audio\dsp\iirdecim_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7259)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`iirdecim_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7259):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_cccf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4704](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4704) · [liquid.h:4750](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4750)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f951827394502537).

- [`audio\dsp\iirdecim_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L28215)

  Создайте бесконечный дециматор импульсной характеристики из внешних коэффициентов. Обратите внимание, что количество коэффициентов прямой и обратной связи не обязательно должно быть равным, но они должны быть ненулевыми. Более того, первый коэффициент обратной связи \(a_0\) не может быть равен нулю, иначе фильтр будет недействителен, поскольку это значение вычитается из всех коэффициентов. По соображениям стабильности количество коэффициентов не должно превышать примерно 8 для чисел с плавающей запятой single precision.

  **Форма вызова [`iirdecim_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L28215):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_cccf_create(input__M input__b input__nb input__a input__na)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4657](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4657) · [liquid.h:4750](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4750)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0d0772737af82254).

- [`audio\dsp\iirdecim_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L29797)

  Создайте object дециматора с прототипом Баттерворта по умолчанию.

  **Форма вызова [`iirdecim_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L29797):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_cccf_create_default(input__M input__order)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4677](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4677) · [liquid.h:4750](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4750)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ec41918f1e88f498).

- [`audio\dsp\iirdecim_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L27187)

  Создайте дециматор IIR из прототипа.

  **Форма вызова [`iirdecim_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L27187):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_cccf_create_prototype(input__M input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4683](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4683) · [liquid.h:4750](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4750)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ead4581a7806ead8).

- [`audio\dsp\iirdecim_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7269)

  Уничтожить object дециматора и освободить внутреннюю memory

  **Форма вызова [`iirdecim_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7269):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_cccf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4707](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4707) · [liquid.h:4750](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4750)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_184e465fd2afb17e).

- [`audio\dsp\iirdecim_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17057)

  Выполнить дециматор на входных выборках _M

  **Форма вызова [`iirdecim_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17057):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_cccf_execute(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4716](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4716) · [liquid.h:4750](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4750)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f4b8b1a51f239353).

- [`audio\dsp\iirdecim_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17074)

  Выполнить дециматор на блоке входных выборок _n*_M

  **Форма вызова [`iirdecim_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17074):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_cccf_execute_block(input__q input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4724](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4724) · [liquid.h:4750](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4750)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_50a3c8ab8e5e21d3).

- [`audio\dsp\iirdecim_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17042)

  Вычислить и вернуть групповую задержку object

  **Форма вызова [`iirdecim_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17042):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_cccf_groupdelay(input__q input__fc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4734](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4734) · [liquid.h:4750](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4750)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_75589827200d679b).

- [`audio\dsp\iirdecim_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7275)

  Распечатать внутренние данные object дециматора

  **Форма вызова [`iirdecim_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7275):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_cccf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4710](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4710) · [liquid.h:4750](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4750)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_35416d1127c0cc83).

- [`audio\dsp\iirdecim_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7281)

  Сбросить object дециматора

  **Форма вызова [`iirdecim_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7281):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_cccf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4713](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4713) · [liquid.h:4750](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4750)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_99141d900c87ef16).

- [`audio\dsp\iirdecim_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7292)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`iirdecim_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7292):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_crcf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4704](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4704) · [liquid.h:4745](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4745)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_aec6f13b9db4b728).

- [`audio\dsp\iirdecim_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L28471)

  Создайте бесконечный дециматор импульсной характеристики из внешних коэффициентов. Обратите внимание, что количество коэффициентов прямой и обратной связи не обязательно должно быть равным, но они должны быть ненулевыми. Более того, первый коэффициент обратной связи \(a_0\) не может быть равен нулю, иначе фильтр будет недействителен, поскольку это значение вычитается из всех коэффициентов. По соображениям стабильности количество коэффициентов не должно превышать примерно 8 для чисел с плавающей запятой single precision.

  **Форма вызова [`iirdecim_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L28471):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_crcf_create(input__M input__b input__nb input__a input__na)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4657](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4657) · [liquid.h:4745](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4745)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_94d93cf139439260).

- [`audio\dsp\iirdecim_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L29809)

  Создайте object дециматора с прототипом Баттерворта по умолчанию.

  **Форма вызова [`iirdecim_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L29809):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_crcf_create_default(input__M input__order)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4677](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4677) · [liquid.h:4745](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4745)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2301fa36b7b77765).

- [`audio\dsp\iirdecim_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L27213)

  Создайте дециматор IIR из прототипа.

  **Форма вызова [`iirdecim_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L27213):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_crcf_create_prototype(input__M input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4683](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4683) · [liquid.h:4745](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4745)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f0c9fcfc89d8415d).

- [`audio\dsp\iirdecim_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7302)

  Уничтожить object дециматора и освободить внутреннюю memory

  **Форма вызова [`iirdecim_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7302):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_crcf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4707](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4707) · [liquid.h:4745](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4745)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2dd7368f7fbcf799).

- [`audio\dsp\iirdecim_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17102)

  Выполнить дециматор на входных выборках _M

  **Форма вызова [`iirdecim_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17102):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_crcf_execute(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4716](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4716) · [liquid.h:4745](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4745)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2da1f1a086111c60).

- [`audio\dsp\iirdecim_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17119)

  Выполнить дециматор на блоке входных выборок _n*_M

  **Форма вызова [`iirdecim_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17119):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_crcf_execute_block(input__q input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4724](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4724) · [liquid.h:4745](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4745)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8d5dc8833e3c50c3).

- [`audio\dsp\iirdecim_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17087)

  Вычислить и вернуть групповую задержку object

  **Форма вызова [`iirdecim_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17087):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_crcf_groupdelay(input__q input__fc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4734](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4734) · [liquid.h:4745](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4745)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4cb0d2ae4522a265).

- [`audio\dsp\iirdecim_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7308)

  Распечатать внутренние данные object дециматора

  **Форма вызова [`iirdecim_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7308):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_crcf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4710](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4710) · [liquid.h:4745](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4745)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6730cd7820fc7297).

- [`audio\dsp\iirdecim_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7314)

  Сбросить object дециматора

  **Форма вызова [`iirdecim_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7314):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_crcf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4713](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4713) · [liquid.h:4745](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4745)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_491ff575ab335059).

- [`audio\dsp\iirdecim_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7325)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`iirdecim_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7325):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_rrrf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4704](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4704) · [liquid.h:4740](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4740)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_65c0b428e5056b2e).

- [`audio\dsp\iirdecim_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L28492)

  Создайте бесконечный дециматор импульсной характеристики из внешних коэффициентов. Обратите внимание, что количество коэффициентов прямой и обратной связи не обязательно должно быть равным, но они должны быть ненулевыми. Более того, первый коэффициент обратной связи \(a_0\) не может быть равен нулю, иначе фильтр будет недействителен, поскольку это значение вычитается из всех коэффициентов. По соображениям стабильности количество коэффициентов не должно превышать примерно 8 для чисел с плавающей запятой single precision.

  **Форма вызова [`iirdecim_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L28492):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_rrrf_create(input__M input__b input__nb input__a input__na)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4657](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4657) · [liquid.h:4740](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4740)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_39a1032aae981347).

- [`audio\dsp\iirdecim_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L29821)

  Создайте object дециматора с прототипом Баттерворта по умолчанию.

  **Форма вызова [`iirdecim_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L29821):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_rrrf_create_default(input__M input__order)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4677](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4677) · [liquid.h:4740](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4740)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d384a5881b24bd97).

- [`audio\dsp\iirdecim_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L27239)

  Создайте дециматор IIR из прототипа.

  **Форма вызова [`iirdecim_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L27239):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_rrrf_create_prototype(input__M input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4683](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4683) · [liquid.h:4740](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4740)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a4b9e6947a2ca7f4).

- [`audio\dsp\iirdecim_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7335)

  Уничтожить object дециматора и освободить внутреннюю memory

  **Форма вызова [`iirdecim_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7335):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_rrrf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4707](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4707) · [liquid.h:4740](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4740)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a6ec964eb0fe8c82).

- [`audio\dsp\iirdecim_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17147)

  Выполнить дециматор на входных выборках _M

  **Форма вызова [`iirdecim_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17147):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_rrrf_execute(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4716](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4716) · [liquid.h:4740](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4740)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c1aaced5cf8586ce).

- [`audio\dsp\iirdecim_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17164)

  Выполнить дециматор на блоке входных выборок _n*_M

  **Форма вызова [`iirdecim_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17164):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4724](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4724) · [liquid.h:4740](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4740)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9385b807a84d862c).

- [`audio\dsp\iirdecim_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17132)

  Вычислить и вернуть групповую задержку object

  **Форма вызова [`iirdecim_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17132):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_rrrf_groupdelay(input__q input__fc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4734](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4734) · [liquid.h:4740](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4740)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_92e04c2b85da27f9).

- [`audio\dsp\iirdecim_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7341)

  Распечатать внутренние данные object дециматора

  **Форма вызова [`iirdecim_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7341):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_rrrf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4710](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4710) · [liquid.h:4740](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4740)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b13eb93c5a3ce2ef).

- [`audio\dsp\iirdecim_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7347)

  Сбросить object дециматора

  **Форма вызова [`iirdecim_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7347):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_rrrf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4713](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4713) · [liquid.h:4740](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4740)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ad6553d58e3b6ec1).

<a id="family-dsp-design"></a>
### Коэффициенты и прототипы фильтров

| Аргументы | Назначение и использование |
| --- | --- |
| `_h`, `_k`, `_m`, `_beta`, `_dt` | Коэффициенты импульсного фильтра; `_k` — отсчётов на символ, `_m` — задержка в символах, `_beta` — roll-off, `_dt` — дробное смещение. |
| `_b`, `_a`, `_n` | Коэффициенты числителя/знаменателя и порядок фильтра. |
| `_zd`, `_pd`, `_kd`, `_zdt`, `_pdt` | Цифровые нули, полюса и усиление до/после преобразования прототипа. |
| `_fc`, `_f0`, `_as`, `_ap` | Частота/полоса нормированы к частоте дискретизации; подавление `_as`/`_As` и неравномерность `_ap` задаются в dB. |
| `_w`, `_zeta`, `_K` | Частота, коэффициент демпфирования и усиление при проектировании контура PLL. |

- [`audio\dsp\iirdes_dzpk2sosf`](../../docs/core_catalog/bindings/audio.lm2#L24358)

  преобразовать дискретную форму z/p/k в секции второго порядка, где r = _n%2, L = (_n-r)/2

  **Форма вызова [`iirdes_dzpk2sosf`](../../docs/core_catalog/bindings/audio.lm2#L24358):**

  ```lm2
  audio\dsp\liquid_dsp\iirdes_dzpk2sosf(input__zd input__pd input__n input__kd input__b input__a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3122](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3122) · [liquid.h:3130](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3130)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c91a32cf67c3a4ba).

- [`audio\dsp\iirdes_dzpk2tff`](../../docs/core_catalog/bindings/audio.lm2#L24369)

  преобразовать дискретную форму z/p/k в передаточную function

  **Форма вызова [`iirdes_dzpk2tff`](../../docs/core_catalog/bindings/audio.lm2#L24369):**

  ```lm2
  audio\dsp\liquid_dsp\iirdes_dzpk2tff(input__zd input__pd input__n input__kd input__b input__a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3108](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3108) · [liquid.h:3115](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3115)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6e19cdb17c0ca886).

- [`audio\dsp\iirdes_dzpk_lp2bp`](../../docs/core_catalog/bindings/audio.lm2#L24409)

  цифровой z/p/k от низкочастотного до полосового

  **Форма вызова [`iirdes_dzpk_lp2bp`](../../docs/core_catalog/bindings/audio.lm2#L24409):**

  ```lm2
  audio\dsp\liquid_dsp\iirdes_dzpk_lp2bp(input__zd input__pd input__n input__f0 input__zdt input__pdt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [iirdes.c:539](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/iirdes.c#L539) · [liquid.h:3094](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3094)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9ec41cdfc1ae417d).

- [`audio\dsp\iirdes_dzpk_lp2hp`](../../docs/core_catalog/bindings/audio.lm2#L24514)

  цифровой z/p/k от нижних частот до верхних частот

  **Форма вызова [`iirdes_dzpk_lp2hp`](../../docs/core_catalog/bindings/audio.lm2#L24514):**

  ```lm2
  audio\dsp\liquid_dsp\iirdes_dzpk_lp2hp(input__zd input__pd input__n input__zdt input__pdt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [iirdes.c:518](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/iirdes.c#L518) · [liquid.h:3082](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3082)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e0507fc001c40d8b).

- [`audio\dsp\iirdes_freqprewarp`](../../docs/core_catalog/bindings/audio.lm2#L18011)

  вычислить коэффициент предварительной деформации частоты

  **Форма вызова [`iirdes_freqprewarp`](../../docs/core_catalog/bindings/audio.lm2#L18011):**

  ```lm2
  audio\dsp\liquid_dsp\iirdes_freqprewarp(input__btype input__fc input__f0)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [iirdes.c:183](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/iirdes.c#L183) · [liquid.h:3030](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3030)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8ebe600ae186a43e).

- [`audio\dsp\iirdes_isstable`](../../docs/core_catalog/bindings/audio.lm2#L26118)

  проверяет стабильность IIR-фильтра

  **Форма вызова [`iirdes_isstable`](../../docs/core_catalog/bindings/audio.lm2#L26118):**

  ```lm2
  audio\dsp\liquid_dsp\iirdes_isstable(input__b input__a input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [iirdes.c:765](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/iirdes.c#L765) · [liquid.h:3171](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3171)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bff475880c477dad).

- [`audio\dsp\iirdes_pll_active_PI`](../../docs/core_catalog/bindings/audio.lm2#L22734)

  расчет фильтра 2-го порядка IIR (активный PI) 1 + t2 * s F(s) = ------------ t1 * s

  **Форма вызова [`iirdes_pll_active_PI`](../../docs/core_catalog/bindings/audio.lm2#L22734):**

  ```lm2
  audio\dsp\liquid_dsp\iirdes_pll_active_PI(input__w input__zeta input__K input__b input__a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [iirdes.pll.c:77](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/iirdes.pll.c#L77) · [liquid.h:3155](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3155)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_aaa7fd3b0520dc24).

- [`audio\dsp\iirdes_pll_active_lag`](../../docs/core_catalog/bindings/audio.lm2#L22744)

  дополнительные шаблоны дизайна фильтров IIR

  **Форма вызова [`iirdes_pll_active_lag`](../../docs/core_catalog/bindings/audio.lm2#L22744):**

  ```lm2
  audio\dsp\liquid_dsp\iirdes_pll_active_lag(input__w input__zeta input__K input__b input__a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [iirdes.pll.c:36](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/iirdes.pll.c#L36) · [liquid.h:3137](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3137)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ba1079866259537c).

- [`audio\dsp\liquid_firdes_arkaiser`](../../docs/core_catalog/bindings/audio.lm2#L28910)

  Проектный (приблизительный) фильтр Найквиста-Кайзера

  **Форма вызова [`liquid_firdes_arkaiser`](../../docs/core_catalog/bindings/audio.lm2#L28910):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_arkaiser(input__k input__m input__beta input__dt input__h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [rkaiser.c:68](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/rkaiser.c#L68) · [liquid.h:2836](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2836)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0015becbddabcf01).

- [`audio\dsp\liquid_firdes_doppler`](../../docs/core_catalog/bindings/audio.lm2#L27750)

  Конструкция доплеровского фильтра FIR

  **Форма вызова [`liquid_firdes_doppler`](../../docs/core_catalog/bindings/audio.lm2#L27750):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_doppler(input__n input__fd input__K input__theta input__h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [firdes.c:454](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/firdes.c#L454) · [liquid.h:2805](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2805)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_430fd4734ea9b9a7).

- [`audio\dsp\liquid_firdes_farcsech`](../../docs/core_catalog/bindings/audio.lm2#L28920)

  Спроектируйте перевернутые дуговые гиперболические секущие фильтры Найквиста/корня Найквиста

  **Форма вызова [`liquid_firdes_farcsech`](../../docs/core_catalog/bindings/audio.lm2#L28920):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_farcsech(input__k input__m input__beta input__dt input__h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fnyquist.c:254](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/fnyquist.c#L254) · [liquid.h:2854](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2854)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bb80220de0b7c500).

- [`audio\dsp\liquid_firdes_fexp`](../../docs/core_catalog/bindings/audio.lm2#L28930)

  Спроектируйте перевернутые экспоненциальные фильтры Найквиста/корневого фильтра Найквиста

  **Форма вызова [`liquid_firdes_fexp`](../../docs/core_catalog/bindings/audio.lm2#L28930):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_fexp(input__k input__m input__beta input__dt input__h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fnyquist.c:100](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/fnyquist.c#L100) · [liquid.h:2846](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2846)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f62e6bf6ab77ef09).

- [`audio\dsp\liquid_firdes_fsech`](../../docs/core_catalog/bindings/audio.lm2#L28940)

  Спроектируйте фильтры Найквиста с перевернутым гиперболическим секансом/корневым фильтром Найквиста.

  **Форма вызова [`liquid_firdes_fsech`](../../docs/core_catalog/bindings/audio.lm2#L28940):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_fsech(input__k input__m input__beta input__dt input__h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fnyquist.c:177](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/fnyquist.c#L177) · [liquid.h:2850](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2850)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c4c0bc94f155402e).

- [`audio\dsp\liquid_firdes_gmskrx`](../../docs/core_catalog/bindings/audio.lm2#L28950)

  Конструкция приемного фильтра GMSK

  **Форма вызова [`liquid_firdes_gmskrx`](../../docs/core_catalog/bindings/audio.lm2#L28950):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_gmskrx(input__k input__m input__beta input__dt input__h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gmsk.c:80](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/gmsk.c#L80) · [liquid.h:2844](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2844)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9a62f9d1f507ba65).

- [`audio\dsp\liquid_firdes_gmsktx`](../../docs/core_catalog/bindings/audio.lm2#L28960)

  Конструкция фильтров передачи и приема GMSK

  **Форма вызова [`liquid_firdes_gmsktx`](../../docs/core_catalog/bindings/audio.lm2#L28960):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_gmsktx(input__k input__m input__beta input__dt input__h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gmsk.c:34](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/gmsk.c#L34) · [liquid.h:2842](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2842)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_29a82d61c31d8c32).

- [`audio\dsp\liquid_firdes_hM3`](../../docs/core_catalog/bindings/audio.lm2#L28970)

  Спроектировать фильтр Рута-Найквиста-Харриса-Мердера

  **Форма вызова [`liquid_firdes_hM3`](../../docs/core_catalog/bindings/audio.lm2#L28970):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_hM3(input__k input__m input__beta input__dt input__h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [hM3.c:41](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/hM3.c#L41) · [liquid.h:2839](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2839)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e1d29d2c16f16363).

- [`audio\dsp\liquid_firdes_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27732)

  Спроектируйте FIR с использованием окна Kaiser.

  **Форма вызова [`liquid_firdes_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27732):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_kaiser(input__n input__fc input__as input__mu input__h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [firdes.c:303](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/firdes.c#L303) · [liquid.h:2783](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2783)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7718a7c4d3756d1a).

- [`audio\dsp\liquid_firdes_notch`](../../docs/core_catalog/bindings/audio.lm2#L27787)

  Спроектируйте режекторный фильтр с конечной импульсной характеристикой

  **Форма вызова [`liquid_firdes_notch`](../../docs/core_catalog/bindings/audio.lm2#L27787):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_notch(input__m input__f0 input__as input__h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [firdes.c:348](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/firdes.c#L348) · [liquid.h:2795](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2795)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d6ff549c2fadf57f).

- [`audio\dsp\liquid_firdes_prototype`](../../docs/core_catalog/bindings/audio.lm2#L17969)

  Спроектируйте (корневой) фильтр Найквиста на основе прототипа.

  **Форма вызова [`liquid_firdes_prototype`](../../docs/core_catalog/bindings/audio.lm2#L17969):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_prototype(input__type input__k input__m input__beta input__dt input__h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [firdes.c:396](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/firdes.c#L396) · [liquid.h:2607](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2607)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1f4d171844c3cdcf).

- [`audio\dsp\liquid_firdes_rcos`](../../docs/core_catalog/bindings/audio.lm2#L28980)

  Спроектируйте фильтр Найквиста с повышенным косинусом

  **Форма вызова [`liquid_firdes_rcos`](../../docs/core_catalog/bindings/audio.lm2#L28980):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_rcos(input__k input__m input__beta input__dt input__h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [rcos.c:33](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/rcos.c#L33) · [liquid.h:2818](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2818)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fecc6f1a6d309eb2).

- [`audio\dsp\liquid_firdes_rfarcsech`](../../docs/core_catalog/bindings/audio.lm2#L28990)

  Спроектируйте фильтр Найквиста с квадратным корнем Farcsech

  **Форма вызова [`liquid_firdes_rfarcsech`](../../docs/core_catalog/bindings/audio.lm2#L28990):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_rfarcsech(input__k input__m input__beta input__dt input__h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fnyquist.c:270](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/fnyquist.c#L270) · [liquid.h:2856](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2856)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_54dc891aa32d13f3).

- [`audio\dsp\liquid_firdes_rfexp`](../../docs/core_catalog/bindings/audio.lm2#L29000)

  Спроектируйте фильтр Найквиста с квадратным корнем fexp

  **Форма вызова [`liquid_firdes_rfexp`](../../docs/core_catalog/bindings/audio.lm2#L29000):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_rfexp(input__k input__m input__beta input__dt input__h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fnyquist.c:116](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/fnyquist.c#L116) · [liquid.h:2848](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2848)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8e3cfe2538de6f0c).

- [`audio\dsp\liquid_firdes_rfsech`](../../docs/core_catalog/bindings/audio.lm2#L29010)

  Спроектируйте фильтр Найквиста с квадратным корнем fsech

  **Форма вызова [`liquid_firdes_rfsech`](../../docs/core_catalog/bindings/audio.lm2#L29010):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_rfsech(input__k input__m input__beta input__dt input__h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fnyquist.c:193](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/fnyquist.c#L193) · [liquid.h:2852](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2852)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7e9230425ca3c622).

- [`audio\dsp\liquid_firdes_rkaiser`](../../docs/core_catalog/bindings/audio.lm2#L29020)

  Спроектируйте корневой фильтр Найквиста Кайзера

  **Форма вызова [`liquid_firdes_rkaiser`](../../docs/core_catalog/bindings/audio.lm2#L29020):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_rkaiser(input__k input__m input__beta input__dt input__h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [rkaiser.c:39](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/rkaiser.c#L39) · [liquid.h:2833](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2833)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fad5b9dca22a8f23).

- [`audio\dsp\liquid_firdes_rrcos`](../../docs/core_catalog/bindings/audio.lm2#L29030)

  Спроектируйте фильтр повышенного косинуса корня-Найквиста

  **Форма вызова [`liquid_firdes_rrcos`](../../docs/core_catalog/bindings/audio.lm2#L29030):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_rrcos(input__k input__m input__beta input__dt input__h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [rrcos.c:32](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/rrcos.c#L32) · [liquid.h:2830](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2830)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a82d0a21670df0e1).

- [`audio\dsp\liquid_firdes_windowf`](../../docs/core_catalog/bindings/audio.lm2#L22975)

  Спроектируйте фильтр FIR, используя общий method окна/конуса.

  **Форма вызова [`liquid_firdes_windowf`](../../docs/core_catalog/bindings/audio.lm2#L22975):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_windowf(input__wtype input__n input__fc input__arg input__h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [firdes.c:266](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/firdes.c#L266) · [liquid.h:2771](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2771)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fb80f4fd7da1bed4).

- [`audio\dsp\liquid_firdespm_halfband_as`](../../docs/core_catalog/bindings/audio.lm2#L27844)

  Спроектируйте полуполосный фильтр с помощью алгоритма Паркса-Макклеллана, учитывая длину фильтра и желаемое подавление полосы задерживания.

  **Форма вызова [`liquid_firdespm_halfband_as`](../../docs/core_catalog/bindings/audio.lm2#L27844):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdespm_halfband_as(input__m input__as input__h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [firdespm_halfband.c:215](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/firdespm_halfband.c#L215) · [liquid.h:2762](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2762)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1ab9f1ebb8a25063).

- [`audio\dsp\liquid_firdespm_halfband_ft`](../../docs/core_catalog/bindings/audio.lm2#L27858)

  Спроектируйте полуполосный фильтр с помощью алгоритма Parks-McClellan, учитывая длину фильтра и желаемую полосу перехода.

  **Форма вызова [`liquid_firdespm_halfband_ft`](../../docs/core_catalog/bindings/audio.lm2#L27858):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdespm_halfband_ft(input__m input__ft input__h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2753](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2753) · [liquid.h:2758](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2758)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a1914b89e43b1c5c).

- [`audio\dsp\liquid_iirdes`](../../docs/core_catalog/bindings/audio.lm2#L18113)

  Шаблон дизайна фильтра IIR

  **Форма вызова [`liquid_iirdes`](../../docs/core_catalog/bindings/audio.lm2#L18113):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_iirdes(input__ftype input__btype input__format input__n input__fc input__f0 input__ap input__as input__b input__a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [iirdes.c:570](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/iirdes.c#L570) · [liquid.h:2982](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2982)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_171472f8a094af4c).

<a id="family-dsp-iirfilt"></a>
### IIR-фильтры

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y`, `_n` | Входные `_x` и выходные `_y` отсчёты; блочные формы обрабатывают `_n` элементов. |
| `_b`, `_nb`, `_a`, `_na` | Массивы feed-forward/feed-back коэффициентов и их отдельные длины. |
| `_order`, `_ftype`, `_btype`, `_format` | Порядок, тип прототипа/полосы и представление коэффициентов IIR. |
| `_fc`, `_f0`, `_as`, `_ap` | Частота/полоса нормированы к частоте дискретизации; подавление `_as`/`_As` и неравномерность `_ap` задаются в dB. |
| `_scale` | Множитель выходных отсчётов: значение для `set_scale`, место для результата `get_scale`. |
| `_w`, `_zeta`, `_K`, `_alpha` | Параметры PLL либо коэффициент DC-blocker согласно конструктору. |

- [`audio\dsp\iirfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7358)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`iirfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7358):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3968](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3968) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6ab3ec7edfdaf895).

- [`audio\dsp\iirfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L25014)

  Создайте бесконечный фильтр импульсной характеристики из внешних коэффициентов. Обратите внимание, что количество коэффициентов прямой и обратной связи не обязательно должно быть равным, но они должны быть ненулевыми. Более того, первый коэффициент обратной связи \(a_0\) не может быть равен нулю, иначе фильтр будет недействителен, поскольку это значение вычитается из всех коэффициентов. По соображениям стабильности количество коэффициентов не должно превышать примерно 8 для чисел с плавающей запятой single precision.

  **Форма вызова [`iirfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L25014):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_create(input__b input__nb input__a input__na)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3897](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3897) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dba48ca4fe265ab9).

- [`audio\dsp\iirfilt_cccf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L11492)

  Создайте простой DC-блокирующий фильтр первого порядка с передаточной function \( H(z) = \frac{1 - z^{-1}}{1 - (1-\alpha)z^{-1}} \)

  **Форма вызова [`iirfilt_cccf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L11492):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_create_dc_blocker(input__alpha)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3954](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3954) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6d926da1205d20e8).

- [`audio\dsp\iirfilt_cccf_create_differentiator`](../../docs/core_catalog/bindings/audio.lm2#L29516)

  Создайте фильтр дифференциатора 8-го порядка.

  **Форма вызова [`iirfilt_cccf_create_differentiator`](../../docs/core_catalog/bindings/audio.lm2#L29516):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_create_differentiator()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [liquid.h:3951](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3951) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a97d52c632c80d33).

- [`audio\dsp\iirfilt_cccf_create_integrator`](../../docs/core_catalog/bindings/audio.lm2#L29522)

  Создайте фильтр интегратора 8-го порядка

  **Форма вызова [`iirfilt_cccf_create_integrator`](../../docs/core_catalog/bindings/audio.lm2#L29522):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_create_integrator()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [liquid.h:3948](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3948) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a5f798f6b0fc3e80).

- [`audio\dsp\iirfilt_cccf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L27440)

  Создайте упрощенный фильтр нижних частот Баттерворта IIR.

  **Форма вызова [`iirfilt_cccf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L27440):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_create_lowpass(input__order input__fc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3942](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3942) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6cbba6e60e9e9186).

- [`audio\dsp\iirfilt_cccf_create_pll`](../../docs/core_catalog/bindings/audio.lm2#L11694)

  Создайте фильтр для работы в качестве интегрирующей системы фазовой автоподстройки частоты второго порядка (проект с активной задержкой).

  **Форма вызова [`iirfilt_cccf_create_pll`](../../docs/core_catalog/bindings/audio.lm2#L11694):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_create_pll(input__w input__zeta input__K)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3959](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3959) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_26b724349ef518af).

- [`audio\dsp\iirfilt_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L18036)

  Создайте фильтр IIR из шаблона дизайна.

  **Форма вызова [`iirfilt_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L18036):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_create_prototype(input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3923](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3923) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f9d8d2367545f094).

- [`audio\dsp\iirfilt_cccf_create_sos`](../../docs/core_catalog/bindings/audio.lm2#L24337)

  Создайте фильтр IIR с помощью разделов 2-го порядка из внешних коэффициентов.

  **Форма вызова [`iirfilt_cccf_create_sos`](../../docs/core_catalog/bindings/audio.lm2#L24337):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_create_sos(input__b input__a input__nsos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3914](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3914) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_887eea422096e200).

- [`audio\dsp\iirfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7368)

  Уничтожить object iirfilt, освободив всю внутреннюю memory.

  **Форма вызова [`iirfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7368):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3971](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3971) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a02f879b182f8be8).

- [`audio\dsp\iirfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17192)

  Вычислите выходные данные фильтра, учитывая одну входную выборку

  **Форма вызова [`iirfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17192):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_execute(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3990](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3990) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_15e469ad60f97c30).

- [`audio\dsp\iirfilt_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17258)

  Выполнить фильтр на блоке входных выборок; разрешена операция на месте (входной и output buffer могут быть одинаковыми)

  **Форма вызова [`iirfilt_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17258):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_execute_block(input__q input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3998](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3998) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a75aa1265d7fa01d).

- [`audio\dsp\iirfilt_cccf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L17227)

  Вычислите комплексную частотную характеристику object фильтра

  **Форма вызова [`iirfilt_cccf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L17227):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_freqresponse(input__q input__fc input__H)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4015](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4015) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fc62e576076cb6be).

- [`audio\dsp\iirfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7391)

  Возвращаемое количество коэффициентов для object iirfilt (максимум между коэффициентами прямой и обратной связи). Обратите внимание, что длина фильтра = порядок фильтра + 1.

  **Форма вызова [`iirfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7391):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_get_length(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4010](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4010) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_66ee32d55eb0c8d7).

- [`audio\dsp\iirfilt_cccf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L17205)

  Вычислить реакцию спектральной плотности мощности object фильтра в dB

  **Форма вызова [`iirfilt_cccf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L17205):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_get_psd(input__q input__fc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4023](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4023) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_04d73ba4e8339916).

- [`audio\dsp\iirfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L17240)

  Получите выходное масштабирование для фильтра

  **Форма вызова [`iirfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L17240):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_get_scale(input__q input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3985](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3985) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cfa09b77684e7377).

- [`audio\dsp\iirfilt_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17212)

  Вычислить и вернуть групповую задержку object фильтра

  **Форма вызова [`iirfilt_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17212):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_groupdelay(input__q input__fc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4029](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4029) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1f30d12a1fa77694).

- [`audio\dsp\iirfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7374)

  Распечатать свойства object iirfilt на стандартный вывод

  **Форма вызова [`iirfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7374):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3974](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3974) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0b73af12654e1306).

- [`audio\dsp\iirfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7380)

  Сбросить внутренние данные object iirfilt

  **Форма вызова [`iirfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7380):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3977](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3977) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5c4b0ab87b37c522).

- [`audio\dsp\iirfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L17177)

  Установите выходное масштабирование для фильтра

  **Форма вызова [`iirfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L17177):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_set_scale(input__q input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3980](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3980) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_84d4f0536c5d227c).

- [`audio\dsp\iirfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7402)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`iirfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7402):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3968](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3968) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_efebcb997acb682a).

- [`audio\dsp\iirfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26700)

  Создайте бесконечный фильтр импульсной характеристики из внешних коэффициентов. Обратите внимание, что количество коэффициентов прямой и обратной связи не обязательно должно быть равным, но они должны быть ненулевыми. Более того, первый коэффициент обратной связи \(a_0\) не может быть равен нулю, иначе фильтр будет недействителен, поскольку это значение вычитается из всех коэффициентов. По соображениям стабильности количество коэффициентов не должно превышать примерно 8 для чисел с плавающей запятой single precision.

  **Форма вызова [`iirfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26700):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_create(input__b input__nb input__a input__na)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3897](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3897) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c5213c569938aae3).

- [`audio\dsp\iirfilt_crcf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L11503)

  Создайте простой DC-блокирующий фильтр первого порядка с передаточной function \( H(z) = \frac{1 - z^{-1}}{1 - (1-\alpha)z^{-1}} \)

  **Форма вызова [`iirfilt_crcf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L11503):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_create_dc_blocker(input__alpha)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3954](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3954) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_87a943702ac10584).

- [`audio\dsp\iirfilt_crcf_create_differentiator`](../../docs/core_catalog/bindings/audio.lm2#L29531)

  Создайте фильтр дифференциатора 8-го порядка.

  **Форма вызова [`iirfilt_crcf_create_differentiator`](../../docs/core_catalog/bindings/audio.lm2#L29531):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_create_differentiator()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [liquid.h:3951](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3951) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_266f00211ca19cc9).

- [`audio\dsp\iirfilt_crcf_create_integrator`](../../docs/core_catalog/bindings/audio.lm2#L29537)

  Создайте фильтр интегратора 8-го порядка

  **Форма вызова [`iirfilt_crcf_create_integrator`](../../docs/core_catalog/bindings/audio.lm2#L29537):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_create_integrator()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [liquid.h:3948](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3948) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3eceada3c7eb7c0b).

- [`audio\dsp\iirfilt_crcf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L27452)

  Создайте упрощенный фильтр нижних частот Баттерворта IIR.

  **Форма вызова [`iirfilt_crcf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L27452):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_create_lowpass(input__order input__fc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3942](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3942) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6a9246dac4002952).

- [`audio\dsp\iirfilt_crcf_create_pll`](../../docs/core_catalog/bindings/audio.lm2#L11708)

  Создайте фильтр для работы в качестве интегрирующей системы фазовой автоподстройки частоты второго порядка (проект с активной задержкой).

  **Форма вызова [`iirfilt_crcf_create_pll`](../../docs/core_catalog/bindings/audio.lm2#L11708):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_create_pll(input__w input__zeta input__K)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3959](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3959) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3675e6b82de432e6).

- [`audio\dsp\iirfilt_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L18060)

  Создайте фильтр IIR из шаблона дизайна.

  **Форма вызова [`iirfilt_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L18060):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_create_prototype(input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3923](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3923) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bab63380b5ed3fd9).

- [`audio\dsp\iirfilt_crcf_create_sos`](../../docs/core_catalog/bindings/audio.lm2#L26132)

  Создайте фильтр IIR с помощью разделов 2-го порядка из внешних коэффициентов.

  **Форма вызова [`iirfilt_crcf_create_sos`](../../docs/core_catalog/bindings/audio.lm2#L26132):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_create_sos(input__b input__a input__nsos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3914](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3914) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b2f9166f12aa60d6).

- [`audio\dsp\iirfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7412)

  Уничтожить object iirfilt, освободив всю внутреннюю memory.

  **Форма вызова [`iirfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7412):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3971](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3971) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_89e519f21c706367).

- [`audio\dsp\iirfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17273)

  Вычислите выходные данные фильтра, учитывая одну входную выборку

  **Форма вызова [`iirfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17273):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_execute(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3990](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3990) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3114fb1ee36e83eb).

- [`audio\dsp\iirfilt_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17338)

  Выполнить фильтр на блоке входных выборок; разрешена операция на месте (входной и output buffer могут быть одинаковыми)

  **Форма вызова [`iirfilt_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17338):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_execute_block(input__q input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3998](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3998) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d3a6b76d983157a5).

- [`audio\dsp\iirfilt_crcf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L17320)

  Вычислите комплексную частотную характеристику object фильтра

  **Форма вызова [`iirfilt_crcf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L17320):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_freqresponse(input__q input__fc input__H)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4015](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4015) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5205f1e584292267).

- [`audio\dsp\iirfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7435)

  Возвращаемое количество коэффициентов для object iirfilt (максимум между коэффициентами прямой и обратной связи). Обратите внимание, что длина фильтра = порядок фильтра + 1.

  **Форма вызова [`iirfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7435):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_get_length(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4010](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4010) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4865e593d72cfdb1).

- [`audio\dsp\iirfilt_crcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L17286)

  Вычислить реакцию спектральной плотности мощности object фильтра в dB

  **Форма вызова [`iirfilt_crcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L17286):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_get_psd(input__q input__fc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4023](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4023) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2bde63e499122739).

- [`audio\dsp\iirfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L17351)

  Получите выходное масштабирование для фильтра

  **Форма вызова [`iirfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L17351):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_get_scale(input__q input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3985](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3985) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f6a697807dce48f1).

- [`audio\dsp\iirfilt_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17293)

  Вычислить и вернуть групповую задержку object фильтра

  **Форма вызова [`iirfilt_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17293):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_groupdelay(input__q input__fc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4029](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4029) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_465409cdb8485d86).

- [`audio\dsp\iirfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7418)

  Распечатать свойства object iirfilt на стандартный вывод

  **Форма вызова [`iirfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7418):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3974](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3974) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_10a35d770f21b6f5).

- [`audio\dsp\iirfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7424)

  Сбросить внутренние данные object iirfilt

  **Форма вызова [`iirfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7424):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3977](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3977) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4d2a8e49214cdcc7).

- [`audio\dsp\iirfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L17305)

  Установите выходное масштабирование для фильтра

  **Форма вызова [`iirfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L17305):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_set_scale(input__q input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3980](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3980) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_62795bb12f7bcb12).

- [`audio\dsp\iirfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7446)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`iirfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7446):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3968](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3968) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_57be17301121f636).

- [`audio\dsp\iirfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L26719)

  Создайте бесконечный фильтр импульсной характеристики из внешних коэффициентов. Обратите внимание, что количество коэффициентов прямой и обратной связи не обязательно должно быть равным, но они должны быть ненулевыми. Более того, первый коэффициент обратной связи \(a_0\) не может быть равен нулю, иначе фильтр будет недействителен, поскольку это значение вычитается из всех коэффициентов. По соображениям стабильности количество коэффициентов не должно превышать примерно 8 для чисел с плавающей запятой single precision.

  **Форма вызова [`iirfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L26719):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_create(input__b input__nb input__a input__na)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3897](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3897) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4ba8fd4ac877e768).

- [`audio\dsp\iirfilt_rrrf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L11514)

  Создайте простой DC-блокирующий фильтр первого порядка с передаточной function \( H(z) = \frac{1 - z^{-1}}{1 - (1-\alpha)z^{-1}} \)

  **Форма вызова [`iirfilt_rrrf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L11514):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_create_dc_blocker(input__alpha)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3954](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3954) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_089cb1bc2b113e79).

- [`audio\dsp\iirfilt_rrrf_create_differentiator`](../../docs/core_catalog/bindings/audio.lm2#L29546)

  Создайте фильтр дифференциатора 8-го порядка.

  **Форма вызова [`iirfilt_rrrf_create_differentiator`](../../docs/core_catalog/bindings/audio.lm2#L29546):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_create_differentiator()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [liquid.h:3951](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3951) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_683c778a487d46ef).

- [`audio\dsp\iirfilt_rrrf_create_integrator`](../../docs/core_catalog/bindings/audio.lm2#L29552)

  Создайте фильтр интегратора 8-го порядка

  **Форма вызова [`iirfilt_rrrf_create_integrator`](../../docs/core_catalog/bindings/audio.lm2#L29552):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_create_integrator()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [liquid.h:3948](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3948) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c0a7653a277ed27f).

- [`audio\dsp\iirfilt_rrrf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L27464)

  Создайте упрощенный фильтр нижних частот Баттерворта IIR.

  **Форма вызова [`iirfilt_rrrf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L27464):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_create_lowpass(input__order input__fc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3942](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3942) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4ceaccffb4d6697c).

- [`audio\dsp\iirfilt_rrrf_create_pll`](../../docs/core_catalog/bindings/audio.lm2#L11722)

  Создайте фильтр для работы в качестве интегрирующей системы фазовой автоподстройки частоты второго порядка (проект с активной задержкой).

  **Форма вызова [`iirfilt_rrrf_create_pll`](../../docs/core_catalog/bindings/audio.lm2#L11722):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_create_pll(input__w input__zeta input__K)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3959](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3959) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5031cfb7a1bb3d5e).

- [`audio\dsp\iirfilt_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L18084)

  Создайте фильтр IIR из шаблона дизайна.

  **Форма вызова [`iirfilt_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L18084):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_create_prototype(input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3923](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3923) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_01a8e5d8be610d9f).

- [`audio\dsp\iirfilt_rrrf_create_sos`](../../docs/core_catalog/bindings/audio.lm2#L26146)

  Создайте фильтр IIR с помощью разделов 2-го порядка из внешних коэффициентов.

  **Форма вызова [`iirfilt_rrrf_create_sos`](../../docs/core_catalog/bindings/audio.lm2#L26146):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_create_sos(input__b input__a input__nsos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3914](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3914) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_abbc5c457af66e6e).

- [`audio\dsp\iirfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7456)

  Уничтожить object iirfilt, освободив всю внутреннюю memory.

  **Форма вызова [`iirfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7456):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3971](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3971) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c7a376c026621be2).

- [`audio\dsp\iirfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17413)

  Вычислите выходные данные фильтра, учитывая одну входную выборку

  **Форма вызова [`iirfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17413):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_execute(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3990](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3990) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ab7a009bdc485393).

- [`audio\dsp\iirfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17444)

  Выполнить фильтр на блоке входных выборок; разрешена операция на месте (входной и output buffer могут быть одинаковыми)

  **Форма вызова [`iirfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17444):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3998](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3998) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2d2102cbe2dcd8ec).

- [`audio\dsp\iirfilt_rrrf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L17398)

  Вычислите комплексную частотную характеристику object фильтра

  **Форма вызова [`iirfilt_rrrf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L17398):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_freqresponse(input__q input__fc input__H)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4015](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4015) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_77c1d1ee1e0928d8).

- [`audio\dsp\iirfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7479)

  Возвращаемое количество коэффициентов для object iirfilt (максимум между коэффициентами прямой и обратной связи). Обратите внимание, что длина фильтра = порядок фильтра + 1.

  **Форма вызова [`iirfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7479):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_get_length(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4010](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4010) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_924eec9d76327512).

- [`audio\dsp\iirfilt_rrrf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L17364)

  Вычислить реакцию спектральной плотности мощности object фильтра в dB

  **Форма вызова [`iirfilt_rrrf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L17364):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_get_psd(input__q input__fc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4023](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4023) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_48b63c57d0c3cc95).

- [`audio\dsp\iirfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L17426)

  Получите выходное масштабирование для фильтра

  **Форма вызова [`iirfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L17426):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_get_scale(input__q input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3985](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3985) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cc6d34676772b74e).

- [`audio\dsp\iirfilt_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17371)

  Вычислить и вернуть групповую задержку object фильтра

  **Форма вызова [`iirfilt_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17371):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_groupdelay(input__q input__fc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4029](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4029) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4dd5ff2a8644f794).

- [`audio\dsp\iirfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7462)

  Распечатать свойства object iirfilt на стандартный вывод

  **Форма вызова [`iirfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7462):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3974](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3974) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4155ed582496446b).

- [`audio\dsp\iirfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7468)

  Сбросить внутренние данные object iirfilt

  **Форма вызова [`iirfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7468):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3977](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3977) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a9d2210b31c5cb54).

- [`audio\dsp\iirfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L17383)

  Установите выходное масштабирование для фильтра

  **Форма вызова [`iirfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L17383):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_set_scale(input__q input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3980](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3980) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_84431ba189449465).

<a id="family-dsp-iirfiltsos"></a>
### Секции второго порядка

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_b`, `_a` | Три коэффициента числителя и три знаменателя секции второго порядка. |
| `_x`, `_y` | Один входной отсчёт и место для одного выходного. |
| `_fc` | Нормированная частота для вычисления групповой задержки. |

- [`audio\dsp\iirfiltsos_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7490)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`iirfiltsos_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7490):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_cccf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4068](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4068) · [liquid.h:4128](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4128)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bed88f9e91f5635b).

- [`audio\dsp\iirfiltsos_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L29717)

  создать фильтр с бесконечной импульсной характеристикой 2-го порядка

  **Форма вызова [`iirfiltsos_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L29717):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_cccf_create(input__b input__a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4062](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4062) · [liquid.h:4128](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4128)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f55f85fe4cf86041).

- [`audio\dsp\iirfiltsos_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7500)

  уничтожить object iirfiltsos, освободив всю внутреннюю memory

  **Форма вызова [`iirfiltsos_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7500):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_cccf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4079](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4079) · [liquid.h:4128](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4128)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6133e279589d5e7f).

- [`audio\dsp\iirfiltsos_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17459)

  вычислить выходные данные фильтра

  **Форма вызова [`iirfiltsos_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17459):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_cccf_execute(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4088](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4088) · [liquid.h:4128](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4128)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3655d19fe2cf4cee).

- [`audio\dsp\iirfiltsos_cccf_execute_df1`](../../docs/core_catalog/bindings/audio.lm2#L17467)

  вычисление выходного сигнала фильтра, method прямой формы I

  **Форма вызова [`iirfiltsos_cccf_execute_df1`](../../docs/core_catalog/bindings/audio.lm2#L17467):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_cccf_execute_df1(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4096](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4096) · [liquid.h:4128](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4128)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_707ef84f525a8088).

- [`audio\dsp\iirfiltsos_cccf_execute_df2`](../../docs/core_catalog/bindings/audio.lm2#L17475)

  вычисление выходного сигнала фильтра, method прямой формы II

  **Форма вызова [`iirfiltsos_cccf_execute_df2`](../../docs/core_catalog/bindings/audio.lm2#L17475):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_cccf_execute_df2(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4104](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4104) · [liquid.h:4128](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4128)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_85e026624dc21bbf).

- [`audio\dsp\iirfiltsos_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17488)

  вычислить и вернуть групповую задержку object фильтра

  **Форма вызова [`iirfiltsos_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17488):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_cccf_groupdelay(input__q input__fc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4112](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4112) · [liquid.h:4128](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4128)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3c303501ffa97df1).

- [`audio\dsp\iirfiltsos_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7506)

  вывести свойства object iirfiltsos на стандартный вывод

  **Форма вызова [`iirfiltsos_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7506):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_cccf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4082](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4082) · [liquid.h:4128](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4128)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_22fda9da52eff7e4).

- [`audio\dsp\iirfiltsos_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7512)

  очистить/сбросить внутренние данные object iirfiltsos

  **Форма вызова [`iirfiltsos_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7512):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_cccf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4085](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4085) · [liquid.h:4128](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4128)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4ddc69b5c4a3f0f7).

- [`audio\dsp\iirfiltsos_cccf_set_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L17503)

  явно установить коэффициенты фильтра IIR 2-го порядка

  **Форма вызова [`iirfiltsos_cccf_set_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L17503):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_cccf_set_coefficients(input__q input__b input__a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4071](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4071) · [liquid.h:4128](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4128)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f47b2e483746ab68).

- [`audio\dsp\iirfiltsos_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7523)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`iirfiltsos_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7523):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_crcf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4068](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4068) · [liquid.h:4123](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4123)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_980f2a134890dd46).

- [`audio\dsp\iirfiltsos_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L29748)

  создать фильтр с бесконечной импульсной характеристикой 2-го порядка

  **Форма вызова [`iirfiltsos_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L29748):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_crcf_create(input__b input__a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4062](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4062) · [liquid.h:4123](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4123)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9f17d2dce2861778).

- [`audio\dsp\iirfiltsos_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7533)

  уничтожить object iirfiltsos, освободив всю внутреннюю memory

  **Форма вызова [`iirfiltsos_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7533):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_crcf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4079](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4079) · [liquid.h:4123](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4123)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f8b390ba193fd8ac).

- [`audio\dsp\iirfiltsos_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17518)

  вычислить выходные данные фильтра

  **Форма вызова [`iirfiltsos_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17518):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_crcf_execute(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4088](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4088) · [liquid.h:4123](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4123)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_418de1b6e64c269e).

- [`audio\dsp\iirfiltsos_crcf_execute_df1`](../../docs/core_catalog/bindings/audio.lm2#L17526)

  вычисление выходного сигнала фильтра, method прямой формы I

  **Форма вызова [`iirfiltsos_crcf_execute_df1`](../../docs/core_catalog/bindings/audio.lm2#L17526):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_crcf_execute_df1(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4096](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4096) · [liquid.h:4123](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4123)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c786075b4689b505).

- [`audio\dsp\iirfiltsos_crcf_execute_df2`](../../docs/core_catalog/bindings/audio.lm2#L17534)

  вычисление выходного сигнала фильтра, method прямой формы II

  **Форма вызова [`iirfiltsos_crcf_execute_df2`](../../docs/core_catalog/bindings/audio.lm2#L17534):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_crcf_execute_df2(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4104](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4104) · [liquid.h:4123](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4123)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_51332b59f045d3c1).

- [`audio\dsp\iirfiltsos_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17547)

  вычислить и вернуть групповую задержку object фильтра

  **Форма вызова [`iirfiltsos_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17547):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_crcf_groupdelay(input__q input__fc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4112](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4112) · [liquid.h:4123](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4123)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4d12711665afd291).

- [`audio\dsp\iirfiltsos_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7539)

  вывести свойства object iirfiltsos на стандартный вывод

  **Форма вызова [`iirfiltsos_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7539):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_crcf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4082](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4082) · [liquid.h:4123](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4123)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_de4674e7119f09bd).

- [`audio\dsp\iirfiltsos_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7545)

  очистить/сбросить внутренние данные object iirfiltsos

  **Форма вызова [`iirfiltsos_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7545):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_crcf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4085](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4085) · [liquid.h:4123](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4123)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e857547d35264866).

- [`audio\dsp\iirfiltsos_crcf_set_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L17562)

  явно установить коэффициенты фильтра IIR 2-го порядка

  **Форма вызова [`iirfiltsos_crcf_set_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L17562):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_crcf_set_coefficients(input__q input__b input__a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4071](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4071) · [liquid.h:4123](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4123)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f991b26970849b7f).

- [`audio\dsp\iirfiltsos_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7556)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`iirfiltsos_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7556):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_rrrf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4068](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4068) · [liquid.h:4118](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4118)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cc0a5b69d097f2f3).

- [`audio\dsp\iirfiltsos_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L29760)

  создать фильтр с бесконечной импульсной характеристикой 2-го порядка

  **Форма вызова [`iirfiltsos_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L29760):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_rrrf_create(input__b input__a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4062](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4062) · [liquid.h:4118](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4118)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_df596f096cf070e0).

- [`audio\dsp\iirfiltsos_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7566)

  уничтожить object iirfiltsos, освободив всю внутреннюю memory

  **Форма вызова [`iirfiltsos_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7566):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_rrrf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4079](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4079) · [liquid.h:4118](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4118)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_612427eb2f9af6c2).

- [`audio\dsp\iirfiltsos_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17590)

  вычислить выходные данные фильтра

  **Форма вызова [`iirfiltsos_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17590):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_rrrf_execute(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4088](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4088) · [liquid.h:4118](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4118)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_46a5b54d11316a16).

- [`audio\dsp\iirfiltsos_rrrf_execute_df1`](../../docs/core_catalog/bindings/audio.lm2#L17598)

  вычисление выходного сигнала фильтра, method прямой формы I

  **Форма вызова [`iirfiltsos_rrrf_execute_df1`](../../docs/core_catalog/bindings/audio.lm2#L17598):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_rrrf_execute_df1(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4096](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4096) · [liquid.h:4118](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4118)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1fd470a31396f526).

- [`audio\dsp\iirfiltsos_rrrf_execute_df2`](../../docs/core_catalog/bindings/audio.lm2#L17606)

  вычисление выходного сигнала фильтра, method прямой формы II

  **Форма вызова [`iirfiltsos_rrrf_execute_df2`](../../docs/core_catalog/bindings/audio.lm2#L17606):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_rrrf_execute_df2(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4104](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4104) · [liquid.h:4118](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4118)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e509f1f28a0cf488).

- [`audio\dsp\iirfiltsos_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17575)

  вычислить и вернуть групповую задержку object фильтра

  **Форма вызова [`iirfiltsos_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17575):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_rrrf_groupdelay(input__q input__fc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4112](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4112) · [liquid.h:4118](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4118)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a221c7613609bc8a).

- [`audio\dsp\iirfiltsos_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7572)

  вывести свойства object iirfiltsos на стандартный вывод

  **Форма вызова [`iirfiltsos_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7572):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_rrrf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4082](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4082) · [liquid.h:4118](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4118)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f64d11be41a7c085).

- [`audio\dsp\iirfiltsos_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7578)

  очистить/сбросить внутренние данные object iirfiltsos

  **Форма вызова [`iirfiltsos_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7578):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_rrrf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4085](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4085) · [liquid.h:4118](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4118)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b20b8ef1fe89ecf3).

- [`audio\dsp\iirfiltsos_rrrf_set_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L17621)

  явно установить коэффициенты фильтра IIR 2-го порядка

  **Форма вызова [`iirfiltsos_rrrf_set_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L17621):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_rrrf_set_coefficients(input__q input__b input__a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4071](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4071) · [liquid.h:4118](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4118)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_53df9d715b13434a).

<a id="family-dsp-hilbert"></a>
### Преобразование Hilbert

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y`, `_n` | Hilbert-decimator: `2×_n` вещественных входных отсчётов → `_n` комплексных. Interpolator: `_n` комплексных → `2×_n` вещественных. |
| `_ftype`, `_as`, `_ap` | Полудлина FIR либо тип IIR-прототипа; подавление/неравномерность задаются в dB. |

- [`audio\dsp\iirhilbf_c2r_execute`](../../docs/core_catalog/bindings/audio.lm2#L17636)

  Выполнить преобразование Гильберта (от сложного к реальному)

  **Форма вызова [`iirhilbf_c2r_execute`](../../docs/core_catalog/bindings/audio.lm2#L17636):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_c2r_execute(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3744](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3744) · [liquid.h:3800](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3800)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bbc86634a5a64948).

- [`audio\dsp\iirhilbf_c2r_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17676)

  Выполнить преобразование Гильберта (от сложного к действительному) на блоке выборок

  **Форма вызова [`iirhilbf_c2r_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17676):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_c2r_execute_block(input__q input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3752](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3752) · [liquid.h:3800](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3800)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d47842fb32c8b4a5).

- [`audio\dsp\iirhilbf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7589)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`iirhilbf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7589):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3709](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3709) · [liquid.h:3800](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3800)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_06031fdb66c1548b).

- [`audio\dsp\iirhilbf_create`](../../docs/core_catalog/bindings/audio.lm2#L18130)

  Создайте object iirhilb с определенным type фильтра, порядком и желаемым затуханием в полосе пропускания и задерживания.

  **Форма вызова [`iirhilbf_create`](../../docs/core_catalog/bindings/audio.lm2#L18130):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_create(input__ftype input__n input__ap input__as)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3698](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3698) · [liquid.h:3800](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3800)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_56b053aa2803171d).

- [`audio\dsp\iirhilbf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30393)

  Создайте object iirhilb по умолчанию с определенным порядком фильтра.

  **Форма вызова [`iirhilbf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30393):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_create_default(input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3712](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3712) · [liquid.h:3800](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3800)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0f9e1651450232d2).

- [`audio\dsp\iirhilbf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L17700)

  Выполнить дециматор преобразования Гильберта (от вещественного к комплексному)

  **Форма вызова [`iirhilbf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L17700):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_decim_execute(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3762](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3762) · [liquid.h:3800](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3800)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_13686fc3217d9321).

- [`audio\dsp\iirhilbf_decim_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17717)

  Выполнить дециматор преобразования Гильберта (от вещественного к комплексному) на блоке выборок

  **Форма вызова [`iirhilbf_decim_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17717):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_decim_execute_block(input__q input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3770](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3770) · [liquid.h:3800](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3800)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ebb354da26f926ed).

- [`audio\dsp\iirhilbf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7599)

  Уничтожьте преобразование Гильберта с конечной импульсной характеристикой, освободив всю внутренне выделенную memory и object.

  **Форма вызова [`iirhilbf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7599):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3716](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3716) · [liquid.h:3800](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3800)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0148bb9754f390ab).

- [`audio\dsp\iirhilbf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L17644)

  Выполнить интерполятор преобразования Гильберта (от вещественного к комплексному)

  **Форма вызова [`iirhilbf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L17644):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_interp_execute(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3781](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3781) · [liquid.h:3800](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3800)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eaaf6621cd9f57ff).

- [`audio\dsp\iirhilbf_interp_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17685)

  Выполнить интерполятор преобразования Гильберта (от комплексного к действительному) на блоке выборок

  **Форма вызова [`iirhilbf_interp_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17685):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_interp_execute_block(input__q input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3789](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3789) · [liquid.h:3800](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3800)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_431343c1135cae17).

- [`audio\dsp\iirhilbf_print`](../../docs/core_catalog/bindings/audio.lm2#L7605)

  Вывести внутренние данные object iirhilb на стандартный вывод

  **Форма вызова [`iirhilbf_print`](../../docs/core_catalog/bindings/audio.lm2#L7605):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3720](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3720) · [liquid.h:3800](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3800)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_86d392ab90bbca34).

- [`audio\dsp\iirhilbf_r2c_execute`](../../docs/core_catalog/bindings/audio.lm2#L17659)

  Выполнить преобразование Гильберта (от вещественного к комплексному)

  **Форма вызова [`iirhilbf_r2c_execute`](../../docs/core_catalog/bindings/audio.lm2#L17659):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_r2c_execute(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3726](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3726) · [liquid.h:3800](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3800)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d93e5dc257ad87be).

- [`audio\dsp\iirhilbf_r2c_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17726)

  Выполнить преобразование Гильберта (от вещественного к комплексному) на блоке выборок

  **Форма вызова [`iirhilbf_r2c_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17726):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_r2c_execute_block(input__q input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3734](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3734) · [liquid.h:3800](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3800)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_92e5103f2b16e543).

- [`audio\dsp\iirhilbf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7611)

  Сбросить внутреннее состояние object iirhilb

  **Форма вызова [`iirhilbf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7611):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3723](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3723) · [liquid.h:3800](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3800)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5b5b21be41b7a071).

<a id="family-dsp-iirinterp"></a>
### Интерполяция с IIR-фильтром

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y`, `_n` | Один входной отсчёт даёт M выходных. В `execute_block` вход имеет `_n` элементов, выход — `_n×M`. |
| `_b`, `_nb`, `_a`, `_na` | Коэффициенты числителя и знаменателя IIR с отдельными длинами `_nb` и `_na`. |
| `_M` | Целочисленный коэффициент изменения частоты. |
| `_ftype` | Тип прототипа; в импульсных фильтрах `_k` — отсчётов на символ, `_m` — задержка в символах, `_beta` — roll-off, `_dt`/`_mu` — дробное смещение отсчёта. |
| `_fc`, `_f0`, `_as`, `_ap` | Частота/полоса нормированы к частоте дискретизации; подавление `_as`/`_As` и неравномерность `_ap` задаются в dB. |

- [`audio\dsp\iirinterp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7622)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`iirinterp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7622):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_cccf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4482](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4482) · [liquid.h:4529](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4529)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b832d9d742c8849e).

- [`audio\dsp\iirinterp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L28236)

  Создайте бесконечный интерполятор импульсной характеристики из внешних коэффициентов. Обратите внимание, что количество коэффициентов прямой и обратной связи не обязательно должно быть равным, но они должны быть ненулевыми. Более того, первый коэффициент обратной связи \(a_0\) не может быть равен нулю, иначе фильтр будет недействителен, поскольку это значение вычитается из всех коэффициентов. По соображениям стабильности количество коэффициентов не должно превышать примерно 8 для чисел с плавающей запятой single precision.

  **Форма вызова [`iirinterp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L28236):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_cccf_create(input__M input__b input__nb input__a input__na)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4435](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4435) · [liquid.h:4529](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4529)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3b2fb7f3966b13e4).

- [`audio\dsp\iirinterp_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L29833)

  Создайте object интерполятора с прототипом Баттерворта по умолчанию.

  **Форма вызова [`iirinterp_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L29833):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_cccf_create_default(input__M input__order)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4455](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4455) · [liquid.h:4529](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4529)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a756881d3259e3f2).

- [`audio\dsp\iirinterp_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L27265)

  Создайте интерполятор IIR из прототипа.

  **Форма вызова [`iirinterp_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L27265):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_cccf_create_prototype(input__M input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4461](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4461) · [liquid.h:4529](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4529)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cdaf7a2859bf96bb).

- [`audio\dsp\iirinterp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7632)

  Уничтожить object интерполятора и освободить внутреннюю memory

  **Форма вызова [`iirinterp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7632):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_cccf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4485](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4485) · [liquid.h:4529](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4529)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4374b2abdbd66b38).

- [`audio\dsp\iirinterp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17741)

  Выполнить интерполяцию на одном входном отсчете и записать \(M\) выходные отсчеты (\(M\) — коэффициент интерполяции)

  **Форма вызова [`iirinterp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17741):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_cccf_execute(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4494](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4494) · [liquid.h:4529](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4529)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_30a5a57e160e1db5).

- [`audio\dsp\iirinterp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17771)

  Выполнить интерполяцию на блоке входных выборок

  **Форма вызова [`iirinterp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17771):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_cccf_execute_block(input__q input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4503](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4503) · [liquid.h:4529](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4529)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_140f302dfb0e1077).

- [`audio\dsp\iirinterp_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17754)

  Вычислить и вернуть групповую задержку object

  **Форма вызова [`iirinterp_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17754):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_cccf_groupdelay(input__q input__fc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4513](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4513) · [liquid.h:4529](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4529)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a33249ad7ff16934).

- [`audio\dsp\iirinterp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7638)

  Распечатать внутренние данные object интерполятора на стандартный вывод

  **Форма вызова [`iirinterp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7638):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_cccf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4488](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4488) · [liquid.h:4529](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4529)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e58def10e6c8a86c).

- [`audio\dsp\iirinterp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7644)

  Сбросить object интерполятора

  **Форма вызова [`iirinterp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7644):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_cccf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4491](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4491) · [liquid.h:4529](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4529)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b4fa7cb3f75932ae).

- [`audio\dsp\iirinterp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7655)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`iirinterp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7655):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_crcf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4482](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4482) · [liquid.h:4524](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4524)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ec932455b6464e3f).

- [`audio\dsp\iirinterp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L28513)

  Создайте бесконечный интерполятор импульсной характеристики из внешних коэффициентов. Обратите внимание, что количество коэффициентов прямой и обратной связи не обязательно должно быть равным, но они должны быть ненулевыми. Более того, первый коэффициент обратной связи \(a_0\) не может быть равен нулю, иначе фильтр будет недействителен, поскольку это значение вычитается из всех коэффициентов. По соображениям стабильности количество коэффициентов не должно превышать примерно 8 для чисел с плавающей запятой single precision.

  **Форма вызова [`iirinterp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L28513):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_crcf_create(input__M input__b input__nb input__a input__na)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4435](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4435) · [liquid.h:4524](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4524)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9793eefb841489d2).

- [`audio\dsp\iirinterp_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L29845)

  Создайте object интерполятора с прототипом Баттерворта по умолчанию.

  **Форма вызова [`iirinterp_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L29845):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_crcf_create_default(input__M input__order)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4455](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4455) · [liquid.h:4524](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4524)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e583350925eddc4d).

- [`audio\dsp\iirinterp_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L27291)

  Создайте интерполятор IIR из прототипа.

  **Форма вызова [`iirinterp_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L27291):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_crcf_create_prototype(input__M input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4461](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4461) · [liquid.h:4524](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4524)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2d6663cc2a424d91).

- [`audio\dsp\iirinterp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7665)

  Уничтожить object интерполятора и освободить внутреннюю memory

  **Форма вызова [`iirinterp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7665):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_crcf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4485](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4485) · [liquid.h:4524](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4524)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bdca21278ea09bd1).

- [`audio\dsp\iirinterp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17786)

  Выполнить интерполяцию на одном входном отсчете и записать \(M\) выходные отсчеты (\(M\) — коэффициент интерполяции)

  **Форма вызова [`iirinterp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17786):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_crcf_execute(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4494](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4494) · [liquid.h:4524](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4524)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_723d944c0614b79a).

- [`audio\dsp\iirinterp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17816)

  Выполнить интерполяцию на блоке входных выборок

  **Форма вызова [`iirinterp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17816):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_crcf_execute_block(input__q input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4503](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4503) · [liquid.h:4524](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4524)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_781885c46e2b9b8a).

- [`audio\dsp\iirinterp_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17799)

  Вычислить и вернуть групповую задержку object

  **Форма вызова [`iirinterp_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17799):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_crcf_groupdelay(input__q input__fc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4513](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4513) · [liquid.h:4524](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4524)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d332240456ae23e2).

- [`audio\dsp\iirinterp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7671)

  Распечатать внутренние данные object интерполятора на стандартный вывод

  **Форма вызова [`iirinterp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7671):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_crcf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4488](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4488) · [liquid.h:4524](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4524)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_97871099d92dbec7).

- [`audio\dsp\iirinterp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7677)

  Сбросить object интерполятора

  **Форма вызова [`iirinterp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7677):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_crcf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4491](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4491) · [liquid.h:4524](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4524)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3ffb3685db6520de).

- [`audio\dsp\iirinterp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7688)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`iirinterp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7688):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_rrrf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4482](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4482) · [liquid.h:4519](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4519)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_604977bb147f2ecf).

- [`audio\dsp\iirinterp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L28534)

  Создайте бесконечный интерполятор импульсной характеристики из внешних коэффициентов. Обратите внимание, что количество коэффициентов прямой и обратной связи не обязательно должно быть равным, но они должны быть ненулевыми. Более того, первый коэффициент обратной связи \(a_0\) не может быть равен нулю, иначе фильтр будет недействителен, поскольку это значение вычитается из всех коэффициентов. По соображениям стабильности количество коэффициентов не должно превышать примерно 8 для чисел с плавающей запятой single precision.

  **Форма вызова [`iirinterp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L28534):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_rrrf_create(input__M input__b input__nb input__a input__na)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4435](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4435) · [liquid.h:4519](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4519)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0cdfc5a18edfb57d).

- [`audio\dsp\iirinterp_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L29857)

  Создайте object интерполятора с прототипом Баттерворта по умолчанию.

  **Форма вызова [`iirinterp_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L29857):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_rrrf_create_default(input__M input__order)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4455](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4455) · [liquid.h:4519](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4519)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_691eb069a440f3f6).

- [`audio\dsp\iirinterp_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L27317)

  Создайте интерполятор IIR из прототипа.

  **Форма вызова [`iirinterp_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L27317):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_rrrf_create_prototype(input__M input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4461](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4461) · [liquid.h:4519](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4519)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_71538ce751a1b8f4).

- [`audio\dsp\iirinterp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7698)

  Уничтожить object интерполятора и освободить внутреннюю memory

  **Форма вызова [`iirinterp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7698):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_rrrf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4485](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4485) · [liquid.h:4519](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4519)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_12245c799040fe02).

- [`audio\dsp\iirinterp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17844)

  Выполнить интерполяцию на одном входном отсчете и записать \(M\) выходные отсчеты (\(M\) — коэффициент интерполяции)

  **Форма вызова [`iirinterp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17844):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_rrrf_execute(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4494](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4494) · [liquid.h:4519](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4519)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dd04a1b8c86e9d05).

- [`audio\dsp\iirinterp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17861)

  Выполнить интерполяцию на блоке входных выборок

  **Форма вызова [`iirinterp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17861):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4503](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4503) · [liquid.h:4519](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4519)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bd9f37ed3dceaf5a).

- [`audio\dsp\iirinterp_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17829)

  Вычислить и вернуть групповую задержку object

  **Форма вызова [`iirinterp_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17829):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_rrrf_groupdelay(input__q input__fc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4513](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4513) · [liquid.h:4519](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4519)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0691e72cc69a7942).

- [`audio\dsp\iirinterp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7704)

  Распечатать внутренние данные object интерполятора на стандартный вывод

  **Форма вызова [`iirinterp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7704):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_rrrf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4488](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4488) · [liquid.h:4519](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4519)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4639f9321fde3eaf).

- [`audio\dsp\iirinterp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7710)

  Сбросить object интерполятора

  **Форма вызова [`iirinterp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7710):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_rrrf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4491](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4491) · [liquid.h:4519](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4519)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_640bbc83219e6102).

<a id="family-dsp-filter-analysis"></a>
### Характеристики фильтра

| Аргументы | Назначение и использование |
| --- | --- |
| `_h`, `_h_len` | Коэффициенты фильтра и число коэффициентов. |
| `_g`, `_g_len`, `_lag` | Второй фильтр и его длина для корреляции; `_lag` — сдвиг в отсчётах. |
| `_fc`, `_H`, `_nfft` | Нормированная частота, место для комплексного отклика и размер FFT при оценке характеристик. |
| `_rms`, `_max` | Выходные RMS и максимальное значение характеристики, вычисляемой выбранной функцией. |

- [`audio\dsp\liquid_filter_autocorr`](../../docs/core_catalog/bindings/audio.lm2#L26514)

  liquid_filter_autocorr()

  **Форма вызова [`liquid_filter_autocorr`](../../docs/core_catalog/bindings/audio.lm2#L26514):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_filter_autocorr(input__h input__h_len input__lag)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [firdes.c:492](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/firdes.c#L492) · [liquid.h:2879](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2879)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bb3d0c17aae3734f).

- [`audio\dsp\liquid_filter_crosscorr`](../../docs/core_catalog/bindings/audio.lm2#L26757)

  liquid_filter_crosscorr()

  **Форма вызова [`liquid_filter_crosscorr`](../../docs/core_catalog/bindings/audio.lm2#L26757):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_filter_crosscorr(input__h input__h_len input__g input__g_len input__lag)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [firdes.c:522](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/firdes.c#L522) · [liquid.h:2890](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2890)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bc5bc098c9c19d9e).

- [`audio\dsp\liquid_filter_energy`](../../docs/core_catalog/bindings/audio.lm2#L26499)

  Вычислить относительную внеполосную энергию

  **Форма вызова [`liquid_filter_energy`](../../docs/core_catalog/bindings/audio.lm2#L26499):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_filter_energy(input__h input__h_len input__fc input__nfft)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [firdes.c:615](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/firdes.c#L615) · [liquid.h:2921](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2921)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c8364b87c175e8a7).

- [`audio\dsp\liquid_filter_isi`](../../docs/core_catalog/bindings/audio.lm2#L27016)

  liquid_filter_isi()

  **Форма вызова [`liquid_filter_isi`](../../docs/core_catalog/bindings/audio.lm2#L27016):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_filter_isi(input__h input__k input__m input__rms input__max)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [firdes.c:575](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/firdes.c#L575) · [liquid.h:2905](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2905)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_530fbdcccb9f56fe).

- [`audio\dsp\liquid_freqrespcf`](../../docs/core_catalog/bindings/audio.lm2#L24742)

  Получите статическую частотную характеристику из коэффициентов фильтра на определенной частоте с комплексными коэффициентами.

  **Форма вызова [`liquid_freqrespcf`](../../docs/core_catalog/bindings/audio.lm2#L24742):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_freqrespcf(input__h input__h_len input__fc input__H)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2943](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2943) · [liquid.h:2949](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2949)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_16e5e76aae4d02ac).

- [`audio\dsp\liquid_freqrespf`](../../docs/core_catalog/bindings/audio.lm2#L26457)

  Получите статическую частотную характеристику из коэффициентов фильтра на определенной частоте с вещественными коэффициентами.

  **Форма вызова [`liquid_freqrespf`](../../docs/core_catalog/bindings/audio.lm2#L26457):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_freqrespf(input__h input__h_len input__fc input__H)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2932](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2932) · [liquid.h:2938](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2938)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6d6666447cca4f27).

- [`audio\dsp\liquid_levinson`](../../docs/core_catalog/bindings/audio.lm2#L26651)

  решить уравнения Юла-Уокера, используя рекурсию Левинсона-Дурбина для автокорреляции _symmetric_

  **Форма вызова [`liquid_levinson`](../../docs/core_catalog/bindings/audio.lm2#L26651):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_levinson(input__r input__p input__a input__e)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lpc.c:69](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/lpc.c#L69) · [liquid.h:3195](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3195)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a6c9fe3fefa004f6).

- [`audio\dsp\liquid_lpc`](../../docs/core_catalog/bindings/audio.lm2#L27033)

  линейное предсказание

  **Форма вызова [`liquid_lpc`](../../docs/core_catalog/bindings/audio.lm2#L27033):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_lpc(input__x input__n input__p input__a input__g)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lpc.c:34](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/lpc.c#L34) · [liquid.h:3179](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3179)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f02b66c8a16d644b).

<a id="family-dsp-ordfilt"></a>
### Порядковые статистики

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_n`, `_k`, `_m` | Длина окна и ранг выбираемого элемента; конкретный конструктор задаёт окно `_n` или `2×_m+1`. |
| `_x`, `_y`, `_n` | Входные `_x` и выходные `_y` отсчёты; блочные формы обрабатывают `_n` элементов. |

- [`audio\dsp\ordfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L8934)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`ordfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L8934):**

  ```lm2
  audio\dsp\liquid_dsp\ordfilt_rrrf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:5687](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5687) · [liquid.h:5738](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5738)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b6d2ad944d6ef065).

- [`audio\dsp\ordfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L30341)

  Создайте object фильтра статистики заказов (ordfilt), указав размер buffer и соответствующий index выборки статистики заказов.

  **Форма вызова [`ordfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L30341):**

  ```lm2
  audio\dsp\liquid_dsp\ordfilt_rrrf_create(input__n input__k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:5676](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5676) · [liquid.h:5738](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5738)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e63ea472b822ee87).

- [`audio\dsp\ordfilt_rrrf_create_medfilt`](../../docs/core_catalog/bindings/audio.lm2#L30260)

  Создайте медианный фильтр путем определения полудлины buffer.

  **Форма вызова [`ordfilt_rrrf_create_medfilt`](../../docs/core_catalog/bindings/audio.lm2#L30260):**

  ```lm2
  audio\dsp\liquid_dsp\ordfilt_rrrf_create_medfilt(input__m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:5683](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5683) · [liquid.h:5738](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5738)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d92ffab98b3a9b0f).

- [`audio\dsp\ordfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8944)

  Уничтожить object фильтра и освободить всю внутреннюю memory.

  **Форма вызова [`ordfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8944):**

  ```lm2
  audio\dsp\liquid_dsp\ordfilt_rrrf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:5690](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5690) · [liquid.h:5738](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5738)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_99b54beec7d06f1b).

- [`audio\dsp\ordfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L19751)

  Выполнить во внутреннем buffer фильтра

  **Форма вызова [`ordfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L19751):**

  ```lm2
  audio\dsp\liquid_dsp\ordfilt_rrrf_execute(input__q input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:5713](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5713) · [liquid.h:5738](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5738)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3295943aae9b33bc).

- [`audio\dsp\ordfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L19784)

  Выполнить фильтр на блоке входных выборок; разрешена операция на месте (_x и _y могут указывать на одно и то же место в memory)

  **Форма вызова [`ordfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L19784):**

  ```lm2
  audio\dsp\liquid_dsp\ordfilt_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:5727](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5727) · [liquid.h:5738](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5738)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2726d7cbb51a2897).

- [`audio\dsp\ordfilt_rrrf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L19738)

  Выполнить фильтр по одной выборке, что эквивалентно push() и Execute().

  **Форма вызова [`ordfilt_rrrf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L19738):**

  ```lm2
  audio\dsp\liquid_dsp\ordfilt_rrrf_execute_one(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:5719](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5719) · [liquid.h:5738](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5738)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8f3b2709397e6fef).

- [`audio\dsp\ordfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L8950)

  Вывести информацию об object фильтра на стандартный вывод

  **Форма вызова [`ordfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L8950):**

  ```lm2
  audio\dsp\liquid_dsp\ordfilt_rrrf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:5696](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5696) · [liquid.h:5738](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5738)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c9edd97f126cf422).

- [`audio\dsp\ordfilt_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L19723)

  Поместите образец во внутренний buffer object фильтра.

  **Форма вызова [`ordfilt_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L19723):**

  ```lm2
  audio\dsp\liquid_dsp\ordfilt_rrrf_push(input__q input__x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:5699](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5699) · [liquid.h:5738](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5738)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2e334bd17d4312a8).

- [`audio\dsp\ordfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L8956)

  Сбросить внутренний buffer object фильтра

  **Форма вызова [`ordfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L8956):**

  ```lm2
  audio\dsp\liquid_dsp\ordfilt_rrrf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:5693](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5693) · [liquid.h:5738](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5738)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b437fcc5cdbf9753).

- [`audio\dsp\ordfilt_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L19766)

  Записать блок сэмплов во внутренний buffer object.

  **Форма вызова [`ordfilt_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L19766):**

  ```lm2
  audio\dsp\liquid_dsp\ordfilt_rrrf_write(input__q input__x input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:5705](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5705) · [liquid.h:5738](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5738)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f3523466aba4fbc7).

<a id="family-dsp-resamp2"></a>
### Изменение частоты в два раза

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_x`, `_y0`, `_y1` | Два входных отсчёта `_x` и два выхода банка: низкочастотный `_y0` и высокочастотный `_y1`. |

- [`audio\dsp\resamp2_cccf_filter_execute`](../../docs/core_catalog/bindings/audio.lm2#L20343)

  Выполните ресэмплер как полуполосный фильтр для одной входной выборки \(x\), где \(y_0\) — выход эффективного фильтра нижних частот, а \(y_1\) — выход эффективного фильтра верхних частот.

  **Форма вызова [`resamp2_cccf_filter_execute`](../../docs/core_catalog/bindings/audio.lm2#L20343):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_cccf_filter_execute(input__q input__x input__y0 input__y1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4815](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4815) · [liquid.h:4876](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4876)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5fa3003f71bfeae4).

- [`audio\dsp\resamp2_crcf_filter_execute`](../../docs/core_catalog/bindings/audio.lm2#L20440)

  Выполните ресэмплер как полуполосный фильтр для одной входной выборки \(x\), где \(y_0\) — выход эффективного фильтра нижних частот, а \(y_1\) — выход эффективного фильтра верхних частот.

  **Форма вызова [`resamp2_crcf_filter_execute`](../../docs/core_catalog/bindings/audio.lm2#L20440):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_crcf_filter_execute(input__q input__x input__y0 input__y1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4815](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4815) · [liquid.h:4871](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4871)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_57460425a7c8ca2b).

- [`audio\dsp\resamp2_rrrf_filter_execute`](../../docs/core_catalog/bindings/audio.lm2#L20578)

  Выполните ресэмплер как полуполосный фильтр для одной входной выборки \(x\), где \(y_0\) — выход эффективного фильтра нижних частот, а \(y_1\) — выход эффективного фильтра верхних частот.

  **Форма вызова [`resamp2_rrrf_filter_execute`](../../docs/core_catalog/bindings/audio.lm2#L20578):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_rrrf_filter_execute(input__q input__x input__y0 input__y1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:4815](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4815) · [liquid.h:4866](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4866)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4e7e437a0ab37ed2).

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
