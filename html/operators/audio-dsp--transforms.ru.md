# Спектральные преобразования

Спектральные преобразования — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

FFT переводит блок между временным и частотным представлениями. Анализаторы спектра накапливают оценки по последовательным блокам; спектрограмма и waterfall дополнительно связывают спектр со временем.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L3835) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-transforms"></a>
## Спектральные преобразования

Преобразование сигналов и оценка их спектральных характеристик.


<a id="family-dsp-asgram"></a>
### Текстовое представление спектра

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_nfft` | Число частотных отсчётов спектра и ширина строки ASCII. |
| `_x`, `_n` | Входные `_x` и выходные `_y` отсчёты; блочные формы обрабатывают `_n` элементов. |
| `_ascii`, `_peakval`, `_peakfreq` | Выходная строка и значения пика: уровень в dB и нормированная частота. |
| `_ref`, `_div` | Опорный уровень и шаг шкалы ASCII в dB. |

- [`audio\dsp\asgramcf_autoscale_disable`](../../docs/core_catalog/bindings/audio.lm2#L4155)

  Отключить автоматическое масштабирование дисплея на основе оценки минимального уровня шума.

  **Форма вызова [`asgramcf_autoscale_disable`](../../docs/core_catalog/bindings/audio.lm2#L4155):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_autoscale_disable(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2377](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2377) · [liquid.h:2428](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_428ca2c7d43b819d).

- [`audio\dsp\asgramcf_autoscale_enable`](../../docs/core_catalog/bindings/audio.lm2#L4161)

  Включить автоматическое масштабирование дисплея на основе оценки минимального уровня шума.

  **Форма вызова [`asgramcf_autoscale_enable`](../../docs/core_catalog/bindings/audio.lm2#L4161):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_autoscale_enable(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2374](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2374) · [liquid.h:2428](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e87d8b230d85c91d).

- [`audio\dsp\asgramcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L4145)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`asgramcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L4145):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2365](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2365) · [liquid.h:2428](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b753a3c055cb6de2).

- [`audio\dsp\asgramcf_create`](../../docs/core_catalog/bindings/audio.lm2#L30491)

  Создайте object asgram размером _nfft.

  **Форма вызова [`asgramcf_create`](../../docs/core_catalog/bindings/audio.lm2#L30491):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_create(input__nfft)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2361](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2361) · [liquid.h:2428](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f08c4af111f090c8).

- [`audio\dsp\asgramcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L4167)

  Уничтожить object asgram, освободив всю внутренне выделенную memory.

  **Форма вызова [`asgramcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L4167):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2368](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2368) · [liquid.h:2428](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e80207c2cf98e1d9).

- [`audio\dsp\asgramcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12413)

  Вычислить выходные данные спектральной периодограммы из текущего содержимого buffer и вернуть string символов ascii для отображения вместе с пиковым значением и его местоположением на частоте.

  **Форма вызова [`asgramcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12413):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_execute(input__q input__ascii input__peakval input__peakfreq)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2412](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2412) · [liquid.h:2428](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7fb065d737ce9a81).

- [`audio\dsp\asgramcf_print`](../../docs/core_catalog/bindings/audio.lm2#L4173)

  Вычислить выходные данные спектральной периодограммы на основе текущего содержимого buffer и вывести стандартный format на стандартный вывод.

  **Форма вызова [`asgramcf_print`](../../docs/core_catalog/bindings/audio.lm2#L4173):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2424](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2424) · [liquid.h:2428](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3eefc1b52e9dd21d).

- [`audio\dsp\asgramcf_push`](../../docs/core_catalog/bindings/audio.lm2#L12352)

  Поместите один образец в object аграммы, при необходимости выполнив внутреннее преобразование.

  **Форма вызова [`asgramcf_push`](../../docs/core_catalog/bindings/audio.lm2#L12352):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_push(input__q input__x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2396](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2396) · [liquid.h:2428](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5d98526aa7228682).

- [`audio\dsp\asgramcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L4179)

  Сброс внутреннего состояния object аграммы

  **Форма вызова [`asgramcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L4179):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2371](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2371) · [liquid.h:2428](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2b7304ebb311c7b6).

- [`audio\dsp\asgramcf_set_display`](../../docs/core_catalog/bindings/audio.lm2#L12365)

  Установите символы дисплея 10 для выходной string, начиная с самого слабого и заканчивая самым сильным.

  **Форма вызова [`asgramcf_set_display`](../../docs/core_catalog/bindings/audio.lm2#L12365):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_set_display(input__q input__ascii)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2389](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2389) · [liquid.h:2428](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c5ea3bd5455f81e3).

- [`audio\dsp\asgramcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12380)

  Установите масштаб и offset спектрограммы в формате dB для целей отображения.

  **Форма вызова [`asgramcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12380):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_set_scale(input__q input__ref input__div)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2380](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2380) · [liquid.h:2428](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f8fa44d6ad9781d3).

- [`audio\dsp\asgramcf_write`](../../docs/core_catalog/bindings/audio.lm2#L12395)

  Запишите блок образцов в object asgram, выполняя внутренние преобразования по мере необходимости.

  **Форма вызова [`asgramcf_write`](../../docs/core_catalog/bindings/audio.lm2#L12395):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_write(input__q input__x input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2403](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2403) · [liquid.h:2428](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0d6c880f55645ce2).

- [`audio\dsp\asgramf_autoscale_disable`](../../docs/core_catalog/bindings/audio.lm2#L4200)

  Отключить автоматическое масштабирование дисплея на основе оценки минимального уровня шума.

  **Форма вызова [`asgramf_autoscale_disable`](../../docs/core_catalog/bindings/audio.lm2#L4200):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_autoscale_disable(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2377](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2377) · [liquid.h:2433](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1dbb708d3c61d4ad).

- [`audio\dsp\asgramf_autoscale_enable`](../../docs/core_catalog/bindings/audio.lm2#L4206)

  Включить автоматическое масштабирование дисплея на основе оценки минимального уровня шума.

  **Форма вызова [`asgramf_autoscale_enable`](../../docs/core_catalog/bindings/audio.lm2#L4206):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_autoscale_enable(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2374](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2374) · [liquid.h:2433](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_aa0ea775c6fbf8b8).

- [`audio\dsp\asgramf_copy`](../../docs/core_catalog/bindings/audio.lm2#L4190)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`asgramf_copy`](../../docs/core_catalog/bindings/audio.lm2#L4190):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2365](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2365) · [liquid.h:2433](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e7d30974669dabfa).

- [`audio\dsp\asgramf_create`](../../docs/core_catalog/bindings/audio.lm2#L30501)

  Создайте object asgram размером _nfft.

  **Форма вызова [`asgramf_create`](../../docs/core_catalog/bindings/audio.lm2#L30501):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_create(input__nfft)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2361](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2361) · [liquid.h:2433](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_41d6a48860aaa795).

- [`audio\dsp\asgramf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L4212)

  Уничтожить object asgram, освободив всю внутренне выделенную memory.

  **Форма вызова [`asgramf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L4212):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2368](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2368) · [liquid.h:2433](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_33693d269813584e).

- [`audio\dsp\asgramf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12472)

  Вычислить выходные данные спектральной периодограммы из текущего содержимого buffer и вернуть string символов ascii для отображения вместе с пиковым значением и его местоположением на частоте.

  **Форма вызова [`asgramf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12472):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_execute(input__q input__ascii input__peakval input__peakfreq)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2412](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2412) · [liquid.h:2433](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_71b362e6ab8bc7bf).

- [`audio\dsp\asgramf_print`](../../docs/core_catalog/bindings/audio.lm2#L4218)

  Вычислить выходные данные спектральной периодограммы на основе текущего содержимого buffer и вывести стандартный format на стандартный вывод.

  **Форма вызова [`asgramf_print`](../../docs/core_catalog/bindings/audio.lm2#L4218):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2424](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2424) · [liquid.h:2433](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_55d8a1a693c52e28).

- [`audio\dsp\asgramf_push`](../../docs/core_catalog/bindings/audio.lm2#L12439)

  Поместите один образец в object аграммы, при необходимости выполнив внутреннее преобразование.

  **Форма вызова [`asgramf_push`](../../docs/core_catalog/bindings/audio.lm2#L12439):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_push(input__q input__x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2396](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2396) · [liquid.h:2433](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ac7ae770b40a648c).

- [`audio\dsp\asgramf_reset`](../../docs/core_catalog/bindings/audio.lm2#L4224)

  Сброс внутреннего состояния object аграммы

  **Форма вызова [`asgramf_reset`](../../docs/core_catalog/bindings/audio.lm2#L4224):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2371](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2371) · [liquid.h:2433](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9a0b89ff3962357b).

- [`audio\dsp\asgramf_set_display`](../../docs/core_catalog/bindings/audio.lm2#L12426)

  Установите символы дисплея 10 для выходной string, начиная с самого слабого и заканчивая самым сильным.

  **Форма вызова [`asgramf_set_display`](../../docs/core_catalog/bindings/audio.lm2#L12426):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_set_display(input__q input__ascii)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2389](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2389) · [liquid.h:2433](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_105a320a62faabf4).

- [`audio\dsp\asgramf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12454)

  Установите масштаб и offset спектрограммы в формате dB для целей отображения.

  **Форма вызова [`asgramf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12454):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_set_scale(input__q input__ref input__div)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2380](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2380) · [liquid.h:2433](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7b565ca63f1608c0).

- [`audio\dsp\asgramf_write`](../../docs/core_catalog/bindings/audio.lm2#L12487)

  Запишите блок образцов в object asgram, выполняя внутренние преобразования по мере необходимости.

  **Форма вызова [`asgramf_write`](../../docs/core_catalog/bindings/audio.lm2#L12487):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_write(input__q input__x input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2403](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2403) · [liquid.h:2433](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_50bb99f50c28e0e2).

<a id="family-dsp-fft"></a>
### Преобразование Fourier

| Аргументы | Назначение и использование |
| --- | --- |
| `_p` | Подготовленный план FFT, сохраняемый между вычислениями. |
| `_n`, `_x`, `_y` | Длина преобразования и входной/выходной массивы соответствующего типа. |
| `_dir`, `_type`, `_flags` | Направление FFT либо тип вещественного преобразования и флаги планирования. |

- [`audio\dsp\fft_create_plan`](../../docs/core_catalog/bindings/audio.lm2#L28129)

  **Форма вызова [`fft_create_plan`](../../docs/core_catalog/bindings/audio.lm2#L28129):**

  ```lm2
  audio\dsp\liquid_dsp\fft_create_plan(input__n input__x input__y input__dir input__flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2155](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2513b37350325117).

- [`audio\dsp\fft_create_plan_r2r_1d`](../../docs/core_catalog/bindings/audio.lm2#L28323)

  **Форма вызова [`fft_create_plan_r2r_1d`](../../docs/core_catalog/bindings/audio.lm2#L28323):**

  ```lm2
  audio\dsp\liquid_dsp\fft_create_plan_r2r_1d(input__n input__x input__y input__type input__flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2155](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_422888000bf8748f).

- [`audio\dsp\fft_destroy_plan`](../../docs/core_catalog/bindings/audio.lm2#L5799)

  Уничтожить преобразование и освободить всю внутренне выделенную memory.

  **Форма вызова [`fft_destroy_plan`](../../docs/core_catalog/bindings/audio.lm2#L5799):**

  ```lm2
  audio\dsp\liquid_dsp\fft_destroy_plan(input__p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2112](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2112) · [liquid.h:2155](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5bee5b53a0ec3e23).

- [`audio\dsp\fft_execute`](../../docs/core_catalog/bindings/audio.lm2#L5805)

  Запустите преобразование в назначенном input buffer и запишите результат в назначенный output buffer.

  **Форма вызова [`fft_execute`](../../docs/core_catalog/bindings/audio.lm2#L5805):**

  ```lm2
  audio\dsp\liquid_dsp\fft_execute(input__p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2120](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2120) · [liquid.h:2155](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7f706b2572b7504a).

- [`audio\dsp\fft_free`](../../docs/core_catalog/bindings/audio.lm2#L29640)

  Освободите одномерный array, выделенный fft_malloc.

  **Форма вызова [`fft_free`](../../docs/core_catalog/bindings/audio.lm2#L29640):**

  ```lm2
  audio\dsp\liquid_dsp\fft_free(input__x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2084](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2084) · [liquid.h:2155](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d0d630a56837f614).

- [`audio\dsp\fft_malloc`](../../docs/core_catalog/bindings/audio.lm2#L30457)

  Выделите одномерный array, аналогичный обычному malloc. Реализация может внутренне выравнивать выделенную memory для поддержки некоторых оптимизаций. Используйте результат в качестве argument входного или выходного array для одного из method fft_create*. Как и в случае с обычным malloc, результат должен быть приведен к правильному type. memory, выделенная этой function, должна быть освобождена fft_free, а не обычным свободным.

  **Форма вызова [`fft_malloc`](../../docs/core_catalog/bindings/audio.lm2#L30457):**

  ```lm2
  audio\dsp\liquid_dsp\fft_malloc(input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2074](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2074) · [liquid.h:2155](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5f7374fe37ea5957).

- [`audio\dsp\fft_print_plan`](../../docs/core_catalog/bindings/audio.lm2#L5812)

  Вывести план преобразования и внутреннюю стратегию на стандартный вывод. Сюда входит информация о стратегии вычисления больших преобразований со многими простыми множителями или с большими простыми множителями.

  **Форма вызова [`fft_print_plan`](../../docs/core_catalog/bindings/audio.lm2#L5812):**

  ```lm2
  audio\dsp\liquid_dsp\fft_print_plan(input__p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2115](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2115) · [liquid.h:2155](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0035b709d6aa36fb).

- [`audio\dsp\fft_r2r_1d_run`](../../docs/core_catalog/bindings/audio.lm2#L28341)

  Выполнить n-точечный реальный одномерный план распределения FFT внутри _nfft : размер fft

  **Форма вызова [`fft_r2r_1d_run`](../../docs/core_catalog/bindings/audio.lm2#L28341):**

  ```lm2
  audio\dsp\liquid_dsp\fft_r2r_1d_run(input__n input__x input__y input__type input__flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2136](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2136) · [liquid.h:2155](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d72c5790164a3ce9).

- [`audio\dsp\fft_run`](../../docs/core_catalog/bindings/audio.lm2#L28147)

  Выполнить внутренний план распределения n-точек FFT _nfft : размер fft

  **Форма вызова [`fft_run`](../../docs/core_catalog/bindings/audio.lm2#L28147):**

  ```lm2
  audio\dsp\liquid_dsp\fft_run(input__n input__x input__y input__dir input__flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2124](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2124) · [liquid.h:2155](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_50517e5f08d2ce7b).

- [`audio\dsp\fft_shift`](../../docs/core_catalog/bindings/audio.lm2#L24661)

  Выполните сдвиг _n-точки FFT за время O(n) и memory O(1).

  **Форма вызова [`fft_shift`](../../docs/core_catalog/bindings/audio.lm2#L24661):**

  ```lm2
  audio\dsp\liquid_dsp\fft_shift(input__x input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2148](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2148) · [liquid.h:2155](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_03287751a1c2f0f6).

- [`audio\dsp\liquid_fftwf_cleanup_wrapper`](../../docs/core_catalog/bindings/audio.lm2#L29615)

  Если вы используете библиотеку fftw (и не переопределены в конфигурации), очистите постоянные данные планировщика. Это необходимо делать вне каких-либо method, поскольку fftw использует *статическую memory* в своем планировщике, которую невозможно очистить, если какая-либо другая function или method в вызывающем процессе создает или использует план fftw.

  **Форма вызова [`liquid_fftwf_cleanup_wrapper`](../../docs/core_catalog/bindings/audio.lm2#L29615):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_fftwf_cleanup_wrapper()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [fft_utilities.c:33](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fft/src/fft_utilities.c#L33) · [liquid.h:2157](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2157)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7068feb76556d86d).

<a id="family-dsp-fftfilt"></a>
### Блочная фильтрация через FFT

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_h`, `_h_len` | Коэффициенты фильтра и число коэффициентов. |
| `_x`, `_y`, `_n` | Блоки входа и выхода по `_n` отсчётов; `_n` выбирается при создании FFT-фильтра. |
| `_scale` | Множитель выходных отсчётов: значение для `set_scale`, место для результата `get_scale`. |

- [`audio\dsp\fftfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5670)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`fftfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5670):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_cccf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3830](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3830) · [liquid.h:3873](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3873)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0e693d1b0bd2e33e).

- [`audio\dsp\fftfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L25056)

  Создайте фильтр FIR на основе FFT с использованием внешних коэффициентов.

  **Форма вызова [`fftfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L25056):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_cccf_create(input__h input__h_len input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3822](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3822) · [liquid.h:3873](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3873)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1ff90db47df193bc).

- [`audio\dsp\fftfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5680)

  Уничтожить object фильтра и освободить всю внутреннюю memory.

  **Форма вызова [`fftfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5680):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_cccf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3833](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3833) · [liquid.h:3873](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3873)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_22adffb204c33061).

- [`audio\dsp\fftfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14562)

  Выполнить фильтр на внутреннем buffer и коэффициентах, заданных блоком входных выборок; разрешена операция на месте (_x и _y могут указывать на одно и то же место в memory)

  **Форма вызова [`fftfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14562):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_cccf_execute(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3850](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3850) · [liquid.h:3873](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3873)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d748158db96e3c69).

- [`audio\dsp\fftfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L5702)

  Получить длину внутренних коэффициентов object фильтра

  **Форма вызова [`fftfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L5702):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_cccf_get_length(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3860](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3860) · [liquid.h:3873](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3873)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e3b5ffac48ce8642).

- [`audio\dsp\fftfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L14546)

  Получите выходное масштабирование для фильтра

  **Форма вызова [`fftfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L14546):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_cccf_get_scale(input__q input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3846](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3846) · [liquid.h:3873](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3873)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_02c6d247dd9c2064).

- [`audio\dsp\fftfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5686)

  Вывести информацию об object фильтра на стандартный вывод

  **Форма вызова [`fftfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5686):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_cccf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3839](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3839) · [liquid.h:3873](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3873)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bb0c7d6ffa5bad38).

- [`audio\dsp\fftfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5692)

  Сбросить внутренний buffer object фильтра

  **Форма вызова [`fftfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5692):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_cccf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3836](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3836) · [liquid.h:3873](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3873)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f22d6884c775a3f3).

- [`audio\dsp\fftfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L14533)

  Установите выходное масштабирование для фильтра

  **Форма вызова [`fftfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L14533):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_cccf_set_scale(input__q input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3842](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3842) · [liquid.h:3873](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3873)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f4edc6f91eeb8cc7).

- [`audio\dsp\fftfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5713)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`fftfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5713):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_crcf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3830](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3830) · [liquid.h:3868](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3868)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_191644aafb0dd948).

- [`audio\dsp\fftfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26793)

  Создайте фильтр FIR на основе FFT с использованием внешних коэффициентов.

  **Форма вызова [`fftfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26793):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_crcf_create(input__h input__h_len input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3822](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3822) · [liquid.h:3868](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3868)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_38c0ac07bf77ac4c).

- [`audio\dsp\fftfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5723)

  Уничтожить object фильтра и освободить всю внутреннюю memory.

  **Форма вызова [`fftfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5723):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_crcf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3833](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3833) · [liquid.h:3868](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3868)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5c6f76b87cf4c0f5).

- [`audio\dsp\fftfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14591)

  Выполнить фильтр на внутреннем buffer и коэффициентах, заданных блоком входных выборок; разрешена операция на месте (_x и _y могут указывать на одно и то же место в memory)

  **Форма вызова [`fftfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14591):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_crcf_execute(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3850](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3850) · [liquid.h:3868](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3868)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_29e05594493185c1).

- [`audio\dsp\fftfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L5745)

  Получить длину внутренних коэффициентов object фильтра

  **Форма вызова [`fftfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L5745):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_crcf_get_length(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3860](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3860) · [liquid.h:3868](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3868)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8cf413be09735cc9).

- [`audio\dsp\fftfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L14604)

  Получите выходное масштабирование для фильтра

  **Форма вызова [`fftfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L14604):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_crcf_get_scale(input__q input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3846](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3846) · [liquid.h:3868](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3868)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e480641e0979e526).

- [`audio\dsp\fftfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L5729)

  Вывести информацию об object фильтра на стандартный вывод

  **Форма вызова [`fftfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L5729):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_crcf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3839](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3839) · [liquid.h:3868](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3868)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e05f5eaf7360bc8b).

- [`audio\dsp\fftfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5735)

  Сбросить внутренний buffer object фильтра

  **Форма вызова [`fftfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5735):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_crcf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3836](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3836) · [liquid.h:3868](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3868)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_52218d85651defdb).

- [`audio\dsp\fftfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L14575)

  Установите выходное масштабирование для фильтра

  **Форма вызова [`fftfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L14575):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_crcf_set_scale(input__q input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3842](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3842) · [liquid.h:3868](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3868)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5b20502e0dca4f85).

- [`audio\dsp\fftfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5756)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`fftfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5756):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_rrrf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3830](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3830) · [liquid.h:3863](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3863)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7f6b286de282662a).

- [`audio\dsp\fftfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L26807)

  Создайте фильтр FIR на основе FFT с использованием внешних коэффициентов.

  **Форма вызова [`fftfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L26807):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_rrrf_create(input__h input__h_len input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3822](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3822) · [liquid.h:3863](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3863)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b1a715e55c4b3205).

- [`audio\dsp\fftfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5766)

  Уничтожить object фильтра и освободить всю внутреннюю memory.

  **Форма вызова [`fftfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5766):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_rrrf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3833](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3833) · [liquid.h:3863](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3863)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9ff0d2e679deab40).

- [`audio\dsp\fftfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14646)

  Выполнить фильтр на внутреннем buffer и коэффициентах, заданных блоком входных выборок; разрешена операция на месте (_x и _y могут указывать на одно и то же место в memory)

  **Форма вызова [`fftfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14646):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_rrrf_execute(input__q input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3850](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3850) · [liquid.h:3863](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3863)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d7c095d63f01d121).

- [`audio\dsp\fftfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L5788)

  Получить длину внутренних коэффициентов object фильтра

  **Форма вызова [`fftfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L5788):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_rrrf_get_length(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3860](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3860) · [liquid.h:3863](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3863)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_46dfce3a324c4bdc).

- [`audio\dsp\fftfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L14630)

  Получите выходное масштабирование для фильтра

  **Форма вызова [`fftfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L14630):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_rrrf_get_scale(input__q input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3846](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3846) · [liquid.h:3863](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3863)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d78d57271357559d).

- [`audio\dsp\fftfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L5772)

  Вывести информацию об object фильтра на стандартный вывод

  **Форма вызова [`fftfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L5772):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_rrrf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3839](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3839) · [liquid.h:3863](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3863)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_87d0d504389c96c5).

- [`audio\dsp\fftfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5778)

  Сбросить внутренний buffer object фильтра

  **Форма вызова [`fftfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5778):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_rrrf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3836](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3836) · [liquid.h:3863](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3863)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cc2ca9a46b1c7709).

- [`audio\dsp\fftfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L14617)

  Установите выходное масштабирование для фильтра

  **Форма вызова [`fftfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L14617):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_rrrf_set_scale(input__q input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:3842](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3842) · [liquid.h:3863](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3863)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c19a843cd2173d8f).

<a id="family-dsp-spgram"></a>
### Оценка спектра

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_nfft`, `_window_len`, `_delay`, `_wtype` | Размер FFT, длина окна, шаг между спектрами в отсчётах и тип окна. |
| `_x`, `_n` | Входные отсчёты и число отсчётов блока. |
| `_psd` | Массив из `_nfft` значений спектральной плотности; `get_psd` выдаёт dB, `get_psd_mag` — линейные значения. |
| `_alpha` | Коэффициент накопления/сглаживания спектральной оценки. |
| `_freq`, `_rate` | Центральная частота и частота дискретизации для подписей шкалы. |
| `_filename` | Параметры вывода спектрограммы: имя файла, команды оформления, размер изображения и число сохраняемых временных срезов. |

- [`audio\dsp\spgramcf_clear`](../../docs/core_catalog/bindings/audio.lm2#L10359)

  Очищает внутреннее состояние object, но не внутренний buffer.

  **Форма вызова [`spgramcf_clear`](../../docs/core_catalog/bindings/audio.lm2#L10359):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_clear(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2215](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2215) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_01d57ca092fc6f0e).

- [`audio\dsp\spgramcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10311)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`spgramcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10311):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2209](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2209) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c3db74b34e02afc3).

- [`audio\dsp\spgramcf_create`](../../docs/core_catalog/bindings/audio.lm2#L27986)

  Создать object spgram, полностью определенный

  **Форма вызова [`spgramcf_create`](../../docs/core_catalog/bindings/audio.lm2#L27986):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_create(input__nfft input__wtype input__window_len input__delay)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2193](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2193) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dea34966cf4c1cf8).

- [`audio\dsp\spgramcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30512)

  Создайте object программы по умолчанию определенного размера преобразования, используя окно Кайзера-Бесселя (LIQUID_WINDOW_KAISER), длину окна, равную _nfft/2, и задержку _nfft/4.

  **Форма вызова [`spgramcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30512):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_create_default(input__nfft)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2203](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2203) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ce1b2f962390313e).

- [`audio\dsp\spgramcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10365)

  Уничтожить object spgram, освободив всю внутренне выделенную memory.

  **Форма вызова [`spgramcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10365):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2212](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2212) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8532e3db225085b8).

- [`audio\dsp\spgramcf_estimate_psd`](../../docs/core_catalog/bindings/audio.lm2#L28253)

  Оцените спектр входного сигнала (для удобства создайте временный object).

  **Форма вызова [`spgramcf_estimate_psd`](../../docs/core_catalog/bindings/audio.lm2#L28253):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_estimate_psd(input__nfft input__x input__n input__psd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2322](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2322) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d980392f7cd8ddf1).

- [`audio\dsp\spgramcf_export_gnuplot`](../../docs/core_catalog/bindings/audio.lm2#L21588)

  Экспортировать отдельный файл gnuplot для построения выходного спектра, возвращая 0 в случае успеха и все, кроме 0 в случае неудачи.

  **Форма вызова [`spgramcf_export_gnuplot`](../../docs/core_catalog/bindings/audio.lm2#L21588):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_export_gnuplot(input__q input__filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2315](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2315) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_72dc37234e9c51ce).

- [`audio\dsp\spgramcf_get_alpha`](../../docs/core_catalog/bindings/audio.lm2#L10349)

  Получите полосу пропускания фильтра для накопления независимых выходных значений квадрата величины преобразования.

  **Форма вызова [`spgramcf_get_alpha`](../../docs/core_catalog/bindings/audio.lm2#L10349):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_alpha(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2243](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2243) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_71e4e72d4346e5a4).

- [`audio\dsp\spgramcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L10394)

  Получить задержку между преобразованиями

  **Форма вызова [`spgramcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L10394):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_delay(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2267](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2267) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_105a9e4bfe694543).

- [`audio\dsp\spgramcf_get_nfft`](../../docs/core_catalog/bindings/audio.lm2#L10400)

  Получить размер преобразования (FFT)

  **Форма вызова [`spgramcf_get_nfft`](../../docs/core_catalog/bindings/audio.lm2#L10400):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_nfft(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2261](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2261) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ac8b3f0fbd33c658).

- [`audio\dsp\spgramcf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L10321)

  Получить количество образцов, обработанных с момента сброса

  **Форма вызова [`spgramcf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L10321):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_num_samples(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2273](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2273) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c3ca41acb082e711).

- [`audio\dsp\spgramcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L10327)

  Получить количество образцов, обработанных с момента создания object.

  **Форма вызова [`spgramcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L10327):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_num_samples_total(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2276](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2276) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d2bfac8ac4004515).

- [`audio\dsp\spgramcf_get_num_transforms`](../../docs/core_catalog/bindings/audio.lm2#L10333)

  Получить количество преобразований, обработанных с момента сброса

  **Форма вызова [`spgramcf_get_num_transforms`](../../docs/core_catalog/bindings/audio.lm2#L10333):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_num_transforms(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2279](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2279) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_738742fffe75dc10).

- [`audio\dsp\spgramcf_get_num_transforms_total`](../../docs/core_catalog/bindings/audio.lm2#L10339)

  Получить количество преобразований, обработанных с момента создания object.

  **Форма вызова [`spgramcf_get_num_transforms_total`](../../docs/core_catalog/bindings/audio.lm2#L10339):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_num_transforms_total(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2282](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2282) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_06d58b8ae5e4f00c).

- [`audio\dsp\spgramcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L21658)

  Вычислить выходные данные спектральной периодограммы (значения со сдвигом FFT в dB) из текущего содержимого buffer

  **Форма вызова [`spgramcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L21658):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_psd(input__q input__psd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2308](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2308) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ebf4d6bb821cb066).

- [`audio\dsp\spgramcf_get_psd_mag`](../../docs/core_catalog/bindings/audio.lm2#L21665)

  Вычислить выходные данные спектральной периодограммы (значения со сдвигом FFT, линейные) из текущего содержимого buffer

  **Форма вызова [`spgramcf_get_psd_mag`](../../docs/core_catalog/bindings/audio.lm2#L21665):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_psd_mag(input__q input__psd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2301](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2301) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_21e764c6d4d6474c).

- [`audio\dsp\spgramcf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L10406)

  Получить длину входного окна сужения

  **Форма вызова [`spgramcf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L10406):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_window_len(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2264](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2264) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c61636140911f9d2).

- [`audio\dsp\spgramcf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L10371)

  Получите type окна, используемый для спектральной оценки

  **Форма вызова [`spgramcf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L10371):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_wtype(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2270](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2270) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5d232447288faaee).

- [`audio\dsp\spgramcf_print`](../../docs/core_catalog/bindings/audio.lm2#L10377)

  Распечатать внутреннее состояние object на стандартный вывод

  **Форма вызова [`spgramcf_print`](../../docs/core_catalog/bindings/audio.lm2#L10377):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2222](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2222) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_8e77db3457087312).

- [`audio\dsp\spgramcf_push`](../../docs/core_catalog/bindings/audio.lm2#L21574)

  Вставьте один образец в object, при необходимости выполнив внутреннее преобразование.

  **Форма вызова [`spgramcf_push`](../../docs/core_catalog/bindings/audio.lm2#L21574):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_push(input__q input__x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2285](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2285) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_70773bad459c7c97).

- [`audio\dsp\spgramcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10384)

  Полностью верните object в исходное состояние. Это эффективно выполняет методclear(), а затем сбрасывает внутренний buffer.

  **Форма вызова [`spgramcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10384):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2218](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2218) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d3c15f587737a1bb).

- [`audio\dsp\spgramcf_set_alpha`](../../docs/core_catalog/bindings/audio.lm2#L21604)

  Установите полосу пропускания фильтра для накопления независимых выходных сигналов преобразования в квадрате величины. Это используется для вычисления средней по времени выходной спектральной плотности мощности. Значение _alpha определяет, как оценка спектра мощности накапливается при преобразованиях, и может варьироваться от 0 до 1, а в особом случае -1 накапливается бесконечно. Установка для _alpha значения 0 минимизирует пропускную способность, и оценка PSD никогда не будет обновляться. Установка _alpha в 1 заставляет object всегда использовать самую последнюю спектральную оценку. Установка _alpha на -1 — это особый случай, позволяющий включить бесконечное спектральное накопление.

  **Форма вызова [`spgramcf_set_alpha`](../../docs/core_catalog/bindings/audio.lm2#L21604):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_set_alpha(input__q input__alpha)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2225](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2225) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c3a778247cd285bf).

- [`audio\dsp\spgramcf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L21617)

  Установите центральную частоту принимаемого сигнала. Это предназначено только для отображения при создании выходного изображения.

  **Форма вызова [`spgramcf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L21617):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_set_freq(input__q input__freq)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2247](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2247) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c365f3b5274c71ef).

- [`audio\dsp\spgramcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L21630)

  Установите частоту дискретизации (частоту) принимаемого сигнала. Это предназначено только для отображения при создании выходного изображения.

  **Форма вызова [`spgramcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L21630):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_set_rate(input__q input__rate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2254](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2254) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eefc709c9c0c327a).

- [`audio\dsp\spgramcf_write`](../../docs/core_catalog/bindings/audio.lm2#L21645)

  Запишите в object блок образцов, при необходимости выполнив внутреннее преобразование.

  **Форма вызова [`spgramcf_write`](../../docs/core_catalog/bindings/audio.lm2#L21645):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_write(input__q input__x input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2292](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2292) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_66e9ab499b3a4d64).

- [`audio\dsp\spgramf_clear`](../../docs/core_catalog/bindings/audio.lm2#L10465)

  Очищает внутреннее состояние object, но не внутренний buffer.

  **Форма вызова [`spgramf_clear`](../../docs/core_catalog/bindings/audio.lm2#L10465):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_clear(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2215](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2215) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_53d1cdeaef07da21).

- [`audio\dsp\spgramf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10417)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`spgramf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10417):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2209](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2209) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1b1256c0474952b6).

- [`audio\dsp\spgramf_create`](../../docs/core_catalog/bindings/audio.lm2#L28002)

  Создать object spgram, полностью определенный

  **Форма вызова [`spgramf_create`](../../docs/core_catalog/bindings/audio.lm2#L28002):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_create(input__nfft input__wtype input__window_len input__delay)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2193](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2193) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6acc08ab12bbddf9).

- [`audio\dsp\spgramf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30523)

  Создайте object программы по умолчанию определенного размера преобразования, используя окно Кайзера-Бесселя (LIQUID_WINDOW_KAISER), длину окна, равную _nfft/2, и задержку _nfft/4.

  **Форма вызова [`spgramf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30523):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_create_default(input__nfft)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2203](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2203) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a684c954ce9e4092).

- [`audio\dsp\spgramf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10471)

  Уничтожить object spgram, освободив всю внутренне выделенную memory.

  **Форма вызова [`spgramf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10471):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2212](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2212) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cb214a5523814c2b).

- [`audio\dsp\spgramf_estimate_psd`](../../docs/core_catalog/bindings/audio.lm2#L28449)

  Оцените спектр входного сигнала (для удобства создайте временный object).

  **Форма вызова [`spgramf_estimate_psd`](../../docs/core_catalog/bindings/audio.lm2#L28449):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_estimate_psd(input__nfft input__x input__n input__psd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2322](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2322) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_91f2271cdd6c93ce).

- [`audio\dsp\spgramf_export_gnuplot`](../../docs/core_catalog/bindings/audio.lm2#L21679)

  Экспортировать отдельный файл gnuplot для построения выходного спектра, возвращая 0 в случае успеха и все, кроме 0 в случае неудачи.

  **Форма вызова [`spgramf_export_gnuplot`](../../docs/core_catalog/bindings/audio.lm2#L21679):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_export_gnuplot(input__q input__filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2315](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2315) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_459277fc7615c63f).

- [`audio\dsp\spgramf_get_alpha`](../../docs/core_catalog/bindings/audio.lm2#L10455)

  Получите полосу пропускания фильтра для накопления независимых выходных значений квадрата величины преобразования.

  **Форма вызова [`spgramf_get_alpha`](../../docs/core_catalog/bindings/audio.lm2#L10455):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_alpha(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2243](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2243) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9283bb64ec8399eb).

- [`audio\dsp\spgramf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L10500)

  Получить задержку между преобразованиями

  **Форма вызова [`spgramf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L10500):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_delay(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2267](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2267) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c6d9e893d51a0dd5).

- [`audio\dsp\spgramf_get_nfft`](../../docs/core_catalog/bindings/audio.lm2#L10506)

  Получить размер преобразования (FFT)

  **Форма вызова [`spgramf_get_nfft`](../../docs/core_catalog/bindings/audio.lm2#L10506):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_nfft(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2261](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2261) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5814761dd73f879d).

- [`audio\dsp\spgramf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L10427)

  Получить количество образцов, обработанных с момента сброса

  **Форма вызова [`spgramf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L10427):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_num_samples(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2273](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2273) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_294db714bd6a5ab8).

- [`audio\dsp\spgramf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L10433)

  Получить количество образцов, обработанных с момента создания object.

  **Форма вызова [`spgramf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L10433):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_num_samples_total(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2276](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2276) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3f8918569d6a5d42).

- [`audio\dsp\spgramf_get_num_transforms`](../../docs/core_catalog/bindings/audio.lm2#L10439)

  Получить количество преобразований, обработанных с момента сброса

  **Форма вызова [`spgramf_get_num_transforms`](../../docs/core_catalog/bindings/audio.lm2#L10439):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_num_transforms(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2279](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2279) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_336cdba750ba0491).

- [`audio\dsp\spgramf_get_num_transforms_total`](../../docs/core_catalog/bindings/audio.lm2#L10445)

  Получить количество преобразований, обработанных с момента создания object.

  **Форма вызова [`spgramf_get_num_transforms_total`](../../docs/core_catalog/bindings/audio.lm2#L10445):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_num_transforms_total(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2282](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2282) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bf5488adb2045ef0).

- [`audio\dsp\spgramf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L21746)

  Вычислить выходные данные спектральной периодограммы (значения со сдвигом FFT в dB) из текущего содержимого buffer

  **Форма вызова [`spgramf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L21746):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_psd(input__q input__psd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2308](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2308) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_da20570aab48b5b7).

- [`audio\dsp\spgramf_get_psd_mag`](../../docs/core_catalog/bindings/audio.lm2#L21753)

  Вычислить выходные данные спектральной периодограммы (значения со сдвигом FFT, линейные) из текущего содержимого buffer

  **Форма вызова [`spgramf_get_psd_mag`](../../docs/core_catalog/bindings/audio.lm2#L21753):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_psd_mag(input__q input__psd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2301](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2301) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a255ad34aef6236b).

- [`audio\dsp\spgramf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L10512)

  Получить длину входного окна сужения

  **Форма вызова [`spgramf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L10512):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_window_len(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2264](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2264) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_38f904b866f1a039).

- [`audio\dsp\spgramf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L10477)

  Получите type окна, используемый для спектральной оценки

  **Форма вызова [`spgramf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L10477):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_wtype(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2270](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2270) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a2cc43138e901210).

- [`audio\dsp\spgramf_print`](../../docs/core_catalog/bindings/audio.lm2#L10483)

  Распечатать внутреннее состояние object на стандартный вывод

  **Форма вызова [`spgramf_print`](../../docs/core_catalog/bindings/audio.lm2#L10483):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2222](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2222) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d811b1361521ba0b).

- [`audio\dsp\spgramf_push`](../../docs/core_catalog/bindings/audio.lm2#L21733)

  Вставьте один образец в object, при необходимости выполнив внутреннее преобразование.

  **Форма вызова [`spgramf_push`](../../docs/core_catalog/bindings/audio.lm2#L21733):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_push(input__q input__x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2285](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2285) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_404d8977051f863e).

- [`audio\dsp\spgramf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10490)

  Полностью верните object в исходное состояние. Это эффективно выполняет методclear(), а затем сбрасывает внутренний buffer.

  **Форма вызова [`spgramf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10490):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2218](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2218) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f38accd45df14b92).

- [`audio\dsp\spgramf_set_alpha`](../../docs/core_catalog/bindings/audio.lm2#L21695)

  Установите полосу пропускания фильтра для накопления независимых выходных сигналов преобразования в квадрате величины. Это используется для вычисления средней по времени выходной спектральной плотности мощности. Значение _alpha определяет, как оценка спектра мощности накапливается при преобразованиях, и может варьироваться от 0 до 1, а в особом случае -1 накапливается бесконечно. Установка для _alpha значения 0 минимизирует пропускную способность, и оценка PSD никогда не будет обновляться. Установка _alpha в 1 заставляет object всегда использовать самую последнюю спектральную оценку. Установка _alpha на -1 — это особый случай, позволяющий включить бесконечное спектральное накопление.

  **Форма вызова [`spgramf_set_alpha`](../../docs/core_catalog/bindings/audio.lm2#L21695):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_set_alpha(input__q input__alpha)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2225](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2225) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_72c7d99a481faf59).

- [`audio\dsp\spgramf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L21708)

  Установите центральную частоту принимаемого сигнала. Это предназначено только для отображения при создании выходного изображения.

  **Форма вызова [`spgramf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L21708):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_set_freq(input__q input__freq)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2247](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2247) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ff9e4e38d4ea72a1).

- [`audio\dsp\spgramf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L21721)

  Установите частоту дискретизации (частоту) принимаемого сигнала. Это предназначено только для отображения при создании выходного изображения.

  **Форма вызова [`spgramf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L21721):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_set_rate(input__q input__rate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2254](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2254) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3b8a2ca2345f2cf1).

- [`audio\dsp\spgramf_write`](../../docs/core_catalog/bindings/audio.lm2#L21768)

  Запишите в object блок образцов, при необходимости выполнив внутреннее преобразование.

  **Форма вызова [`spgramf_write`](../../docs/core_catalog/bindings/audio.lm2#L21768):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_write(input__q input__x input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2292](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2292) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_00b87f64af54de08).

<a id="family-dsp-spwaterfall"></a>
### Спектр во времени

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_nfft`, `_window_len`, `_delay`, `_wtype` | Размер FFT, длина окна, шаг между спектрами в отсчётах и тип окна. |
| `_x`, `_n` | Входные отсчёты и число отсчётов блока. |
| `_freq`, `_rate` | Центральная частота и частота дискретизации для подписей шкалы. |
| `_base`, `_commands`, `_width`, `_height`, `_time` | Параметры вывода спектрограммы: имя файла, команды оформления, размер изображения и число сохраняемых временных срезов. |

- [`audio\dsp\spwaterfallcf_clear`](../../docs/core_catalog/bindings/audio.lm2#L10553)

  Очищает внутреннее состояние object, но не внутренний buffer.

  **Форма вызова [`spwaterfallcf_clear`](../../docs/core_catalog/bindings/audio.lm2#L10553):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_clear(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2480](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2480) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_aa695aa70faf842e).

- [`audio\dsp\spwaterfallcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10523)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`spwaterfallcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10523):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2474](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2474) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_db966a30738ee074).

- [`audio\dsp\spwaterfallcf_create`](../../docs/core_catalog/bindings/audio.lm2#L28021)

  Создать object spwaterfall, полностью определенный

  **Форма вызова [`spwaterfallcf_create`](../../docs/core_catalog/bindings/audio.lm2#L28021):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_create(input__nfft input__wtype input__window_len input__delay input__time)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2456](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2456) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fe1ba1d2fa0d30f1).

- [`audio\dsp\spwaterfallcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30469)

  Создать object spwaterfall по умолчанию (окно Кайзера-Бесселя)

  **Форма вызова [`spwaterfallcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30469):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_create_default(input__nfft input__time)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2468](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2468) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0a9451a6cc887e07).

- [`audio\dsp\spwaterfallcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10559)

  Уничтожить object spwaterfall, освободив всю внутренне выделенную memory.

  **Форма вызова [`spwaterfallcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10559):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2477](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2477) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_df5458cd22320585).

- [`audio\dsp\spwaterfallcf_export`](../../docs/core_catalog/bindings/audio.lm2#L21794)

  Экспорт набора файлов для печати

  **Форма вызова [`spwaterfallcf_export`](../../docs/core_catalog/bindings/audio.lm2#L21794):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_export(input__q input__base)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2556](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2556) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f8302632e9739349).

- [`audio\dsp\spwaterfallcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L10588)

  Получите задержку между преобразованиями, используемыми в спектральной оценке

  **Форма вызова [`spwaterfallcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L10588):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_get_delay(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2502](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2502) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5bccf116635d7b23).

- [`audio\dsp\spwaterfallcf_get_num_freq`](../../docs/core_catalog/bindings/audio.lm2#L10594)

  Получить размер FFT (столбцы в выходных данных PSD)

  **Форма вызова [`spwaterfallcf_get_num_freq`](../../docs/core_catalog/bindings/audio.lm2#L10594):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_get_num_freq(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2493](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2493) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_214b82c6796f8fc6).

- [`audio\dsp\spwaterfallcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L10543)

  Получить количество образцов, обработанных с момента создания object.

  **Форма вызова [`spwaterfallcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L10543):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_get_num_samples_total(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2490](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2490) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_45f4c7fb46b5b621).

- [`audio\dsp\spwaterfallcf_get_num_time`](../../docs/core_catalog/bindings/audio.lm2#L10600)

  Получить количество накопленных FFT (строки в выводе PSD)

  **Форма вызова [`spwaterfallcf_get_num_time`](../../docs/core_catalog/bindings/audio.lm2#L10600):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_get_num_time(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2496](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2496) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2ff4b52f349bbe3f).

- [`audio\dsp\spwaterfallcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L10533)

  Получите спектральную плотность мощности (PSD), размер: nfft x time.

  **Форма вызова [`spwaterfallcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L10533):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_get_psd(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2508](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2508) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_25b128b1b174af49).

- [`audio\dsp\spwaterfallcf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L10606)

  Получите длину окна, используемую в спектральной оценке

  **Форма вызова [`spwaterfallcf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L10606):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_get_window_len(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2499](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2499) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a23fc6ae1c0ed948).

- [`audio\dsp\spwaterfallcf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L10565)

  Получить type окна, используемый в спектральной оценке

  **Форма вызова [`spwaterfallcf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L10565):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_get_wtype(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2505](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2505) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bfb3946a6e919f71).

- [`audio\dsp\spwaterfallcf_print`](../../docs/core_catalog/bindings/audio.lm2#L10571)

  Распечатать внутреннее состояние object на стандартный вывод

  **Форма вызова [`spwaterfallcf_print`](../../docs/core_catalog/bindings/audio.lm2#L10571):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2487](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2487) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ab556dbfac7d0e64).

- [`audio\dsp\spwaterfallcf_push`](../../docs/core_catalog/bindings/audio.lm2#L21781)

  Вставьте один образец в object, при необходимости выполнив внутреннее преобразование.

  **Форма вызова [`spwaterfallcf_push`](../../docs/core_catalog/bindings/audio.lm2#L21781):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_push(input__q input__x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2540](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2540) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_597a80c52dbf4348).

- [`audio\dsp\spwaterfallcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10578)

  Полностью верните object в исходное состояние. Это эффективно выполняет методclear(), а затем сбрасывает внутренний buffer.

  **Форма вызова [`spwaterfallcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10578):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2483](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2483) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a702741dc04d2a8a).

- [`audio\dsp\spwaterfallcf_set_commands`](../../docs/core_catalog/bindings/audio.lm2#L21806)

  Установите команды для выполнения непосредственно перед оператором 'plot'.

  **Форма вызова [`spwaterfallcf_set_commands`](../../docs/core_catalog/bindings/audio.lm2#L21806):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_set_commands(input__q input__commands)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2534](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2534) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d5bd0548b7b31bd3).

- [`audio\dsp\spwaterfallcf_set_dims`](../../docs/core_catalog/bindings/audio.lm2#L21863)

  Установите размер холста. Это предназначено только для отображения при создании выходного изображения.

  **Форма вызова [`spwaterfallcf_set_dims`](../../docs/core_catalog/bindings/audio.lm2#L21863):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_set_dims(input__q input__width input__height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2525](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2525) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3184edecb43f0192).

- [`audio\dsp\spwaterfallcf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L21820)

  Установите центральную частоту принимаемого сигнала. Это предназначено только для отображения при создании выходного изображения.

  **Форма вызова [`spwaterfallcf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L21820):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_set_freq(input__q input__freq)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2511](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2511) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1418d7612d579519).

- [`audio\dsp\spwaterfallcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L21833)

  Установите частоту дискретизации (частоту) принимаемого сигнала. Это предназначено только для отображения при создании выходного изображения.

  **Форма вызова [`spwaterfallcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L21833):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_set_rate(input__q input__rate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2518](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2518) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c3d035ff1c452fab).

- [`audio\dsp\spwaterfallcf_write`](../../docs/core_catalog/bindings/audio.lm2#L21848)

  Запишите в object блок образцов, при необходимости выполнив внутреннее преобразование.

  **Форма вызова [`spwaterfallcf_write`](../../docs/core_catalog/bindings/audio.lm2#L21848):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_write(input__q input__x input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2547](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2547) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_90c997c5d9dc5835).

- [`audio\dsp\spwaterfallf_clear`](../../docs/core_catalog/bindings/audio.lm2#L10647)

  Очищает внутреннее состояние object, но не внутренний buffer.

  **Форма вызова [`spwaterfallf_clear`](../../docs/core_catalog/bindings/audio.lm2#L10647):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_clear(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2480](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2480) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_eaf57cd9984a5bd7).

- [`audio\dsp\spwaterfallf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10617)

  Копировать object, включая все внутренние object и состояние

  **Форма вызова [`spwaterfallf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10617):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_copy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2474](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2474) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_07e32b6cd61376d8).

- [`audio\dsp\spwaterfallf_create`](../../docs/core_catalog/bindings/audio.lm2#L28039)

  Создать object spwaterfall, полностью определенный

  **Форма вызова [`spwaterfallf_create`](../../docs/core_catalog/bindings/audio.lm2#L28039):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_create(input__nfft input__wtype input__window_len input__delay input__time)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2456](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2456) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_65971249dcc76731).

- [`audio\dsp\spwaterfallf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30481)

  Создать object spwaterfall по умолчанию (окно Кайзера-Бесселя)

  **Форма вызова [`spwaterfallf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30481):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_create_default(input__nfft input__time)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2468](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2468) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_354a93103c6175f2).

- [`audio\dsp\spwaterfallf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10653)

  Уничтожить object spwaterfall, освободив всю внутренне выделенную memory.

  **Форма вызова [`spwaterfallf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10653):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2477](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2477) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c45ca892b61a4c38).

- [`audio\dsp\spwaterfallf_export`](../../docs/core_catalog/bindings/audio.lm2#L21876)

  Экспорт набора файлов для печати

  **Форма вызова [`spwaterfallf_export`](../../docs/core_catalog/bindings/audio.lm2#L21876):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_export(input__q input__base)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2556](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2556) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d1826826a9e04553).

- [`audio\dsp\spwaterfallf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L10682)

  Получите задержку между преобразованиями, используемыми в спектральной оценке

  **Форма вызова [`spwaterfallf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L10682):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_get_delay(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2502](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2502) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2ad83922a0057e6d).

- [`audio\dsp\spwaterfallf_get_num_freq`](../../docs/core_catalog/bindings/audio.lm2#L10688)

  Получить размер FFT (столбцы в выходных данных PSD)

  **Форма вызова [`spwaterfallf_get_num_freq`](../../docs/core_catalog/bindings/audio.lm2#L10688):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_get_num_freq(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2493](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2493) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b0db5670f139b53f).

- [`audio\dsp\spwaterfallf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L10637)

  Получить количество образцов, обработанных с момента создания object.

  **Форма вызова [`spwaterfallf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L10637):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_get_num_samples_total(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2490](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2490) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_09bce4a3982425ab).

- [`audio\dsp\spwaterfallf_get_num_time`](../../docs/core_catalog/bindings/audio.lm2#L10694)

  Получить количество накопленных FFT (строки в выводе PSD)

  **Форма вызова [`spwaterfallf_get_num_time`](../../docs/core_catalog/bindings/audio.lm2#L10694):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_get_num_time(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2496](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2496) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6da609505bda31e1).

- [`audio\dsp\spwaterfallf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L10627)

  Получите спектральную плотность мощности (PSD), размер: nfft x time.

  **Форма вызова [`spwaterfallf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L10627):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_get_psd(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2508](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2508) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2cdf5b58ceaea65d).

- [`audio\dsp\spwaterfallf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L10700)

  Получите длину окна, используемую в спектральной оценке

  **Форма вызова [`spwaterfallf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L10700):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_get_window_len(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2499](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2499) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6ab6cd14982b15cd).

- [`audio\dsp\spwaterfallf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L10659)

  Получить type окна, используемый в спектральной оценке

  **Форма вызова [`spwaterfallf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L10659):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_get_wtype(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2505](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2505) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f2f5c75a3f6bc867).

- [`audio\dsp\spwaterfallf_print`](../../docs/core_catalog/bindings/audio.lm2#L10665)

  Распечатать внутреннее состояние object на стандартный вывод

  **Форма вызова [`spwaterfallf_print`](../../docs/core_catalog/bindings/audio.lm2#L10665):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2487](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2487) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2067373f1d8bf1ba).

- [`audio\dsp\spwaterfallf_push`](../../docs/core_catalog/bindings/audio.lm2#L21927)

  Вставьте один образец в object, при необходимости выполнив внутреннее преобразование.

  **Форма вызова [`spwaterfallf_push`](../../docs/core_catalog/bindings/audio.lm2#L21927):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_push(input__q input__x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2540](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2540) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_94193981ade9ddcf).

- [`audio\dsp\spwaterfallf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10672)

  Полностью верните object в исходное состояние. Это эффективно выполняет методclear(), а затем сбрасывает внутренний buffer.

  **Форма вызова [`spwaterfallf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10672):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2483](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2483) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_992f9b298fbb7144).

- [`audio\dsp\spwaterfallf_set_commands`](../../docs/core_catalog/bindings/audio.lm2#L21888)

  Установите команды для выполнения непосредственно перед оператором 'plot'.

  **Форма вызова [`spwaterfallf_set_commands`](../../docs/core_catalog/bindings/audio.lm2#L21888):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_set_commands(input__q input__commands)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2534](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2534) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ac940a2fcb0c658c).

- [`audio\dsp\spwaterfallf_set_dims`](../../docs/core_catalog/bindings/audio.lm2#L21957)

  Установите размер холста. Это предназначено только для отображения при создании выходного изображения.

  **Форма вызова [`spwaterfallf_set_dims`](../../docs/core_catalog/bindings/audio.lm2#L21957):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_set_dims(input__q input__width input__height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2525](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2525) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_849244f5dd243a73).

- [`audio\dsp\spwaterfallf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L21902)

  Установите центральную частоту принимаемого сигнала. Это предназначено только для отображения при создании выходного изображения.

  **Форма вызова [`spwaterfallf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L21902):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_set_freq(input__q input__freq)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2511](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2511) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e29a38e6b1fefab0).

- [`audio\dsp\spwaterfallf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L21915)

  Установите частоту дискретизации (частоту) принимаемого сигнала. Это предназначено только для отображения при создании выходного изображения.

  **Форма вызова [`spwaterfallf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L21915):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_set_rate(input__q input__rate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2518](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2518) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5c632846911db041).

- [`audio\dsp\spwaterfallf_write`](../../docs/core_catalog/bindings/audio.lm2#L21942)

  Запишите в object блок образцов, при необходимости выполнив внутреннее преобразование.

  **Форма вызова [`spwaterfallf_write`](../../docs/core_catalog/bindings/audio.lm2#L21942):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_write(input__q input__x input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:2547](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2547) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_44c9f9f77d924e18).

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
