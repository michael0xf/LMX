# Передача данных через звук

Передача данных через звук — библиотека Quiet.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\modem`.

Звуковой модем передаёт байтовые кадры как аудио. Профиль задаёт параметры модуляции и кодирования; encoder получает байты и выдаёт отсчёты, decoder получает отсчёты и выдаёт восстановленные кадры. Оба объекта сохраняют состояние между блоками.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Quiet | [Справка](../../docs/core_catalog/bindings/acoustic_quiet.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L50257) | Кодирование кадров данных в звуковые отсчёты и обратное декодирование по настраиваемым профилям модема. |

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

- [`audio\modem\constrained_write`](../../docs/core_catalog/bindings/audio.lm2#L50984)

  **Форма вызова [`constrained_write`](../../docs/core_catalog/bindings/audio.lm2#L50984):**

  ```lm2
  audio\modem\quiet\constrained_write(input_src input_src_len input_dst input_dest_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [common.h:39](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/common.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_9a2d321a9ed965e3).

- [`audio\modem\demodulator_create`](../../docs/core_catalog/bindings/audio.lm2#L50340)

  **Форма вызова [`demodulator_create`](../../docs/core_catalog/bindings/audio.lm2#L50340):**

  ```lm2
  audio\modem\quiet\demodulator_create(input_opt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [demodulator.h:5](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/demodulator.h#L5)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_fd889c1c40dec4e1).

- [`audio\modem\demodulator_destroy`](../../docs/core_catalog/bindings/audio.lm2#L51003)

  **Форма вызова [`demodulator_destroy`](../../docs/core_catalog/bindings/audio.lm2#L51003):**

  ```lm2
  audio\modem\quiet\demodulator_destroy(input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [demodulator.h:9](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/demodulator.h#L9)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_3c31c1e8402d1976).

- [`audio\modem\demodulator_flush`](../../docs/core_catalog/bindings/audio.lm2#L50631)

  **Форма вызова [`demodulator_flush`](../../docs/core_catalog/bindings/audio.lm2#L50631):**

  ```lm2
  audio\modem\quiet\demodulator_flush(input_d input_symbols)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [demodulator.h:8](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/demodulator.h#L8)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_3c19bf963eba24b6).

- [`audio\modem\demodulator_flush_symbol_len`](../../docs/core_catalog/bindings/audio.lm2#L50330)

  **Форма вызова [`demodulator_flush_symbol_len`](../../docs/core_catalog/bindings/audio.lm2#L50330):**

  ```lm2
  audio\modem\quiet\demodulator_flush_symbol_len(input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [demodulator.h:10](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/demodulator.h#L10)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_dacde40c894fc75f).

- [`audio\modem\demodulator_recv`](../../docs/core_catalog/bindings/audio.lm2#L50647)

  **Форма вызова [`demodulator_recv`](../../docs/core_catalog/bindings/audio.lm2#L50647):**

  ```lm2
  audio\modem\quiet\demodulator_recv(input_d input_samples input_sample_len input_symbols)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [demodulator.h:6](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/demodulator.h#L6)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_9eef1bfd920a1ec3).

- [`audio\modem\encoder_fillsymbols`](../../docs/core_catalog/bindings/audio.lm2#L50659)

  **Форма вызова [`encoder_fillsymbols`](../../docs/core_catalog/bindings/audio.lm2#L50659):**

  ```lm2
  audio\modem\quiet\encoder_fillsymbols(input_e input_requested_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [encoder.h:56](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/encoder.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_315b95c4a19a7db9).

- [`audio\modem\encoder_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L51013)

  **Форма вызова [`encoder_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L51013):**

  ```lm2
  audio\modem\quiet\encoder_is_assembled(input_e)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [encoder.h:55](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/encoder.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_c67cceae77bb1d7a).

- [`audio\modem\encoder_modem_create`](../../docs/core_catalog/bindings/audio.lm2#L50455)

  **Форма вызова [`encoder_modem_create`](../../docs/core_catalog/bindings/audio.lm2#L50455):**

  ```lm2
  audio\modem\quiet\encoder_modem_create(input_opt input_e)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [encoder.h:54](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/encoder.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_4e27ed8befbe9208).

- [`audio\modem\encoder_ofdm_create`](../../docs/core_catalog/bindings/audio.lm2#L50461)

  **Форма вызова [`encoder_ofdm_create`](../../docs/core_catalog/bindings/audio.lm2#L50461):**

  ```lm2
  audio\modem\quiet\encoder_ofdm_create(input_opt input_e)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [encoder.h:53](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/encoder.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_d1ba5239c587908a).

- [`audio\modem\modulator_create`](../../docs/core_catalog/bindings/audio.lm2#L50350)

  **Форма вызова [`modulator_create`](../../docs/core_catalog/bindings/audio.lm2#L50350):**

  ```lm2
  audio\modem\quiet\modulator_create(input_opt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [modulator.h:3](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L3)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_7048fe1bb98890e1).

- [`audio\modem\modulator_destroy`](../../docs/core_catalog/bindings/audio.lm2#L51031)

  **Форма вызова [`modulator_destroy`](../../docs/core_catalog/bindings/audio.lm2#L51031):**

  ```lm2
  audio\modem\quiet\modulator_destroy(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [modulator.h:14](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_1ff71332100634c9).

- [`audio\modem\modulator_emit`](../../docs/core_catalog/bindings/audio.lm2#L50677)

  modulator_emit предполагает, что выборки достаточно велики для хранения. symbol_len * samples_per_symbol samples возвращает количество выборок, записанных в *samples.

  **Форма вызова [`modulator_emit`](../../docs/core_catalog/bindings/audio.lm2#L50677):**

  ```lm2
  audio\modem\quiet\modulator_emit(input_m input_symbols input_symbol_len input_samples)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [modulator.c:47](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/modulator.c#L47) · [modulator.h:6](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L6)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_45da342ff200580f).

- [`audio\modem\modulator_flush`](../../docs/core_catalog/bindings/audio.lm2#L50689)

  **Форма вызова [`modulator_flush`](../../docs/core_catalog/bindings/audio.lm2#L50689):**

  ```lm2
  audio\modem\quiet\modulator_flush(input_m input_samples)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [modulator.h:12](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_18ca618c9d3453c1).

- [`audio\modem\modulator_flush_sample_len`](../../docs/core_catalog/bindings/audio.lm2#L51023)

  **Форма вызова [`modulator_flush_sample_len`](../../docs/core_catalog/bindings/audio.lm2#L51023):**

  ```lm2
  audio\modem\quiet\modulator_flush_sample_len(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [modulator.h:11](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L11)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_9c69919fed5f4ddd).

- [`audio\modem\modulator_reset`](../../docs/core_catalog/bindings/audio.lm2#L51036)

  **Форма вызова [`modulator_reset`](../../docs/core_catalog/bindings/audio.lm2#L51036):**

  ```lm2
  audio\modem\quiet\modulator_reset(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [modulator.h:13](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_0785965b2c132645).

- [`audio\modem\modulator_sample_len`](../../docs/core_catalog/bindings/audio.lm2#L50484)

  **Форма вызова [`modulator_sample_len`](../../docs/core_catalog/bindings/audio.lm2#L50484):**

  ```lm2
  audio\modem\quiet\modulator_sample_len(input_m input_symbol_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [modulator.h:4](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L4)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_c31771ff710cb99b).

- [`audio\modem\modulator_symbol_len`](../../docs/core_catalog/bindings/audio.lm2#L50473)

  **Форма вызова [`modulator_symbol_len`](../../docs/core_catalog/bindings/audio.lm2#L50473):**

  ```lm2
  audio\modem\quiet\modulator_symbol_len(input_m input_sample_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [modulator.h:5](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L5)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_22afed423bac5b92).

- [`audio\modem\quiet_encoder_clamp_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L50885)

  Зафиксируйте длину рамы до максимально возможной длины образца.

  **Результат:** новая длина frame

  **Форма вызова [`quiet_encoder_clamp_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L50885):**

  ```lm2
  audio\modem\quiet\quiet_encoder_clamp_frame_len(input_e input_sample_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quiet.h:822](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L822) · [quiet.h:842](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L842)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_bf1513a5b19bd7f6).

- [`audio\modem\quiet_encoder_close`](../../docs/core_catalog/bindings/audio.lm2#L51133)

  Закрыть кодер

  **Форма вызова [`quiet_encoder_close`](../../docs/core_catalog/bindings/audio.lm2#L51133):**

  ```lm2
  audio\modem\quiet\quiet_encoder_close(input_e)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quiet.h:895](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L895) · [quiet.h:905](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L905)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_04c6aa9866c0aebf).

- [`audio\modem\quiet_encoder_create`](../../docs/core_catalog/bindings/audio.lm2#L50516)

  Создать кодировщик

  **Результат:** pointer на новый object кодировщика или NULL, если создание не удалось

  **Форма вызова [`quiet_encoder_create`](../../docs/core_catalog/bindings/audio.lm2#L50516):**

  ```lm2
  audio\modem\quiet\quiet_encoder_create(input_opt input_sample_rate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quiet.h:708](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L708) · [quiet.h:720](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L720)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_0cf4aaedea334428).

- [`audio\modem\quiet_encoder_destroy`](../../docs/core_catalog/bindings/audio.lm2#L51141)

  Уничтожить кодировщик

  **Форма вызова [`quiet_encoder_destroy`](../../docs/core_catalog/bindings/audio.lm2#L51141):**

  ```lm2
  audio\modem\quiet\quiet_encoder_destroy(input_e)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quiet.h:907](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L907) · [quiet.h:915](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L915)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_fd0caecb7e4273ca).

- [`audio\modem\quiet_encoder_emit`](../../docs/core_catalog/bindings/audio.lm2#L50853)

  Выдача образцов foo bar baz qux quuux

  **Результат:** количество выборок, записанных в samplebuf, которое никогда не должно превышать samplebuf_len. Если возвращенное количество записанных выборок меньше samplebuf_len, то кодер завершил кодирование payload (его queue передачи пуста и все состояние очищено). Пользователь должен 0 заполнить оставшуюся длину, если блок должен быть передан.

  Если quiet_encoder_emit возвращает отрицательную длину, будет установлена ​​тихая ошибка. Чаще всего это происходит, когда queue передачи пуста и нет frame, готовых к отправке, но queue все еще открыта. Если и только если queue *закрыта* и полностью прочитана, quiet_encoder_emit вернет 0 для сигнала EOF.

  **Форма вызова [`quiet_encoder_emit`](../../docs/core_catalog/bindings/audio.lm2#L50853):**

  ```lm2
  audio\modem\quiet\quiet_encoder_emit(input_e input_samplebuf input_samplebuf_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quiet.h:853](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L853) · [quiet.h:893](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L893)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_9cccdb2085f8c4f3).

- [`audio\modem\quiet_encoder_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L50385)

  Получить длину frame кодера

  **Результат:** максимальная длина frame кодера, например наибольшая длина, которую можно передать в quiet_encoder_send

  **Форма вызова [`quiet_encoder_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L50385):**

  ```lm2
  audio\modem\quiet\quiet_encoder_get_frame_len(input_e)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quiet.h:844](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L844) · [quiet.h:851](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L851)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_c3ffab0581b752ae).

- [`audio\modem\quiet_encoder_profile_file`](../../docs/core_catalog/bindings/audio.lm2#L50602)

  Получить профиль кодировщика из файла

  **Результат:** pointer на инициализированный quiet_encoder_options или NULL, если декодирование не удалось. должен быть освобожден вызывающей стороной (с помощью free()).

  **Форма вызова [`quiet_encoder_profile_file`](../../docs/core_catalog/bindings/audio.lm2#L50602):**

  ```lm2
  audio\modem\quiet\quiet_encoder_profile_file(input_f input_profilename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quiet.h:611](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L611) · [quiet.h:622](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L622)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_96c829dc57bc8c24).

- [`audio\modem\quiet_encoder_profile_filename`](../../docs/core_catalog/bindings/audio.lm2#L50290)

  Получить профиль кодировщика по имени файла

  **Результат:** pointer на инициализированный quiet_encoder_options или NULL, если декодирование не удалось. должен быть освобожден вызывающей стороной (с помощью free()).

  **Форма вызова [`quiet_encoder_profile_filename`](../../docs/core_catalog/bindings/audio.lm2#L50290):**

  ```lm2
  audio\modem\quiet\quiet_encoder_profile_filename(input_fname input_profilename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quiet.h:625](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L625) · [quiet.h:638](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L638)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_7b5d017764978fc6).

- [`audio\modem\quiet_encoder_profile_str`](../../docs/core_catalog/bindings/audio.lm2#L50320)

  Получить профиль кодировщика из string

  **Результат:** pointer на инициализированный quiet_encoder_options или NULL, если декодирование не удалось. должен быть освобожден вызывающей стороной (с помощью free()).

  **Форма вызова [`quiet_encoder_profile_str`](../../docs/core_catalog/bindings/audio.lm2#L50320):**

  ```lm2
  audio\modem\quiet\quiet_encoder_profile_str(input_input input_profilename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quiet.h:641](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L641) · [quiet.h:652](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L652)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_024e421095b591bb).

- [`audio\modem\quiet_encoder_sample_len`](../../docs/core_catalog/bindings/audio.lm2#L50865)

  **Форма вызова [`quiet_encoder_sample_len`](../../docs/core_catalog/bindings/audio.lm2#L50865):**

  ```lm2
  audio\modem\quiet\quiet_encoder_sample_len(input_e input_data_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [encoder.h:57](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/encoder.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_0e21f3df7db26238).

- [`audio\modem\quiet_encoder_send`](../../docs/core_catalog/bindings/audio.lm2#L50804)

  Отправить один frame

  **Результат:** количество byte, скопированных из buffer, 0, если queue закрыта, или -1, если отправка не удалась

  **Форма вызова [`quiet_encoder_send`](../../docs/core_catalog/bindings/audio.lm2#L50804):**

  ```lm2
  audio\modem\quiet\quiet_encoder_send(input_e input_buf input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quiet.h:722](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L722) · [quiet.h:754](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L754)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_f89c64e4ade5c11f).

- [`audio\modem\quiet_encoder_set_blocking`](../../docs/core_catalog/bindings/audio.lm2#L50822)

  Установить режим блокировки quiet_encoder_send

  **Форма вызова [`quiet_encoder_set_blocking`](../../docs/core_catalog/bindings/audio.lm2#L50822):**

  ```lm2
  audio\modem\quiet\quiet_encoder_set_blocking(input_e input_sec input_nano)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quiet.h:756](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L756) · [quiet.h:774](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L774)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_d0957d499448584d).

- [`audio\modem\quiet_encoder_set_emit_blocking`](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_92bd1a36c7925ba7)

  Установить режим блокировки quiet_encoder_emit

  **Форма вызова `quiet_encoder_set_emit_blocking`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [quiet.h:788](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L788) · [quiet.h:809](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L809)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_92bd1a36c7925ba7).

- [`audio\modem\quiet_encoder_set_emit_nonblocking`](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_f012e4e3e11e5ee1)

  Установить неблокирующий режим quiet_encoder_emit

  **Форма вызова `quiet_encoder_set_emit_nonblocking`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [quiet.h:811](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L811) · [quiet.h:820](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L820)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_f012e4e3e11e5ee1).

- [`audio\modem\quiet_encoder_set_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L51149)

  Установить неблокирующий режим quiet_encoder_send

  **Форма вызова [`quiet_encoder_set_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L51149):**

  ```lm2
  audio\modem\quiet\quiet_encoder_set_nonblocking(input_e)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quiet.h:776](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L776) · [quiet.h:786](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L786)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_8810d6f56293753f).

- [`audio\modem\ring_set_writer_blocking`](../../docs/core_catalog/bindings/audio.lm2#L50929)

  необходимо вызывать с удержанием lock

  **Форма вызова [`ring_set_writer_blocking`](../../docs/core_catalog/bindings/audio.lm2#L50929):**

  ```lm2
  audio\modem\quiet\ring_set_writer_blocking(input_r input_sec input_nano)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ring_blocking.c:116](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L116) · [ring_blocking.h:62](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_bbfd7803707643d4).

- [`audio\modem\ring_set_writer_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L51207)

  необходимо вызывать с удержанием lock

  **Форма вызова [`ring_set_writer_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L51207):**

  ```lm2
  audio\modem\quiet\ring_set_writer_nonblocking(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ring_blocking.c:121](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L121) · [ring_blocking.h:64](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_9723e856999ee46c).

- [`audio\modem\ring_write`](../../docs/core_catalog/bindings/audio.lm2#L50900)

  необходимо вызывать с удержанием lock

  **Форма вызова [`ring_write`](../../docs/core_catalog/bindings/audio.lm2#L50900):**

  ```lm2
  audio\modem\quiet\ring_write(input_r input_buf input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ring_blocking.c:126](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L126) · [ring_blocking.h:43](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_ce916305adad7817).

- [`audio\modem\ring_write_partial`](../../docs/core_catalog/bindings/audio.lm2#L50907)

  **Форма вызова [`ring_write_partial`](../../docs/core_catalog/bindings/audio.lm2#L50907):**

  ```lm2
  audio\modem\quiet\ring_write_partial(input_r input_buf input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ring.h:25](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_4d3da08581ea7e5a).

- [`audio\modem\ring_write_partial_commit`](../../docs/core_catalog/bindings/audio.lm2#L51169)

  **Форма вызова [`ring_write_partial_commit`](../../docs/core_catalog/bindings/audio.lm2#L51169):**

  ```lm2
  audio\modem\quiet\ring_write_partial_commit(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ring.h:26](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_399beb87027a9a63).

- [`audio\modem\ring_write_partial_init`](../../docs/core_catalog/bindings/audio.lm2#L50957)

  необходимо вызывать с удержанием lock

  **Форма вызова [`ring_write_partial_init`](../../docs/core_catalog/bindings/audio.lm2#L50957):**

  ```lm2
  audio\modem\quiet\ring_write_partial_init(input_r input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ring_blocking.c:192](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L192) · [ring.h:24](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_3389c9d9dc929d62).

- [`audio\modem\ring_writer_lock`](../../docs/core_catalog/bindings/audio.lm2#L51215)

  function lock ring_atomic поддерживает одно устройство чтения и одно устройство записи одновременно без какой-либо lock. Если одновременно будет работать более 1 устройств записи, то каждый модуль записи должен использовать ring_writer_lock/ring_writer_unlock . Если будет одновременное число устройств чтения более 1, то каждое устройство чтения должно использовать ring_reader_lock/ring_reader_unlock.

  **Форма вызова [`ring_writer_lock`](../../docs/core_catalog/bindings/audio.lm2#L51215):**

  ```lm2
  audio\modem\quiet\ring_writer_lock(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ring_atomic.h:46](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_atomic.h#L46) · [ring.h:35](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_ac1e1fa6bd4b09d2).

- [`audio\modem\ring_writer_unlock`](../../docs/core_catalog/bindings/audio.lm2#L51220)

  **Форма вызова [`ring_writer_unlock`](../../docs/core_catalog/bindings/audio.lm2#L51220):**

  ```lm2
  audio\modem\quiet\ring_writer_unlock(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ring.h:36](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_24c942741dff2696).

<a id="example-capi_c3ffab0581b752ae"></a>
### Шаблон вызова: `audio\modem\quiet_encoder_get_frame_len`

Чтение настроенной длины полезных данных подготовленного кодера.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.lmx_acoustic_quiet_readonly_quiet_encoder_faa4b1bb8a: e
        return: size_t
        run:
            return: audio\modem\quiet_encoder_get_frame_len(e)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `e` | A live quiet_encoder created from a valid profile with frame_len set to 64; no clamp operation has run. |

Условия этого примера:

- Prepare and own a valid encoder with frame_len = 64; use no audio device or PortAudio stream. Keep it alive until the query returns.

Проверка ожидает нативный результат: `64`.

[Пример LMX](../../docs/core_catalog/bindings/acoustic_quiet.help.lm2#L46) · [Проверка LMX](../../docs/core_catalog/bindings/acoustic_quiet.help.lm2#L59)

Статус исполнения проверок: `NOT_RUN`.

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

- [`audio\modem\decoder_max_len`](../../docs/core_catalog/bindings/audio.lm2#L50994)

  **Форма вызова [`decoder_max_len`](../../docs/core_catalog/bindings/audio.lm2#L50994):**

  ```lm2
  audio\modem\quiet\decoder_max_len(input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decoder.h:62](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/decoder.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_ad517e877569b058).

- [`audio\modem\decoder_modem_create`](../../docs/core_catalog/bindings/audio.lm2#L50438)

  **Форма вызова [`decoder_modem_create`](../../docs/core_catalog/bindings/audio.lm2#L50438):**

  ```lm2
  audio\modem\quiet\decoder_modem_create(input_opt input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decoder.h:61](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/decoder.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_52fa8c626a83b4a8).

- [`audio\modem\decoder_ofdm_create`](../../docs/core_catalog/bindings/audio.lm2#L50444)

  **Форма вызова [`decoder_ofdm_create`](../../docs/core_catalog/bindings/audio.lm2#L50444):**

  ```lm2
  audio\modem\quiet\decoder_ofdm_create(input_opt input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decoder.h:60](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/decoder.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_b20186b8f100856a).

- [`audio\modem\decoder_on_decode`](../../docs/core_catalog/bindings/audio.lm2#L50566)

  **Форма вызова [`decoder_on_decode`](../../docs/core_catalog/bindings/audio.lm2#L50566):**

  ```lm2
  audio\modem\quiet\decoder_on_decode(input_header input_header_valid input_payload input_payload_len input_payload_valid input_stats input_dvoid)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decoder.h:57](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/decoder.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_8389ebb082ab214c).

- [`audio\modem\quiet_decoder_checksum_fails`](../../docs/core_catalog/bindings/audio.lm2#L50373)

  Возвращает количество неудачных frame

  **Результат:** Общее количество полученных frame с неверными контрольными суммами

  **Форма вызова [`quiet_decoder_checksum_fails`](../../docs/core_catalog/bindings/audio.lm2#L50373):**

  ```lm2
  audio\modem\quiet\quiet_decoder_checksum_fails(input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quiet.h:1074](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1074) · [quiet.h:1083](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1083)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_bdecd1db82e8fb92).

- [`audio\modem\quiet_decoder_close`](../../docs/core_catalog/bindings/audio.lm2#L51075)

  Закрыть декодер

  **Форма вызова [`quiet_decoder_close`](../../docs/core_catalog/bindings/audio.lm2#L51075):**

  ```lm2
  audio\modem\quiet\quiet_decoder_close(input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quiet.h:1060](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1060) · [quiet.h:1072](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1072)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_fe5577b0148ecc62).

- [`audio\modem\quiet_decoder_consume`](../../docs/core_catalog/bindings/audio.lm2#L50709)

  Подача полученных образцов звука в декодер

  **Результат:** количество использованных выборок или 0, если декодер закрыт

  **Форма вызова [`quiet_decoder_consume`](../../docs/core_catalog/bindings/audio.lm2#L50709):**

  ```lm2
  audio\modem\quiet\quiet_decoder_consume(input_d input_samplebuf input_sample_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quiet.h:1008](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1008) · [quiet.h:1025](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1025)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_c6f5cf553f50c19e).

- [`audio\modem\quiet_decoder_consume_stats`](../../docs/core_catalog/bindings/audio.lm2#L50779)

  Получить статистику с последнего звонка на номер quiet_decoder_consume.

  **Результат:** quiet_decoder_frame_stats, который представляет собой array структур, содержащих информацию о статистике, длиной num_frames.

  **Форма вызова [`quiet_decoder_consume_stats`](../../docs/core_catalog/bindings/audio.lm2#L50779):**

  ```lm2
  audio\modem\quiet\quiet_decoder_consume_stats(input_d input_num_frames)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quiet.h:1085](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1085) · [quiet.h:1106](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1106)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_db2a165a7edcd4a0).

- [`audio\modem\quiet_decoder_create`](../../docs/core_catalog/bindings/audio.lm2#L50500)

  Создать декодер

  **Результат:** pointer на новый object декодера или NULL, если создание не удалось.

  **Форма вызова [`quiet_decoder_create`](../../docs/core_catalog/bindings/audio.lm2#L50500):**

  ```lm2
  audio\modem\quiet\quiet_decoder_create(input_opt input_sample_rate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quiet.h:924](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L924) · [quiet.h:937](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L937)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_ba4d7f20467a9a84).

- [`audio\modem\quiet_decoder_destroy`](../../docs/core_catalog/bindings/audio.lm2#L51083)

  Уничтожить декодер

  **Форма вызова [`quiet_decoder_destroy`](../../docs/core_catalog/bindings/audio.lm2#L51083):**

  ```lm2
  audio\modem\quiet\quiet_decoder_destroy(input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quiet.h:1137](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1137) · [quiet.h:1145](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1145)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_f1c752e91ae89f36).

- [`audio\modem\quiet_decoder_disable_stats`](../../docs/core_catalog/bindings/audio.lm2#L51090)

  Отключить сбор статистики

  **Форма вызова [`quiet_decoder_disable_stats`](../../docs/core_catalog/bindings/audio.lm2#L51090):**

  ```lm2
  audio\modem\quiet\quiet_decoder_disable_stats(input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quiet.h:1124](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1124) · [quiet.h:1131](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1131)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_c980e43f2e54ca8b).

- [`audio\modem\quiet_decoder_enable_stats`](../../docs/core_catalog/bindings/audio.lm2#L51099)

  Включить сбор статистики

  **Форма вызова [`quiet_decoder_enable_stats`](../../docs/core_catalog/bindings/audio.lm2#L51099):**

  ```lm2
  audio\modem\quiet\quiet_decoder_enable_stats(input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quiet.h:1110](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1110) · [quiet.h:1122](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1122)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_6fab40cb7b8d23ca).

- [`audio\modem\quiet_decoder_flush`](../../docs/core_catalog/bindings/audio.lm2#L51108)

  Сбросить существующее состояние через декодер

  **Форма вызова [`quiet_decoder_flush`](../../docs/core_catalog/bindings/audio.lm2#L51108):**

  ```lm2
  audio\modem\quiet\quiet_decoder_flush(input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quiet.h:1047](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1047) · [quiet.h:1058](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1058)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_cc7c34e4bb9b11a3).

- [`audio\modem\quiet_decoder_frame_in_progress`](../../docs/core_catalog/bindings/audio.lm2#L51053)

  Проверьте, вероятно ли получен frame

  **Результат:** true, если frame, вероятно, получен

  **Форма вызова [`quiet_decoder_frame_in_progress`](../../docs/core_catalog/bindings/audio.lm2#L51053):**

  ```lm2
  audio\modem\quiet\quiet_decoder_frame_in_progress(input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quiet.h:1027](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1027) · [quiet.h:1045](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1045)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_e38f27c7853fe360).

- [`audio\modem\quiet_decoder_profile_file`](../../docs/core_catalog/bindings/audio.lm2#L50587)

  Получить профиль декодера из файла

  **Результат:** pointer на инициализированный quiet_decoder_options или NULL, если декодирование не удалось. должен быть освобожден вызывающей стороной (с помощью free()).

  **Форма вызова [`quiet_decoder_profile_file`](../../docs/core_catalog/bindings/audio.lm2#L50587):**

  ```lm2
  audio\modem\quiet\quiet_decoder_profile_file(input_f input_profilename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quiet.h:557](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L557) · [quiet.h:578](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L578)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_116906d8215329f8).

- [`audio\modem\quiet_decoder_profile_filename`](../../docs/core_catalog/bindings/audio.lm2#L50273)

  Получить профиль декодера по имени файла

  **Результат:** pointer на инициализированный quiet_decoder_options или NULL, если декодирование не удалось. должен быть освобожден вызывающей стороной (с помощью free()).

  **Форма вызова [`quiet_decoder_profile_filename`](../../docs/core_catalog/bindings/audio.lm2#L50273):**

  ```lm2
  audio\modem\quiet\quiet_decoder_profile_filename(input_fname input_profilename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quiet.h:581](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L581) · [quiet.h:594](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L594)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_fce922f326d371fb).

- [`audio\modem\quiet_decoder_profile_str`](../../docs/core_catalog/bindings/audio.lm2#L50305)

  Получить профиль декодера из string

  **Результат:** pointer на инициализированный quiet_decoder_options или NULL, если декодирование не удалось. должен быть освобожден вызывающей стороной (с помощью free()).

  **Форма вызова [`quiet_decoder_profile_str`](../../docs/core_catalog/bindings/audio.lm2#L50305):**

  ```lm2
  audio\modem\quiet\quiet_decoder_profile_str(input_input input_profilename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quiet.h:597](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L597) · [quiet.h:608](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L608)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_cb9d5f4e8999fd09).

- [`audio\modem\quiet_decoder_recv`](../../docs/core_catalog/bindings/audio.lm2#L50760)

  Попробуйте получить один frame

  **Результат:** количество byte, записанных в buffer, 0 или EOF или -1, если нет доступных frame.

  **Форма вызова [`quiet_decoder_recv`](../../docs/core_catalog/bindings/audio.lm2#L50760):**

  ```lm2
  audio\modem\quiet\quiet_decoder_recv(input_d input_data input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quiet.h:939](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L939) · [quiet.h:974](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L974)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_25304eb5bd013e0e).

- [`audio\modem\quiet_decoder_recv_stats`](../../docs/core_catalog/bindings/audio.lm2#L51062)

  **Форма вызова [`quiet_decoder_recv_stats`](../../docs/core_catalog/bindings/audio.lm2#L51062):**

  ```lm2
  audio\modem\quiet\quiet_decoder_recv_stats(input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quiet.h:1108](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1108)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_209876bbc360b3d2).

- [`audio\modem\quiet_decoder_set_blocking`](../../docs/core_catalog/bindings/audio.lm2#L50727)

  Установить режим блокировки quiet_decoder_recv

  **Форма вызова [`quiet_decoder_set_blocking`](../../docs/core_catalog/bindings/audio.lm2#L50727):**

  ```lm2
  audio\modem\quiet\quiet_decoder_set_blocking(input_d input_sec input_nano)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quiet.h:976](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L976) · [quiet.h:994](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L994)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_a069770c8eb9942b).

- [`audio\modem\quiet_decoder_set_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L51116)

  Установить неблокирующий режим quiet_decoder_recv

  **Форма вызова [`quiet_decoder_set_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L51116):**

  ```lm2
  audio\modem\quiet\quiet_decoder_set_nonblocking(input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quiet.h:996](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L996) · [quiet.h:1006](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1006)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_cc0dd1c4e0d9d505).

- [`audio\modem\quiet_decoder_set_stats_blocking`](../../docs/core_catalog/bindings/audio.lm2#L50734)

  **Форма вызова [`quiet_decoder_set_stats_blocking`](../../docs/core_catalog/bindings/audio.lm2#L50734):**

  ```lm2
  audio\modem\quiet\quiet_decoder_set_stats_blocking(input_d input_sec input_nano)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quiet.h:1133](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1133)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_0ba3cb5deca45c8a).

- [`audio\modem\quiet_decoder_set_stats_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L51121)

  **Форма вызова [`quiet_decoder_set_stats_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L51121):**

  ```lm2
  audio\modem\quiet\quiet_decoder_set_stats_nonblocking(input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quiet.h:1135](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1135)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_c7b5de3b0577df43).

- [`audio\modem\ring_advance_reader`](../../docs/core_catalog/bindings/audio.lm2#L50968)

  необходимо вызывать с удержанием lock

  **Форма вызова [`ring_advance_reader`](../../docs/core_catalog/bindings/audio.lm2#L50968):**

  ```lm2
  audio\modem\quiet\ring_advance_reader(input_r input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ring_blocking.c:353](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L353) · [ring_blocking.h:51](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_6a1831984dcd9879).

- [`audio\modem\ring_read`](../../docs/core_catalog/bindings/audio.lm2#L50944)

  необходимо вызывать с удержанием lock

  **Форма вызова [`ring_read`](../../docs/core_catalog/bindings/audio.lm2#L50944):**

  ```lm2
  audio\modem\quiet\ring_read(input_r input_dst input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ring_blocking.c:292](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L292) · [ring_blocking.h:45](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_5ad96b39223401c1).

- [`audio\modem\ring_reader_lock`](../../docs/core_catalog/bindings/audio.lm2#L51190)

  здесь только один mutex, но этот API позволяет нам имитировать атомное кольцо

  **Форма вызова [`ring_reader_lock`](../../docs/core_catalog/bindings/audio.lm2#L51190):**

  ```lm2
  audio\modem\quiet\ring_reader_lock(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ring_blocking.h:67](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L67) · [ring.h:37](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_8ba6a8b3130faf4f).

- [`audio\modem\ring_reader_unlock`](../../docs/core_catalog/bindings/audio.lm2#L51195)

  **Форма вызова [`ring_reader_unlock`](../../docs/core_catalog/bindings/audio.lm2#L51195):**

  ```lm2
  audio\modem\quiet\ring_reader_unlock(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ring.h:38](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_e2d472afd3dc9949).

- [`audio\modem\ring_set_reader_blocking`](../../docs/core_catalog/bindings/audio.lm2#L50921)

  необходимо вызывать с удержанием lock

  **Форма вызова [`ring_set_reader_blocking`](../../docs/core_catalog/bindings/audio.lm2#L50921):**

  ```lm2
  audio\modem\quiet\ring_set_reader_blocking(input_r input_sec input_nano)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ring_blocking.c:106](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L106) · [ring_blocking.h:58](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_c834c70651edaae6).

- [`audio\modem\ring_set_reader_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L51201)

  необходимо вызывать с удержанием lock

  **Форма вызова [`ring_set_reader_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L51201):**

  ```lm2
  audio\modem\quiet\ring_set_reader_nonblocking(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ring_blocking.c:111](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L111) · [ring_blocking.h:60](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_aed6be02968ea959).

<a id="purpose-framing"></a>
## Кадры, синхронизация и ошибки

**Аргументы:** `err` — Код ошибки для сохранения текущего состояния; getter без аргументов возвращает последнюю ошибку.

- [`audio\modem\quiet_get_last_error`](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_f56657d99d0acccc)

  Получить последнюю ошибку, установленную libquiet

  **Форма вызова `quiet_get_last_error`:** Объявление f() в C99 не задаёт требования к argument

  Источник: [quiet.h:32](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L32) · [quiet.h:39](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_f56657d99d0acccc).

- [`audio\modem\quiet_set_last_error`](../../docs/core_catalog/bindings/audio.lm2#L50394)

  **Форма вызова [`quiet_set_last_error`](../../docs/core_catalog/bindings/audio.lm2#L50394):**

  ```lm2
  audio\modem\quiet\quiet_set_last_error(input_err)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [error.h:7](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/error.h#L7)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_d204261396b003a6).

<a id="purpose-configuration"></a>
## Контексты и параметры модема

| Аргументы | Назначение и использование |
| --- | --- |
| `r`, `p`, `adv` | Кольцевой буфер, доступный участок и число байтов для сдвига позиции. |
| `src`, `dst`, `length` | Исходный/целевой буферы и длина копирования в байтах. |
| `f`, `fname`, `input`, `numkeys`, `opt` | Источник профилей, число найденных ключей и настройки модема. |

- [`audio\modem\ofdm_subcarriers_create`](../../docs/core_catalog/bindings/audio.lm2#L50360)

  **Форма вызова [`ofdm_subcarriers_create`](../../docs/core_catalog/bindings/audio.lm2#L50360):**

  ```lm2
  audio\modem\quiet\ofdm_subcarriers_create(input_opt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [common.h:38](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/common.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_f4085ccd11cfc023).

- [`audio\modem\quiet_profile_keys_file`](../../docs/core_catalog/bindings/audio.lm2#L50619)

  Получить список ключей профиля из файла

  **Результат:** array string с именами ключей или NULL, если анализ JSON не удался.
  должен быть освобожден вызывающей стороной (с помощью free()). длина этого array будет записана в numkeys.

  **Форма вызова [`quiet_profile_keys_file`](../../docs/core_catalog/bindings/audio.lm2#L50619):**

  ```lm2
  audio\modem\quiet\quiet_profile_keys_file(input_f input_numkeys)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quiet.h:655](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L655) · [quiet.h:668](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L668)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_46a44a880fe38e18).

- [`audio\modem\quiet_profile_keys_filename`](../../docs/core_catalog/bindings/audio.lm2#L50411)

  Получить список ключей профиля из имени файла

  **Результат:** array string с именами ключей или NULL, если анализ JSON не удался.
  должен быть освобожден вызывающей стороной (с помощью free()). длина этого array будет записана в numkeys.

  **Форма вызова [`quiet_profile_keys_filename`](../../docs/core_catalog/bindings/audio.lm2#L50411):**

  ```lm2
  audio\modem\quiet\quiet_profile_keys_filename(input_fname input_numkeys)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quiet.h:670](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L670) · [quiet.h:684](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L684)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_8a4f9dcad6189c63).

- [`audio\modem\quiet_profile_keys_str`](../../docs/core_catalog/bindings/audio.lm2#L50427)

  Получить список ключей профиля из string

  **Результат:** array string с именами ключей или NULL, если анализ JSON не удался.
  должен быть освобожден вызывающей стороной (с помощью free()). длина этого array будет записана в numkeys.

  **Форма вызова [`quiet_profile_keys_str`](../../docs/core_catalog/bindings/audio.lm2#L50427):**

  ```lm2
  audio\modem\quiet\quiet_profile_keys_str(input_input input_numkeys)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quiet.h:686](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L686) · [quiet.h:699](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L699)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_69f4f83cb92fc607).

- [`audio\modem\ring_calculate_advance`](../../docs/core_catalog/bindings/audio.lm2#L50544)

  **Форма вызова [`ring_calculate_advance`](../../docs/core_catalog/bindings/audio.lm2#L50544):**

  ```lm2
  audio\modem\quiet\ring_calculate_advance(input_r input_p input_adv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ring.h:17](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_3fc302e92b57ec10).

- [`audio\modem\ring_calculate_distance`](../../docs/core_catalog/bindings/audio.lm2#L50530)

  **Форма вызова [`ring_calculate_distance`](../../docs/core_catalog/bindings/audio.lm2#L50530):**

  ```lm2
  audio\modem\quiet\ring_calculate_distance(input_r input_src input_dst)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ring.h:16](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L16)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_d19f3a99be573f06).

- [`audio\modem\ring_close`](../../docs/core_catalog/bindings/audio.lm2#L51178)

  необходимо вызывать с удержанием lock

  **Форма вызова [`ring_close`](../../docs/core_catalog/bindings/audio.lm2#L51178):**

  ```lm2
  audio\modem\quiet\ring_close(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ring_blocking.c:346](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L346) · [ring_blocking.h:47](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_82672a658ef653fe).

- [`audio\modem\ring_create`](../../docs/core_catalog/bindings/audio.lm2#L51230)

  **Форма вызова [`ring_create`](../../docs/core_catalog/bindings/audio.lm2#L51230):**

  ```lm2
  audio\modem\quiet\ring_create(input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ring.h:14](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_4b09f9d6e2f37df2).

- [`audio\modem\ring_destroy`](../../docs/core_catalog/bindings/audio.lm2#L51184)

  pointer равны -- можно писать все, но не читать write == читать - 1 -- можно читать все, но не писать ничего

  **Форма вызова [`ring_destroy`](../../docs/core_catalog/bindings/audio.lm2#L51184):**

  ```lm2
  audio\modem\quiet\ring_destroy(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ring.c:19](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring.c#L19) · [ring.h:15](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_7b4316fe0baabaf9).

- [`audio\modem\ring_is_closed`](../../docs/core_catalog/bindings/audio.lm2#L51160)

  необходимо вызывать с удержанием lock

  **Форма вызова [`ring_is_closed`](../../docs/core_catalog/bindings/audio.lm2#L51160):**

  ```lm2
  audio\modem\quiet\ring_is_closed(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ring_blocking.c:358](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L358) · [ring_blocking.h:49](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#method-capi_3cd48b2be2d8226b).

[Все группы операторов](../operators.ru.md)
