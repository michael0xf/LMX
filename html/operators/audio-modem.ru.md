# Передача данных через звук

Передача данных через звук — библиотека Quiet.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\modem`.

Звуковой модем передаёт байтовые кадры как аудио. Профиль задаёт параметры модуляции и кодирования; encoder получает байты и выдаёт отсчёты, decoder получает отсчёты и выдаёт восстановленные кадры. Оба объекта сохраняют состояние между блоками.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Quiet | [Справка](../../docs/core_catalog/bindings/acoustic_quiet.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L57286) | Кодирование кадров данных в звуковые отсчёты и обратное декодирование по настраиваемым профилям модема. |

## Содержание

- [Формирование и передача сигнала](#purpose-transmit)
- [Приём и декодирование сигнала](#purpose-receive)
- [Кадры, синхронизация и ошибки](#purpose-framing)
- [Контексты и параметры модема](#purpose-configuration)

<a id="purpose-transmit"></a>
## Формирование и передача сигнала

Размер полезных данных и параметры профиля определяют кадр. Данные передаются encoder, после чего приложение забирает сформированные аудиоотсчёты.

| Аргументы | Назначение и использование |
| --- | --- |
| `e`, `m`, `r`, `opt` | Encoder, модулятор или кольцевой буфер и настройки профиля передачи. |
| `src`, `src_len`, `dst`, `dest_len`, `buf`, `len`, `requested_length` | Буферы полезных байтов и их размеры/вместимости; send передаёт байты encoder. |
| `symbols`, `symbol_len`, `samples`, `sample_len` | Модуляционные символы, аудиоотсчёты и размеры соответствующих массивов. |
| `sample_rate` | Частота аудиосигнала в Hz. |
| `sec`, `nano` | Timeout ожидания: секунды и наносекунды. |

- [`audio\modem\constrained_write`](../../docs/core_catalog/bindings/audio.lm2#L58024)

  **Форма вызова [`constrained_write`](../../docs/core_catalog/bindings/audio.lm2#L58024):**

  ```lm2
  audio\modem\quiet\constrained_write(input_src input_src_len input_dst input_dest_len)
  ```

  **Реализация C:** [utility.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Futility.c&lang=ru#line-29)

  Источник: [common.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fcommon.h&lang=ru#line-39) · [Адаптер LMX: audio.lm2:58013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58013)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_9a2d321a9ed965e3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Репозиторий: quiet](https://github.com/quiet/quiet)

- [`audio\modem\demodulator_create`](../../docs/core_catalog/bindings/audio.lm2#L58199)

  **Форма вызова [`demodulator_create`](../../docs/core_catalog/bindings/audio.lm2#L58199):**

  ```lm2
  audio\modem\quiet\demodulator_create(input_opt)
  ```

  **Реализация C:** [demodulator.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdemodulator.c&lang=ru#line-3)

  Источник: [demodulator.h:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fdemodulator.h&lang=ru#line-5) · [Адаптер LMX: audio.lm2:58193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58193)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_fd889c1c40dec4e1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Репозиторий: quiet](https://github.com/quiet/quiet)

- [`audio\modem\demodulator_destroy`](../../docs/core_catalog/bindings/audio.lm2#L58265)

  **Форма вызова [`demodulator_destroy`](../../docs/core_catalog/bindings/audio.lm2#L58265):**

  ```lm2
  audio\modem\quiet\demodulator_destroy(input_d)
  ```

  **Реализация C:** [demodulator.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdemodulator.c&lang=ru#line-83)

  Источник: [demodulator.h:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fdemodulator.h&lang=ru#line-9) · [Адаптер LMX: audio.lm2:58261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58261)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_3c31c1e8402d1976).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Репозиторий: quiet](https://github.com/quiet/quiet)

- [`audio\modem\demodulator_flush`](../../docs/core_catalog/bindings/audio.lm2#L57671)

  **Форма вызова [`demodulator_flush`](../../docs/core_catalog/bindings/audio.lm2#L57671):**

  ```lm2
  audio\modem\quiet\demodulator_flush(input_d input_symbols)
  ```

  **Реализация C:** [demodulator.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdemodulator.c&lang=ru#line-69)

  Источник: [demodulator.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fdemodulator.h&lang=ru#line-8) · [Адаптер LMX: audio.lm2:57664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57664)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_3c19bf963eba24b6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Репозиторий: quiet](https://github.com/quiet/quiet)

- [`audio\modem\demodulator_flush_symbol_len`](../../docs/core_catalog/bindings/audio.lm2#L58188)

  **Форма вызова [`demodulator_flush_symbol_len`](../../docs/core_catalog/bindings/audio.lm2#L58188):**

  ```lm2
  audio\modem\quiet\demodulator_flush_symbol_len(input_d)
  ```

  **Реализация C:** [demodulator.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdemodulator.c&lang=ru#line-61)

  Источник: [demodulator.h:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fdemodulator.h&lang=ru#line-10) · [Адаптер LMX: audio.lm2:58182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58182)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_dacde40c894fc75f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Репозиторий: quiet](https://github.com/quiet/quiet)

- [`audio\modem\demodulator_recv`](../../docs/core_catalog/bindings/audio.lm2#L57659)

  **Форма вызова [`demodulator_recv`](../../docs/core_catalog/bindings/audio.lm2#L57659):**

  ```lm2
  audio\modem\quiet\demodulator_recv(input_d input_samples input_sample_len input_symbols)
  ```

  **Реализация C:** [demodulator.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdemodulator.c&lang=ru#line-28)

  Источник: [demodulator.h:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fdemodulator.h&lang=ru#line-6) · [Адаптер LMX: audio.lm2:57648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57648)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_9eef1bfd920a1ec3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Репозиторий: quiet](https://github.com/quiet/quiet)

- [`audio\modem\encoder_fillsymbols`](../../docs/core_catalog/bindings/audio.lm2#L57685)

  **Форма вызова [`encoder_fillsymbols`](../../docs/core_catalog/bindings/audio.lm2#L57685):**

  ```lm2
  audio\modem\quiet\encoder_fillsymbols(input_e input_requested_length)
  ```

  **Реализация C:** [encoder.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=ru#line-323)

  Источник: [encoder.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fencoder.h&lang=ru#line-56) · [Адаптер LMX: audio.lm2:57676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57676)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_315b95c4a19a7db9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Репозиторий: quiet](https://github.com/quiet/quiet)

- [`audio\modem\encoder_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L58276)

  **Форма вызова [`encoder_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L58276):**

  ```lm2
  audio\modem\quiet\encoder_is_assembled(input_e)
  ```

  **Реализация C:** [encoder.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=ru#line-199)

  Источник: [encoder.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fencoder.h&lang=ru#line-55) · [Адаптер LMX: audio.lm2:58270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58270)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_c67cceae77bb1d7a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Репозиторий: quiet](https://github.com/quiet/quiet)

- [`audio\modem\encoder_modem_create`](../../docs/core_catalog/bindings/audio.lm2#L57549)

  **Форма вызова [`encoder_modem_create`](../../docs/core_catalog/bindings/audio.lm2#L57549):**

  ```lm2
  audio\modem\quiet\encoder_modem_create(input_opt input_e)
  ```

  **Реализация C:** [encoder.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=ru#line-39)

  Источник: [encoder.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fencoder.h&lang=ru#line-54) · [Адаптер LMX: audio.lm2:57541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57541)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_4e27ed8befbe9208).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Репозиторий: quiet](https://github.com/quiet/quiet)

- [`audio\modem\encoder_ofdm_create`](../../docs/core_catalog/bindings/audio.lm2#L57557)

  **Форма вызова [`encoder_ofdm_create`](../../docs/core_catalog/bindings/audio.lm2#L57557):**

  ```lm2
  audio\modem\quiet\encoder_ofdm_create(input_opt input_e)
  ```

  **Реализация C:** [encoder.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=ru#line-3)

  Источник: [encoder.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fencoder.h&lang=ru#line-53) · [Адаптер LMX: audio.lm2:57541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57541)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_d1ba5239c587908a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Репозиторий: quiet](https://github.com/quiet/quiet)

- [`audio\modem\modulator_create`](../../docs/core_catalog/bindings/audio.lm2#L58210)

  **Форма вызова [`modulator_create`](../../docs/core_catalog/bindings/audio.lm2#L58210):**

  ```lm2
  audio\modem\quiet\modulator_create(input_opt)
  ```

  **Реализация C:** [modulator.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=ru#line-3)

  Источник: [modulator.h:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=ru#line-3) · [Адаптер LMX: audio.lm2:58204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58204)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_7048fe1bb98890e1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: modulator.h:3 (quiet: modulator_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=ru#line-3) · [Адаптер LMX: audio.lm2:58204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58204)

- [`audio\modem\modulator_destroy`](../../docs/core_catalog/bindings/audio.lm2#L58296)

  **Форма вызова [`modulator_destroy`](../../docs/core_catalog/bindings/audio.lm2#L58296):**

  ```lm2
  audio\modem\quiet\modulator_destroy(input_m)
  ```

  **Реализация C:** [modulator.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=ru#line-114)

  Источник: [modulator.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=ru#line-14) · [Адаптер LMX: audio.lm2:58291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58291)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_1ff71332100634c9).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: modulator.h:14 (quiet: modulator_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=ru#line-14) · [Адаптер LMX: audio.lm2:58291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58291)

- [`audio\modem\modulator_emit`](../../docs/core_catalog/bindings/audio.lm2#L57704)

  modulator_emit предполагает, что выборки достаточно велики для хранения. symbol_len * samples_per_symbol samples возвращает количество выборок, записанных в *samples.

  **Форма вызова [`modulator_emit`](../../docs/core_catalog/bindings/audio.lm2#L57704):**

  ```lm2
  audio\modem\quiet\modulator_emit(input_m input_symbols input_symbol_len input_samples)
  ```

  **Реализация C:** [modulator.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=ru#line-50)

  Источник: [modulator.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=ru#line-47) · [modulator.h:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=ru#line-6) · [Адаптер LMX: audio.lm2:57690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57690)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_45da342ff200580f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: modulator.h:9 (quiet: modulator_emit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=ru#line-9) · [Адаптер LMX: audio.lm2:57690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57690)

- [`audio\modem\modulator_flush`](../../docs/core_catalog/bindings/audio.lm2#L57717)

  **Форма вызова [`modulator_flush`](../../docs/core_catalog/bindings/audio.lm2#L57717):**

  ```lm2
  audio\modem\quiet\modulator_flush(input_m input_samples)
  ```

  **Реализация C:** [modulator.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=ru#line-87)

  Источник: [modulator.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=ru#line-12) · [Адаптер LMX: audio.lm2:57709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57709)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_18ca618c9d3453c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: modulator.h:12 (quiet: modulator_flush)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=ru#line-12) · [Адаптер LMX: audio.lm2:57709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57709)

- [`audio\modem\modulator_flush_sample_len`](../../docs/core_catalog/bindings/audio.lm2#L58287)

  **Форма вызова [`modulator_flush_sample_len`](../../docs/core_catalog/bindings/audio.lm2#L58287):**

  ```lm2
  audio\modem\quiet\modulator_flush_sample_len(input_m)
  ```

  **Реализация C:** [modulator.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=ru#line-79)

  Источник: [modulator.h:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=ru#line-11) · [Адаптер LMX: audio.lm2:58281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58281)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_9c69919fed5f4ddd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: modulator.h:11 (quiet: modulator_flush_sample_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=ru#line-11) · [Адаптер LMX: audio.lm2:58281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58281)

- [`audio\modem\modulator_reset`](../../docs/core_catalog/bindings/audio.lm2#L58302)

  **Форма вызова [`modulator_reset`](../../docs/core_catalog/bindings/audio.lm2#L58302):**

  ```lm2
  audio\modem\quiet\modulator_reset(input_m)
  ```

  **Реализация C:** [modulator.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=ru#line-105)

  Источник: [modulator.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=ru#line-13) · [Адаптер LMX: audio.lm2:58291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58291)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_0785965b2c132645).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: modulator.h:13 (quiet: modulator_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=ru#line-13) · [Адаптер LMX: audio.lm2:58291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58291)

- [`audio\modem\modulator_sample_len`](../../docs/core_catalog/bindings/audio.lm2#L57582)

  **Форма вызова [`modulator_sample_len`](../../docs/core_catalog/bindings/audio.lm2#L57582):**

  ```lm2
  audio\modem\quiet\modulator_sample_len(input_m input_symbol_len)
  ```

  **Реализация C:** [modulator.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=ru#line-31)

  Источник: [modulator.h:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=ru#line-4) · [Адаптер LMX: audio.lm2:57574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57574)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_c31771ff710cb99b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: modulator.h:4 (quiet: modulator_sample_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=ru#line-4) · [Адаптер LMX: audio.lm2:57574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57574)

- [`audio\modem\modulator_symbol_len`](../../docs/core_catalog/bindings/audio.lm2#L57570)

  **Форма вызова [`modulator_symbol_len`](../../docs/core_catalog/bindings/audio.lm2#L57570):**

  ```lm2
  audio\modem\quiet\modulator_symbol_len(input_m input_sample_len)
  ```

  **Реализация C:** [modulator.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=ru#line-39)

  Источник: [modulator.h:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=ru#line-5) · [Адаптер LMX: audio.lm2:57562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57562)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_22afed423bac5b92).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: modulator.h:5 (quiet: modulator_symbol_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=ru#line-5) · [Адаптер LMX: audio.lm2:57562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57562)

- [`audio\modem\quiet_encoder_clamp_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L57898)

  Зафиксируйте длину рамы до максимально возможной длины образца.

  **Результат:** новая длина frame

  **Форма вызова [`quiet_encoder_clamp_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L57898):**

  ```lm2
  audio\modem\quiet\quiet_encoder_clamp_frame_len(input_e input_sample_len)
  ```

  **Реализация C:** [encoder.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=ru#line-143)

  Источник: [quiet.h:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-822) · [Адаптер LMX: audio.lm2:57882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57882) · [quiet.h:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-842) · [Адаптер LMX: audio.lm2:57882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57882)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_bf1513a5b19bd7f6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:842 (quiet: quiet_encoder_clamp_frame_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-842) · [Адаптер LMX: audio.lm2:57882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57882)

- [`audio\modem\quiet_encoder_close`](../../docs/core_catalog/bindings/audio.lm2#L58401)

  Закрыть кодер

  **Форма вызова [`quiet_encoder_close`](../../docs/core_catalog/bindings/audio.lm2#L58401):**

  ```lm2
  audio\modem\quiet\quiet_encoder_close(input_e)
  ```

  **Реализация C:** [encoder.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=ru#line-243)

  Источник: [quiet.h:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-895) · [Адаптер LMX: audio.lm2:58394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58394) · [quiet.h:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-905) · [Адаптер LMX: audio.lm2:58394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58394)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_04c6aa9866c0aebf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:905 (quiet: quiet_encoder_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-905) · [Адаптер LMX: audio.lm2:58394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58394)

- [`audio\modem\quiet_encoder_create`](../../docs/core_catalog/bindings/audio.lm2#L57614)

  Создать кодировщик

  **Результат:** pointer на новый object кодировщика или NULL, если создание не удалось

  **Форма вызова [`quiet_encoder_create`](../../docs/core_catalog/bindings/audio.lm2#L57614):**

  ```lm2
  audio\modem\quiet\quiet_encoder_create(input_opt input_sample_rate)
  ```

  **Реализация C:** [encoder.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=ru#line-83)

  Источник: [quiet.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-708) · [Адаптер LMX: audio.lm2:57603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57603) · [quiet.h:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-720) · [Адаптер LMX: audio.lm2:57603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57603)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_0cf4aaedea334428).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:720 (quiet: quiet_encoder_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-720) · [Адаптер LMX: audio.lm2:57603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57603)

- [`audio\modem\quiet_encoder_destroy`](../../docs/core_catalog/bindings/audio.lm2#L58409)

  Уничтожить кодировщик

  **Форма вызова [`quiet_encoder_destroy`](../../docs/core_catalog/bindings/audio.lm2#L58409):**

  ```lm2
  audio\modem\quiet\quiet_encoder_destroy(input_e)
  ```

  **Реализация C:** [encoder.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=ru#line-489)

  Источник: [quiet.h:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-907) · [Адаптер LMX: audio.lm2:58394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58394) · [quiet.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-915) · [Адаптер LMX: audio.lm2:58394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58394)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_fd0caecb7e4273ca).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:915 (quiet: quiet_encoder_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-915) · [Адаптер LMX: audio.lm2:58394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58394)

- [`audio\modem\quiet_encoder_emit`](../../docs/core_catalog/bindings/audio.lm2#L57865)

  Выдача образцов foo bar baz qux quuux

  **Результат:** количество выборок, записанных в samplebuf, которое никогда не должно превышать samplebuf_len. Если возвращенное количество записанных выборок меньше samplebuf_len, то кодер завершил кодирование payload (его queue передачи пуста и все состояние очищено). Пользователь должен 0 заполнить оставшуюся длину, если блок должен быть передан.

  Если quiet_encoder_emit возвращает отрицательную длину, будет установлена ​​тихая ошибка. Чаще всего это происходит, когда queue передачи пуста и нет frame, готовых к отправке, но queue все еще открыта. Если и только если queue *закрыта* и полностью прочитана, quiet_encoder_emit вернет 0 для сигнала EOF.

  **Форма вызова [`quiet_encoder_emit`](../../docs/core_catalog/bindings/audio.lm2#L57865):**

  ```lm2
  audio\modem\quiet\quiet_encoder_emit(input_e input_samplebuf input_samplebuf_len)
  ```

  **Реализация C:** [encoder.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=ru#line-374)

  Источник: [quiet.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-853) · [Адаптер LMX: audio.lm2:57839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57839) · [quiet.h:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-893) · [Адаптер LMX: audio.lm2:57839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57839)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_9cccdb2085f8c4f3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:893 (quiet: quiet_encoder_emit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-893) · [Адаптер LMX: audio.lm2:57839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57839)

- [`audio\modem\quiet_encoder_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L58245)

  Получить длину frame кодера

  **Результат:** максимальная длина frame кодера, например наибольшая длина, которую можно передать в quiet_encoder_send

  **Форма вызова [`quiet_encoder_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L58245):**

  ```lm2
  audio\modem\quiet\quiet_encoder_get_frame_len(input_e)
  ```

  **Реализация C:** [encoder.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=ru#line-139)

  Источник: [quiet.h:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-844) · [Адаптер LMX: audio.lm2:58238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58238) · [quiet.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-851) · [Адаптер LMX: audio.lm2:58238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58238)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_c3ffab0581b752ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:851 (quiet: quiet_encoder_get_frame_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-851) · [Адаптер LMX: audio.lm2:58238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58238)

- [`audio\modem\quiet_encoder_profile_file`](../../docs/core_catalog/bindings/audio.lm2#L57498)

  Получить профиль кодировщика из файла

  **Результат:** pointer на инициализированный quiet_encoder_options или NULL, если декодирование не удалось. должен быть освобожден вызывающей стороной (с помощью free()).

  **Форма вызова [`quiet_encoder_profile_file`](../../docs/core_catalog/bindings/audio.lm2#L57498):**

  ```lm2
  audio\modem\quiet\quiet_encoder_profile_file(input_f input_profilename)
  ```

  **Реализация C:** [profile.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=ru#line-150)

  Источник: [quiet.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-611) · [Адаптер LMX: audio.lm2:57487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57487) · [quiet.h:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-622) · [Адаптер LMX: audio.lm2:57487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57487)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_96c829dc57bc8c24).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:622 (quiet: quiet_encoder_profile_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-622) · [Адаптер LMX: audio.lm2:57487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57487)

- [`audio\modem\quiet_encoder_profile_filename`](../../docs/core_catalog/bindings/audio.lm2#L57317)

  Получить профиль кодировщика по имени файла

  **Результат:** pointer на инициализированный quiet_encoder_options или NULL, если декодирование не удалось. должен быть освобожден вызывающей стороной (с помощью free()).

  **Форма вызова [`quiet_encoder_profile_filename`](../../docs/core_catalog/bindings/audio.lm2#L57317):**

  ```lm2
  audio\modem\quiet\quiet_encoder_profile_filename(input_fname input_profilename)
  ```

  <a id="worked-capi_7b5d017764978fc6"></a>
  **Пример на LMX · `quiet_encoder_profile_filename`**

  Сохраним адрес, возвращённый `quiet_encoder_profile_filename`, и проверим его перед обращением к данным.

  ```lm2
  @audio\modem\quiet\quiet_encoder_options: address := audio\modem\quiet\quiet_encoder_profile_filename(fname profilename)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [profile.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=ru#line-164)

  Источник: [quiet.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-625) · [Адаптер LMX: audio.lm2:57305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57305) · [quiet.h:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-638) · [Адаптер LMX: audio.lm2:57305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57305)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_7b5d017764978fc6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:638 (quiet: quiet_encoder_profile_filename)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-638) · [Адаптер LMX: audio.lm2:57305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57305)

- [`audio\modem\quiet_encoder_profile_str`](../../docs/core_catalog/bindings/audio.lm2#L57345)

  Получить профиль кодировщика из string

  **Результат:** pointer на инициализированный quiet_encoder_options или NULL, если декодирование не удалось. должен быть освобожден вызывающей стороной (с помощью free()).

  **Форма вызова [`quiet_encoder_profile_str`](../../docs/core_catalog/bindings/audio.lm2#L57345):**

  ```lm2
  audio\modem\quiet\quiet_encoder_profile_str(input_input input_profilename)
  ```

  **Реализация C:** [profile.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=ru#line-179)

  Источник: [quiet.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-641) · [Адаптер LMX: audio.lm2:57335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57335) · [quiet.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-652) · [Адаптер LMX: audio.lm2:57335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57335)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_024e421095b591bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:652 (quiet: quiet_encoder_profile_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-652) · [Адаптер LMX: audio.lm2:57335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57335)

- [`audio\modem\quiet_encoder_sample_len`](../../docs/core_catalog/bindings/audio.lm2#L57878)

  **Форма вызова [`quiet_encoder_sample_len`](../../docs/core_catalog/bindings/audio.lm2#L57878):**

  ```lm2
  audio\modem\quiet\quiet_encoder_sample_len(input_e input_data_len)
  ```

  **Реализация C:** [encoder.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=ru#line-293)

  Источник: [encoder.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fencoder.h&lang=ru#line-57) · [Адаптер LMX: audio.lm2:57870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57870)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_0e21f3df7db26238).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Репозиторий: quiet](https://github.com/quiet/quiet)

- [`audio\modem\quiet_encoder_send`](../../docs/core_catalog/bindings/audio.lm2#L57834)

  Отправить один frame

  **Результат:** количество byte, скопированных из buffer, 0, если queue закрыта, или -1, если отправка не удалась

  **Форма вызова [`quiet_encoder_send`](../../docs/core_catalog/bindings/audio.lm2#L57834):**

  ```lm2
  audio\modem\quiet\quiet_encoder_send(input_e input_buf input_len)
  ```

  **Реализация C:** [encoder.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=ru#line-210)

  Источник: [quiet.h:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-722) · [Адаптер LMX: audio.lm2:57814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57814) · [quiet.h:754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-754) · [Адаптер LMX: audio.lm2:57814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57814)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_f89c64e4ade5c11f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:754 (quiet: quiet_encoder_send)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-754) · [Адаптер LMX: audio.lm2:57814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57814)

  <a id="scenario-more_science_pcm_message_roundtrip"></a>
  **Передача сообщения через звуковые отсчёты**

  Профиль audible модулирует три байта LMX в звуковые отсчёты с частотой 44100 Гц. Передадим эти блоки напрямую декодеру; звуковое устройство для такого опыта не требуется.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/audio.lm2"
  include: "fixtures/more_science_quiet_profile.lm3"

  PcmMessageRoundtrip:
      return: int
      run:
          const: @char: profile := QuietProfiles\audible
          @audio\modem\quiet\quiet_encoder_options: eo := audio\modem\quiet_encoder_profile_str(profile "audible")
          @audio\modem\quiet\quiet_decoder_options: decoder_options := audio\modem\quiet_decoder_profile_str(profile "audible")
          Standard\assert(eo != 0 && decoder_options != 0)
          @audio\modem\quiet\quiet_encoder: encoder := audio\modem\quiet_encoder_create(eo 44100)
          @audio\modem\quiet\quiet_decoder: decoder := audio\modem\quiet_decoder_create(decoder_options 44100)
          Standard\assert(encoder != 0 && decoder != 0)
          audio\modem\quiet_decoder_set_nonblocking(decoder)
          Standard\assert(audio\modem\quiet_encoder_send(encoder "LMX" 3) = 3)
          audio\modem\quiet_encoder_close(encoder)
          [1024]float: samples
          int:
              blocks := 0
              emitting := 1
          while: emitting
              ssize_t: count := audio\modem\quiet_encoder_emit(encoder @samples[0] 1024)
              blocks := blocks + 1
              Standard\assert(count >= 0 && blocks < 1000)
              if: count = 0
                  emitting := 0
              else:
                  Standard\assert(audio\modem\quiet_decoder_consume(decoder @samples[0] count) = count)
          size_t: sample := 0
          while: sample < length(@samples)
              samples[sample] := 0
              sample := sample + 1
          int: i := 0
          while: i < 4
              Standard\assert(audio\modem\quiet_decoder_consume(decoder @samples[0] 1024) = 1024)
              i := i + 1
          audio\modem\quiet_decoder_flush(decoder)
          [16]uint8_t: message
          Standard\assert(audio\modem\quiet_decoder_recv(decoder @message[0] 16) = 3)
          Standard\assert(Standard\memcmp(@message[0] "LMX" 3) = 0)
          audio\modem\quiet_decoder_destroy(decoder)
          audio\modem\quiet_encoder_destroy(encoder)
          Standard\free(decoder_options)
          Standard\free(eo)
          Standard\puts("PCM modem round trip = LMX (3 bytes)")
          return: 0
  ```

  После завершения кадра декодер возвращает те же три байта. Профиль включает CRC32 и исправление ошибок; после проверки освобождаются оба кодека и настройки.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_pcm_message_roundtrip.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_pcm_message_roundtrip.lm3&lang=ru&ref=main#line-1)

- [`audio\modem\quiet_encoder_set_blocking`](../../docs/core_catalog/bindings/audio.lm2#L57916)

  Установить режим блокировки quiet_encoder_send

  **Форма вызова [`quiet_encoder_set_blocking`](../../docs/core_catalog/bindings/audio.lm2#L57916):**

  ```lm2
  audio\modem\quiet\quiet_encoder_set_blocking(input_e input_sec input_nano)
  ```

  **Реализация C:** [encoder.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=ru#line-187)

  Источник: [quiet.h:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-756) · [Адаптер LMX: audio.lm2:57903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57903) · [quiet.h:774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-774) · [Адаптер LMX: audio.lm2:57903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57903)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_d0957d499448584d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:774 (quiet: quiet_encoder_set_blocking)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-774) · [Адаптер LMX: audio.lm2:57903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57903)

- [`audio\modem\quiet_encoder_set_emit_blocking`](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_92bd1a36c7925ba7)

  Установить режим блокировки quiet_encoder_emit

  **Форма вызова `quiet_encoder_set_emit_blocking`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [quiet.h:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-788) · [Описание LMX: acoustic_quiet.lmx:101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_quiet.lmx&lang=ru#line-101) · [quiet.h:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-809) · [Описание LMX: acoustic_quiet.lmx:101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_quiet.lmx&lang=ru#line-101)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_92bd1a36c7925ba7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:809 (quiet: quiet_encoder_set_emit_blocking)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-809) · [Описание LMX: acoustic_quiet.lmx:101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_quiet.lmx&lang=ru#line-101)

- [`audio\modem\quiet_encoder_set_emit_nonblocking`](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_f012e4e3e11e5ee1)

  Установить неблокирующий режим quiet_encoder_emit

  **Форма вызова `quiet_encoder_set_emit_nonblocking`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [quiet.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-811) · [Описание LMX: acoustic_quiet.lmx:102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_quiet.lmx&lang=ru#line-102) · [quiet.h:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-820) · [Описание LMX: acoustic_quiet.lmx:102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_quiet.lmx&lang=ru#line-102)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_f012e4e3e11e5ee1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:820 (quiet: quiet_encoder_set_emit_nonblocking)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-820) · [Описание LMX: acoustic_quiet.lmx:102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_quiet.lmx&lang=ru#line-102)

- [`audio\modem\quiet_encoder_set_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L58417)

  Установить неблокирующий режим quiet_encoder_send

  **Форма вызова [`quiet_encoder_set_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L58417):**

  ```lm2
  audio\modem\quiet\quiet_encoder_set_nonblocking(input_e)
  ```

  **Реализация C:** [encoder.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=ru#line-193)

  Источник: [quiet.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-776) · [Адаптер LMX: audio.lm2:58394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58394) · [quiet.h:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-786) · [Адаптер LMX: audio.lm2:58394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58394)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_8810d6f56293753f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:786 (quiet: quiet_encoder_set_nonblocking)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-786) · [Адаптер LMX: audio.lm2:58394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58394)

- [`audio\modem\ring_set_writer_blocking`](../../docs/core_catalog/bindings/audio.lm2#L58008)

  необходимо вызывать с удержанием lock

  **Форма вызова [`ring_set_writer_blocking`](../../docs/core_catalog/bindings/audio.lm2#L58008):**

  ```lm2
  audio\modem\quiet\ring_set_writer_blocking(input_r input_sec input_nano)
  ```

  **Реализация C:** [ring_blocking.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-117)

  Источник: [ring_blocking.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-116) · [ring_blocking.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=ru#line-62) · [Адаптер LMX: audio.lm2:57987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57987)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_bbfd7803707643d4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:31 (quiet: ring_set_writer_blocking)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-31) · [Адаптер LMX: audio.lm2:57987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57987)

- [`audio\modem\ring_set_writer_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L58483)

  необходимо вызывать с удержанием lock

  **Форма вызова [`ring_set_writer_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L58483):**

  ```lm2
  audio\modem\quiet\ring_set_writer_nonblocking(input_r)
  ```

  **Реализация C:** [ring_blocking.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-122)

  Источник: [ring_blocking.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-121) · [ring_blocking.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=ru#line-64) · [Адаптер LMX: audio.lm2:58443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_9723e856999ee46c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:32 (quiet: ring_set_writer_nonblocking)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-32) · [Адаптер LMX: audio.lm2:58443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443)

- [`audio\modem\ring_write`](../../docs/core_catalog/bindings/audio.lm2#L57932)

  необходимо вызывать с удержанием lock

  **Форма вызова [`ring_write`](../../docs/core_catalog/bindings/audio.lm2#L57932):**

  ```lm2
  audio\modem\quiet\ring_write(input_r input_buf input_len)
  ```

  **Реализация C — варианты исходников:** [ring.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=ru#line-37) · [ring_atomic.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=ru#line-40) · [ring_blocking.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-127)

  Источник: [ring_blocking.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-126) · [ring_blocking.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=ru#line-43) · [Адаптер LMX: audio.lm2:57921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57921)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_ce916305adad7817).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:18 (quiet: ring_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-18) · [Адаптер LMX: audio.lm2:57921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57921)

- [`audio\modem\ring_write_partial`](../../docs/core_catalog/bindings/audio.lm2#L57940)

  **Форма вызова [`ring_write_partial`](../../docs/core_catalog/bindings/audio.lm2#L57940):**

  ```lm2
  audio\modem\quiet\ring_write_partial(input_r input_buf input_len)
  ```

  **Реализация C — варианты исходников:** [ring.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=ru#line-148) · [ring_atomic.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=ru#line-176) · [ring_blocking.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-247)

  Источник: [ring.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-25) · [Адаптер LMX: audio.lm2:57921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57921)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_4d3da08581ea7e5a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:25 (quiet: ring_write_partial)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-25) · [Адаптер LMX: audio.lm2:57921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57921)

- [`audio\modem\ring_write_partial_commit`](../../docs/core_catalog/bindings/audio.lm2#L58439)

  **Форма вызова [`ring_write_partial_commit`](../../docs/core_catalog/bindings/audio.lm2#L58439):**

  ```lm2
  audio\modem\quiet\ring_write_partial_commit(input_r)
  ```

  **Реализация C — варианты исходников:** [ring.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=ru#line-173) · [ring_atomic.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=ru#line-201) · [ring_blocking.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-272)

  Источник: [ring.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-26) · [Адаптер LMX: audio.lm2:58433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58433)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_399beb87027a9a63).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:26 (quiet: ring_write_partial_commit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-26) · [Адаптер LMX: audio.lm2:58433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58433)

- [`audio\modem\ring_write_partial_init`](../../docs/core_catalog/bindings/audio.lm2#L57970)

  необходимо вызывать с удержанием lock

  **Форма вызова [`ring_write_partial_init`](../../docs/core_catalog/bindings/audio.lm2#L57970):**

  ```lm2
  audio\modem\quiet\ring_write_partial_init(input_r input_len)
  ```

  **Реализация C — варианты исходников:** [ring.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=ru#line-115) · [ring_atomic.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=ru#line-140) · [ring_blocking.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-193)

  Источник: [ring_blocking.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-192) · [ring.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-24) · [Адаптер LMX: audio.lm2:57961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57961)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_3389c9d9dc929d62).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:24 (quiet: ring_write_partial_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-24) · [Адаптер LMX: audio.lm2:57961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57961)

- [`audio\modem\ring_writer_lock`](../../docs/core_catalog/bindings/audio.lm2#L58492)

  function lock ring_atomic поддерживает одно устройство чтения и одно устройство записи одновременно без какой-либо lock. Если одновременно будет работать более 1 устройств записи, то каждый модуль записи должен использовать ring_writer_lock/ring_writer_unlock . Если будет одновременное число устройств чтения более 1, то каждое устройство чтения должно использовать ring_reader_lock/ring_reader_unlock.

  **Форма вызова [`ring_writer_lock`](../../docs/core_catalog/bindings/audio.lm2#L58492):**

  ```lm2
  audio\modem\quiet\ring_writer_lock(input_r)
  ```

  **Реализация C — варианты исходников:** [ring.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=ru#line-216) · [ring_atomic.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=ru#line-238) · [ring_blocking.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-371)

  Источник: [ring_atomic.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_atomic.h&lang=ru#line-46) · [Адаптер LMX: audio.lm2:58443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443) · [ring.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-35) · [Адаптер LMX: audio.lm2:58443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_ac1e1fa6bd4b09d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:35 (quiet: ring_writer_lock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-35) · [Адаптер LMX: audio.lm2:58443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443)

- [`audio\modem\ring_writer_unlock`](../../docs/core_catalog/bindings/audio.lm2#L58498)

  **Форма вызова [`ring_writer_unlock`](../../docs/core_catalog/bindings/audio.lm2#L58498):**

  ```lm2
  audio\modem\quiet\ring_writer_unlock(input_r)
  ```

  **Реализация C — варианты исходников:** [ring.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=ru#line-220) · [ring_atomic.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=ru#line-242) · [ring_blocking.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-375)

  Источник: [ring.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-36) · [Адаптер LMX: audio.lm2:58443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_24c942741dff2696).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:36 (quiet: ring_writer_unlock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-36) · [Адаптер LMX: audio.lm2:58443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443)

<a id="example-capi_c3ffab0581b752ae"></a>
### Пример на LMX · `quiet_encoder_get_frame_len`

Нужно передать 60 байтов за один звуковой кадр. Узнаем, сколько байтов полезных данных принимает настроенный кодировщик Quiet.

```lm2
FitsOneFrame:
    const: @audio\modem\quiet\quiet_encoder: encoder
    return: int
    run:
        size_t: capacity := audio\modem\quiet\quiet_encoder_get_frame_len(encoder)
        return: capacity >= 60
```

Если предел равен 64 байтам, сообщение помещается целиком. Для более длинного сообщения проверку повторяют после разделения на части.

[`quiet_encoder_get_frame_len`](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_c3ffab0581b752ae) · [Исходные данные](../../docs/core_catalog/bindings/acoustic_quiet.help.lm2#L53) · [Проверка вызова](../../docs/core_catalog/bindings/acoustic_quiet.help.lm2#L67)

**Практические примеры**

- [Передача сообщения через звуковые отсчёты](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#scenario-more_science_pcm_message_roundtrip)

<a id="purpose-receive"></a>
## Приём и декодирование сигнала

Порции входного аудио подаются одному decoder. Готовые кадры читаются после обработки достаточного числа отсчётов.

| Аргументы | Назначение и использование |
| --- | --- |
| `d`, `r`, `opt` | Decoder/кольцевой буфер и настройки профиля приёма. |
| `samplebuf`, `sample_len`, `sample_rate` | Входные аудиоотсчёты, их число и частота в Hz. |
| `len`, `payload`, `payload_len` | Буфер полученных байтов, вместимость либо длина полезных данных. |
| `header`, `header_valid`, `payload_valid`, `stats` | Заголовок, признаки успешной проверки и статистика принятого кадра. |
| `sec`, `nano` | Timeout ожидания в секундах и наносекундах. |

- [`audio\modem\decoder_max_len`](../../docs/core_catalog/bindings/audio.lm2#L58256)

  **Форма вызова [`decoder_max_len`](../../docs/core_catalog/bindings/audio.lm2#L58256):**

  ```lm2
  audio\modem\quiet\decoder_max_len(input_d)
  ```

  **Реализация C:** [decoder.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-492)

  Источник: [decoder.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fdecoder.h&lang=ru#line-62) · [Адаптер LMX: audio.lm2:58250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58250)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_ad517e877569b058).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Репозиторий: quiet](https://github.com/quiet/quiet)

- [`audio\modem\decoder_modem_create`](../../docs/core_catalog/bindings/audio.lm2#L57528)

  **Форма вызова [`decoder_modem_create`](../../docs/core_catalog/bindings/audio.lm2#L57528):**

  ```lm2
  audio\modem\quiet\decoder_modem_create(input_opt input_d)
  ```

  **Реализация C:** [decoder.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-185)

  Источник: [decoder.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fdecoder.h&lang=ru#line-61) · [Адаптер LMX: audio.lm2:57520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57520)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_52fa8c626a83b4a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модуляция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Репозиторий: quiet](https://github.com/quiet/quiet)

- [`audio\modem\decoder_ofdm_create`](../../docs/core_catalog/bindings/audio.lm2#L57536)

  **Форма вызова [`decoder_ofdm_create`](../../docs/core_catalog/bindings/audio.lm2#L57536):**

  ```lm2
  audio\modem\quiet\decoder_ofdm_create(input_opt input_d)
  ```

  **Реализация C:** [decoder.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-151)

  Источник: [decoder.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fdecoder.h&lang=ru#line-60) · [Адаптер LMX: audio.lm2:57520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57520)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_b20186b8f100856a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Репозиторий: quiet](https://github.com/quiet/quiet)

- [`audio\modem\decoder_on_decode`](../../docs/core_catalog/bindings/audio.lm2#L58048)

  **Форма вызова [`decoder_on_decode`](../../docs/core_catalog/bindings/audio.lm2#L58048):**

  ```lm2
  audio\modem\quiet\decoder_on_decode(input_header input_header_valid input_payload input_payload_len input_payload_valid input_stats input_dvoid)
  ```

  **Реализация C:** [decoder.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-111)

  Источник: [decoder.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fdecoder.h&lang=ru#line-57) · [Адаптер LMX: audio.lm2:58029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58029)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_8389ebb082ab214c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Репозиторий: quiet](https://github.com/quiet/quiet)

- [`audio\modem\quiet_decoder_checksum_fails`](../../docs/core_catalog/bindings/audio.lm2#L58233)

  Возвращает количество неудачных frame

  **Результат:** Общее количество полученных frame с неверными контрольными суммами

  **Форма вызова [`quiet_decoder_checksum_fails`](../../docs/core_catalog/bindings/audio.lm2#L58233):**

  ```lm2
  audio\modem\quiet\quiet_decoder_checksum_fails(input_d)
  ```

  **Реализация C:** [decoder.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-3)

  Источник: [quiet.h:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1074) · [Адаптер LMX: audio.lm2:58225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58225) · [quiet.h:1083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1083) · [Адаптер LMX: audio.lm2:58225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58225)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_bdecd1db82e8fb92).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:1083 (quiet: quiet_decoder_checksum_fails)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1083) · [Адаптер LMX: audio.lm2:58225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58225)

- [`audio\modem\quiet_decoder_close`](../../docs/core_catalog/bindings/audio.lm2#L58342)

  Закрыть декодер

  **Форма вызова [`quiet_decoder_close`](../../docs/core_catalog/bindings/audio.lm2#L58342):**

  ```lm2
  audio\modem\quiet\quiet_decoder_close(input_d)
  ```

  **Реализация C:** [decoder.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-686)

  Источник: [quiet.h:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1060) · [Адаптер LMX: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333) · [quiet.h:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1072) · [Адаптер LMX: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_fe5577b0148ecc62).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:1072 (quiet: quiet_decoder_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1072) · [Адаптер LMX: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333)

- [`audio\modem\quiet_decoder_consume`](../../docs/core_catalog/bindings/audio.lm2#L57737)

  Подача полученных образцов звука в декодер

  **Результат:** количество использованных выборок или 0, если декодер закрыт

  **Форма вызова [`quiet_decoder_consume`](../../docs/core_catalog/bindings/audio.lm2#L57737):**

  ```lm2
  audio\modem\quiet\quiet_decoder_consume(input_d input_samplebuf input_sample_len)
  ```

  **Реализация C:** [decoder.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-500)

  Источник: [quiet.h:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1008) · [Адаптер LMX: audio.lm2:57722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57722) · [quiet.h:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1025) · [Адаптер LMX: audio.lm2:57722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57722)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_c6f5cf553f50c19e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:1025 (quiet: quiet_decoder_consume)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1025) · [Адаптер LMX: audio.lm2:57722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57722)

- [`audio\modem\quiet_decoder_consume_stats`](../../docs/core_catalog/bindings/audio.lm2#L57756)

  Получить статистику с последнего звонка на номер quiet_decoder_consume.

  **Результат:** quiet_decoder_frame_stats, который представляет собой array структур, содержащих информацию о статистике, длиной num_frames.

  **Форма вызова [`quiet_decoder_consume_stats`](../../docs/core_catalog/bindings/audio.lm2#L57756):**

  ```lm2
  audio\modem\quiet\quiet_decoder_consume_stats(input_d input_num_frames)
  ```

  **Реализация C:** [decoder.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-360)

  Источник: [quiet.h:1085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1085) · [Адаптер LMX: audio.lm2:57742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57742) · [quiet.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1106) · [Адаптер LMX: audio.lm2:57742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57742)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_db2a165a7edcd4a0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:1106 (quiet: quiet_decoder_consume_stats)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1106) · [Адаптер LMX: audio.lm2:57742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57742)

- [`audio\modem\quiet_decoder_create`](../../docs/core_catalog/bindings/audio.lm2#L57598)

  Создать декодер

  **Результат:** pointer на новый object декодера или NULL, если создание не удалось.

  **Форма вызова [`quiet_decoder_create`](../../docs/core_catalog/bindings/audio.lm2#L57598):**

  ```lm2
  audio\modem\quiet\quiet_decoder_create(input_opt input_sample_rate)
  ```

  **Реализация C:** [decoder.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-229)

  Источник: [quiet.h:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-924) · [Адаптер LMX: audio.lm2:57587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57587) · [quiet.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-937) · [Адаптер LMX: audio.lm2:57587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57587)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_ba4d7f20467a9a84).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:937 (quiet: quiet_decoder_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-937) · [Адаптер LMX: audio.lm2:57587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57587)

- [`audio\modem\quiet_decoder_destroy`](../../docs/core_catalog/bindings/audio.lm2#L58350)

  Уничтожить декодер

  **Форма вызова [`quiet_decoder_destroy`](../../docs/core_catalog/bindings/audio.lm2#L58350):**

  ```lm2
  audio\modem\quiet\quiet_decoder_destroy(input_d)
  ```

  **Реализация C:** [decoder.c:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-698)

  Источник: [quiet.h:1137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1137) · [Адаптер LMX: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333) · [quiet.h:1145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1145) · [Адаптер LMX: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_f1c752e91ae89f36).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:1145 (quiet: quiet_decoder_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1145) · [Адаптер LMX: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333)

- [`audio\modem\quiet_decoder_disable_stats`](../../docs/core_catalog/bindings/audio.lm2#L58357)

  Отключить сбор статистики

  **Форма вызова [`quiet_decoder_disable_stats`](../../docs/core_catalog/bindings/audio.lm2#L58357):**

  ```lm2
  audio\modem\quiet\quiet_decoder_disable_stats(input_d)
  ```

  **Реализация C:** [decoder.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-327)

  Источник: [quiet.h:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1124) · [Адаптер LMX: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333) · [quiet.h:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1131) · [Адаптер LMX: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_c980e43f2e54ca8b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:1131 (quiet: quiet_decoder_disable_stats)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1131) · [Адаптер LMX: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333)

- [`audio\modem\quiet_decoder_enable_stats`](../../docs/core_catalog/bindings/audio.lm2#L58366)

  Включить сбор статистики

  **Форма вызова [`quiet_decoder_enable_stats`](../../docs/core_catalog/bindings/audio.lm2#L58366):**

  ```lm2
  audio\modem\quiet\quiet_decoder_enable_stats(input_d)
  ```

  **Реализация C:** [decoder.c:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-310)

  Источник: [quiet.h:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1110) · [Адаптер LMX: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333) · [quiet.h:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1122) · [Адаптер LMX: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_6fab40cb7b8d23ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:1122 (quiet: quiet_decoder_enable_stats)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1122) · [Адаптер LMX: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333)

- [`audio\modem\quiet_decoder_flush`](../../docs/core_catalog/bindings/audio.lm2#L58375)

  Сбросить существующее состояние через декодер

  **Форма вызова [`quiet_decoder_flush`](../../docs/core_catalog/bindings/audio.lm2#L58375):**

  ```lm2
  audio\modem\quiet\quiet_decoder_flush(input_d)
  ```

  **Реализация C:** [decoder.c:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-615)

  Источник: [quiet.h:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1047) · [Адаптер LMX: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333) · [quiet.h:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1058) · [Адаптер LMX: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_cc7c34e4bb9b11a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:1058 (quiet: quiet_decoder_flush)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1058) · [Адаптер LMX: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333)

- [`audio\modem\quiet_decoder_frame_in_progress`](../../docs/core_catalog/bindings/audio.lm2#L58319)

  Проверьте, вероятно ли получен frame

  **Результат:** true, если frame, вероятно, получен

  **Форма вызова [`quiet_decoder_frame_in_progress`](../../docs/core_catalog/bindings/audio.lm2#L58319):**

  ```lm2
  audio\modem\quiet\quiet_decoder_frame_in_progress(input_d)
  ```

  <a id="worked-capi_e38f27c7853fe360"></a>
  **Пример на LMX · `quiet_decoder_frame_in_progress`**

  Сохраним ответ `quiet_decoder_frame_in_progress` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := audio\modem\quiet\quiet_decoder_frame_in_progress(d)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [decoder.c:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-601)

  Источник: [quiet.h:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1027) · [Адаптер LMX: audio.lm2:58307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58307) · [quiet.h:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1045) · [Адаптер LMX: audio.lm2:58307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58307)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_e38f27c7853fe360).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:1045 (quiet: quiet_decoder_frame_in_progress)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1045) · [Адаптер LMX: audio.lm2:58307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58307)

- [`audio\modem\quiet_decoder_profile_file`](../../docs/core_catalog/bindings/audio.lm2#L57483)

  Получить профиль декодера из файла

  **Результат:** pointer на инициализированный quiet_decoder_options или NULL, если декодирование не удалось. должен быть освобожден вызывающей стороной (с помощью free()).

  **Форма вызова [`quiet_decoder_profile_file`](../../docs/core_catalog/bindings/audio.lm2#L57483):**

  ```lm2
  audio\modem\quiet\quiet_decoder_profile_file(input_f input_profilename)
  ```

  **Реализация C:** [profile.c:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=ru#line-310)

  Источник: [quiet.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-557) · [Адаптер LMX: audio.lm2:57467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57467) · [quiet.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-578) · [Адаптер LMX: audio.lm2:57467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57467)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_116906d8215329f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:578 (quiet: quiet_decoder_profile_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-578) · [Адаптер LMX: audio.lm2:57467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57467)

- [`audio\modem\quiet_decoder_profile_filename`](../../docs/core_catalog/bindings/audio.lm2#L57301)

  Получить профиль декодера по имени файла

  **Результат:** pointer на инициализированный quiet_decoder_options или NULL, если декодирование не удалось. должен быть освобожден вызывающей стороной (с помощью free()).

  **Форма вызова [`quiet_decoder_profile_filename`](../../docs/core_catalog/bindings/audio.lm2#L57301):**

  ```lm2
  audio\modem\quiet\quiet_decoder_profile_filename(input_fname input_profilename)
  ```

  **Реализация C:** [profile.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=ru#line-324)

  Источник: [quiet.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-581) · [Адаптер LMX: audio.lm2:57289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57289) · [quiet.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-594) · [Адаптер LMX: audio.lm2:57289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57289)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_fce922f326d371fb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:594 (quiet: quiet_decoder_profile_filename)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-594) · [Адаптер LMX: audio.lm2:57289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57289)

- [`audio\modem\quiet_decoder_profile_str`](../../docs/core_catalog/bindings/audio.lm2#L57331)

  Получить профиль декодера из string

  **Результат:** pointer на инициализированный quiet_decoder_options или NULL, если декодирование не удалось. должен быть освобожден вызывающей стороной (с помощью free()).

  **Форма вызова [`quiet_decoder_profile_str`](../../docs/core_catalog/bindings/audio.lm2#L57331):**

  ```lm2
  audio\modem\quiet\quiet_decoder_profile_str(input_input input_profilename)
  ```

  **Реализация C:** [profile.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=ru#line-339)

  Источник: [quiet.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-597) · [Адаптер LMX: audio.lm2:57321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57321) · [quiet.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-608) · [Адаптер LMX: audio.lm2:57321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57321)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_cb9d5f4e8999fd09).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:608 (quiet: quiet_decoder_profile_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-608) · [Адаптер LMX: audio.lm2:57321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57321)

- [`audio\modem\quiet_decoder_recv`](../../docs/core_catalog/bindings/audio.lm2#L57782)

  Попробуйте получить один frame

  **Результат:** количество byte, записанных в buffer, 0 или EOF или -1, если нет доступных frame.

  **Форма вызова [`quiet_decoder_recv`](../../docs/core_catalog/bindings/audio.lm2#L57782):**

  ```lm2
  audio\modem\quiet\quiet_decoder_recv(input_d input_data input_len)
  ```

  **Реализация C:** [decoder.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-447)

  Источник: [quiet.h:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-939) · [Адаптер LMX: audio.lm2:57761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57761) · [quiet.h:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-974) · [Адаптер LMX: audio.lm2:57761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57761)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_25304eb5bd013e0e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:974 (quiet: quiet_decoder_recv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-974) · [Адаптер LMX: audio.lm2:57761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57761)

- [`audio\modem\quiet_decoder_recv_stats`](../../docs/core_catalog/bindings/audio.lm2#L58329)

  **Форма вызова [`quiet_decoder_recv_stats`](../../docs/core_catalog/bindings/audio.lm2#L58329):**

  ```lm2
  audio\modem\quiet\quiet_decoder_recv_stats(input_d)
  ```

  **Реализация C:** [decoder.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-366)

  Источник: [quiet.h:1108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1108) · [Адаптер LMX: audio.lm2:58323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58323)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_209876bbc360b3d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:1108 (quiet: quiet_decoder_recv_stats)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1108) · [Адаптер LMX: audio.lm2:58323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58323)

- [`audio\modem\quiet_decoder_set_blocking`](../../docs/core_catalog/bindings/audio.lm2#L57800)

  Установить режим блокировки quiet_decoder_recv

  **Форма вызова [`quiet_decoder_set_blocking`](../../docs/core_catalog/bindings/audio.lm2#L57800):**

  ```lm2
  audio\modem\quiet\quiet_decoder_set_blocking(input_d input_sec input_nano)
  ```

  **Реализация C:** [decoder.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-282)

  Источник: [quiet.h:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-976) · [Адаптер LMX: audio.lm2:57787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57787) · [quiet.h:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-994) · [Адаптер LMX: audio.lm2:57787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57787)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_a069770c8eb9942b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:994 (quiet: quiet_decoder_set_blocking)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-994) · [Адаптер LMX: audio.lm2:57787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57787)

- [`audio\modem\quiet_decoder_set_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L58383)

  Установить неблокирующий режим quiet_decoder_recv

  **Форма вызова [`quiet_decoder_set_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L58383):**

  ```lm2
  audio\modem\quiet\quiet_decoder_set_nonblocking(input_d)
  ```

  **Реализация C:** [decoder.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-288)

  Источник: [quiet.h:996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-996) · [Адаптер LMX: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333) · [quiet.h:1006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1006) · [Адаптер LMX: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_cc0dd1c4e0d9d505).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:1006 (quiet: quiet_decoder_set_nonblocking)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1006) · [Адаптер LMX: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333)

- [`audio\modem\quiet_decoder_set_stats_blocking`](../../docs/core_catalog/bindings/audio.lm2#L57809)

  **Форма вызова [`quiet_decoder_set_stats_blocking`](../../docs/core_catalog/bindings/audio.lm2#L57809):**

  ```lm2
  audio\modem\quiet\quiet_decoder_set_stats_blocking(input_d input_sec input_nano)
  ```

  **Реализация C:** [decoder.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-294)

  Источник: [quiet.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1133) · [Адаптер LMX: audio.lm2:57787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57787)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_0ba3cb5deca45c8a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:1133 (quiet: quiet_decoder_set_stats_blocking)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1133) · [Адаптер LMX: audio.lm2:57787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57787)

- [`audio\modem\quiet_decoder_set_stats_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L58389)

  **Форма вызова [`quiet_decoder_set_stats_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L58389):**

  ```lm2
  audio\modem\quiet\quiet_decoder_set_stats_nonblocking(input_d)
  ```

  **Реализация C:** [decoder.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=ru#line-302)

  Источник: [quiet.h:1135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1135) · [Адаптер LMX: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_c7b5de3b0577df43).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:1135 (quiet: quiet_decoder_set_stats_nonblocking)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-1135) · [Адаптер LMX: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58333)

- [`audio\modem\ring_advance_reader`](../../docs/core_catalog/bindings/audio.lm2#L57982)

  необходимо вызывать с удержанием lock

  **Форма вызова [`ring_advance_reader`](../../docs/core_catalog/bindings/audio.lm2#L57982):**

  ```lm2
  audio\modem\quiet\ring_advance_reader(input_r input_len)
  ```

  **Реализация C — варианты исходников:** [ring.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=ru#line-111) · [ring_atomic.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=ru#line-134) · [ring_blocking.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-354)

  Источник: [ring_blocking.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-353) · [ring_blocking.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=ru#line-51) · [Адаптер LMX: audio.lm2:57974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57974)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_6a1831984dcd9879).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:22 (quiet: ring_advance_reader)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-22) · [Адаптер LMX: audio.lm2:57974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57974)

- [`audio\modem\ring_read`](../../docs/core_catalog/bindings/audio.lm2#L57956)

  необходимо вызывать с удержанием lock

  **Форма вызова [`ring_read`](../../docs/core_catalog/bindings/audio.lm2#L57956):**

  ```lm2
  audio\modem\quiet\ring_read(input_r input_dst input_len)
  ```

  **Реализация C — варианты исходников:** [ring.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=ru#line-78) · [ring_atomic.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=ru#line-95) · [ring_blocking.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-293)

  Источник: [ring_blocking.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-292) · [ring_blocking.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=ru#line-45) · [Адаптер LMX: audio.lm2:57945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57945)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_5ad96b39223401c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:19 (quiet: ring_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-19) · [Адаптер LMX: audio.lm2:57945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57945)

- [`audio\modem\ring_reader_lock`](../../docs/core_catalog/bindings/audio.lm2#L58463)

  здесь только один mutex, но этот API позволяет нам имитировать атомное кольцо

  **Форма вызова [`ring_reader_lock`](../../docs/core_catalog/bindings/audio.lm2#L58463):**

  ```lm2
  audio\modem\quiet\ring_reader_lock(input_r)
  ```

  **Реализация C — варианты исходников:** [ring.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=ru#line-208) · [ring_atomic.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=ru#line-246) · [ring_blocking.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-363)

  Источник: [ring_blocking.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=ru#line-67) · [Адаптер LMX: audio.lm2:58443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443) · [ring.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-37) · [Адаптер LMX: audio.lm2:58443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_8ba6a8b3130faf4f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:37 (quiet: ring_reader_lock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-37) · [Адаптер LMX: audio.lm2:58443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443)

- [`audio\modem\ring_reader_unlock`](../../docs/core_catalog/bindings/audio.lm2#L58469)

  **Форма вызова [`ring_reader_unlock`](../../docs/core_catalog/bindings/audio.lm2#L58469):**

  ```lm2
  audio\modem\quiet\ring_reader_unlock(input_r)
  ```

  **Реализация C — варианты исходников:** [ring.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=ru#line-212) · [ring_atomic.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=ru#line-250) · [ring_blocking.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-367)

  Источник: [ring.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-38) · [Адаптер LMX: audio.lm2:58443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_e2d472afd3dc9949).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:38 (quiet: ring_reader_unlock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-38) · [Адаптер LMX: audio.lm2:58443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443)

- [`audio\modem\ring_set_reader_blocking`](../../docs/core_catalog/bindings/audio.lm2#L57998)

  необходимо вызывать с удержанием lock

  **Форма вызова [`ring_set_reader_blocking`](../../docs/core_catalog/bindings/audio.lm2#L57998):**

  ```lm2
  audio\modem\quiet\ring_set_reader_blocking(input_r input_sec input_nano)
  ```

  **Реализация C:** [ring_blocking.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-107)

  Источник: [ring_blocking.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-106) · [ring_blocking.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=ru#line-58) · [Адаптер LMX: audio.lm2:57987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57987)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_c834c70651edaae6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:29 (quiet: ring_set_reader_blocking)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-29) · [Адаптер LMX: audio.lm2:57987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57987)

- [`audio\modem\ring_set_reader_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L58476)

  необходимо вызывать с удержанием lock

  **Форма вызова [`ring_set_reader_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L58476):**

  ```lm2
  audio\modem\quiet\ring_set_reader_nonblocking(input_r)
  ```

  **Реализация C:** [ring_blocking.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-112)

  Источник: [ring_blocking.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-111) · [ring_blocking.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=ru#line-60) · [Адаптер LMX: audio.lm2:58443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_aed6be02968ea959).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:30 (quiet: ring_set_reader_nonblocking)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-30) · [Адаптер LMX: audio.lm2:58443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443)

<a id="purpose-framing"></a>
## Кадры, синхронизация и ошибки

**Аргументы:** `err` — Код ошибки для сохранения текущего состояния; getter без аргументов возвращает последнюю ошибку.

- [`audio\modem\quiet_get_last_error`](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_f56657d99d0acccc)

  Получить последнюю ошибку, установленную libquiet

  **Форма вызова `quiet_get_last_error`:** Объявление f() в C99 не задаёт требования к argument

  <details>
  <summary>Подробности из документации библиотеки</summary>

  quiet_get_last_error извлекает последний набор ошибок. Если libquiet был скомпилирован с pthread, то эта ошибка будет характерна для thread, в котором он вызывается.

  </details>

  **Реализация C:** [error.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Ferror.c&lang=ru#line-47)

  Источник: [quiet.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-32) · [Описание LMX: acoustic_quiet.lmx:104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_quiet.lmx&lang=ru#line-104) · [quiet.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-39) · [Описание LMX: acoustic_quiet.lmx:104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_quiet.lmx&lang=ru#line-104)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_f56657d99d0acccc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:39 (quiet: quiet_get_last_error)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-39) · [Описание LMX: acoustic_quiet.lmx:104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_quiet.lmx&lang=ru#line-104)

- [`audio\modem\quiet_set_last_error`](../../docs/core_catalog/bindings/audio.lm2#L58165)

  **Форма вызова [`quiet_set_last_error`](../../docs/core_catalog/bindings/audio.lm2#L58165):**

  ```lm2
  audio\modem\quiet\quiet_set_last_error(input_err)
  ```

  <a id="worked-capi_d204261396b003a6"></a>
  **Пример на LMX · `quiet_set_last_error`**

  Вызовем `quiet_set_last_error` только при изменении настроек.

  ```lm2
  if: settingsChanged
      audio\modem\quiet\quiet_set_last_error(err)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  **Реализация C:** [error.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Ferror.c&lang=ru#line-55)

  Источник: [error.h:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Ferror.h&lang=ru#line-7) · [Адаптер LMX: audio.lm2:58161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58161)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_d204261396b003a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Репозиторий: quiet](https://github.com/quiet/quiet)

<a id="purpose-configuration"></a>
## Контексты и параметры модема

| Аргументы | Назначение и использование |
| --- | --- |
| `r`, `p`, `adv` | Кольцевой буфер, доступный участок и число байтов для сдвига позиции. |
| `src`, `dst`, `length` | Исходный/целевой буферы и длина копирования в байтах. |
| `f`, `fname`, `input`, `numkeys`, `opt` | Источник профилей, число найденных ключей и настройки модема. |

- [`audio\modem\ofdm_subcarriers_create`](../../docs/core_catalog/bindings/audio.lm2#L58220)

  **Форма вызова [`ofdm_subcarriers_create`](../../docs/core_catalog/bindings/audio.lm2#L58220):**

  ```lm2
  audio\modem\quiet\ofdm_subcarriers_create(input_opt)
  ```

  **Реализация C:** [utility.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Futility.c&lang=ru#line-3)

  Источник: [common.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fcommon.h&lang=ru#line-38) · [Адаптер LMX: audio.lm2:58215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58215)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_f4085ccd11cfc023).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Репозиторий: quiet](https://github.com/quiet/quiet)

- [`audio\modem\quiet_profile_keys_file`](../../docs/core_catalog/bindings/audio.lm2#L57515)

  Получить список ключей профиля из файла

  **Результат:** array string с именами ключей или NULL, если анализ JSON не удался.
  должен быть освобожден вызывающей стороной (с помощью free()). длина этого array будет записана в numkeys.

  **Форма вызова [`quiet_profile_keys_file`](../../docs/core_catalog/bindings/audio.lm2#L57515):**

  ```lm2
  audio\modem\quiet\quiet_profile_keys_file(input_f input_numkeys)
  ```

  **Реализация C:** [profile.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=ru#line-374)

  Источник: [quiet.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-655) · [Адаптер LMX: audio.lm2:57503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57503) · [quiet.h:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-668) · [Адаптер LMX: audio.lm2:57503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57503)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_46a44a880fe38e18).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:668 (quiet: quiet_profile_keys_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-668) · [Адаптер LMX: audio.lm2:57503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57503)

- [`audio\modem\quiet_profile_keys_filename`](../../docs/core_catalog/bindings/audio.lm2#L57446)

  Получить список ключей профиля из имени файла

  **Результат:** array string с именами ключей или NULL, если анализ JSON не удался.
  должен быть освобожден вызывающей стороной (с помощью free()). длина этого array будет записана в numkeys.

  **Форма вызова [`quiet_profile_keys_filename`](../../docs/core_catalog/bindings/audio.lm2#L57446):**

  ```lm2
  audio\modem\quiet\quiet_profile_keys_filename(input_fname input_numkeys)
  ```

  <a id="worked-capi_8a4f9dcad6189c63"></a>
  **Пример на LMX · `quiet_profile_keys_filename`**

  Сохраним адрес, возвращённый `quiet_profile_keys_filename`, и проверим его перед обращением к данным.

  ```lm2
  @@char: address := audio\modem\quiet\quiet_profile_keys_filename(fname numkeys)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [profile.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=ru#line-388)

  Источник: [quiet.h:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-670) · [Адаптер LMX: audio.lm2:57434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57434) · [quiet.h:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-684) · [Адаптер LMX: audio.lm2:57434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57434)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_8a4f9dcad6189c63).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:684 (quiet: quiet_profile_keys_filename)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-684) · [Адаптер LMX: audio.lm2:57434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57434)

- [`audio\modem\quiet_profile_keys_str`](../../docs/core_catalog/bindings/audio.lm2#L57462)

  Получить список ключей профиля из string

  **Результат:** array string с именами ключей или NULL, если анализ JSON не удался.
  должен быть освобожден вызывающей стороной (с помощью free()). длина этого array будет записана в numkeys.

  **Форма вызова [`quiet_profile_keys_str`](../../docs/core_catalog/bindings/audio.lm2#L57462):**

  ```lm2
  audio\modem\quiet\quiet_profile_keys_str(input_input input_numkeys)
  ```

  **Реализация C:** [profile.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=ru#line-402)

  Источник: [quiet.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-686) · [Адаптер LMX: audio.lm2:57450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57450) · [quiet.h:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-699) · [Адаптер LMX: audio.lm2:57450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57450)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_69f4f83cb92fc607).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: quiet.h:699 (quiet: quiet_profile_keys_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=ru#line-699) · [Адаптер LMX: audio.lm2:57450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57450)

- [`audio\modem\ring_calculate_advance`](../../docs/core_catalog/bindings/audio.lm2#L57643)

  **Форма вызова [`ring_calculate_advance`](../../docs/core_catalog/bindings/audio.lm2#L57643):**

  ```lm2
  audio\modem\quiet\ring_calculate_advance(input_r input_p input_adv)
  ```

  **Реализация C — варианты исходников:** [ring.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=ru#line-32) · [ring_atomic.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=ru#line-35) · [ring_blocking.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-101)

  Источник: [ring.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-17) · [Адаптер LMX: audio.lm2:57633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57633)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_3fc302e92b57ec10).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:17 (quiet: ring_calculate_advance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-17) · [Адаптер LMX: audio.lm2:57633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57633)

- [`audio\modem\ring_calculate_distance`](../../docs/core_catalog/bindings/audio.lm2#L57628)

  **Форма вызова [`ring_calculate_distance`](../../docs/core_catalog/bindings/audio.lm2#L57628):**

  ```lm2
  audio\modem\quiet\ring_calculate_distance(input_r input_src input_dst)
  ```

  **Реализация C — варианты исходников:** [ring.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=ru#line-27) · [ring_atomic.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=ru#line-30) · [ring_blocking.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-96)

  Источник: [ring.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-16) · [Адаптер LMX: audio.lm2:57619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57619)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_d19f3a99be573f06).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:16 (quiet: ring_calculate_distance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-16) · [Адаптер LMX: audio.lm2:57619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57619)

- [`audio\modem\ring_close`](../../docs/core_catalog/bindings/audio.lm2#L58449)

  необходимо вызывать с удержанием lock

  **Форма вызова [`ring_close`](../../docs/core_catalog/bindings/audio.lm2#L58449):**

  ```lm2
  audio\modem\quiet\ring_close(input_r)
  ```

  **Реализация C — варианты исходников:** [ring.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=ru#line-103) · [ring.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=ru#line-107) · [ring_atomic.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=ru#line-126) · [ring_blocking.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-347)

  Источник: [ring_blocking.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-346) · [ring_blocking.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=ru#line-47) · [Адаптер LMX: audio.lm2:58443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_82672a658ef653fe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:20 (quiet: ring_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-20) · [Адаптер LMX: audio.lm2:58443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443)

- [`audio\modem\ring_create`](../../docs/core_catalog/bindings/audio.lm2#L58532)

  **Форма вызова [`ring_create`](../../docs/core_catalog/bindings/audio.lm2#L58532):**

  ```lm2
  audio\modem\quiet\ring_create(input_length)
  ```

  **Реализация C — варианты исходников:** [ring.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=ru#line-3) · [ring_atomic.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=ru#line-3) · [ring_blocking.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-68)

  Источник: [ring.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-14) · [Адаптер LMX: audio.lm2:58527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58527)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_4b09f9d6e2f37df2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:14 (quiet: ring_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-14) · [Адаптер LMX: audio.lm2:58527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58527)

- [`audio\modem\ring_destroy`](../../docs/core_catalog/bindings/audio.lm2#L58456)

  pointer равны -- можно писать все, но не читать write == читать - 1 -- можно читать все, но не писать ничего

  **Форма вызова [`ring_destroy`](../../docs/core_catalog/bindings/audio.lm2#L58456):**

  ```lm2
  audio\modem\quiet\ring_destroy(input_r)
  ```

  **Реализация C — варианты исходников:** [ring.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=ru#line-22) · [ring_atomic.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=ru#line-23) · [ring_blocking.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-88)

  Источник: [ring.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=ru#line-19) · [ring.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-15) · [Адаптер LMX: audio.lm2:58443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_7b4316fe0baabaf9).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:15 (quiet: ring_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-15) · [Адаптер LMX: audio.lm2:58443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58443)

- [`audio\modem\ring_is_closed`](../../docs/core_catalog/bindings/audio.lm2#L58429)

  необходимо вызывать с удержанием lock

  **Форма вызова [`ring_is_closed`](../../docs/core_catalog/bindings/audio.lm2#L58429):**

  ```lm2
  audio\modem\quiet\ring_is_closed(input_r)
  ```

  **Реализация C — варианты исходников:** [ring_atomic.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=ru#line-130) · [ring_blocking.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-359)

  Источник: [ring_blocking.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=ru#line-358) · [ring_blocking.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=ru#line-49) · [Адаптер LMX: audio.lm2:58422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58422)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_3cd48b2be2d8226b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Модем](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%B4%D0%B5%D0%BC) · [Исходник C: ring.h:21 (quiet: ring_is_closed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=ru#line-21) · [Адаптер LMX: audio.lm2:58422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-58422)

[Все группы операторов](../operators.ru.md)
