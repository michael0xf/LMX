# Числовые и специальные функции

Числовые и специальные функции — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

Числовые методы вычисляют специальные функции, полиномы и вспомогательные величины для обработки сигналов. Они принимают явные аргументы; коэффициенты и пределы допустимых значений относятся к конкретной функции.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L3835) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-numeric"></a>
## Числовые и специальные функции


<a id="family-dsp-special"></a>
### Специальные функции

| Аргументы | Назначение и использование |
| --- | --- |
| `_z`, `_alpha`, `_beta`, `_nu`, `_n` | Аргумент и параметры порядка специальных функций: Gamma, Bessel и связанных функций. |
| `_q`, `q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_level`, `_callback`, `_context`, `_config`, `_fid` | Настройки журнала: порог сообщений, callback с пользовательскими данными, конфигурация или выходной поток. |
| `_i`, `_wlen` | Индекс и длина окна для вспомогательных оконных функций. |

- [`audio\dsp\liquid_lnbesselif`](../../docs/core_catalog/bindings/audio.lm2#L11605)

  log Модифицированная function Бесселя первого рода

  **Форма вызова [`liquid_lnbesselif`](../../docs/core_catalog/bindings/audio.lm2#L11605):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_lnbesselif(input__nu input__z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [math.bessel.c:40](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/math.bessel.c#L40) · [liquid.h:7827](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7827)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7366c55eda5af87c).

- [`audio\dsp\liquid_besseljf`](../../docs/core_catalog/bindings/audio.lm2#L11598)

  function Бесселя первого рода

  **Форма вызова [`liquid_besseljf`](../../docs/core_catalog/bindings/audio.lm2#L11598):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_besseljf(input__nu input__z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [math.bessel.c:122](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/math.bessel.c#L122) · [liquid.h:7836](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7836)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a92a735acc89eea7).

- [`audio\dsp\liquid_besselj0f`](../../docs/core_catalog/bindings/audio.lm2#L11945)

  function Бесселя первого рода (нулевого порядка)

  **Форма вызова [`liquid_besselj0f`](../../docs/core_catalog/bindings/audio.lm2#L11945):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_besselj0f(input__z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [math.bessel.c:168](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/math.bessel.c#L168) · [liquid.h:7839](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7839)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_da908e6db2bc586e).

- [`audio\dsp\liquid_besselif`](../../docs/core_catalog/bindings/audio.lm2#L11591)

  Модифицированная function Бесселя первого рода.

  **Форма вызова [`liquid_besselif`](../../docs/core_catalog/bindings/audio.lm2#L11591):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_besselif(input__nu input__z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [math.bessel.c:93](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/math.bessel.c#L93) · [liquid.h:7830](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7830)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1e9fbb5bda1c8fc6).

- [`audio\dsp\liquid_besseli0f`](../../docs/core_catalog/bindings/audio.lm2#L11939)

  Модифицированная function Бесселя первого рода (нулевого порядка)

  **Форма вызова [`liquid_besseli0f`](../../docs/core_catalog/bindings/audio.lm2#L11939):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_besseli0f(input__z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [math.bessel.c:116](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/math.bessel.c#L116) · [liquid.h:7833](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7833)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_94f3d58dbc1a8d14).

- [`audio\dsp\liquid_MarcumQ1f`](../../docs/core_catalog/bindings/audio.lm2#L11458)

  Q-function Маркума (M=1)

  **Форма вызова [`liquid_MarcumQ1f`](../../docs/core_catalog/bindings/audio.lm2#L11458):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_MarcumQ1f(input__alpha input__beta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [math.c:83](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/math.c#L83) · [liquid.h:7851](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7851)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cb809efabb8a2181).

- [`audio\dsp\liquid_MarcumQf`](../../docs/core_catalog/bindings/audio.lm2#L22882)

  Q-function Маркума

  **Форма вызова [`liquid_MarcumQf`](../../docs/core_catalog/bindings/audio.lm2#L22882):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_MarcumQf(input__M input__alpha input__beta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [math.c:51](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/math.c#L51) · [liquid.h:7846](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7846)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1f3e410cce269081).

- [`audio\dsp\liquid_Qf`](../../docs/core_catalog/bindings/audio.lm2#L11933)

  Q-function

  **Форма вызова [`liquid_Qf`](../../docs/core_catalog/bindings/audio.lm2#L11933):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_Qf(input__z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [math.c:41](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/math.c#L41) · [liquid.h:7843](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7843)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6032ae63b353e2cf).

- [`audio\dsp\liquid_gammaf`](../../docs/core_catalog/bindings/audio.lm2#L11951)

  Гамма(z)

  **Форма вызова [`liquid_gammaf`](../../docs/core_catalog/bindings/audio.lm2#L11951):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_gammaf(input__z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:7807](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7807) · [liquid.h:7808](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7808)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_658da9d4e126f5d0).

- [`audio\dsp\liquid_invgauss`](../../docs/core_catalog/bindings/audio.lm2#L23550)

  n-мерная обратная function полезности Гаусса (минимум при _v = {0,0,0...}

  **Форма вызова [`liquid_invgauss`](../../docs/core_catalog/bindings/audio.lm2#L23550):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_invgauss(input__userdata input__v input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utilities.c:51](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/optim/src/utilities.c#L51) · [liquid.h:10146](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10146)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bda28eaafb09468e).

- [`audio\dsp\liquid_lngammaf`](../../docs/core_catalog/bindings/audio.lm2#L11957)

  MODULE : математика

  **Форма вызова [`liquid_lngammaf`](../../docs/core_catalog/bindings/audio.lm2#L11957):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_lngammaf(input__z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [math.gamma.c:23](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/math.gamma.c#L23) · [liquid.h:7800](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7800)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_126a499af3c84399).

- [`audio\dsp\liquid_lnlowergammaf`](../../docs/core_catalog/bindings/audio.lm2#L11969)

  нижняя неполная гамма-function

  **Форма вызова [`liquid_lnlowergammaf`](../../docs/core_catalog/bindings/audio.lm2#L11969):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_lnlowergammaf(input__z input__alpha)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [math.gamma.c:93](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/math.gamma.c#L93) · [liquid.h:7810](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7810)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5398e66ac671db7b).

- [`audio\dsp\liquid_lnuppergammaf`](../../docs/core_catalog/bindings/audio.lm2#L11976)

  верхняя неполная гамма-function

  **Форма вызова [`liquid_lnuppergammaf`](../../docs/core_catalog/bindings/audio.lm2#L11976):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_lnuppergammaf(input__z input__alpha)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [math.gamma.c:135](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/math.gamma.c#L135) · [liquid.h:7813](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7813)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f3f30b7f30f24d4e).

- [`audio\dsp\liquid_log`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_028aff9a92fc9a9b)

  добавить сообщение журнала в регистратор

  **Форма вызова `liquid_log`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [liquid.h:498](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L498) · [liquid.h:504](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L504)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_028aff9a92fc9a9b).

- [`audio\dsp\liquid_logger_add_callback`](../../docs/core_catalog/bindings/audio.lm2#L18162)

  добавить callback с context

  **Форма вызова [`liquid_logger_add_callback`](../../docs/core_catalog/bindings/audio.lm2#L18162):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_add_callback(input__q input__callback input__context input__level)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [logging.c:731](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/core/src/logging.c#L731) · [liquid.h:431](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L431)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cd0c12c009d1cd5f).

- [`audio\dsp\liquid_logger_add_file`](../../docs/core_catalog/bindings/audio.lm2#L18267)

  добавить pointer файла, для которого будут добавляться журналы; используйте :api:`liquid_logger_close_file`, чтобы прекратить добавление в файл

  **Форма вызова [`liquid_logger_add_file`](../../docs/core_catalog/bindings/audio.lm2#L18267):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_add_file(input__q input__fid input__level)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [logging.c:738](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/core/src/logging.c#L738) · [liquid.h:441](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L441)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_38d0f7fd4dd6071a).

- [`audio\dsp\liquid_logger_add_filename`](../../docs/core_catalog/bindings/audio.lm2#L18193)

  открыть файл для добавления логов, вернув pointer на file handle (или NULL в случае ошибки); используйте :api:`liquid_logger_close_file`, чтобы прекратить добавление к файлу _fid : file handle _return : pointer FILE, если файл был успешно открыт для записи, в противном случае NULL

  **Форма вызова [`liquid_logger_add_filename`](../../docs/core_catalog/bindings/audio.lm2#L18193):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_add_filename(input__q input__filename input__level)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [logging.c:744](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/core/src/logging.c#L744) · [liquid.h:450](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L450)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fba2cd031025364d).

- [`audio\dsp\liquid_logger_close_file`](../../docs/core_catalog/bindings/audio.lm2#L18252)

  закрыть файл и удалить из списка callback

  **Форма вызова [`liquid_logger_close_file`](../../docs/core_catalog/bindings/audio.lm2#L18252):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_close_file(input__q input__fid)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [logging.c:511](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/core/src/logging.c#L511) · [liquid.h:460](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L460)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fdc47baacf678fe3).

- [`audio\dsp\liquid_logger_create`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_32a3f9c0da9f80a6)

  создать object журнала с parameter по умолчанию

  **Форма вызова `liquid_logger_create`:** Объявление f() в C99 не задаёт требования к argument

  Источник: [liquid.h:394](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L394) · [liquid.h:395](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L395)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_32a3f9c0da9f80a6).

- [`audio\dsp\liquid_logger_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7770)

  уничтожить object регистратора, освободив всю внутреннюю memory

  **Форма вызова [`liquid_logger_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7770):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_destroy(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [logging.c:705](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/core/src/logging.c#L705) · [liquid.h:397](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L397)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5f229153547284a0).

- [`audio\dsp\liquid_logger_get_config`](../../docs/core_catalog/bindings/audio.lm2#L7792)

  получить конфигурацию вывода

  **Форма вызова [`liquid_logger_get_config`](../../docs/core_catalog/bindings/audio.lm2#L7792):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_config(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [logging.c:364](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/core/src/logging.c#L364) · [liquid.h:415](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L415)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_125a2bb08e851ddc).

- [`audio\dsp\liquid_logger_get_level`](../../docs/core_catalog/bindings/audio.lm2#L7798)

  получить уровень регистрации для основного дисплея

  **Форма вызова [`liquid_logger_get_level`](../../docs/core_catalog/bindings/audio.lm2#L7798):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_level(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:409](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L409) · [liquid.h:410](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L410)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9f7a2691415b5a88).

- [`audio\dsp\liquid_logger_get_num_callbacks`](../../docs/core_catalog/bindings/audio.lm2#L7808)

  получить количество используемых в данный момент callback. _return: количество используемых в данный момент callback.

  **Форма вызова [`liquid_logger_get_num_callbacks`](../../docs/core_catalog/bindings/audio.lm2#L7808):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_num_callbacks(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [logging.c:759](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/core/src/logging.c#L759) · [liquid.h:466](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L466)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_847ba0c6da7ad4fc).

- [`audio\dsp\liquid_logger_get_num_debug`](../../docs/core_catalog/bindings/audio.lm2#L7814)

  получить количество зарегистрированных событий "debug". _return: количество зарегистрированных событий "debug".

  **Форма вызова [`liquid_logger_get_num_debug`](../../docs/core_catalog/bindings/audio.lm2#L7814):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_num_debug(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:478](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L478) · [liquid.h:480](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L480)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ecedc556b816912a).

- [`audio\dsp\liquid_logger_get_num_error`](../../docs/core_catalog/bindings/audio.lm2#L7820)

  получить количество зарегистрированных событий "error". _return: количество зарегистрированных событий "error".

  **Форма вызова [`liquid_logger_get_num_error`](../../docs/core_catalog/bindings/audio.lm2#L7820):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_num_error(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:490](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L490) · [liquid.h:492](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L492)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2b0defe42f87a078).

- [`audio\dsp\liquid_logger_get_num_events`](../../docs/core_catalog/bindings/audio.lm2#L7826)

  получить общее количество событий журнала. _return: общее количество событий журнала.

  **Форма вызова [`liquid_logger_get_num_events`](../../docs/core_catalog/bindings/audio.lm2#L7826):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_num_events(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:470](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L470) · [liquid.h:472](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L472)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6974ef998c9d0b09).

- [`audio\dsp\liquid_logger_get_num_fatal`](../../docs/core_catalog/bindings/audio.lm2#L7832)

  получить количество зарегистрированных событий "fatal". _return: количество зарегистрированных событий "fatal".

  **Форма вызова [`liquid_logger_get_num_fatal`](../../docs/core_catalog/bindings/audio.lm2#L7832):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_num_fatal(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:494](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L494) · [liquid.h:496](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L496)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_249661479478034b).

- [`audio\dsp\liquid_logger_get_num_info`](../../docs/core_catalog/bindings/audio.lm2#L7838)

  получить количество зарегистрированных событий "info". _return: количество зарегистрированных событий "info".

  **Форма вызова [`liquid_logger_get_num_info`](../../docs/core_catalog/bindings/audio.lm2#L7838):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_num_info(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:482](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L482) · [liquid.h:484](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L484)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a829a7ad4a11e996).

- [`audio\dsp\liquid_logger_get_num_trace`](../../docs/core_catalog/bindings/audio.lm2#L7844)

  получить количество зарегистрированных событий "trace". _return: количество зарегистрированных событий "trace".

  **Форма вызова [`liquid_logger_get_num_trace`](../../docs/core_catalog/bindings/audio.lm2#L7844):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_num_trace(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:474](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L474) · [liquid.h:476](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L476)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9f38fcd6afdb1aba).

- [`audio\dsp\liquid_logger_get_num_warn`](../../docs/core_catalog/bindings/audio.lm2#L7850)

  получить количество зарегистрированных событий "warning". _return: количество зарегистрированных событий "warning".

  **Форма вызова [`liquid_logger_get_num_warn`](../../docs/core_catalog/bindings/audio.lm2#L7850):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_num_warn(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:486](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L486) · [liquid.h:488](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L488)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_07a649b84593c87e).

- [`audio\dsp\liquid_logger_print`](../../docs/core_catalog/bindings/audio.lm2#L7776)

  вывести информацию о регистраторе на стандартный вывод

  **Форма вызова [`liquid_logger_print`](../../docs/core_catalog/bindings/audio.lm2#L7776):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_print(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [logging.c:713](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/core/src/logging.c#L713) · [liquid.h:403](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L403)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_98062ca87ea320db).

- [`audio\dsp\liquid_logger_reset`](../../docs/core_catalog/bindings/audio.lm2#L7782)

  сброс внутренних счетчиков object регистратора, уровень сброса, очистка callback

  **Форма вызова [`liquid_logger_reset`](../../docs/core_catalog/bindings/audio.lm2#L7782):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_reset(input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [logging.c:709](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/core/src/logging.c#L709) · [liquid.h:400](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L400)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b3a2c271af32cd27).

- [`audio\dsp\liquid_logger_set_config`](../../docs/core_catalog/bindings/audio.lm2#L18206)

  установить конфигурацию выходного дисплея

  **Форма вызова [`liquid_logger_set_config`](../../docs/core_catalog/bindings/audio.lm2#L18206):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_set_config(input_q input__config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [logging.c:355](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/core/src/logging.c#L355) · [liquid.h:412](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L412)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6c897ab084f60e18).

- [`audio\dsp\liquid_logger_set_config_str`](../../docs/core_catalog/bindings/audio.lm2#L18176)

  Настройте object журналирования на основе строки. Это устанавливает как отображение вывода, так и уровень, позволяющий легко анализировать командную строку.

  **Форма вызова [`liquid_logger_set_config_str`](../../docs/core_catalog/bindings/audio.lm2#L18176):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_set_config_str(input_q input__config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [logging.c:371](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/core/src/logging.c#L371) · [liquid.h:418](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L418)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7f02f4f86cb41ea9).

- [`audio\dsp\liquid_logger_set_level`](../../docs/core_catalog/bindings/audio.lm2#L18218)

  установить уровень журнала; любое значение ниже этого не будет зарегистрировано

  **Форма вызова [`liquid_logger_set_level`](../../docs/core_catalog/bindings/audio.lm2#L18218):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_set_level(input_q input__level)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [logging.c:717](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/core/src/logging.c#L717) · [liquid.h:406](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L406)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6743c215415dce50).

- [`audio\dsp\liquid_logger_set_lock`](../../docs/core_catalog/bindings/audio.lm2#L18145)

  добавить function lock с context

  **Форма вызова [`liquid_logger_set_lock`](../../docs/core_catalog/bindings/audio.lm2#L18145):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_set_lock(input__q input__callback input__context)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:423](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L423) · [liquid.h:427](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L427)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dfae10e75f76c60d).

- [`audio\dsp\liquid_lowergammaf`](../../docs/core_catalog/bindings/audio.lm2#L11983)

  нижняя неполная гамма-function

  **Форма вызова [`liquid_lowergammaf`](../../docs/core_catalog/bindings/audio.lm2#L11983):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_lowergammaf(input__z input__alpha)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [math.gamma.c:142](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/math.gamma.c#L142) · [liquid.h:7816](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7816)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c4989803c910f167).

- [`audio\dsp\liquid_triangular`](../../docs/core_catalog/bindings/audio.lm2#L29961)

  Треугольное окно

  **Форма вызова [`liquid_triangular`](../../docs/core_catalog/bindings/audio.lm2#L29961):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_triangular(input__i input__wlen input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [windows.c:325](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/windows.c#L325) · [liquid.h:7943](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7943)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e114ae788987a8b2).

- [`audio\dsp\liquid_uppergammaf`](../../docs/core_catalog/bindings/audio.lm2#L11990)

  верхняя неполная гамма-function

  **Форма вызова [`liquid_uppergammaf`](../../docs/core_catalog/bindings/audio.lm2#L11990):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_uppergammaf(input__z input__alpha)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [math.gamma.c:148](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/math.gamma.c#L148) · [liquid.h:7819](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7819)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fec19d525eeb5749).

- [`audio\dsp\sincf`](../../docs/core_catalog/bindings/audio.lm2#L11744)

  грех(пи х) / (пи х)

  **Форма вызова [`sincf`](../../docs/core_catalog/bindings/audio.lm2#L11744):**

  ```lm2
  audio\dsp\liquid_dsp\sincf(input__x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [math.c:126](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/math.c#L126) · [liquid.h:7855](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7855)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_460fee59c444a0ba).

- [`audio\dsp\triangular`](../../docs/core_catalog/bindings/audio.lm2#L29968)

  **Форма вызова [`triangular`](../../docs/core_catalog/bindings/audio.lm2#L29968):**

  ```lm2
  audio\dsp\liquid_dsp\triangular(input__i input__wlen input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [liquid.h:7982](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7982) · [windows.c:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liquid_dsp/src/math/src/windows.c#L392)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_07c890a0dfb9ccd0).

<a id="family-dsp-phase"></a>
### Фаза, масштаб и единицы

| Аргументы | Назначение и использование |
| --- | --- |
| `_theta`, `_n` | Массив из `_n` фаз в радианах; `unwrap` изменяет его на месте, устраняя скачки на 2π. |
| `_v`, `_val`, `_unit`, `_scale` | Число для представления с масштабным множителем; `_unit`/`_scale` получают выбранную единицу и масштаб. |

- [`audio\dsp\liquid_convert_units`](../../docs/core_catalog/bindings/audio.lm2#L29771)

  преобразовать необработанное значение в величину в метрическом масштабе и вернуть префикс единицы измерения, например: 0.01397 -> 13.97 с единицей измерения 'm'

  **Форма вызова [`liquid_convert_units`](../../docs/core_catalog/bindings/audio.lm2#L29771):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_convert_units(input__v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utility.c:58](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/utility.c#L58) · [liquid.h:11001](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11001)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_915e5fd82b4d51c5).

- [`audio\dsp\liquid_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22775)

  получить масштаб для константы, особенно для целей построения графиков

  **Форма вызова [`liquid_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22775):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_get_scale(input__val input__unit input__scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [utility.c:36](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/utility.c#L36) · [liquid.h:10993](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10993)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f0ea7408261cf456).

- [`audio\dsp\liquid_unwrap_phase`](../../docs/core_catalog/bindings/audio.lm2#L26330)

  НКО коммунальные услуги

  **Форма вызова [`liquid_unwrap_phase`](../../docs/core_catalog/bindings/audio.lm2#L26330):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_unwrap_phase(input__theta input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nco.utilities.c:37](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/nco/src/nco.utilities.c#L37) · [liquid.h:10022](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10022)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fa32ce0658e16203).

- [`audio\dsp\liquid_unwrap_phase2`](../../docs/core_catalog/bindings/audio.lm2#L26337)

  этап развертывания array (расширенный)

  **Форма вызова [`liquid_unwrap_phase2`](../../docs/core_catalog/bindings/audio.lm2#L26337):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_unwrap_phase2(input__theta input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nco.utilities.c:48](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/nco/src/nco.utilities.c#L48) · [liquid.h:10027](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10027)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ff73819188aed6a9).

<a id="family-dsp-integer"></a>
### Целочисленные вспомогательные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `_n`, `_p`, `_q`, `_base`, `_exp`, `_k`, `_x` | Целые аргументы факторизации, модульной степени, проверки простоты или битовой операции. |
| `_factors`, `_num_factors` | Массив найденных множителей и место для их количества. |

- [`audio\dsp\liquid_factor`](../../docs/core_catalog/bindings/audio.lm2#L27345)

  вычислить простые множители числа

  **Форма вызова [`liquid_factor`](../../docs/core_catalog/bindings/audio.lm2#L27345):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_factor(input__n input__factors input__num_factors)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [modular_arithmetic.c:51](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/modular_arithmetic.c#L51) · [liquid.h:8192](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8192)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cddd8eb24e4207c8).

- [`audio\dsp\liquid_factorialf`](../../docs/core_catalog/bindings/audio.lm2#L30435)

  н!

  **Форма вызова [`liquid_factorialf`](../../docs/core_catalog/bindings/audio.lm2#L30435):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_factorialf(input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [math.gamma.c:154](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/math.gamma.c#L154) · [liquid.h:7822](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7822)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f5e4b56cb9479d02).

- [`audio\dsp\liquid_gcd`](../../docs/core_catalog/bindings/audio.lm2#L30637)

  вычислить наибольший общий делитель между integer \(p\) и \(q\)

  **Форма вызова [`liquid_gcd`](../../docs/core_catalog/bindings/audio.lm2#L30637):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_gcd(input__p input__q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [modular_arithmetic.c:115](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/modular_arithmetic.c#L115) · [liquid.h:8208](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8208)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a0e85fa013befd5a).

- [`audio\dsp\liquid_is_prime`](../../docs/core_catalog/bindings/audio.lm2#L30445)

  число простое?

  **Форма вызова [`liquid_is_prime`](../../docs/core_catalog/bindings/audio.lm2#L30445):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_is_prime(input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [modular_arithmetic.c:31](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/modular_arithmetic.c#L31) · [liquid.h:8189](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8189)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a5f1c9643ff35e5f).

- [`audio\dsp\liquid_modpow`](../../docs/core_catalog/bindings/audio.lm2#L29871)

  вычислить c = base^exp (модуль n)

  **Форма вызова [`liquid_modpow`](../../docs/core_catalog/bindings/audio.lm2#L29871):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_modpow(input__base input__exp input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [modular_arithmetic.c:146](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/modular_arithmetic.c#L146) · [liquid.h:8212](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8212)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d915f05bf47dfe11).

- [`audio\dsp\liquid_nchoosek`](../../docs/core_catalog/bindings/audio.lm2#L30353)

  (n выберите k) = n! / (к! (н-к)!)

  **Форма вызова [`liquid_nchoosek`](../../docs/core_catalog/bindings/audio.lm2#L30353):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_nchoosek(input__n input__k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [math.c:158](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/math.c#L158) · [liquid.h:7861](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7861)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3565e3717a48edd3).

- [`audio\dsp\liquid_nextpow2`](../../docs/core_catalog/bindings/audio.lm2#L30761)

  следующая степень 2 : y = ceil(log2(_x))

  **Форма вызова [`liquid_nextpow2`](../../docs/core_catalog/bindings/audio.lm2#L30761):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_nextpow2(input__x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [math.c:141](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/math.c#L141) · [liquid.h:7858](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7858)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_12e5c14ec04c7a52).

- [`audio\dsp\liquid_primitive_root`](../../docs/core_catalog/bindings/audio.lm2#L30316)

  найти наименьший примитивный корень из _n

  **Форма вызова [`liquid_primitive_root`](../../docs/core_catalog/bindings/audio.lm2#L30316):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_primitive_root(input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [modular_arithmetic.c:159](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/modular_arithmetic.c#L159) · [liquid.h:8217](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8217)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d5dfefec3fae9ef3).

- [`audio\dsp\liquid_primitive_root_prime`](../../docs/core_catalog/bindings/audio.lm2#L30322)

  найти наименьший примитивный корень из _n, предполагая, что _n — простое число

  **Форма вызова [`liquid_primitive_root_prime`](../../docs/core_catalog/bindings/audio.lm2#L30322):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_primitive_root_prime(input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [modular_arithmetic.c:166](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/modular_arithmetic.c#L166) · [liquid.h:8220](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8220)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_24ed94b6a4e1b95c).

- [`audio\dsp\liquid_totient`](../../docs/core_catalog/bindings/audio.lm2#L30328)

  function Эйлера

  **Форма вызова [`liquid_totient`](../../docs/core_catalog/bindings/audio.lm2#L30328):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_totient(input__n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [modular_arithmetic.c:224](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/modular_arithmetic.c#L224) · [liquid.h:8223](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8223)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_aa8317deb66ea162).

- [`audio\dsp\liquid_unique_factor`](../../docs/core_catalog/bindings/audio.lm2#L27353)

  вычислить уникальные простые множители числа

  **Форма вызова [`liquid_unique_factor`](../../docs/core_catalog/bindings/audio.lm2#L27353):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_unique_factor(input__n input__factors input__num_factors)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [modular_arithmetic.c:80](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/modular_arithmetic.c#L80) · [liquid.h:8200](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8200)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_df25ac6d1b21dc00).

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
