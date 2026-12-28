# Криптография

Криптография — библиотеки Apache APR-util, libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `crypto`.

Криптографические операции разделены по задаче: защитить содержимое, проверить подлинность, согласовать ключ или получить ключ из пароля. В каждой группе сначала выбирают алгоритм и его размеры, затем подготавливают ключи и рабочее состояние; чувствительные буферы очищают после использования.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L2128) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L9883) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L6) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |

## Связанные группы

- [Сертификаты](crypto-certificate.ru.md) — `crypto.certificate`.

## Операции по назначению

[`crypto.sodium` · Согласование ключей в Mix](crypto--key-exchange.ru.md#crypto-kx)

| Раздел | Операций |
| --- | ---: |
| [Пароли и получение ключей](crypto--passwords.ru.md) | 191 |
| [Согласование ключей](crypto--key-exchange.ru.md) | 93 |
| [Асимметричное шифрование и ключи](crypto--public-key.ru.md) | 101 |
| [Симметричные шифры](crypto--symmetric.ru.md) | 223 |
| [Аутентифицированное шифрование](crypto--aead.ru.md) | 166 |
| [Проверка подлинности сообщений](crypto--mac.ru.md) | 99 |
| [Криптографические хеши](crypto--hashing.ru.md) | 195 |
| [Цифровые подписи](crypto--signatures.ru.md) | 143 |
| [Эллиптические кривые](crypto--elliptic-curves.ru.md) | 74 |
| [Кодирование и разбор](crypto--encoding.ru.md) | 67 |
| [Память и очистка секретов](crypto--memory.ru.md) | 47 |
| [Настройка и диагностика](crypto--configuration.ru.md) | 56 |

## Содержание

- [Энтропия и случайные значения](#purpose-randomness)
- [Хранение и параметры ключей](#purpose-keys)
- [Инкапсуляция ключей](#purpose-encapsulation)
- [Упаковка ключей](#purpose-key-wrap)
- [Многословная арифметика](#purpose-big-integers)
- [Идентификаторы защищённого сеанса](#purpose-session-identity)

<a id="purpose-randomness"></a>
## Энтропия и случайные значения

Источник энтропии подготавливает генератор, который выдаёт случайные байты или значения нужного диапазона.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`ctx` — CTR-DRBG context, который free очищает и освобождает.

- [`crypto.mbedtls_ctr_drbg_free`](../../docs/core_catalog/bindings/crypto.lm2#L21899)

  Эта function сбрасывает context CTR_DRBG в состояние сразу после первоначального вызова mbedtls_ctr_drbg_init().

  **Фрагмент исходного примера:**

  ```c

  cleanup:
      mbedtls_printf("\n");

      fclose(f);
      mbedtls_ctr_drbg_free(&ctr_drbg);
      mbedtls_entropy_free(&entropy);

      mbedtls_exit(exit_code);
  }
  #endif /* MBEDTLS_CTR_DRBG_C && MBEDTLS_ENTROPY_C */
  ```

  Первый аргумент задаёт путь к выходному файлу. Существующий файл будет перезаписан. Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_ctr_drbg_free`](../../docs/core_catalog/bindings/crypto.lm2#L21899):**

  ```lm2
  crypto.mbedtls\mbedtls_ctr_drbg_free(input_ctx)
  ```

  <a id="worked-capi_455beb97ea308731"></a>
  **Пример на LMX · `mbedtls_ctr_drbg_free`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      crypto.mbedtls\mbedtls_ctr_drbg_free(ctx)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `mbedtls_ctr_drbg_free`.

  **Реализация C:** [ctr_drbg.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=ru#line-93)

  Источник: [ctr_drbg.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=ru#line-352) · [LMX adapter: crypto.lm2:21894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21894) · [ctr_drbg.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=ru#line-358) · [LMX adapter: crypto.lm2:21894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21894)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_455beb97ea308731).

  <a id="reading-method-capi_455beb97ea308731"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`ctx` — выделенное место под CTR-DRBG context; init подготавливает его к последующему seed.

- [`crypto.mbedtls_ctr_drbg_init`](../../docs/core_catalog/bindings/crypto.lm2#L21906)

  Эта function инициализирует context CTR_DRBG и подготавливает его для mbedtls_ctr_drbg_seed() или mbedtls_ctr_drbg_free().

  **Фрагмент исходного примера:**

  ```c
  int exit_code = MBEDTLS_EXIT_FAILURE;
  mbedtls_ctr_drbg_context ctr_drbg;
  mbedtls_entropy_context entropy;
  unsigned char buf[1024];

  mbedtls_ctr_drbg_init(&ctr_drbg);

  if (argc < 2) {
      mbedtls_fprintf(stderr, "usage: %s <output filename>\n", argv[0]);
      mbedtls_exit(exit_code);
  }

  if ((f = fopen(argv[1], "wb+")) == NULL) {
  ```

  Первый аргумент задаёт путь к выходному файлу. Существующий файл будет перезаписан. Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_ctr_drbg_init`](../../docs/core_catalog/bindings/crypto.lm2#L21906):**

  ```lm2
  crypto.mbedtls\mbedtls_ctr_drbg_init(input_ctx)
  ```

  <a id="worked-capi_b8598684b6849903"></a>
  **Пример на LMX · `mbedtls_ctr_drbg_init`**

  Вызовем `mbedtls_ctr_drbg_init` только при изменении настроек.

  ```lm2
  if: settingsChanged
      crypto.mbedtls\mbedtls_ctr_drbg_init(ctx)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  CTR_DRBG инициализация context

  Примечание. Интервал повторной подачи
  #MBEDTLS_CTR_DRBG_RESEED_INTERVAL по умолчанию.
  Вы можете переопределить его, вызвав mbedtls_ctr_drbg_set_reseed_interval().

  </details>

  **Реализация C:** [ctr_drbg.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=ru#line-73)

  Источник: [ctr_drbg.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=ru#line-70) · [ctr_drbg.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=ru#line-233) · [LMX adapter: crypto.lm2:21894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21894)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b8598684b6849903).

  <a id="reading-method-capi_b8598684b6849903"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `p_rng`, `f_entropy`, `p_entropy` | CTR-DRBG хранит состояние в `ctx`; entropy callback вызывается с `p_entropy`. Random использует этот context как `p_rng`. |
| `output`, `output_len`, `output_size`, `olen` | Выходной буфер принимает случайные байты. Длина/ёмкость задаётся в байтах; `olen` принимает фактически полученное количество. |
| `additional`, `add_len`, `custom`, `len`, `seed`, `seed_size`, `perso`, `perso_size`, `data` | Дополнительные данные, `seed` и данные персонализации передаются отдельными буферами и длинами в байтах. |
| `path`, `verbose` | `path` выбирает файл `seed`; `verbose` включает вывод результатов самопроверки. |

- [`crypto.mbedtls_ctr_drbg_random`](../../docs/core_catalog/bindings/crypto.lm2#L11853)

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CTR_DRBG_ENTROPY_SOURCE_FAILED или
  #MBEDTLS_ERR_CTR_DRBG_REQUEST_TOO_BIG в случае сбоя.

  **Фрагмент исходного примера:**

  ```c
          goto cleanup;
      }
  #endif

      for (i = 0, k = 768; i < k; i++) {
          ret = mbedtls_ctr_drbg_random(&ctr_drbg, buf, sizeof(buf));
          if (ret != 0) {
              mbedtls_printf("failed!\n");
              goto cleanup;
          }

          fwrite(buf, 1, sizeof(buf), f);

  ```

  Первый аргумент задаёт путь к выходному файлу. Существующий файл будет перезаписан. Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_ctr_drbg_random`](../../docs/core_catalog/bindings/crypto.lm2#L11853):**

  ```lm2
  crypto.mbedtls\mbedtls_ctr_drbg_random(input_p_rng input_output input_output_len)
  ```

  **Реализация C:** [ctr_drbg.c:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=ru#line-696)

  Источник: [ctr_drbg.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=ru#line-536) · [LMX adapter: crypto.lm2:11842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11842) · [ctr_drbg.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=ru#line-546) · [LMX adapter: crypto.lm2:11842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11842)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cb40f2de2dc3a458).

  <a id="reading-method-capi_cb40f2de2dc3a458"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_ctr_drbg_random_with_add`](../../docs/core_catalog/bindings/crypto.lm2#L11896)

  Эта function обновляет instance CTR_DRBG дополнительными данными и использует их для генерации случайных данных.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CTR_DRBG_ENTROPY_SOURCE_FAILED или
  #MBEDTLS_ERR_CTR_DRBG_REQUEST_TOO_BIG в случае сбоя.

  **Форма вызова [`mbedtls_ctr_drbg_random_with_add`](../../docs/core_catalog/bindings/crypto.lm2#L11896):**

  ```lm2
  crypto.mbedtls\mbedtls_ctr_drbg_random_with_add(input_p_rng input_output input_output_len input_additional input_add_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function автоматически перезаполняется, если превышено значение счетчика повторного заполнения или включено сопротивление прогнозированию.

  CTR_DRBG_Generate с function деривации (SP 800-90A §10.2.1.5.2)
  mbedtls_ctr_drbg_random_with_add(ctx, выход, output_len, дополнительный, add_len) реализует CTR_DRBG_Reseed(working_state, entropy_input, additional[:add_len])
  -> working_state_after_reseed
  , если требуется, то CTR_DRBG_Generate(working_state_after_reseed,
  requested_number_of_bits, additional_input)
  -> status, returned_bits, new_working_state
  с входами ctx содержит working_state
  requested_number_of_bits = 8 * output_len
  additional[:add_len] = additional_input
   и entropy_input происходит от вызова ctx->f_entropy и с выходами status = SUCCESS (эта function выполняет внутреннее перезаполнение) returned_bits = вывод[:output_len] ctx содержит new_working_state

  Примечание. Эта function не является thread-safe. Небезопасно вызывать эту function, если другой thread может одновременно получать случайные числа из того же context или обновлять или повторно заполнять тот же context.

  </details>

  **Реализация C:** [ctr_drbg.c:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=ru#line-609)

  Источник: [ctr_drbg.c:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=ru#line-590) · [ctr_drbg.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=ru#line-487) · [LMX adapter: crypto.lm2:11877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11877)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_67b65cc06449db03).

  <a id="reading-method-capi_67b65cc06449db03"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_ctr_drbg_reseed`](../../docs/core_catalog/bindings/crypto.lm2#L14973)

  Эта function повторно заполняет context CTR_DRBG, то есть извлекает данные из источника энтропии.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CTR_DRBG_ENTROPY_SOURCE_FAILED в случае сбоя.

  **Форма вызова [`mbedtls_ctr_drbg_reseed`](../../docs/core_catalog/bindings/crypto.lm2#L14973):**

  ```lm2
  crypto.mbedtls\mbedtls_ctr_drbg_reseed(input_ctx input_additional input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function не является thread-safe. Небезопасно вызывать эту function, если другой thread может одновременно получать случайные числа из того же context или обновлять или повторно заполнять тот же context.

  </details>

  **Реализация C:** [ctr_drbg.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=ru#line-504)

  Источник: [ctr_drbg.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=ru#line-440) · [LMX adapter: crypto.lm2:14961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14961) · [ctr_drbg.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=ru#line-460) · [LMX adapter: crypto.lm2:14961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14961)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d9a2dc150e1dbf82).

  <a id="reading-method-capi_d9a2dc150e1dbf82"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_ctr_drbg_seed`](../../docs/core_catalog/bindings/crypto.lm2#L15022)

  - string `custom`.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CTR_DRBG_ENTROPY_SOURCE_FAILED в случае сбоя.

  **Фрагмент исходного примера:**

  ```c
      mbedtls_printf("failed to open '%s' for writing.\n", argv[1]);
      mbedtls_exit(exit_code);
  }

  mbedtls_entropy_init(&entropy);
  ret = mbedtls_ctr_drbg_seed(&ctr_drbg,
                              mbedtls_entropy_func,
                              &entropy,
                              (const unsigned char *) "RANDOM_GEN",
                              10);
  if (ret != 0) {
      mbedtls_printf("failed in mbedtls_ctr_drbg_seed: %d\n", ret);
      goto cleanup;
  ```

  Первый аргумент задаёт путь к выходному файлу. Существующий файл будет перезаписан. Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_ctr_drbg_seed`](../../docs/core_catalog/bindings/crypto.lm2#L15022):**

  ```lm2
  crypto.mbedtls\mbedtls_ctr_drbg_seed(input_ctx input_f_entropy input_p_entropy input_custom input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  context p_entropy, buffer для заполнения и длина buffer.
  f_entropy всегда вызывается с размером buffer, меньшим или равным длине энтропии.

  CTR_DRBG_Instantiate с function деривации (SP 800-90A §10.2.1.3.2)
  mbedtls_ctr_drbg_seed(ctx, f_entropy, p_entropy, custom, len) реализует CTR_DRBG_Instantiate(entropy_input, nonce, personalization_string,
  security_strength) -> initial_working_state
   с входными параметрами custom[:len] = nonce || personalization_string, где entropy_input происходит от f_entropy для ctx->entropy_len byte и с выходами ctx = initial_working_state

  Примечание. Для достижения номинальной стойкости безопасности, разрешенной CTR_DRBG, длина энтропии должна составлять:
  - не менее 16 byte для силы 128-bit (максимально достижимая сила при использовании AES-128);
  - ) не менее 32 byte для силы 256-bit (максимально достижимая сила при использовании AES-256).

  Кроме того, если вы не передаете nonce в `custom` сумма длины энтропии и длины энтропии nonce должна быть:
  - не менее 24 byte для разряда 128 (максимально достижимая надежность при использовании AES-128);
  - ) не менее 48 byte для разряда 256 (максимально достижимая надежность при использовании AES-256).)

  </details>

  **Реализация C:** [ctr_drbg.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=ru#line-535)

  Источник: [ctr_drbg.c:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=ru#line-524) · [ctr_drbg.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=ru#line-301) · [LMX adapter: crypto.lm2:15001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15001)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cc8321f9037746a5).

  <a id="reading-method-capi_cc8321f9037746a5"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_ctr_drbg_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10098)

  Процедура проверки CTR_DRBG.

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_ctr_drbg_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10098):**

  ```lm2
  crypto.mbedtls\mbedtls_ctr_drbg_self_test(input_verbose)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  План осмотра

  </details>

  **Реализация C:** [ctr_drbg.c:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=ru#line-949)

  Источник: [ctr_drbg.c:946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=ru#line-946) · [ctr_drbg.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=ru#line-582) · [LMX adapter: crypto.lm2:10042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10042)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_663ce0def68a6e3f).

  <a id="reading-method-capi_663ce0def68a6e3f"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_ctr_drbg_update`](../../docs/core_catalog/bindings/crypto.lm2#L14957)

  Эта function обновляет состояние context CTR_DRBG.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CTR_DRBG_INPUT_TOO_BIG, если ошибка базового шифра AES при сбое.

  **Форма вызова [`mbedtls_ctr_drbg_update`](../../docs/core_catalog/bindings/crypto.lm2#L14957):**

  ```lm2
  crypto.mbedtls\mbedtls_ctr_drbg_update(input_ctx input_additional input_add_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NULL, кроме случая, когда `add_len` равен `0.`
  add_len больше
  #MBEDTLS_CTR_DRBG_MAX_SEED_INPUT.

  CTR_DRBG_Instantiate с function деривации (SP 800-90A §10.2.1.3.2)
  mbedtls_ctr_drbg_update(ctx, additional, add_len)
  реализует
  CTR_DRBG_Instantiate(entropy_input, nonce, personalization_string,
  security_strength) -> initial_working_state
  со входными данными
  ctx->counter = all-bits-0
  ctx->aes_ctx = context ключа, у которого все bit равны 0
  additional[:add_len] = entropy_input || nonce || personalization_string
  и выходными данными
  ctx = initial_working_state

  Примечание. Эта function не является thread-safe. Небезопасно вызывать эту function, если другой thread может одновременно получать случайные числа из того же context или обновлять или повторно заполнять тот же context.

  </details>

  **Реализация C:** [ctr_drbg.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=ru#line-411)

  Источник: [ctr_drbg.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=ru#line-399) · [ctr_drbg.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=ru#line-463) · [LMX adapter: crypto.lm2:14945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14945)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e8fd8b71cf39b6f7).

  <a id="reading-method-capi_e8fd8b71cf39b6f7"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_ctr_drbg_update_seed_file`](../../docs/core_catalog/bindings/crypto.lm2#L14931)

  Эта function читает и обновляет исходный файл. К этому instance добавляется начальное число.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CTR_DRBG_FILE_IO_ERROR при ошибке файла.
  #MBEDTLS_ERR_CTR_DRBG_ENTROPY_SOURCE_FAILED при ошибке повторного заполнения.
  #MBEDTLS_ERR_CTR_DRBG_INPUT_TOO_BIG, если существующий исходный файл слишком велик.

  **Фрагмент исходного примера:**

  ```c
          goto cleanup;
      }
      mbedtls_ctr_drbg_set_prediction_resistance(&ctr_drbg, MBEDTLS_CTR_DRBG_PR_OFF);

  #if defined(MBEDTLS_FS_IO)
      ret = mbedtls_ctr_drbg_update_seed_file(&ctr_drbg, "seedfile");

      if (ret == MBEDTLS_ERR_CTR_DRBG_FILE_IO_ERROR) {
          mbedtls_printf("Failed to open seedfile. Generating one.\n");
          ret = mbedtls_ctr_drbg_write_seed_file(&ctr_drbg, "seedfile");
          if (ret != 0) {
              mbedtls_printf("failed in mbedtls_ctr_drbg_write_seed_file: %d\n", ret);
              goto cleanup;
  ```

  Первый аргумент задаёт путь к выходному файлу. Существующий файл будет перезаписан. Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_ctr_drbg_update_seed_file`](../../docs/core_catalog/bindings/crypto.lm2#L14931):**

  ```lm2
  crypto.mbedtls\mbedtls_ctr_drbg_update_seed_file(input_ctx input_path)
  ```

  **Реализация C:** [ctr_drbg.c:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=ru#line-753)

  Источник: [ctr_drbg.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=ru#line-563) · [LMX adapter: crypto.lm2:14920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14920) · [ctr_drbg.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=ru#line-577) · [LMX adapter: crypto.lm2:14920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14920)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_fbb736e56d7f8197).

  <a id="reading-method-capi_fbb736e56d7f8197"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_ctr_drbg_write_seed_file`](../../docs/core_catalog/bindings/crypto.lm2#L14940)

  Эта function записывает исходный файл.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CTR_DRBG_FILE_IO_ERROR при ошибке файла.
  #MBEDTLS_ERR_CTR_DRBG_ENTROPY_SOURCE_FAILED при ошибке повторного заполнения.

  **Фрагмент исходного примера:**

  ```c
  #if defined(MBEDTLS_FS_IO)
      ret = mbedtls_ctr_drbg_update_seed_file(&ctr_drbg, "seedfile");

      if (ret == MBEDTLS_ERR_CTR_DRBG_FILE_IO_ERROR) {
          mbedtls_printf("Failed to open seedfile. Generating one.\n");
          ret = mbedtls_ctr_drbg_write_seed_file(&ctr_drbg, "seedfile");
          if (ret != 0) {
              mbedtls_printf("failed in mbedtls_ctr_drbg_write_seed_file: %d\n", ret);
              goto cleanup;
          }
      } else if (ret != 0) {
          mbedtls_printf("failed in mbedtls_ctr_drbg_update_seed_file: %d\n", ret);
          goto cleanup;
  ```

  Первый аргумент задаёт путь к выходному файлу. Существующий файл будет перезаписан. Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_ctr_drbg_write_seed_file`](../../docs/core_catalog/bindings/crypto.lm2#L14940):**

  ```lm2
  crypto.mbedtls\mbedtls_ctr_drbg_write_seed_file(input_ctx input_path)
  ```

  **Реализация C:** [ctr_drbg.c:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=ru#line-720)

  Источник: [ctr_drbg.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=ru#line-550) · [LMX adapter: crypto.lm2:14920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14920) · [ctr_drbg.h:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=ru#line-561) · [LMX adapter: crypto.lm2:14920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14920)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e0a1a9b275276649).

  <a id="reading-method-capi_e0a1a9b275276649"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_platform_entropy_poll`](../../docs/core_catalog/bindings/crypto.lm2#L11927)

  callback энтропийного опроса для конкретной платформы

  **Форма вызова [`mbedtls_platform_entropy_poll`](../../docs/core_catalog/bindings/crypto.lm2#L11927):**

  ```lm2
  crypto.mbedtls\mbedtls_platform_entropy_poll(input_data input_output input_len input_olen)
  ```

  **Реализация C — варианты исходников:** [entropy_poll.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy_poll.c&lang=ru#line-45) · [entropy_poll.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy_poll.c&lang=ru#line-152)

  Источник: [entropy.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-123) · [LMX adapter: crypto.lm2:11914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11914) · [entropy.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=ru#line-126) · [LMX adapter: crypto.lm2:11914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11914)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9cfbd6f0266d0cf5).

  <a id="reading-method-capi_9cfbd6f0266d0cf5"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_psa_inject_entropy`](../../docs/core_catalog/bindings/crypto.lm2#L10741)

  Внесите начальное начальное значение энтропии для генератора случайных чисел в безопасное storage.

  **Результат:** #PSA_SUCCESS Начальное значение было успешно введено. Генератор случайных чисел реализации PSA Crypto теперь готов к использованию.
  Теперь вы можете вызвать psa_crypto_init() и использовать реализацию PSA Crypto.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_STORAGE_FAILURE Произошла ошибка чтения или записи из storage.
  #PSA_ERROR_NOT_PERMITTED Библиотека уже инициализирована. Вызов этой function больше невозможен.

  **Форма вызова [`mbedtls_psa_inject_entropy`](../../docs/core_catalog/bindings/crypto.lm2#L10741):**

  ```lm2
  crypto.mbedtls\mbedtls_psa_inject_entropy(input_seed input_seed_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function вводит данные, которые будут использоваться в качестве начального числа для генератора случайных чисел, используемого реализацией PSA Crypto. На устройствах, у которых нет надежного источника энтропии (предпочтительно аппаратного генератора случайных чисел), реализация Mbed PSA Crypto использует это значение для заполнения своего генератора случайных чисел.

  На устройствах без доверенного источника энтропии эту function необходимо вызывать ровно один раз за время существования устройства. На устройствах с доверенным источником энтропии вызов этой function не является обязательным.
  Во всех случаях эту function можно вызывать только перед вызовом любой другой function в PSA Crypto API, включая psa_crypto_init().

  Когда эта function завершается успешно, она заполняет файл в постоянном storage. После создания файла эта function больше не может выполняться.

  В случае возникновения какой-либо ошибки эта function не меняет состояние системы.
  Вы можете вызвать эту function еще раз после устранения причины ошибки, если это возможно.

  seed_size находится вне диапазона.

  предупреждение: эта function **может** выйти из строя! Вызывающие абоненты должны проверить статус возврата.

  предупреждение: если вы используете эту function, вам следует использовать ее как часть процесса заводской подготовки. Ценность введенного начального числа имеет решающее значение для безопасности устройства. Должно быть, это
  *секретно*, *непредсказуемо* и (статистически) *уникально для каждого устройства*.

  Вы должны генерировать его случайным образом, используя криптографически безопасный генератор случайных чисел, полученный из надежных источников энтропии. Вы должны безопасно передать его на устройство и гарантировать, что его значение не утечет и не сохранится где-либо за пределами необходимости его передачи от точки генерации до вызова этой function, а также стереть все копии значения после возврата этой function.

  Это расширение Mbed TLS.

  Примечание. Эта function доступна только на следующих платформах:
  * Если включена опция времени компиляции MBEDTLS_PSA_INJECT_ENTROPY.
  Обратите внимание, что вы должны предоставить совместимые реализации
  mbedtls_nv_seed_read и mbedtls_nv_seed_write.
  * При клиент-серверной интеграции криптографии PSA на стороне клиента, если сервер поддерживает эту function.

  </details>

  **Реализация C:** [psa_crypto.c:8116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-8116)

  Источник: [crypto_extra.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-283) · [LMX adapter: crypto.lm2:10726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10726) · [crypto_extra.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-352) · [LMX adapter: crypto.lm2:10726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10726)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_97fc0a479c49ae6a).

  <a id="reading-method-capi_97fc0a479c49ae6a"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.psa_generate_random`](../../docs/core_catalog/bindings/crypto.lm2#L20652)

  Генерировать случайные byte.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_INSUFFICIENT_ENTROPY \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_generate_random`](../../docs/core_catalog/bindings/crypto.lm2#L20652):**

  ```lm2
  crypto.mbedtls\psa_generate_random(input_output input_output_size)
  ```

  <a id="worked-capi_f1c3ad50ee95cf3c"></a>
  **Пример на LMX · `psa_generate_random`**

  Вызовем `psa_generate_random` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :crypto.mbedtls\psa_status_t crypto.mbedtls\psa_generate_random(output output_size)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: эта function **может** выйти из строя! Вызывающая сторона должна проверить статус возврата и не должна использовать содержимое output buffer, если статус возврата не #PSA_SUCCESS.

  Примечание. Чтобы сгенерировать ключ, вместо этого используйте psa_generate_key().

  </details>

  **Реализация C:** [psa_crypto.c:8098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-8098)

  Источник: [crypto.h:4172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-4172) · [LMX adapter: crypto.lm2:20638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20638) · [crypto.h:4196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-4196) · [LMX adapter: crypto.lm2:20638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20638)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f1c3ad50ee95cf3c).

  <a id="reading-method-capi_f1c3ad50ee95cf3c"></a>

  [По теме: Как CSPRNG и KDF готовят keys и зачем нужны nonce и salt](../read.html?doc=html/reading/keys-randomness.ru.md&lang=ru)

- [`crypto.psa_random_deplete`](../../docs/core_catalog/bindings/crypto.lm2#L20872)

  Принудительно перезадайте генератор случайных чисел PSA при следующем его использовании.

  **Результат:** #PSA_SUCCESS Повторное заполнение прошло успешно.
  #PSA_ERROR_BAD_STATE Генератор случайных чисел PSA не активен.
  #PSA_ERROR_NOT_SUPPORTED
  PSA использует внешний генератор случайных чисел, поскольку включена опция компиляции #MBEDTLS_PSA_CRYPTO_EXTERNAL_RNG. Эта конфигурация не поддерживает явное повторное заполнение.

  **Форма вызова [`psa_random_deplete`](../../docs/core_catalog/bindings/crypto.lm2#L20872):**

  ```lm2
  crypto.mbedtls\psa_random_deplete()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Источник(и) энтропии настраиваются во время компиляции.

  Генератор случайных чисел всегда заполняется автоматически перед использованием и повторно заполняется по мере необходимости в соответствии с настроенной политикой, поэтому большинству приложений не требуется вызывать эту function.

  Эта function имеет то же назначение, что и psa_random_reseed(), но повторное заполнение произойдет при следующем использовании генератора случайных чисел.
  Преимущество этой function заключается в том, что она не дает сбоя, если система не находится в непредусмотренном состоянии, поэтому ее можно использовать в context, где распространение ошибок затруднено.

  Примечание. Эта function не действует, если включен #MBEDTLS_PSA_CRYPTO_EXTERNAL_RNG.

  Примечание. Если сопротивление прогнозированию включено (либо явно, либо потому, что интервал повторного заполнения установлен на 1), вызов этой function не требуется, поскольку генератор случайных чисел в любом случае всегда будет повторно задавать значения.

  </details>

  **Реализация C:** [psa_crypto.c:8043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-8043)

  Источник: [crypto_extra.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-577) · [LMX adapter: crypto.lm2:20852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20852) · [crypto_extra.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-607) · [LMX adapter: crypto.lm2:20852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20852)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0aa06343d132812b).

  <a id="reading-method-capi_0aa06343d132812b"></a>

  [По теме: Как CSPRNG и KDF готовят keys и зачем нужны nonce и salt](../read.html?doc=html/reading/keys-randomness.ru.md&lang=ru)

- [`crypto.psa_random_reseed`](../../docs/core_catalog/bindings/crypto.lm2#L10722)

  Принудительно перезапустите генератор случайных чисел PSA.

  **Результат:** #PSA_SUCCESS Повторное заполнение прошло успешно.
  #PSA_ERROR_BAD_STATE Генератор случайных чисел PSA не активен.
  #PSA_ERROR_NOT_SUPPORTED
  PSA использует внешний генератор случайных чисел, поскольку включена опция компиляции #MBEDTLS_PSA_CRYPTO_EXTERNAL_RNG. Эта конфигурация не поддерживает явное повторное заполнение.
  #PSA_ERROR_INSUFFICIENT_ENTROPY Ошибка источника энтропии.

  **Форма вызова [`psa_random_reseed`](../../docs/core_catalog/bindings/crypto.lm2#L10722):**

  ```lm2
  crypto.mbedtls\psa_random_reseed(input_perso input_perso_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Источник(и) энтропии настраиваются во время компиляции.

  Генератор случайных чисел всегда заполняется автоматически перед использованием и повторно заполняется по мере необходимости в соответствии с настроенной политикой, поэтому большинству приложений не требуется вызывать эту function.

  Основная причина вызова этой function — сценарии, в которых состояние процесса клонируется (т. е. дублируется), когда генератор случайных чисел активен.
  В таких сценариях вы должны вызывать эту function в каждом клоне исходного процесса перед выполнением любой криптографической операции, использующей случайность. (Обратите внимание, что любая операция, использующая закрытый или secret key, может использовать внутреннюю случайность, даже если результат не рандомизирован, но хеширование и проверка подписи допустимы.) Например:

  — Если процесс является частью действующей виртуальной машины, которая клонируется, вызовите эту function после клонирования, чтобы новый instance имел отличное состояние генератора случайных чисел.
  — Если процесс является частью спящего образа, который можно возобновлять несколько раз, вызывайте эту function после возобновления, чтобы каждый возобновленный instance имел отдельное состояние генератора случайных чисел.
  — Если процесс клонируется с помощью системного вызова fork(), дочерний процесс должен вызвать эту function перед использованием генератора случайных чисел.

  Дополнительное соображение применимо в конфигурациях, где нет фактического источника энтропии, а есть только энергонезависимое начальное значение (т.
  #MBEDTLS_ENTROPY_NV_SEED включен, #MBEDTLS_NO_PLATFORM_ENTROPY включен и #MBEDTLS_ENTROPY_HARDWARE_ALT отключен).
  В таких конфигурациях простой вызов psa_random_reseed() в нескольких клонированных процессах приведет к тому же состоянию генератора случайных чисел во всех клонах. Чтобы этого избежать, в таких конфигурациях необходимо передавать в каждом клоне уникальную string `perso`.

  примечание: эта function не действует, если опция компиляции
  #MBEDTLS_PSA_CRYPTO_EXTERNAL_RNG включен.

  Примечание. В сборках клиент-сервер эта function может быть недоступна для клиентов, поскольку решение о повторном заполнении обычно зависит от состояния сервера.

  Примечание. Если источник энтропии выходит из строя, генератор случайных чисел остается работоспособным:
  последующие вызовы для генерации случайных данных будут успешными до тех пор, пока сам генератор случайных чисел не решит выполнить повторное заполнение. Если вы хотите принудительно выполнить повторное заполнение, либо считайте сбой фатальной ошибкой, либо вызовите psa_random_deplete() вместо этой function (или в дополнение).

  </details>

  **Реализация C:** [psa_crypto.c:8021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-8021)

  Источник: [crypto_extra.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-505) · [LMX adapter: crypto.lm2:10707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10707) · [crypto_extra.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-575) · [LMX adapter: crypto.lm2:10707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10707)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_86feaa9e93d6bd2e).

  <a id="reading-method-capi_86feaa9e93d6bd2e"></a>

  [По теме: Как CSPRNG и KDF готовят keys и зачем нужны nonce и salt](../read.html?doc=html/reading/keys-randomness.ru.md&lang=ru)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `len` | Context выбирает CTR-DRBG; `len` задаёт длину entropy или nonce в байтах для соответствующего setter. |
| `resistance`, `enabled`, `interval` | Prediction `resistance` включает reseed перед генерацией; `interval` задаёт число запросов между автоматическими reseed. |

- [`crypto.mbedtls_ctr_drbg_set_entropy_len`](../../docs/core_catalog/bindings/crypto.lm2#L15052)

  Эта function устанавливает количество энтропии, захватываемой каждым начальным или повторным начальным числом.

  **Форма вызова [`mbedtls_ctr_drbg_set_entropy_len`](../../docs/core_catalog/bindings/crypto.lm2#L15052):**

  ```lm2
  crypto.mbedtls\mbedtls_ctr_drbg_set_entropy_len(input_ctx input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Значение по умолчанию — #MBEDTLS_CTR_DRBG_ENTROPY_LEN.

  len должен быть не менее 32 (в byte), чтобы обеспечить битовую силу 256.
  - При использовании AES-128
  (`MBEDTLS_CTR_DRBG_USE_128_BIT_KEY`  (включено) len должен быть не меньше 16 (в byte), чтобы достичь битовой силы 128.

  Примечание. Уровень безопасности CTR_DRBG ограничен длиной энтропии. Таким образом:
  - При использовании AES-256
  (`MBEDTLS_CTR_DRBG_USE_128_BIT_KEY`  отключен, что по умолчанию),

  </details>

  **Реализация C:** [ctr_drbg.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=ru#line-121)

  Источник: [ctr_drbg.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=ru#line-376) · [LMX adapter: crypto.lm2:15044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15044) · [ctr_drbg.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=ru#line-400) · [LMX adapter: crypto.lm2:15044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15044)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a342b96698870ca3).

  <a id="reading-method-capi_a342b96698870ca3"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_ctr_drbg_set_nonce_len`](../../docs/core_catalog/bindings/crypto.lm2#L15040)

  Эта function устанавливает количество полученной энтропии в качестве nonce для первоначального заполнения.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CTR_DRBG_INPUT_TOO_BIG, если `len` больше, чем #MBEDTLS_CTR_DRBG_MAX_SEED_INPUT.
  #MBEDTLS_ERR_CTR_DRBG_ENTROPY_SOURCE_FAILED, если первоначальный разсев уже состоялся.

  **Форма вызова [`mbedtls_ctr_drbg_set_nonce_len`](../../docs/core_catalog/bindings/crypto.lm2#L15040):**

  ```lm2
  crypto.mbedtls\mbedtls_ctr_drbg_set_nonce_len(input_ctx input_len)
  ```

  <a id="worked-capi_949a89670e975fe7"></a>
  **Пример на LMX · `mbedtls_ctr_drbg_set_nonce_len`**

  Проверим, успешно ли завершился вызов `mbedtls_ctr_drbg_set_nonce_len`.

  ```lm2
  int:
      status := crypto.mbedtls\mbedtls_ctr_drbg_set_nonce_len(ctx len)
      succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызовите эту function перед вызовом mbedtls_ctr_drbg_seed(), чтобы прочитать одноразовый номер из источника энтропии во время первоначального заполнения.

  </details>

  **Реализация C:** [ctr_drbg.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=ru#line-127)

  Источник: [ctr_drbg.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=ru#line-403) · [LMX adapter: crypto.lm2:15027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15027) · [ctr_drbg.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=ru#line-422) · [LMX adapter: crypto.lm2:15027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15027)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_949a89670e975fe7).

  <a id="reading-method-capi_949a89670e975fe7"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_ctr_drbg_set_prediction_resistance`](../../docs/core_catalog/bindings/crypto.lm2#L14996)

  Эта function включает или выключает сопротивление прогнозированию. Значение по умолчанию выключено.

  **Фрагмент исходного примера:**

  ```c
                                  10);
      if (ret != 0) {
          mbedtls_printf("failed in mbedtls_ctr_drbg_seed: %d\n", ret);
          goto cleanup;
      }
      mbedtls_ctr_drbg_set_prediction_resistance(&ctr_drbg, MBEDTLS_CTR_DRBG_PR_OFF);

  #if defined(MBEDTLS_FS_IO)
      ret = mbedtls_ctr_drbg_update_seed_file(&ctr_drbg, "seedfile");

      if (ret == MBEDTLS_ERR_CTR_DRBG_FILE_IO_ERROR) {
          mbedtls_printf("Failed to open seedfile. Generating one.\n");
          ret = mbedtls_ctr_drbg_write_seed_file(&ctr_drbg, "seedfile");
  ```

  Первый аргумент задаёт путь к выходному файлу. Существующий файл будет перезаписан. Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_ctr_drbg_set_prediction_resistance`](../../docs/core_catalog/bindings/crypto.lm2#L14996):**

  ```lm2
  crypto.mbedtls\mbedtls_ctr_drbg_set_prediction_resistance(input_ctx input_resistance)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Если этот параметр включен, энтропия собирается в начале каждого вызова mbedtls_ctr_drbg_random_with_add() или mbedtls_ctr_drbg_random().
  Используйте это только в том случае, если ваш источник энтропии имеет достаточную пропускную способность.

  </details>

  **Реализация C:** [ctr_drbg.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=ru#line-115)

  Источник: [ctr_drbg.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=ru#line-360) · [LMX adapter: crypto.lm2:14989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14989) · [ctr_drbg.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=ru#line-373) · [LMX adapter: crypto.lm2:14989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14989)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_746ac519950cc840).

  <a id="reading-method-capi_746ac519950cc840"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_ctr_drbg_set_reseed_interval`](../../docs/core_catalog/bindings/crypto.lm2#L14985)

  Эта function устанавливает интервал повторного заполнения.

  **Форма вызова [`mbedtls_ctr_drbg_set_reseed_interval`](../../docs/core_catalog/bindings/crypto.lm2#L14985):**

  ```lm2
  crypto.mbedtls\mbedtls_ctr_drbg_set_reseed_interval(input_ctx input_interval)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Интервал повторного заполнения — это количество вызовов mbedtls_ctr_drbg_random() или mbedtls_ctr_drbg_random_with_add(), после которых function энтропии вызывается снова.

  Значение по умолчанию — #MBEDTLS_CTR_DRBG_RESEED_INTERVAL.

  </details>

  **Реализация C:** [ctr_drbg.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=ru#line-155)

  Источник: [ctr_drbg.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=ru#line-425) · [LMX adapter: crypto.lm2:14978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14978) · [ctr_drbg.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=ru#line-437) · [LMX adapter: crypto.lm2:14978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14978)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_308279c8d539fe6b).

  <a id="reading-method-capi_308279c8d539fe6b"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.psa_random_set_prediction_resistance`](../../docs/core_catalog/bindings/crypto.lm2#L22787)

  Включите или отключите сопротивление прогнозированию в генераторе случайных чисел PSA.

  **Результат:** #PSA_SUCCESS Генератор случайных чисел PSA активен, а сопротивление прогнозированию изменено на желаемый вариант.
  #PSA_ERROR_BAD_STATE Генератор случайных чисел PSA не активен.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  PSA использует внешний генератор случайных чисел, поскольку включена опция компиляции #MBEDTLS_PSA_CRYPTO_EXTERNAL_RNG.
  Или генератор случайных чисел имеет только энергонезависимое начальное значение, но не имеет источника энтропии, и запрошена устойчивость к прогнозированию.

  **Форма вызова [`psa_random_set_prediction_resistance`](../../docs/core_catalog/bindings/crypto.lm2#L22787):**

  ```lm2
  crypto.mbedtls\psa_random_set_prediction_resistance(input_enabled)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Когда сопротивление прогнозированию включено, генератор случайных чисел вводит дополнительную энтропию перед каждым запросом независимо от его размера.
  Как следствие, временная компрометация состояния генератора случайных чисел сама по себе не ставит под угрозу будущие шаги.
  Более того, дублирование состояния генератора случайных чисел (поскольку запущенный instance приложения клонируется) безопасно, поскольку оно не приведет к идентичным выводам генератора случайных чисел в клонах.

  Когда сопротивление прогнозированию отключено, генератор случайных чисел периодически вводит дополнительную энтропию только в соответствии с определением
  #MBEDTLS_CTR_DRBG_RESEED_INTERVAL, если #MBEDTLS_CTR_DRBG_C включен, или #MBEDTLS_HMAC_DRBG_RESEED_INTERVAL в противном случае.

  По умолчанию прогнозируемое сопротивление отключено, хотя настройка
  #MBEDTLS_CTR_DRBG_RESEED_INTERVAL или #MBEDTLS_HMAC_DRBG_RESEED_INTERVAL — `1` удовлетворяет свойству устойчивости к прогнозированию, даже если этот параметр отключен.

  0, чтобы отключить сопротивление прогнозированию.

  включено, недействительно.

  Примечание. Эта function не действует, если включен #MBEDTLS_PSA_CRYPTO_EXTERNAL_RNG.

  Примечание. Устойчивость к прогнозированию не может быть включена, если единственным источником энтропии является энергонезависимое начальное значение, поскольку устойчивость к прогнозированию практически невозможно достичь без фактической энтропии.

  </details>

  **Реализация C:** [psa_crypto.c:8062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-8062)

  Источник: [crypto_extra.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-609) · [LMX adapter: crypto.lm2:22776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22776) · [crypto_extra.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-652) · [LMX adapter: crypto.lm2:22776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22776)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_07f3fe407b0b91ce).

  <a id="reading-method-capi_07f3fe407b0b91ce"></a>

  [По теме: Как CSPRNG и KDF готовят keys и зачем нужны nonce и salt](../read.html?doc=html/reading/keys-randomness.ru.md&lang=ru)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `context`, `p_rng` | Состояние источника случайных байтов, требуемое соответствующим callback-интерфейсом PSA/Mbed TLS. |
| `output`, `output_size`, `output_length` | Буфер для случайных байтов, его ёмкость и выходной указатель фактически записанной длины. |

- [`crypto.mbedtls_psa_external_get_random`](../../docs/core_catalog/bindings/crypto.lm2#L17900)

  function внешнего генератора случайных чисел, реализованная платформой.

  **Результат:** #PSA_SUCCESS Успех. output buffer содержит `output_size` byte случайных данных криптографического качества, а для `*output_length` установлено значение `output_size.`.
  #PSA_ERROR_INSUFFICIENT_ENTROPY Генератору случайных чисел требуется дополнительная энтропия, и нет способа получить энтропию в текущих условиях окружающей среды.
  Эта ошибка не должна возникать при нормальных обстоятельствах, поскольку эта function отвечает за получение столько энтропии, сколько ей необходимо. Однако реализации этой function могут возвращать
  #PSA_ERROR_INSUFFICIENT_ENTROPY, если нет возможности получить энтропию без блокировки на неопределенный срок.
  #PSA_ERROR_HARDWARE_FAILURE Сбой оборудования генератора случайных чисел, не описанный в #PSA_ERROR_INSUFFICIENT_ENTROPY.

  **Форма вызова [`mbedtls_psa_external_get_random`](../../docs/core_catalog/bindings/crypto.lm2#L17900):**

  ```lm2
  crypto.mbedtls\mbedtls_psa_external_get_random(input_context input_output input_output_size input_output_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Когда включена опция времени компиляции #MBEDTLS_PSA_CRYPTO_EXTERNAL_RNG, эта function заменяет энтропию Mbed TLS и модули DRBG для всей случайной генерации, запускаемой через криптоинтерфейсы PSA.

  Примечание. Этот генератор случайных чисел должен выдавать случайные числа с криптографическим качеством и высокой производительностью. Он должен предоставлять непредсказуемые числа с равномерным распределением. Реализация этой function отвечает за обеспечение достаточной энтропии в генераторе случайных чисел. Если у вас есть аппаратное обеспечение TRNG, которое работает медленно или обеспечивает неравномерный вывод, объявите его как источник энтропии с помощью mbedtls_entropy_add_source() вместо включения этой опции.

  </details>

  Источник: [crypto_extra.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-461) · [LMX adapter: crypto.lm2:17879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17879) · [crypto_extra.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-500) · [LMX adapter: crypto.lm2:17879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17879)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_da1c18af70c51ad9).

  <a id="reading-method-capi_da1c18af70c51ad9"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_psa_get_random`](../../docs/core_catalog/bindings/crypto.lm2#L11872)

  function генератора случайных чисел для подсистемы PSA.

  **Результат:** `0` при успехе.
  При ошибке — `MBEDTLS_ERR_ENTROPY_xxx`, `MBEDTLS_ERR_PLATFORM_xxx`,
  `MBEDTLS_ERR_CTR_DRBG_xxx` или `MBEDTLS_ERR_HMAC_DRBG_xxx`.

  **Форма вызова [`mbedtls_psa_get_random`](../../docs/core_catalog/bindings/crypto.lm2#L11872):**

  ```lm2
  crypto.mbedtls\mbedtls_psa_get_random(input_p_rng input_output input_output_size)
  ```

  <a id="worked-capi_dc98c576d164b73a"></a>
  **Пример на LMX · `mbedtls_psa_get_random`**

  Проверим, успешно ли завершился вызов `mbedtls_psa_get_random`.

  ```lm2
  int:
      status := crypto.mbedtls\mbedtls_psa_get_random(p_rng output output_size)
      succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function подходит в качестве parameter function генератора случайных чисел `f_rng` многих function `mbedtls_xxx`.

  Реализация этой function зависит от конфигурации библиотеки.

  output_size byte.

  function-оболочка, позволяющая классическому API использовать вызовы PSA RNG.

  `mbedtls_psa_get_random(MBEDTLS_PSA_RANDOM_STATE, ...)`  `psa_generate_random(...)`. parameter состояния игнорируется, поскольку PSA API  не поддерживает передачу явного состояния.

  Примечание. Эту function можно использовать только в том случае, если криптоподсистема PSA активна.
  Это означает, что вы должны вызывать psa_crypto_init() перед любым вызовом этой function и не должны вызывать эту function после вызова mbedtls_psa_crypto_free().

  </details>

  **Реализация C:** [psa_util.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_util.c&lang=ru#line-348)

  Источник: [psa_util.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_util.c&lang=ru#line-342) · [psa_util.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpsa_util.h&lang=ru#line-26) · [LMX adapter: crypto.lm2:11857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11857)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_dc98c576d164b73a).

  <a id="reading-method-capi_dc98c576d164b73a"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

<a id="purpose-keys"></a>
## Хранение и параметры ключей

Атрибуты ключа задают алгоритм, размер, разрешённые применения и время жизни; импорт и экспорт работают с его представлением.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `attributes`, `key`, `key_id`, `handle` | `attributes` хранит метаданные ключа; ID ключа/`handle` выбирает ключ, чьи свойства запрашиваются. |
| `data`, `data_size`, `data_length`, `lifetime`, `slot_number` | Выходы получают параметры группы или сведения о хранилище ключа. `data_size` — ёмкость в байтах, `data_length` — записанная длина. |
| `f`, `modes`, `types`, `oid`, `desc`, `stats` | APR crypto context `f` определяет доступные `modes`/`types`; `oid` преобразуется в описание `desc`. `stats` принимает статистику PSA. |

- [`crypto.crypto_get_block_key_modes`](../../docs/core_catalog/bindings/crypto.lm2#L312)

  Получите hash table ключевых режимов, связанную с именем режима и pointer на apr_crypto_block_key_mode_t, который, в свою очередь, начинается с integer.

  **Результат:** APR_SUCCESS для успеха

  **Форма вызова [`apr_crypto_get_block_key_modes`](../../docs/core_catalog/bindings/crypto.lm2#L312):**

  ```lm2
  crypto.apr_util\crypto_get_block_key_modes(input_modes input_f)
  ```

  **Реализация C:** [apr_crypto.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-421)

  Источник: [apr_crypto.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-285) · [LMX adapter: crypto.lm2:302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-302) · [apr_crypto.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-294) · [LMX adapter: crypto.lm2:302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-302)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_1287284031c59b07).

  <a id="reading-method-capi_1287284031c59b07"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`crypto.crypto_get_block_key_types`](../../docs/core_catalog/bindings/crypto.lm2#L326)

  Получите hash table type ключей, основанную на имени type и pointer на apr_crypto_block_key_type_t, который, в свою очередь, начинается с integer.

  **Результат:** APR_SUCCESS для успеха

  **Форма вызова [`apr_crypto_get_block_key_types`](../../docs/core_catalog/bindings/crypto.lm2#L326):**

  ```lm2
  crypto.apr_util\crypto_get_block_key_types(input_types input_f)
  ```

  **Реализация C:** [apr_crypto.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-406)

  Источник: [apr_crypto.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-273) · [LMX adapter: crypto.lm2:316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-316) · [apr_crypto.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-282) · [LMX adapter: crypto.lm2:316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-316)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_34fe1c2bd4bccf18).

  <a id="reading-method-capi_34fe1c2bd4bccf18"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`crypto.mbedtls_oid_get_extended_key_usage`](../../docs/core_catalog/bindings/crypto.lm2#L12007)

  Перевести расширенное использование ключа OID в описание

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_OID_NOT_FOUND.

  **Форма вызова [`mbedtls_oid_get_extended_key_usage`](../../docs/core_catalog/bindings/crypto.lm2#L12007):**

  ```lm2
  crypto.mbedtls\mbedtls_oid_get_extended_key_usage(input_oid input_desc)
  ```

  **Реализация через макрос:** [oid.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-350) · [тело макроса: oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-82)

  Источник: [oid.h:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-664) · [LMX adapter: crypto.lm2:11990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11990) · [oid.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-672) · [LMX adapter: crypto.lm2:11990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11990)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_50c33fcb7711d644).

  <a id="reading-method-capi_50c33fcb7711d644"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_psa_get_stats`](../../docs/core_catalog/bindings/crypto.lm2#L22416)

  Получите статистику потребления ресурсов, связанных с хранилищем ключей PSA.

  **Форма вызова [`mbedtls_psa_get_stats`](../../docs/core_catalog/bindings/crypto.lm2#L22416):**

  ```lm2
  crypto.mbedtls\mbedtls_psa_get_stats(input_stats)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Когда Mbed TLS построен как часть службы с изоляцией между приложением и хранилищем ключей, служба может предоставлять или не предоставлять эту function.

  </details>

  **Реализация C:** [psa_crypto_slot_management.c:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto_slot_management.c&lang=ru#line-1097)

  Источник: [crypto_extra.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-274) · [LMX adapter: crypto.lm2:22410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22410) · [crypto_extra.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-281) · [LMX adapter: crypto.lm2:22410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22410)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b396f17e8d85c3cc).

  <a id="reading-method-capi_b396f17e8d85c3cc"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_psa_platform_get_builtin_key`](../../docs/core_catalog/bindings/crypto.lm2#L11606)

  function платформы для получения местоположения и номера слота встроенного ключа.

  **Результат:** #PSA_SUCCESS Запрошенный идентификатор ключа обозначает встроенный ключ.
  В конфигурации с несколькими приложениями запрошенному владельцу разрешен доступ к нему.
  #PSA_ERROR_DOES_NOT_EXIST Запрошенный идентификатор ключа не является встроенным ключом, известным этой function. Если в storage ключей существует ключ с этим идентификатором, будут использованы данные из storage.
  (любая другая ошибка) Любая другая ошибка передается function, запросившей ключ.
  К частым ошибкам относятся:
  - #PSA_ERROR_NOT_PERMITTED: ключ существует, но запрошенному владельцу не разрешен доступ к нему.

  **Форма вызова [`mbedtls_psa_platform_get_builtin_key`](../../docs/core_catalog/bindings/crypto.lm2#L11606):**

  ```lm2
  crypto.mbedtls\mbedtls_psa_platform_get_builtin_key(input_key_id input_lifetime input_slot_number)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Должна быть предусмотрена реализация этой function для конкретного приложения, если
  #MBEDTLS_PSA_CRYPTO_BUILTIN_KEYS включен. Обычно это предоставляется как часть образа системы платформы.

  #MBEDTLS_SVC_KEY_ID_GET_KEY_ID(`key_id`) должен находиться в диапазоне от
  От #MBEDTLS_PSA_KEY_ID_BUILTIN_MIN до #MBEDTLS_PSA_KEY_ID_BUILTIN_MAX.

  В конфигурации с несколькими приложениями (определен `MBEDTLS_PSA_CRYPTO_KEY_ID_ENCODES_OWNER`) эта function должна проверять, разрешено ли #MBEDTLS_SVC_KEY_ID_GET_OWNER_ID(`key_id`)
   использовать данный ключ.

  </details>

  Источник: [crypto_extra.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-702) · [LMX adapter: crypto.lm2:11586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11586) · [crypto_extra.h:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-746) · [LMX adapter: crypto.lm2:11586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11586)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_360db81ae8f258fa).

  <a id="reading-method-capi_360db81ae8f258fa"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_svc_key_id_is_null`](../../docs/core_catalog/bindings/crypto.lm2#L10463)

  Проверьте, является ли идентификатор ключа нулевым.

  **Результат:** Ненулевое значение, если идентификатор ключа равен нулю, в противном случае — ноль.

  **Форма вызова [`mbedtls_svc_key_id_is_null`](../../docs/core_catalog/bindings/crypto.lm2#L10463):**

  ```lm2
  crypto.mbedtls\mbedtls_svc_key_id_is_null(input_key)
  ```

  **Реализация в заголовке — варианты исходников:** [crypto_values.h:2473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_values.h&lang=ru#line-2473) · [LMX adapter: crypto.lm2:10456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10456) · [crypto_values.h:2516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_values.h&lang=ru#line-2516) · [LMX adapter: crypto.lm2:10456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10456)

  Источник: [crypto_values.h:2467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_values.h&lang=ru#line-2467) · [LMX adapter: crypto.lm2:10456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10456) · [crypto_values.h:2473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_values.h&lang=ru#line-2473) · [LMX adapter: crypto.lm2:10456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10456)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3a0af4db5208e93b).

  <a id="reading-method-capi_3a0af4db5208e93b"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.psa_get_key_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L21542)

  Получите политику алгоритма из ключевых атрибутов.

  **Результат:** Алгоритм хранится в structure атрибутов.

  **Форма вызова [`psa_get_key_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L21542):**

  ```lm2
  crypto.mbedtls\psa_get_key_algorithm(input_attributes)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function можно объявить как `static` (т.е. без внешней связи). Эту function можно предоставить как макрос, подобный function, но в этом случае она должна вычислить свой argument ровно один раз.

  </details>

  **Реализация в заголовке:** [crypto_struct.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=ru#line-413) · [LMX adapter: crypto.lm2:21535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21535)

  Источник: [crypto.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-293) · [LMX adapter: crypto.lm2:21535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21535) · [crypto.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-303) · [LMX adapter: crypto.lm2:21535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21535)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0008358dd250b106).

  <a id="reading-method-capi_0008358dd250b106"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_get_key_attributes`](../../docs/core_catalog/bindings/crypto.lm2#L11557)

  Получить атрибуты ключа.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Фрагмент исходного примера:**

  ```c
   * function demonstrates how each piece can be recovered from (key, alg).
   */
  static void aead_info(psa_key_id_t key, psa_algorithm_t alg)
  {
      psa_key_attributes_t attr = PSA_KEY_ATTRIBUTES_INIT;
      (void) psa_get_key_attributes(key, &attr);
      psa_key_type_t key_type = psa_get_key_type(&attr);
      size_t key_bits = psa_get_key_bits(&attr);
      psa_algorithm_t base_alg = PSA_ALG_AEAD_WITH_DEFAULT_LENGTH_TAG(alg);
      size_t tag_len = PSA_AEAD_TAG_LENGTH(key_type, key_bits, alg);

      const char *type_str = key_type == PSA_KEY_TYPE_AES ? "AES"
                           : key_type == PSA_KEY_TYPE_CHACHA20 ? "Chacha"
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`psa_get_key_attributes`](../../docs/core_catalog/bindings/crypto.lm2#L11557):**

  ```lm2
  crypto.mbedtls\psa_get_key_attributes(input_key input_attributes)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function сначала сбрасывает structure атрибутов, как и в случае с psa_reset_key_attributes(). Затем он копирует атрибуты данного ключа в данную structure атрибутов.

  Получите все общедоступные атрибуты ключа.

  Примечание. Эта function может выделять memory или другие ресурсы.
  После того как вы вызвали эту function для structure атрибутов, вы должны вызвать psa_reset_key_attributes(), чтобы освободить эти ресурсы.

  </details>

  **Реализация C:** [psa_crypto.c:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-1430)

  Источник: [psa_crypto.c:1428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-1428) · [crypto.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-365) · [LMX adapter: crypto.lm2:11542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11542)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_114826106d358049).

  <a id="reading-method-capi_114826106d358049"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_get_key_bits`](../../docs/core_catalog/bindings/crypto.lm2#L21617)

  Получите размер ключа из ключевых атрибутов.

  **Результат:** Размер ключа, хранящийся в structure атрибута, в bit.

  **Фрагмент исходного примера:**

  ```c
  static void aead_info(psa_key_id_t key, psa_algorithm_t alg)
  {
      psa_key_attributes_t attr = PSA_KEY_ATTRIBUTES_INIT;
      (void) psa_get_key_attributes(key, &attr);
      psa_key_type_t key_type = psa_get_key_type(&attr);
      size_t key_bits = psa_get_key_bits(&attr);
      psa_algorithm_t base_alg = PSA_ALG_AEAD_WITH_DEFAULT_LENGTH_TAG(alg);
      size_t tag_len = PSA_AEAD_TAG_LENGTH(key_type, key_bits, alg);

      const char *type_str = key_type == PSA_KEY_TYPE_AES ? "AES"
                           : key_type == PSA_KEY_TYPE_CHACHA20 ? "Chacha"
                           : "???";
      const char *base_str = base_alg == PSA_ALG_GCM ? "GCM"
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`psa_get_key_bits`](../../docs/core_catalog/bindings/crypto.lm2#L21617):**

  ```lm2
  crypto.mbedtls\psa_get_key_bits(input_attributes)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function можно объявить как `static` (т.е. без внешней связи). Эту function можно предоставить как макрос, подобный function, но в этом случае она должна вычислить свой argument ровно один раз.

  </details>

  **Реализация в заголовке:** [crypto_struct.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=ru#line-441) · [LMX adapter: crypto.lm2:21610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21610)

  Источник: [crypto.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-353) · [LMX adapter: crypto.lm2:21610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21610) · [crypto.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-363) · [LMX adapter: crypto.lm2:21610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21610)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3415b31f41f77440).

  <a id="reading-method-capi_3415b31f41f77440"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_get_key_domain_parameters`](../../docs/core_catalog/bindings/crypto.lm2#L13489)

  Получите parameter домена для ключа.

  **Результат:** #PSA_SUCCESS \emptydescription

  **Форма вызова [`psa_get_key_domain_parameters`](../../docs/core_catalog/bindings/crypto.lm2#L13489):**

  ```lm2
  crypto.mbedtls\psa_get_key_domain_parameters(input_attributes input_data input_data_size input_data_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: Mbed TLS больше не поддерживает никакие parameter домена.
  Эта function всегда имеет пустой вывод и будет удалена в будущей версии библиотеки.

  </details>

  **Реализация в заголовке:** [crypto_compat.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_compat.h&lang=ru#line-206) · [LMX adapter: crypto.lm2:13476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13476)

  Источник: [crypto_compat.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_compat.h&lang=ru#line-192) · [LMX adapter: crypto.lm2:13476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13476) · [crypto_compat.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_compat.h&lang=ru#line-206) · [LMX adapter: crypto.lm2:13476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13476)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e2aff8b879fbd621).

  <a id="reading-method-capi_e2aff8b879fbd621"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_get_key_enrollment_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L21549)

  Получите политику алгоритма регистрации из ключевых атрибутов.

  **Результат:** Алгоритм регистрации хранится в structure атрибутов.

  **Форма вызова [`psa_get_key_enrollment_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L21549):**

  ```lm2
  crypto.mbedtls\psa_get_key_enrollment_algorithm(input_attributes)
  ```

  **Реализация в заголовке:** [crypto_extra.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-100) · [LMX adapter: crypto.lm2:21535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21535)

  Источник: [crypto_extra.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-94) · [LMX adapter: crypto.lm2:21535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21535) · [crypto_extra.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-100) · [LMX adapter: crypto.lm2:21535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21535)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_48abba759adff268).

  <a id="reading-method-capi_48abba759adff268"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_get_key_id`](../../docs/core_catalog/bindings/crypto.lm2#L21531)

  Получите идентификатор ключа из ключевых атрибутов.

  **Результат:** Постоянный идентификатор, хранящийся в structure атрибута.
  Это значение не указано, если structure атрибута объявляет ключ как изменчивый.

  **Форма вызова [`psa_get_key_id`](../../docs/core_catalog/bindings/crypto.lm2#L21531):**

  ```lm2
  crypto.mbedtls\psa_get_key_id(input_attributes)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function можно объявить как `static` (т.е. без внешней связи). Эту function можно предоставить как макрос, подобный function, но в этом случае она должна вычислить свой argument ровно один раз.

  </details>

  **Реализация в заголовке:** [crypto_struct.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=ru#line-350) · [LMX adapter: crypto.lm2:21523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21523)

  Источник: [crypto.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-199) · [LMX adapter: crypto.lm2:21523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21523) · [crypto.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-211) · [LMX adapter: crypto.lm2:21523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21523)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ed98d8deed84af08).

  <a id="reading-method-capi_ed98d8deed84af08"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_get_key_lifetime`](../../docs/core_catalog/bindings/crypto.lm2#L21560)

  Получите lifetime по ключевым атрибутам.

  **Результат:** Значение lifetime, хранящееся в structure атрибута.

  **Форма вызова [`psa_get_key_lifetime`](../../docs/core_catalog/bindings/crypto.lm2#L21560):**

  ```lm2
  crypto.mbedtls\psa_get_key_lifetime(input_attributes)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function можно объявить как `static` (т.е. без внешней связи). Эту function можно предоставить как макрос, подобный function, но в этом случае она должна вычислить свой argument ровно один раз.

  </details>

  **Реализация в заголовке:** [crypto_struct.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=ru#line-377) · [LMX adapter: crypto.lm2:21553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21553)

  Источник: [crypto.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-214) · [LMX adapter: crypto.lm2:21553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21553) · [crypto.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-224) · [LMX adapter: crypto.lm2:21553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21553)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_380511cdc0eb3f2d).

  <a id="reading-method-capi_380511cdc0eb3f2d"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_get_key_slot_number`](../../docs/core_catalog/bindings/crypto.lm2#L13471)

  Получите номер слота, в котором хранится ключ.

  **Результат:** #PSA_SUCCESS Ключ расположен в защищенном элементе, а `*slot_number` указывает номер слота, в котором он содержится.
  #PSA_ERROR_NOT_PERMITTED Вызывающему абоненту не разрешено запрашивать номер слота.
  Mbed TLS в настоящее время не возвращает эту ошибку.
  #PSA_ERROR_INVALID_ARGUMENT Ключ не находится в защищенном элементе.

  **Форма вызова [`psa_get_key_slot_number`](../../docs/core_catalog/bindings/crypto.lm2#L13471):**

  ```lm2
  crypto.mbedtls\psa_get_key_slot_number(input_attributes input_slot_number)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Номер слота определяется только для ключей, которые хранятся в защищенном элементе.

  Эта информация полезна только в том случае, если элемент безопасности не полностью управляется с помощью криптографии PSA API. Драйвер элемента безопасности должен решить, как номера слотов PSA сопоставляются с любым другим интерфейсом, который может иметь элемент безопасности.

  </details>

  **Реализация C:** [psa_crypto.c:1456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-1456)

  Источник: [crypto_extra.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-108) · [LMX adapter: crypto.lm2:13460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13460) · [crypto_extra.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-130) · [LMX adapter: crypto.lm2:13460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13460)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_97b8b9f83e47237b).

  <a id="reading-method-capi_97b8b9f83e47237b"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_get_key_type`](../../docs/core_catalog/bindings/crypto.lm2#L21571)

  Получите type ключа из ключевых атрибутов.

  **Результат:** type ключа, хранящийся в structure атрибута.

  **Фрагмент исходного примера:**

  ```c
   */
  static void aead_info(psa_key_id_t key, psa_algorithm_t alg)
  {
      psa_key_attributes_t attr = PSA_KEY_ATTRIBUTES_INIT;
      (void) psa_get_key_attributes(key, &attr);
      psa_key_type_t key_type = psa_get_key_type(&attr);
      size_t key_bits = psa_get_key_bits(&attr);
      psa_algorithm_t base_alg = PSA_ALG_AEAD_WITH_DEFAULT_LENGTH_TAG(alg);
      size_t tag_len = PSA_AEAD_TAG_LENGTH(key_type, key_bits, alg);

      const char *type_str = key_type == PSA_KEY_TYPE_AES ? "AES"
                           : key_type == PSA_KEY_TYPE_CHACHA20 ? "Chacha"
                           : "???";
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`psa_get_key_type`](../../docs/core_catalog/bindings/crypto.lm2#L21571):**

  ```lm2
  crypto.mbedtls\psa_get_key_type(input_attributes)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function можно объявить как `static` (т.е. без внешней связи). Эту function можно предоставить как макрос, подобный function, но в этом случае она должна вычислить свой argument ровно один раз.

  </details>

  **Реализация в заголовке:** [crypto_struct.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=ru#line-425) · [LMX adapter: crypto.lm2:21564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21564)

  Источник: [crypto.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-341) · [LMX adapter: crypto.lm2:21564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21564) · [crypto.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-351) · [LMX adapter: crypto.lm2:21564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21564)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e05df7dde1aac9a1).

  <a id="reading-method-capi_e05df7dde1aac9a1"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_get_key_usage_flags`](../../docs/core_catalog/bindings/crypto.lm2#L21582)

  Получите flag использования из ключевых атрибутов.

  **Результат:** flag использования хранятся в structure атрибутов.

  **Форма вызова [`psa_get_key_usage_flags`](../../docs/core_catalog/bindings/crypto.lm2#L21582):**

  ```lm2
  crypto.mbedtls\psa_get_key_usage_flags(input_attributes)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function можно объявить как `static` (т.е. без внешней связи). Эту function можно предоставить как макрос, подобный function, но в этом случае она должна вычислить свой argument ровно один раз.

  </details>

  **Реализация в заголовке:** [crypto_struct.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=ru#line-401) · [LMX adapter: crypto.lm2:21575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21575)

  Источник: [crypto.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-246) · [LMX adapter: crypto.lm2:21575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21575) · [crypto.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-256) · [LMX adapter: crypto.lm2:21575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21575)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0809f35f1fac463b).

  <a id="reading-method-capi_0809f35f1fac463b"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_key_handle_is_null`](../../docs/core_catalog/bindings/crypto.lm2#L21008)

  Проверьте, является ли handle нулевым.

  **Результат:** Ненулевое значение, если handle имеет значение null, и ноль в противном случае.

  **Форма вызова [`psa_key_handle_is_null`](../../docs/core_catalog/bindings/crypto.lm2#L21008):**

  ```lm2
  crypto.mbedtls\psa_key_handle_is_null(input_handle)
  ```

  **Реализация в заголовке:** [crypto_compat.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_compat.h&lang=ru#line-41) · [LMX adapter: crypto.lm2:21001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21001)

  Источник: [crypto_compat.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_compat.h&lang=ru#line-35) · [LMX adapter: crypto.lm2:21001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21001) · [crypto_compat.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_compat.h&lang=ru#line-41) · [LMX adapter: crypto.lm2:21001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21001)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_72f6dfe1f4d67421).

  <a id="reading-method-capi_72f6dfe1f4d67421"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_key_id_is_builtin`](../../docs/core_catalog/bindings/crypto.lm2#L21034)

  Проверьте, принадлежит ли идентификатор ключа встроенному диапазону ключей.

  **Результат:** 1 Идентификатор ключа является встроенным идентификатором ключа.
  0 Идентификатор ключа не является встроенным идентификатором ключа.

  **Форма вызова [`psa_key_id_is_builtin`](../../docs/core_catalog/bindings/crypto.lm2#L21034):**

  ```lm2
  crypto.mbedtls\psa_key_id_is_builtin(input_key_id)
  ```

  <a id="worked-capi_6d432b0170e1b2c7"></a>
  **Пример на LMX · `psa_key_id_is_builtin`**

  Сохраним ответ `psa_key_id_is_builtin` и отметим его в счётчике истинных ответов.

  ```lm2
  int:
      matches := 0, flag := crypto.mbedtls\psa_key_id_is_builtin(key_id)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [crypto_extra.h:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-696) · [LMX adapter: crypto.lm2:21027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21027)

  Источник: [crypto_extra.h:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-687) · [LMX adapter: crypto.lm2:21027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21027) · [crypto_extra.h:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-696) · [LMX adapter: crypto.lm2:21027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21027)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6d432b0170e1b2c7).

  <a id="reading-method-capi_6d432b0170e1b2c7"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `attributes`, `key`, `key_id`, `source_key`, `target_key`, `handle` | `attributes` задаёт новый или импортируемый ключ. `source_key` — исходный ID; `target_key`/`key`/`handle` принимает созданный ID там, где параметр является выходным указателем. |
| `data`, `data_size`, `data_length` | Import читает байты ключа; export заполняет буфер с `data_size` байтов и сообщает `data_length`. |
| `custom`, `custom_data`, `custom_data_length`, `params`, `params_data_length` | Дополнительные параметры generation передаются в формате выбранного алгоритма с отдельной длиной в байтах. |
| `id1`, `id2`, `unused`, `usage_flags` | ID сравниваются как идентификаторы ключа/владельца; `usage_flags` задаёт разрешённые операции. |
| APR: `key`, `rec`, `f`, `p` | `rec` описывает создаваемый ключ, `f` выбирает crypto context, `p` — pool; `key` принимает объект APR `key`. |

- [`crypto.crypto_key`](../../docs/core_catalog/bindings/crypto.lm2#L275)

  Создайте ключ на основе предоставленного секретного кода или фразы-пароля. Ключ очищается при очистке context и может быть повторно использован в нескольких операциях шифрования или дешифрования.

  **Результат:** Возвращает APR_ENOKEY, если парольная фраза отсутствует или пуста, или если при создании ключа произошла внутренняя ошибка. APR_ENOCIPHER, если type или режим не поддерживается конкретной серверной частью. APR_EKEYTYPE, если type ключа неизвестен. APR_EPADDING, если заполнение было запрошено, но не поддерживается.
  APR_ENOTIMPL, если не реализовано.

  **Форма вызова [`apr_crypto_key`](../../docs/core_catalog/bindings/crypto.lm2#L275):**

  ```lm2
  crypto.apr_util\crypto_key(input_key input_rec input_f input_p)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Если *key — NULL, из пула будет создан apr_crypto_key_t. Если
  *ключ не NULL, *ключ должен указывать на ранее созданную structure.

  </details>

  **Реализация C:** [apr_crypto.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-443)

  Источник: [apr_crypto.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-297) · [LMX adapter: crypto.lm2:258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-258) · [apr_crypto.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-313) · [LMX adapter: crypto.lm2:258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-258)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_e6b57c375184449b).

  <a id="reading-method-capi_e6b57c375184449b"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`crypto.mbedtls_key_owner_id_equal`](../../docs/core_catalog/bindings/crypto.lm2#L10303)

  Сравните два идентификатора владельца ключа.

  **Результат:** Ненулевое значение, если два идентификатора владельца ключа равны, в противном случае — ноль.

  **Форма вызова [`mbedtls_key_owner_id_equal`](../../docs/core_catalog/bindings/crypto.lm2#L10303):**

  ```lm2
  crypto.mbedtls\mbedtls_key_owner_id_equal(input_id1 input_id2)
  ```

  **Реализация в заголовке:** [crypto_platform.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_platform.h&lang=ru#line-57) · [LMX adapter: crypto.lm2:10295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10295)

  Источник: [crypto_platform.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_platform.h&lang=ru#line-50) · [LMX adapter: crypto.lm2:10295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10295) · [crypto_platform.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_platform.h&lang=ru#line-57) · [LMX adapter: crypto.lm2:10295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10295)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2856c5b742064b40).

  <a id="reading-method-capi_2856c5b742064b40"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_psa_register_se_key`](../../docs/core_catalog/bindings/crypto.lm2#L21606)

  Зарегистрируйте ключ, который уже присутствует в защищенном элементе.

  **Результат:** #PSA_SUCCESS Ключ успешно зарегистрирован.
  Обратите внимание, что в зависимости от конструкции драйвера это может гарантировать, а может и не гарантировать, что ключ действительно существует в назначенном слоте и совместим с указанными атрибутами.
  #PSA_ERROR_ALREADY_EXISTS Уже существует ключ с идентификатором, указанным в
  #PSA_ERROR_NOT_SUPPORTED Драйвер защищенного элемента для указанного срока действия не поддерживает регистрацию ключа.
  #PSA_ERROR_INVALID_ARGUMENT Идентификатор в `attributes` недействителен, то есть идентификатор не находится в пользовательском диапазоне, или
  #PSA_ERROR_NOT_PERMITTED Вызывающий абонент не авторизован для регистрации указанного слота ключа.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_INSUFFICIENT_STORAGE \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`mbedtls_psa_register_se_key`](../../docs/core_catalog/bindings/crypto.lm2#L21606):**

  ```lm2
  crypto.mbedtls\mbedtls_psa_register_se_key(input_attributes)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ключ должен находиться в защищенном элементе, обозначенном field срока действия в `attributes`, в слоте, заданном с помощью psa_set_key_slot_number() в structure атрибута.
  Эта function делает ключ доступным через идентификатор ключа, указанный в `attributes.`.

  атрибуты.
  Атрибуты указывают lifetime, которое не находится в защищенном элементе, или в `attributes` не указан номер слота, или указанный номер слота недействителен.

  </details>

  **Реализация C:** [psa_crypto.c:2168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-2168)

  Источник: [crypto_extra.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-177) · [LMX adapter: crypto.lm2:21586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21586) · [crypto_extra.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-225) · [LMX adapter: crypto.lm2:21586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21586)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_17204c5a05764cda).

  <a id="reading-method-capi_17204c5a05764cda"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_svc_key_id_equal`](../../docs/core_catalog/bindings/crypto.lm2#L10452)

  Сравните два ключевых идентификатора.

  **Результат:** Ненулевое значение, если два идентификатора ключа равны, в противном случае — ноль.

  **Форма вызова [`mbedtls_svc_key_id_equal`](../../docs/core_catalog/bindings/crypto.lm2#L10452):**

  ```lm2
  crypto.mbedtls\mbedtls_svc_key_id_equal(input_id1 input_id2)
  ```

  **Реализация в заголовке — варианты исходников:** [crypto_values.h:2461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_values.h&lang=ru#line-2461) · [LMX adapter: crypto.lm2:10444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10444) · [crypto_values.h:2503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_values.h&lang=ru#line-2503) · [LMX adapter: crypto.lm2:10444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10444)

  Источник: [crypto_values.h:2454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_values.h&lang=ru#line-2454) · [LMX adapter: crypto.lm2:10444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10444) · [crypto_values.h:2461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_values.h&lang=ru#line-2461) · [LMX adapter: crypto.lm2:10444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10444)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2d8d2f0ed911306f).

  <a id="reading-method-capi_2d8d2f0ed911306f"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_svc_key_id_make`](../../docs/core_catalog/bindings/crypto.lm2#L20730)

  Утилита для инициализации идентификатора ключа во время выполнения.

  **Форма вызова [`mbedtls_svc_key_id_make`](../../docs/core_catalog/bindings/crypto.lm2#L20730):**

  ```lm2
  crypto.mbedtls\mbedtls_svc_key_id_make(input_unused input_key_id)
  ```

  **Реализация в заголовке — варианты исходников:** [crypto_values.h:2446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_values.h&lang=ru#line-2446) · [LMX adapter: crypto.lm2:20722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20722) · [crypto_values.h:2489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_values.h&lang=ru#line-2489) · [LMX adapter: crypto.lm2:20722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20722)

  Источник: [crypto_values.h:2441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_values.h&lang=ru#line-2441) · [LMX adapter: crypto.lm2:20722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20722) · [crypto_values.h:2446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_values.h&lang=ru#line-2446) · [LMX adapter: crypto.lm2:20722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20722)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d339486c2b186c34).

  <a id="reading-method-capi_d339486c2b186c34"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.psa_clear_key_slot_number`](../../docs/core_catalog/bindings/crypto.lm2#L22605)

  Удалите атрибут номера слота из structure ключевых атрибутов.

  **Форма вызова [`psa_clear_key_slot_number`](../../docs/core_catalog/bindings/crypto.lm2#L22605):**

  ```lm2
  crypto.mbedtls\psa_clear_key_slot_number(input_attributes)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function отменяет действие psa_set_key_slot_number().

  </details>

  **Реализация в заголовке:** [crypto_extra.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-171) · [LMX adapter: crypto.lm2:22600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22600)

  Источник: [crypto_extra.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-165) · [LMX adapter: crypto.lm2:22600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22600) · [crypto_extra.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-171) · [LMX adapter: crypto.lm2:22600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22600)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7ba8dea76774ea30).

  <a id="reading-method-capi_7ba8dea76774ea30"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_copy_key`](../../docs/core_catalog/bindings/crypto.lm2#L11514)

  Сделайте копию ключа.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_INVALID_HANDLE
  #PSA_ERROR_ALREADY_EXISTS Это попытка создать постоянный ключ, и постоянный ключ с данным идентификатором уже существует.
  #PSA_ERROR_INVALID_ARGUMENT lifetime или идентификатор в `attributes` недействительны, или ограничения политики для источника указаны в
  #PSA_ERROR_NOT_PERMITTED Исходный ключ не имеет flag использования #PSA_KEY_USAGE_COPY, либо исходный ключ не подлежит экспорту, а его срок действия не позволяет скопировать его в течение срока действия целевого объекта.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_INSUFFICIENT_STORAGE \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_copy_key`](../../docs/core_catalog/bindings/crypto.lm2#L11514):**

  ```lm2
  crypto.mbedtls\psa_copy_key(input_source_key input_attributes input_target_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Скопируйте ключевой материал из одного места в другое.

  Эта function в первую очередь полезна для копирования ключа из одного места в другое, поскольку она заполняет ключ, используя материал из другого ключа, который может иметь другое lifetime.

  Эту function можно использовать для передачи ключа другой стороне при условии соблюдения определенных реализацией ограничений на совместное использование ключей.

  Политика исходного ключа должна иметь flag использования.
  Набор #PSA_KEY_USAGE_COPY.
  Этого flag достаточно, чтобы разрешить копирование, если у ключа есть lifetime.
  #PSA_KEY_LIFETIME_VOLATILE или #PSA_KEY_LIFETIME_PERSISTENT.
  Некоторые элементы безопасности не предоставляют возможности скопировать ключ без возможности его извлечения из элемента безопасности. Если ключ находится в таком защищенном элементе, то ключ должен иметь оба flag использования.
  #PSA_KEY_USAGE_COPY и #PSA_KEY_USAGE_EXPORT, чтобы сделать копию ключа за пределами защищенного элемента.

  Полученный ключ можно использовать только таким образом, который соответствует как политике исходного ключа, так и политике, указанной в parameter `attributes`:
  - flag использования результирующего ключа являются побитовыми flag использования исходной политики и flag использования в `attributes.`.
  - Если оба допускают один и тот же алгоритм или политику алгоритма на основе подстановочных знаков, результирующий ключ имеет ту же политику алгоритма.
  - Если одна из политик разрешает использование алгоритма, а другая политика разрешает политику алгоритма на основе подстановочных знаков, включающую этот алгоритм, результирующий ключ разрешает тот же алгоритм.
  - Если политики не допускают использования какого-либо общего алгоритма, эта function завершается с ошибкой со статусом #PSA_ERROR_INVALID_ARGUMENT.

  Влияние этой function на атрибуты, определенные реализацией, определяется реализацией.

  0 при сбое.

  source_key недействителен.
  атрибуты несовместимы, или атрибуты указывают type или размер ключа, который не соответствует атрибутам исходного ключа.

  </details>

  **Реализация C:** [psa_crypto.c:2214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-2214)

  Источник: [crypto.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-439) · [LMX adapter: crypto.lm2:11487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11487) · [crypto.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-527) · [LMX adapter: crypto.lm2:11487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11487)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_56379ca82025008b).

  <a id="reading-method-capi_56379ca82025008b"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_export_key`](../../docs/core_catalog/bindings/crypto.lm2#L11633)

  Экспортируйте ключ в двоичном format.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED Ключ не имеет flag #PSA_KEY_USAGE_EXPORT.
  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_BUFFER_TOO_SMALL Размер buffer `data` слишком мал. Вы можете определить достаточный размер buffer, вызвав
  #PSA_EXPORT_KEY_OUTPUT_SIZE(`type`, `bits`)
  , где `type` — type ключа, а `bits` — размер ключа в bit.
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_export_key`](../../docs/core_catalog/bindings/crypto.lm2#L11633):**

  ```lm2
  crypto.mbedtls\psa_export_key(input_key input_data input_data_size input_data_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вывод этой function можно передать в psa_import_key() для создания эквивалентного object.

  Если реализация psa_import_key() поддерживает другие format, помимо указанного здесь, выходные данные psa_export_key() должны использовать указанное здесь представление, а не исходное представление.

  Для стандартных type ключей format вывода следующий:

  - Для симметричных ключей (включая ключи MAC) format являются необработанные byte ключа.
  - Для DES ключевые данные состоят из byte 8. bit четности должны быть правильными.
  - Для Triple-DES format представляет собой объединение двух или трех ключей DES.
  - Для key pair RSA (#PSA_KEY_TYPE_RSA_KEY_PAIR) format представляет собой незашифрованную кодировку DER представления, определенного PKCS\#1 (RFC 8017) as `RSAPrivateKey`, версия 0.

  ```
  RSAPrivateKey ::= SEQUENCE {
  version             INTEGER,  -- must be 0
  modulus             INTEGER,  -- n
  publicExponent      INTEGER,  -- e
  privateExponent     INTEGER,  -- d
  prime1              INTEGER,  -- p
  prime2              INTEGER,  -- q
  exponent1           INTEGER,  -- d mod (p-1)
  exponent2           INTEGER,  -- d mod (q-1)
  coefficient         INTEGER,  -- (inverse of q) mod p
  }
  ```

  - Для key pair с эллиптической кривой (type ключей). для чего
  #PSA_KEY_TYPE_IS_ECC_KEY_PAIR — true), format представляет собой представление частного значения в виде байтовой string `ceiling(m/8)`, где `m` — это размер bit, связанный с кривой, т. е. размер bit порядка field координат кривой. Эта string byte имеет прямой порядок byte для кривых Монтгомери (type кривых `PSA_ECC_FAMILY_CURVEXXX`) и обратный порядок byte для кривых Вейерштрасса (type кривых `PSA_ECC_FAMILY_SECTXXX`, `PSA_ECC_FAMILY_SECPXXX`
   и `PSA_ECC_FAMILY_BRAINPOOL_PXXX`).
  Для кривых Вейерштрасса это содержимое field `privateKey` format `ECPrivateKey`, определенного RFC 5915.  . Для кривых Монтгомери format определяется RFC 7748, , а выходные данные маскируются в соответствии с §5.
  Для искривленных кривых Эдвардса private key определяется байтовой string RFC 8032
  (a 32 для Edwards25519 и байтовой string 57 для Edwards448).
  - Для key pair key exchange Диффи-Хеллмана (type ключей, для которых
  #PSA_KEY_TYPE_IS_DH_KEY_PAIR — это правда), format представляет собой представление private key `x` в виде байтовой string с обратным порядком byte. Длина байтовой string представляет собой размер private key в byte (ведущие нули не удаляются).
  - Для public key (type ключей, для которых #PSA_KEY_TYPE_IS_PUBLIC_KEY имеет значение true) format такой же, как для psa_export_public_key().

  В политике ключа должен быть установлен flag использования #PSA_KEY_USAGE_EXPORT.

  </details>

  **Реализация C:** [psa_crypto.c:1507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-1507)

  Источник: [crypto.h:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-668) · [LMX adapter: crypto.lm2:11611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11611) · [crypto.h:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-756) · [LMX adapter: crypto.lm2:11611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11611)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_36428e07a814dc8a).

  <a id="reading-method-capi_36428e07a814dc8a"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_export_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L11651)

  Экспортируйте public key или открытую часть key pair в двоичном format.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT Ключ не является ни public key, ни key pair.
  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_BUFFER_TOO_SMALL Размер buffer `data` слишком мал. Вы можете определить достаточный размер buffer, вызвав
  #PSA_EXPORT_KEY_OUTPUT_SIZE(#PSA_KEY_TYPE_PUBLIC_KEY_OF_KEY_PAIR(`type`), `bits`)
  где `type` — type ключа, а `bits` — размер ключа в bit.
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_export_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L11651):**

  ```lm2
  crypto.mbedtls\psa_export_public_key(input_key input_data input_data_size input_data_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вывод этой function можно передать в psa_import_key(), чтобы создать object, эквивалентный public key.

  Эта спецификация поддерживает один format для каждого type ключа.
  Реализации могут поддерживать другие format, если поддерживается стандартный format. Реализации, поддерживающие другие format, должны гарантировать, что format однозначно однозначны, чтобы минимизировать риск того, что неверный ввод будет случайно интерпретирован в соответствии с другим format.

  Для стандартных type ключей format вывода следующий:
  - Для public key RSA (#PSA_KEY_TYPE_RSA_PUBLIC_KEY) используется кодировка DER представления, определенного RFC 3279 §2.3.1 as `RSAPublicKey`.

  ```
  RSAPublicKey ::= SEQUENCE {
  modulus            INTEGER,    -- n
  publicExponent     INTEGER  }  -- e
  ```

  - . Для ключей с эллиптической кривой на скрученной кривой Эдвардса (type ключей, для которых
  #PSA_KEY_TYPE_IS_ECC_PUBLIC_KEY имеет значение true, а #PSA_KEY_TYPE_ECC_GET_FAMILY возвращает #PSA_ECC_FAMILY_TWISTED_EDWARDS), public key определяется string byte RFC 8032
  (a 32 для Edwards25519, string byte 57 для Edwards448).
  - Для других public key эллиптической кривой (type ключей, для которых
  #PSA_KEY_TYPE_IS_ECC_PUBLIC_KEY — это правда), format — это несжатое представление, определенное SEC1 §2.3.3  как содержимое ECPoint.
  Пусть `m` — битовый размер, связанный с кривой, т. е. битовый размер `q` для кривой над `F_q`. Представительство состоит из:
  - byte 0x04;
  - `x_P` как байтовая string `ceiling(m/8)` с прямым порядком byte;
  - `y_P` как байтовая string `ceiling(m/8)` с прямым порядком byte.
  - Для обмена public key Диффи-Хеллмана (type ключей, для которых
  #PSA_KEY_TYPE_IS_DH_PUBLIC_KEY — это правда), format представляет собой представление public key `y = g^x mod p` в виде байтовой string с прямым порядком byte. Длина байтовой string равна длине базового простого числа `p` в byte.

  Экспорт object public key или открытой части key pair разрешен всегда, независимо от flag использования ключа.

  </details>

  **Реализация C:** [psa_crypto.c:1622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-1622)

  Источник: [crypto.h:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-761) · [LMX adapter: crypto.lm2:11611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11611) · [crypto.h:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-831) · [LMX adapter: crypto.lm2:11611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11611)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3f32d77fd54bfc62).

  <a id="reading-method-capi_3f32d77fd54bfc62"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_extend_key_usage_flags`](../../docs/core_catalog/bindings/crypto.lm2#L22636)

  **Форма вызова [`psa_extend_key_usage_flags`](../../docs/core_catalog/bindings/crypto.lm2#L22636):**

  ```lm2
  crypto.mbedtls\psa_extend_key_usage_flags(input_usage_flags)
  ```

  **Реализация в заголовке:** [crypto_struct.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=ru#line-383) · [LMX adapter: crypto.lm2:22631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22631)

  Источник: [crypto_struct.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=ru#line-383) · [LMX adapter: crypto.lm2:22631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22631)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0c6d82173d48f20e).

  <a id="reading-method-capi_0c6d82173d48f20e"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_generate_key`](../../docs/core_catalog/bindings/crypto.lm2#L13341)

  Создайте ключ или key pair.

  **Результат:** #PSA_SUCCESS Успех.
  Если ключ является постоянным, материал ключа и метаданные ключа сохраняются в постоянном storage.
  #PSA_ERROR_ALREADY_EXISTS Это попытка создать постоянный ключ, и постоянный ключ с данным идентификатором уже существует.
  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_INSUFFICIENT_ENTROPY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_INSUFFICIENT_STORAGE \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_generate_key`](../../docs/core_catalog/bindings/crypto.lm2#L13341):**

  ```lm2
  crypto.mbedtls\psa_generate_key(input_attributes input_key)
  ```

  <a id="worked-capi_5eab350cca19aac6"></a>
  **Пример на LMX · `psa_generate_key`**

  Вызовем `psa_generate_key` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :crypto.mbedtls\psa_status_t crypto.mbedtls\psa_generate_key(attributes key)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ключ генерируется случайным образом.
  Его расположение, политика использования, type и размер взяты из `attributes.`.

  Реализации должны отклонять попытку создания ключа размера 0.

  Применяются следующие соображения, относящиеся к конкретному type:
  - Для ключей RSA (#PSA_KEY_TYPE_RSA_KEY_PAIR) общедоступным показателем является 65537.
  Модуль представляет собой произведение двух вероятностных простых чисел между 2^{n-1} и 2^n, где n — размер bit, указанный в атрибутах.

  0 при сбое.

  Примечание. Эта function эквивалентна вызову psa_generate_key_custom() с пользовательскими производственными parameter #PSA_CUSTOM_KEY_PARAMETERS_INIT и `custom_data_length == 0` (т. е. `custom_data` пуст).

  </details>

  **Реализация C:** [psa_crypto.c:8361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-8361)

  Источник: [crypto.h:4199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-4199) · [LMX adapter: crypto.lm2:13322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13322) · [crypto.h:4247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-4247) · [LMX adapter: crypto.lm2:13322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13322)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5eab350cca19aac6).

  <a id="reading-method-capi_5eab350cca19aac6"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_generate_key_custom`](../../docs/core_catalog/bindings/crypto.lm2#L13287)

  Создайте ключ или key pair, используя пользовательские производственные parameter.

  **Результат:** #PSA_SUCCESS Успех.
  Если ключ является постоянным, материал ключа и метаданные ключа сохраняются в постоянном storage.
  #PSA_ERROR_ALREADY_EXISTS Это попытка создать постоянный ключ, и постоянный ключ с данным идентификатором уже существует.
  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_INSUFFICIENT_ENTROPY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_INSUFFICIENT_STORAGE \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_generate_key_custom`](../../docs/core_catalog/bindings/crypto.lm2#L13287):**

  ```lm2
  crypto.mbedtls\psa_generate_key_custom(input_attributes input_custom input_custom_data input_custom_data_length input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  См. описание psa_generate_key() для работы этой function с производственными parameter по умолчанию. Кроме того, эта function поддерживает следующие настройки производства, более подробно описанные в документации ::psa_custom_key_parameters_t:

  - RSA keys: генерация с пользовательским общедоступным показателем.

  0 при сбое.

  Примечание. Эта function является экспериментальной и может измениться в будущих младших версиях Mbed TLS.

  </details>

  **Реализация C:** [psa_crypto.c:8258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-8258)

  Источник: [crypto.h:4250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-4250) · [LMX adapter: crypto.lm2:13260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13260) · [crypto.h:4300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-4300) · [LMX adapter: crypto.lm2:13260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13260)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d3d09de78b4b7f7a).

  <a id="reading-method-capi_d3d09de78b4b7f7a"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_generate_key_ext`](../../docs/core_catalog/bindings/crypto.lm2#L13317)

  Создайте ключ или key pair, используя пользовательские производственные parameter.

  **Результат:** #PSA_SUCCESS Успех.
  Если ключ является постоянным, материал ключа и метаданные ключа сохраняются в постоянном storage.
  #PSA_ERROR_ALREADY_EXISTS Это попытка создать постоянный ключ, и постоянный ключ с данным идентификатором уже существует.
  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_INSUFFICIENT_ENTROPY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_INSUFFICIENT_STORAGE \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_generate_key_ext`](../../docs/core_catalog/bindings/crypto.lm2#L13317):**

  ```lm2
  crypto.mbedtls\psa_generate_key_ext(input_attributes input_params input_params_data_length input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  0 при сбое.

  примечание:
  Это устаревший вариант psa_key_derivation_output_key_custom().
  Это эквивалентно, за исключением того, что связанные данные переменной длины передаются в `params->data` вместо отдельного parameter.
  Эта function будет удалена в будущей версии Mbed TLS.

  </details>

  **Реализация C:** [psa_crypto.c:8349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-8349)

  Источник: [crypto.h:4312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-4312) · [LMX adapter: crypto.lm2:13292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13292) · [crypto.h:4357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-4357) · [LMX adapter: crypto.lm2:13292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13292)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f6ddab44e2b96875).

  <a id="reading-method-capi_f6ddab44e2b96875"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_import_key`](../../docs/core_catalog/bindings/crypto.lm2#L13255)

  Импортируйте ключ в двоичном format.

  **Результат:** #PSA_SUCCESS Успех.
  Если ключ является постоянным, материал ключа и метаданные ключа сохраняются в постоянном storage.
  #PSA_ERROR_ALREADY_EXISTS Это попытка создать постоянный ключ, и постоянный ключ с данным идентификатором уже существует.
  #PSA_ERROR_NOT_SUPPORTED type или размер ключа не поддерживаются ни реализацией в целом, ни в этом конкретном постоянном расположении.
  #PSA_ERROR_INVALID_ARGUMENT Атрибуты ключа в целом недопустимы, либо данные ключа отформатированы неправильно, либо размер в `attributes` ненулевой и не соответствует размеру данных ключа.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_INSUFFICIENT_STORAGE \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Фрагмент исходного примера:**

  ```c
  psa_set_key_usage_flags(&attributes, PSA_KEY_USAGE_SIGN_MESSAGE);
  psa_set_key_algorithm(&attributes, alg);
  psa_set_key_type(&attributes, PSA_KEY_TYPE_HMAC);
  psa_set_key_bits(&attributes, 8 * sizeof(key_bytes));     // optional

  status = psa_import_key(&attributes,
                          key_bytes, sizeof(key_bytes), &key);
  if (status != PSA_SUCCESS) {
      return status;
  }

  /* prepare operation */
  psa_mac_operation_t op = PSA_MAC_OPERATION_INIT;
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`psa_import_key`](../../docs/core_catalog/bindings/crypto.lm2#L13255):**

  ```lm2
  crypto.mbedtls\psa_import_key(input_attributes input_data input_data_length input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function поддерживает любой вывод psa_export_key(). Обратитесь к документации psa_export_public_key() для format public key и к документации psa_export_key() для format для других type ключей.

  Ключевые данные определяют размер ключа. Атрибуты могут дополнительно указывать размер ключа; в этом случае он должен соответствовать размеру, определенному на основе ключевых данных. Размер ключа 0 в `attributes` указывает, что размер ключа определяется исключительно данными ключа.

  Реализации должны отклонять попытку импортировать ключ размера 0.

  Эта спецификация поддерживает один format для каждого type ключа.
  Реализации могут поддерживать другие format, если поддерживается стандартный format. Реализации, поддерживающие другие format, должны гарантировать, что format однозначно однозначны, чтобы минимизировать риск того, что неверный ввод будет случайно интерпретирован в соответствии с другим format.

  buffer данных.
  Если размер ключа в `attributes` не равен нулю, он должен быть равен размеру из ошибки `data.`
  0 on.

  </details>

  **Реализация C:** [psa_crypto.c:2077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-2077)

  Источник: [crypto.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-590) · [LMX adapter: crypto.lm2:13225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13225) · [crypto.h:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-661) · [LMX adapter: crypto.lm2:13225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13225)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8a9a7e5029f3f69e).

  <a id="reading-method-capi_8a9a7e5029f3f69e"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_open_key`](../../docs/core_catalog/bindings/crypto.lm2#L11581)

  Откройте handle существующего постоянного ключа.

  **Результат:** #PSA_SUCCESS Успех. Теперь приложение может использовать значение `*handle` для доступа к ключу.
  #PSA_ERROR_INSUFFICIENT_MEMORY Реализация не имеет достаточных ресурсов для открытия ключа. Это может быть связано с достижением ограничения реализации на количество открытых ключей, количество handle открытых ключей или доступную memory.
  #PSA_ERROR_DOES_NOT_EXIST Не существует постоянного ключа с идентификатором ключа `key.`.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_PERMITTED Указанный ключ существует, но у приложения нет разрешения на доступ к нему. Обратите внимание, что эта спецификация не определяет какой-либо способ создания такого ключа, но это может быть возможно с помощью средств, специфичных для реализации.
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_open_key`](../../docs/core_catalog/bindings/crypto.lm2#L11581):**

  ```lm2
  crypto.mbedtls\psa_open_key(input_key input_handle)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Откройте handle постоянного ключа. Ключ является постоянным, если он был создан со сроком действия, отличным от #PSA_KEY_LIFETIME_VOLATILE. Постоянный ключ всегда имеет ненулевой идентификатор ключа, устанавливаемый с помощью psa_set_key_id() при создании ключа. Реализации могут предоставлять дополнительные предварительно предоставленные ключи, которые можно открыть с помощью psa_open_key(). Такие ключи имеют идентификатор ключа приложения в диапазоне поставщика, как описано в описании
  #psa_key_id_t.

  Приложение должно в конечном итоге закрыть handle с помощью psa_close_key() или psa_destroy_key(), чтобы освободить связанные ресурсы. Если приложение завершает работу без вызова одной из этих function, реализация должна выполнить эквивалент вызова psa_close_key().

  Некоторые реализации позволяют приложению открывать один и тот же ключ несколько раз. Если это удастся, каждый вызов psa_open_key() будет возвращать другой handle ключа.

  key не является допустимым идентификатором постоянного ключа.

  Примечание. Этот API не является частью спецификации PSA Cryptography API Release 1.0.0
  . Он был определен в бета-версии спецификации 1.0 3, но был удален в выпущенной версии 1.0.0 . Этот API пока сохраняется, чтобы не нарушать работу приложений, использующих его. Он еще не устарел, но будет в ближайшем будущем.

  Примечание. Приложения, которые полагаются на многократное открытие ключа, не будут переносимы на реализации, которые позволяют открывать только один handle ключа. См. также :ref:\`key-handles\`.

  </details>

  **Реализация C:** [psa_crypto_slot_management.c:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto_slot_management.c&lang=ru#line-993)

  Источник: [crypto_compat.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_compat.h&lang=ru#line-46) · [LMX adapter: crypto.lm2:11562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11562) · [crypto_compat.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_compat.h&lang=ru#line-106) · [LMX adapter: crypto.lm2:11562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11562)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_175459306a2ac958).

  <a id="reading-method-capi_175459306a2ac958"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_purge_key`](../../docs/core_catalog/bindings/crypto.lm2#L10494)

  Удалите из memory несущественные копии ключевого материала.

  **Результат:** #PSA_SUCCESS Материал ключа будет удален из memory, если он в данный момент не требуется.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_purge_key`](../../docs/core_catalog/bindings/crypto.lm2#L10494):**

  ```lm2
  crypto.mbedtls\psa_purge_key(input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если идентификатор ключа обозначает изменчивый ключ, эта function ничего не делает и завершает работу успешно.

  Если идентификатор ключа обозначает постоянный ключ, эта function освободит все ресурсы, связанные с ключом, в энергозависимой memory. Ключевые данные в постоянном storage не затрагиваются, и ключ по-прежнему можно использовать.

  ключ не является допустимым идентификатором ключа.

  </details>

  **Реализация C:** [psa_crypto_slot_management.c:1062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto_slot_management.c&lang=ru#line-1062)

  Источник: [crypto.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-416) · [LMX adapter: crypto.lm2:10467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10467) · [crypto.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-437) · [LMX adapter: crypto.lm2:10467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10467)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b3272164aee9fc17).

  <a id="reading-method-capi_b3272164aee9fc17"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `attributes`, `key`, `owner` | Объект `attributes` получает свойства PSA `key`; `owner` задаёт владельца service ID ключа. |
| `alg`, `alg2`, `bits`, `type`, `usage_flags` | Алгоритмы, разрядность ключа в битах, тип и разрешённые операции задаются соответствующими PSA constants. |
| `lifetime`, `slot_number`, `data`, `data_length` | `lifetime`/slot выбирают хранилище; параметры группы передаются буфером с длиной в байтах. |

- [`crypto.mbedtls_set_key_owner_id`](../../docs/core_catalog/bindings/crypto.lm2#L19172)

  Установите идентификатор владельца ключа.

  **Форма вызова [`mbedtls_set_key_owner_id`](../../docs/core_catalog/bindings/crypto.lm2#L19172):**

  ```lm2
  crypto.mbedtls\mbedtls_set_key_owner_id(input_attributes input_owner)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Когда идентификаторы ключей кодируют идентификаторы владельцев ключей, psa_set_key_id() не позволяет определять в атрибутах ключей владельца изменчивых ключей, поскольку psa_set_key_id() обеспечивает постоянство ключа.

  Эта function позволяет установить в атрибутах ключа идентификатор владельца ключа. Он предназначен для использования с энергозависимыми ключами. Для постоянных ключей рекомендуется использовать криптографию PSA API psa_set_key_id() , чтобы определить владельца ключа.

  </details>

  **Реализация в заголовке:** [crypto_struct.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=ru#line-357) · [LMX adapter: crypto.lm2:19165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19165)

  Источник: [crypto.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-152) · [LMX adapter: crypto.lm2:19165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19165) · [crypto.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-166) · [LMX adapter: crypto.lm2:19165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19165)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_921becc629760384).

  <a id="reading-method-capi_921becc629760384"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.psa_set_key_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L19209)

  Объявите разрешенную политику алгоритма для ключа.

  **Фрагмент исходного примера:**

  ```c
  psa_key_attributes_t attributes = PSA_KEY_ATTRIBUTES_INIT;
  psa_key_id_t key = 0;

  /* prepare key */
  psa_set_key_usage_flags(&attributes, PSA_KEY_USAGE_SIGN_MESSAGE);
  psa_set_key_algorithm(&attributes, alg);
  psa_set_key_type(&attributes, PSA_KEY_TYPE_HMAC);
  psa_set_key_bits(&attributes, 8 * sizeof(key_bytes));     // optional

  status = psa_import_key(&attributes,
                          key_bytes, sizeof(key_bytes), &key);
  if (status != PSA_SUCCESS) {
      return status;
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`psa_set_key_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L19209):**

  ```lm2
  crypto.mbedtls\psa_set_key_algorithm(input_attributes input_alg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Политика разрешенного алгоритма ключа определяет, какой алгоритм или алгоритмы разрешено использовать с этим ключом. Поддерживаются следующие политики алгоритмов:
  - 0 не допускает никаких криптографических операций с ключом. Ключ можно использовать для некриптографических действий, таких как экспорт (если это разрешено flag использования).
  - Значение алгоритма разрешает этот конкретный алгоритм.
  - Подстановочный знак алгоритма, созданный из #PSA_ALG_ANY_HASH, позволяет использовать указанную схему подписи с любым алгоритмом хеширования.
  - Алгоритм, построенный на основе #PSA_ALG_AT_LEAST_THIS_LENGTH_MAC, позволяет использовать любой алгоритм MAC из того же базового class (например, CMAC), который генерирует/проверяет длину MAC, большую или равную длине, закодированной в алгоритме подстановочных знаков.
  - Алгоритм, созданный на основе #PSA_ALG_AEAD_WITH_AT_LEAST_THIS_LENGTH_TAG, позволяет использовать любой алгоритм AEAD из того же базового class (например, CCM), который генерирует/проверяет длину тега, превышающую или равную длине, закодированной в алгоритме с подстановочными знаками.

  Эта function перезаписывает любую политику алгоритма, ранее установленную в `attributes.`.

  Эту function можно объявить как `static` (т.е. без внешней связи). Эту function можно предоставить как макрос, подобный function, но в этом случае она должна оценивать каждый из своих argument ровно один раз.

  </details>

  **Реализация в заголовке:** [crypto_struct.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=ru#line-407) · [LMX adapter: crypto.lm2:19202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19202)

  Источник: [crypto.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-259) · [LMX adapter: crypto.lm2:19202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19202) · [crypto.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-289) · [LMX adapter: crypto.lm2:19202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19202)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6308fe37ce21fcce).

  <a id="reading-method-capi_6308fe37ce21fcce"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_set_key_bits`](../../docs/core_catalog/bindings/crypto.lm2#L19289)

  Объявите размер ключа.

  **Фрагмент исходного примера:**

  ```c

  /* prepare key */
  psa_set_key_usage_flags(&attributes, PSA_KEY_USAGE_SIGN_MESSAGE);
  psa_set_key_algorithm(&attributes, alg);
  psa_set_key_type(&attributes, PSA_KEY_TYPE_HMAC);
  psa_set_key_bits(&attributes, 8 * sizeof(key_bytes));     // optional

  status = psa_import_key(&attributes,
                          key_bytes, sizeof(key_bytes), &key);
  if (status != PSA_SUCCESS) {
      return status;
  }

  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`psa_set_key_bits`](../../docs/core_catalog/bindings/crypto.lm2#L19289):**

  ```lm2
  crypto.mbedtls\psa_set_key_bits(input_attributes input_bits)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function перезаписывает любой размер ключа, ранее установленный в `attributes.`.

  Эту function можно объявить как `static` (т.е. без внешней связи). Эту function можно предоставить как макрос, подобный function, но в этом случае она должна оценивать каждый из своих argument ровно один раз.

  </details>

  **Реализация в заголовке:** [crypto_struct.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=ru#line-431) · [LMX adapter: crypto.lm2:19281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19281)

  Источник: [crypto.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-324) · [LMX adapter: crypto.lm2:19281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19281) · [crypto.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-338) · [LMX adapter: crypto.lm2:19281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19281)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b1f5095376cf0030).

  <a id="reading-method-capi_b1f5095376cf0030"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_set_key_domain_parameters`](../../docs/core_catalog/bindings/crypto.lm2#L19264)

  Установите parameter домена для ключа.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_NOT_SUPPORTED \emptydescription

  **Форма вызова [`psa_set_key_domain_parameters`](../../docs/core_catalog/bindings/crypto.lm2#L19264):**

  ```lm2
  crypto.mbedtls\psa_set_key_domain_parameters(input_attributes input_type input_data input_data_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарело: Mbed TLS больше не поддерживает никакие parameter домена.
  Эта function выполняет только эквивалент psa_set_key_type() и будет удалена в будущей версии библиотеки.

  </details>

  **Реализация в заголовке:** [crypto_compat.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_compat.h&lang=ru#line-180) · [LMX adapter: crypto.lm2:19251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19251)

  Источник: [crypto_compat.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_compat.h&lang=ru#line-164) · [LMX adapter: crypto.lm2:19251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19251) · [crypto_compat.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_compat.h&lang=ru#line-180) · [LMX adapter: crypto.lm2:19251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19251)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a8ee265c43da89e3).

  <a id="reading-method-capi_a8ee265c43da89e3"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_set_key_enrollment_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L19198)

  Объявите алгоритм регистрации ключа.

  **Форма вызова [`psa_set_key_enrollment_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L19198):**

  ```lm2
  crypto.mbedtls\psa_set_key_enrollment_algorithm(input_attributes input_alg2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Операция с ключом может как угодно использовать алгоритм, установленный с помощью psa_set_key_algorithm() или с помощью этой function.

  предупреждение: установка алгоритма регистрации не рекомендуется, поскольку использование одного и того же ключа с разными алгоритмами может привести к некоторым атакам, основанным на арифметических отношениях между различными вычислениями, выполняемыми с одним и тем же ключом, или может превратить безобидные побочные каналы в уязвимые. Используйте эту function только в том случае, если необходимо поддерживать протокол, для которого было проверено, что использование ключа с несколькими алгоритмами безопасно.

  </details>

  **Реализация в заголовке:** [crypto_extra.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-87) · [LMX adapter: crypto.lm2:19190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19190)

  Источник: [crypto_extra.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-68) · [LMX adapter: crypto.lm2:19190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19190) · [crypto_extra.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-87) · [LMX adapter: crypto.lm2:19190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19190)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0c721f788f7ae8d9).

  <a id="reading-method-capi_0c721f788f7ae8d9"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_set_key_id`](../../docs/core_catalog/bindings/crypto.lm2#L19185)

  Объявите ключ как постоянный и установите его идентификатор ключа.

  **Форма вызова [`psa_set_key_id`](../../docs/core_catalog/bindings/crypto.lm2#L19185):**

  ```lm2
  crypto.mbedtls\psa_set_key_id(input_attributes input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если structure атрибута в настоящее время объявляет ключ как изменчивый (что является содержимым structure атрибута по умолчанию), эта function устанавливает для атрибута lifetime значение #PSA_KEY_LIFETIME_PERSISTENT.

  Эта function не обращается к storage, она просто сохраняет заданное значение в structure.
  Постоянный ключ будет записан в storage, когда structure атрибута будет передана function создания ключа, например psa_import_key(), psa_generate_key(), psa_generate_key_custom(),
  psa_key_derivation_output_key(), psa_key_derivation_output_key_custom()
   или psa_copy_key().

  Эту function можно объявить как `static` (т.е. без внешней связи). Эту function можно предоставить как макрос, подобный function, но в этом случае она должна оценивать каждый из своих argument ровно один раз.

  </details>

  **Реализация в заголовке:** [crypto_struct.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=ru#line-335) · [LMX adapter: crypto.lm2:19177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19177)

  Источник: [crypto.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-124) · [LMX adapter: crypto.lm2:19177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19177) · [crypto.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-148) · [LMX adapter: crypto.lm2:19177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19177)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5ffebab96f87c574).

  <a id="reading-method-capi_5ffebab96f87c574"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_set_key_lifetime`](../../docs/core_catalog/bindings/crypto.lm2#L19222)

  Установите местоположение постоянного ключа.

  **Форма вызова [`psa_set_key_lifetime`](../../docs/core_catalog/bindings/crypto.lm2#L19222):**

  ```lm2
  crypto.mbedtls\psa_set_key_lifetime(input_attributes input_lifetime)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Чтобы сделать ключ постоянным, вы должны присвоить ему постоянный идентификатор ключа с помощью psa_set_key_id(). По умолчанию ключ, имеющий постоянный идентификатор, сохраняется в идентификаторе области хранения по умолчанию с помощью
  #PSA_KEY_LIFETIME_PERSISTENT. Вызовите эту function, чтобы выбрать область хранения или явно объявить ключ как изменчивый.

  Эта function не обращается к storage, она просто сохраняет заданное значение в structure.
  Постоянный ключ будет записан в storage, когда structure атрибута будет передана function создания ключа, например psa_import_key(), psa_generate_key(), psa_generate_key_custom(),
  psa_key_derivation_output_key(), psa_key_derivation_output_key_custom()
   или psa_copy_key().

  Эту function можно объявить как `static` (т.е. без внешней связи). Эту function можно предоставить как макрос, подобный function, но в этом случае она должна оценивать каждый из своих argument ровно один раз.

  </details>

  **Реализация в заголовке:** [crypto_struct.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=ru#line-364) · [LMX adapter: crypto.lm2:19214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19214)

  Источник: [crypto.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-170) · [LMX adapter: crypto.lm2:19214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19214) · [crypto.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-196) · [LMX adapter: crypto.lm2:19214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19214)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_78a813d9f2ede865).

  <a id="reading-method-capi_78a813d9f2ede865"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_set_key_slot_number`](../../docs/core_catalog/bindings/crypto.lm2#L19234)

  Выберите номер слота, в котором хранится ключ.

  **Форма вызова [`psa_set_key_slot_number`](../../docs/core_catalog/bindings/crypto.lm2#L19234):**

  ```lm2
  crypto.mbedtls\psa_set_key_slot_number(input_attributes input_slot_number)
  ```

  <a id="worked-capi_8f3143edf734a7dc"></a>
  **Пример на LMX · `psa_set_key_slot_number`**

  Вызовем `psa_set_key_slot_number` только при изменении настроек.

  ```lm2
  if: settingsChanged
      crypto.mbedtls\psa_set_key_slot_number(attributes slot_number)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function объявляет номер слота в указанной structure атрибута.

  Номер слота имеет значение только для ключей, которые хранятся в защищенном элементе. Драйвер элемента безопасности должен решить, как номера слотов PSA сопоставляются с любым другим интерфейсом, который может иметь элемент безопасности.

  Примечание. Установка номера слота в атрибутах ключа для создания ключа может привести к следующим ошибкам при создании ключа:
  - #PSA_ERROR_NOT_SUPPORTED, если выбранный элемент защиты не поддерживает выбор определенного номера слота.
  - #PSA_ERROR_NOT_PERMITTED, если вызывающему абоненту не разрешено выбирать номера слотов вообще или выбирать этот конкретный слот.
  - #PSA_ERROR_INVALID_ARGUMENT, если выбранный номер слота недействителен вообще или недействителен для данного конкретного ключа.
  - #PSA_ERROR_ALREADY_EXISTS, если в выбранном слоте уже есть ключ.

  </details>

  **Реализация в заголовке:** [crypto_extra.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-157) · [LMX adapter: crypto.lm2:19227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19227)

  Источник: [crypto_extra.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-134) · [LMX adapter: crypto.lm2:19227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19227) · [crypto_extra.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-157) · [LMX adapter: crypto.lm2:19227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19227)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8f3143edf734a7dc).

  <a id="reading-method-capi_8f3143edf734a7dc"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_set_key_type`](../../docs/core_catalog/bindings/crypto.lm2#L19246)

  Объявите type ключа.

  **Фрагмент исходного примера:**

  ```c
  psa_key_id_t key = 0;

  /* prepare key */
  psa_set_key_usage_flags(&attributes, PSA_KEY_USAGE_SIGN_MESSAGE);
  psa_set_key_algorithm(&attributes, alg);
  psa_set_key_type(&attributes, PSA_KEY_TYPE_HMAC);
  psa_set_key_bits(&attributes, 8 * sizeof(key_bytes));     // optional

  status = psa_import_key(&attributes,
                          key_bytes, sizeof(key_bytes), &key);
  if (status != PSA_SUCCESS) {
      return status;
  }
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`psa_set_key_type`](../../docs/core_catalog/bindings/crypto.lm2#L19246):**

  ```lm2
  crypto.mbedtls\psa_set_key_type(input_attributes input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function перезаписывает любой type ключа, ранее установленный в `attributes.`.

  Эту function можно объявить как `static` (т.е. без внешней связи). Эту function можно предоставить как макрос, подобный function, но в этом случае она должна оценивать каждый из своих argument ровно один раз.

  </details>

  **Реализация в заголовке:** [crypto_struct.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=ru#line-419) · [LMX adapter: crypto.lm2:19239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19239)

  Источник: [crypto.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-306) · [LMX adapter: crypto.lm2:19239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19239) · [crypto.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-320) · [LMX adapter: crypto.lm2:19239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19239)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2f72625e999e0a93).

  <a id="reading-method-capi_2f72625e999e0a93"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_set_key_usage_flags`](../../docs/core_catalog/bindings/crypto.lm2#L19276)

  Объявите flag использования для ключа.

  **Фрагмент исходного примера:**

  ```c

  psa_key_attributes_t attributes = PSA_KEY_ATTRIBUTES_INIT;
  psa_key_id_t key = 0;

  /* prepare key */
  psa_set_key_usage_flags(&attributes, PSA_KEY_USAGE_SIGN_MESSAGE);
  psa_set_key_algorithm(&attributes, alg);
  psa_set_key_type(&attributes, PSA_KEY_TYPE_HMAC);
  psa_set_key_bits(&attributes, 8 * sizeof(key_bytes));     // optional

  status = psa_import_key(&attributes,
                          key_bytes, sizeof(key_bytes), &key);
  if (status != PSA_SUCCESS) {
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`psa_set_key_usage_flags`](../../docs/core_catalog/bindings/crypto.lm2#L19276):**

  ```lm2
  crypto.mbedtls\psa_set_key_usage_flags(input_attributes input_usage_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  flag использования являются частью политики использования ключа. Они кодируют, какие операции разрешены с ключом. Более подробную информацию можно найти в документации type #psa_key_usage_t.

  Эта function перезаписывает любые flag использования, ранее установленные в `attributes.`.

  Эту function можно объявить как `static` (т.е. без внешней связи). Эту function можно предоставить как макрос, подобный function, но в этом случае она должна оценивать каждый из своих argument ровно один раз.

  </details>

  **Реализация в заголовке:** [crypto_struct.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=ru#line-394) · [LMX adapter: crypto.lm2:19269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19269)

  Источник: [crypto.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-227) · [LMX adapter: crypto.lm2:19269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19269) · [crypto.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-243) · [LMX adapter: crypto.lm2:19269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19269)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7c563c077f97f186).

  <a id="reading-method-capi_7c563c077f97f186"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`handle` закрывается через `psa_close_key`; `key` уничтожается через `psa_destroy_key`. Это разные операции над `handle` и самим ключом.

- [`crypto.psa_close_key`](../../docs/core_catalog/bindings/crypto.lm2#L21022)

  Закройте ручку-ключ.

  **Результат:** #PSA_SUCCESS
  #PSA_ERROR_INVALID_HANDLE
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_close_key`](../../docs/core_catalog/bindings/crypto.lm2#L21022):**

  ```lm2
  crypto.mbedtls\psa_close_key(input_handle)
  ```

  <a id="worked-capi_dfd2c111724eb6f1"></a>
  **Пример на LMX · `psa_close_key`**

  Вызовем `psa_close_key` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :crypto.mbedtls\psa_status_t crypto.mbedtls\psa_close_key(handle)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если handle обозначает изменчивый ключ, это приведет к уничтожению материала ключа и освобождению всех связанных ресурсов, точно так же, как psa_destroy_key().

  Если это последний открытый handle постоянного ключа, то закрытие handle освободит все ресурсы, связанные с ключом, в энергозависимой memory. Ключевые данные в постоянном storage не затрагиваются, и их можно открыть позже снова с помощью вызова psa_open_key().

  Закрытие handle ключа делает его недействительным, и приложение не может повторно использовать handle ключа.

  handle был действительным handle или `0.`. Теперь он закрыт.
  handle не является допустимым handle или `0.`

  Примечание. Этот API не является частью спецификации PSA Cryptography API Release 1.0.0
  . Он был определен в бета-версии спецификации 1.0 3, но был удален в выпущенной версии 1.0.0 . Этот API пока сохраняется, чтобы не нарушать работу приложений, использующих его. Он еще не устарел, но будет в ближайшем будущем.

  Примечание. Если handle ключа использовался для настройки активного :ref:\`multipart operation <multipart-operations>\`, то закрытие handle ключа может привести к сбою многочастной операции. Приложения должны сохранять handle ключа до завершения многочастной операции.

  </details>

  **Реализация C:** [psa_crypto_slot_management.c:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto_slot_management.c&lang=ru#line-1021)

  Источник: [crypto_compat.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_compat.h&lang=ru#line-109) · [LMX adapter: crypto.lm2:21012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21012) · [crypto_compat.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_compat.h&lang=ru#line-147) · [LMX adapter: crypto.lm2:21012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21012)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_dfd2c111724eb6f1).

  <a id="reading-method-capi_dfd2c111724eb6f1"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_destroy_key`](../../docs/core_catalog/bindings/crypto.lm2#L10485)

  Уничтожьте ключ.

  **Результат:** #PSA_SUCCESS
  #PSA_ERROR_NOT_PERMITTED Ключ невозможно стереть, поскольку он доступен read-only либо в соответствии с политикой, либо из-за физических ограничений.
  #PSA_ERROR_INVALID_HANDLE
  #PSA_ERROR_COMMUNICATION_FAILURE Произошел сбой связи с криптопроцессором.
  Ключевой материал может все еще присутствовать в криптопроцессоре.
  #PSA_ERROR_DATA_INVALID Эта ошибка обычно является результатом либо повреждения storage на внутреннем storage открытого текста, либо попытки прочитать данные, записанные несовместимой версией библиотеки.
  #PSA_ERROR_STORAGE_FAILURE storage повреждено. Реализации должны приложить все усилия, чтобы стереть ключевой материал даже на этом этапе, однако приложения должны осознавать, что в таких случаях может быть невозможно гарантировать, что ключевой материал не будет восстановлен.
  #PSA_ERROR_CORRUPTION_DETECTED Возникла непредвиденная ситуация, которая не является повреждением storage или сбоем связи. Возможно, криптопроцессор был скомпрометирован.
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Фрагмент исходного примера:**

  ```c
      PSA_CHECK(psa_mac_sign_finish(&op, out, sizeof(out), &out_len));
      print_buf("msg2", out, out_len);

  exit:
      psa_mac_abort(&op);   // needed on error, harmless on success
      psa_destroy_key(key);
      mbedtls_platform_zeroize(out, sizeof(out));

      return status;
  }

  int main(void)
  {
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`psa_destroy_key`](../../docs/core_catalog/bindings/crypto.lm2#L10485):**

  ```lm2
  crypto.mbedtls\psa_destroy_key(input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function уничтожает ключ как из энергозависимой memory, так и, если применимо, из энергонезависимой memory. Реализации должны приложить все усилия, чтобы гарантировать, что ключевой материал не может быть восстановлен.

  Эта function также удаляет любые метаданные, такие как политики, и освобождает ресурсы, связанные с ключом.

  Если ключ в настоящее время используется в составной операции, то уничтожение ключа приведет к сбою составной операции.

  Ключ был действительным идентификатором, а материал ключа, на который он ссылался, был стерт. Альтернативно, `key` — это ключ `0.`, который не является действительным идентификатором, а `0.` не является действительным идентификатором.

  предупреждение: мы можем только гарантировать, что ключевой материал в конечном итоге будет стерт из memory. При включенной многопоточности и во время одновременного выполнения копии материала ключа могут существовать до тех пор, пока все thread не завершат использование ключа.

  </details>

  **Реализация C:** [psa_crypto.c:1280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-1280)

  Источник: [crypto.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-532) · [LMX adapter: crypto.lm2:10467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10467) · [crypto.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-582) · [LMX adapter: crypto.lm2:10467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10467)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9d116f3a57e2e9c8).

  <a id="reading-method-capi_9d116f3a57e2e9c8"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

Init-функции не принимают аргументов и возвращают пустое значение `attributes`/policy. `attributes` в reset — изменяемый объект, чьи свойства сбрасываются.

- [`crypto.psa_key_attributes_init`](../../docs/core_catalog/bindings/crypto.lm2#L20813)

  Возвращает начальное значение для structure ключевых атрибутов.

  **Форма вызова [`psa_key_attributes_init`](../../docs/core_catalog/bindings/crypto.lm2#L20813):**

  ```lm2
  crypto.mbedtls\psa_key_attributes_init()
  ```

  <a id="worked-capi_25848a56a473e3c9"></a>
  **Пример на LMX · `psa_key_attributes_init`**

  Соберём входные данные для `psa_key_attributes_init` в одном описании метода.

  ```lm2
  ReadPsaKeyAttributesInit:
      return: crypto.mbedtls\psa_key_attributes_t
      run:
          return: crypto.mbedtls\psa_key_attributes_init()
  ```

  При вызове `run` получим значение типа `psa_key_attributes_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [crypto_struct.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=ru#line-329) · [LMX adapter: crypto.lm2:20807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20807)

  Источник: [crypto.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-120) · [LMX adapter: crypto.lm2:20807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20807) · [crypto.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-122) · [LMX adapter: crypto.lm2:20807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20807)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_25848a56a473e3c9).

  <a id="reading-method-capi_25848a56a473e3c9"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_key_policy_init`](../../docs/core_catalog/bindings/crypto.lm2#L20901)

  **Форма вызова [`psa_key_policy_init`](../../docs/core_catalog/bindings/crypto.lm2#L20901):**

  ```lm2
  crypto.mbedtls\psa_key_policy_init()
  ```

  **Реализация в заголовке:** [crypto_struct.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=ru#line-276) · [LMX adapter: crypto.lm2:20896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20896)

  Источник: [crypto_struct.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=ru#line-276) · [LMX adapter: crypto.lm2:20896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20896)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_498dc6b67f4b294c).

  <a id="reading-method-capi_498dc6b67f4b294c"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.psa_reset_key_attributes`](../../docs/core_catalog/bindings/crypto.lm2#L22611)

  Сбросьте structure ключевого атрибута в свежеинициализированное состояние.

  **Форма вызова [`psa_reset_key_attributes`](../../docs/core_catalog/bindings/crypto.lm2#L22611):**

  ```lm2
  crypto.mbedtls\psa_reset_key_attributes(input_attributes)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Перед вызовом этой function необходимо инициализировать structure атрибутов, как описано в документации type #psa_key_attributes_t. После инициализации structure вы можете вызвать эту function в любое время.

  Эта function освобождает любые вспомогательные ресурсы, которые может содержать structure.

  </details>

  **Реализация C:** [psa_crypto_client.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto_client.c&lang=ru#line-17)

  Источник: [crypto.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-396) · [LMX adapter: crypto.lm2:22600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22600) · [crypto.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-408) · [LMX adapter: crypto.lm2:22600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22600)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_51fc337a8a649b25).

  <a id="reading-method-capi_51fc337a8a649b25"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

<a id="purpose-encapsulation"></a>
## Инкапсуляция ключей

Encapsulation получает общий секрет и передаваемое сообщение; decapsulation восстанавливает секрет по этому сообщению и закрытому ключу.

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `pk`, `sk` | Keypair записывает открытый/секретный ключ; encapsulate читает `pk`, decapsulate читает `sk`. |
| `ct`, `ss` | Encapsulate записывает ciphertext `ct` и общий секрет `ss`; decapsulate читает `ct` и восстанавливает `ss`. |
| `seed` | `seed` задаёт детерминированное создание пары или encapsulation; его размер зависит от выбранного варианта и операции. |
| publickeybytes / secretkeybytes / ciphertextbytes / sharedsecretbytes / seedbytes | Эти запросы вызываются без аргументов и возвращают число байтов для своего семейства. |

- [`crypto.crypto_kem_ciphertextbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7204)

  **Форма вызова [`crypto_kem_ciphertextbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7204):**

  ```lm2
  crypto.libsodium\crypto_kem_ciphertextbytes()
  ```

  **Реализация C:** [crypto_kem.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fcrypto_kem.c&lang=ru#line-16)

  Источник: [crypto_kem.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem.h&lang=ru#line-33) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ed5b587a38202c0c).

  <a id="reading-method-capi_ed5b587a38202c0c"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_kem_dec`](../../docs/core_catalog/bindings/crypto.lm2#L3814)

  **Форма вызова [`crypto_kem_dec`](../../docs/core_catalog/bindings/crypto.lm2#L3814):**

  ```lm2
  crypto.libsodium\crypto_kem_dec(input_ss input_ct input_sk)
  ```

  **Реализация C:** [crypto_kem.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fcrypto_kem.c&lang=ru#line-59)

  Источник: [crypto_kem.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem.h&lang=ru#line-62) · [LMX adapter: crypto.lm2:3805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3805)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_cf7dc0358fbc897f).

  <a id="reading-method-capi_cf7dc0358fbc897f"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_kem_enc`](../../docs/core_catalog/bindings/crypto.lm2#L4672)

  **Форма вызова [`crypto_kem_enc`](../../docs/core_catalog/bindings/crypto.lm2#L4672):**

  ```lm2
  crypto.libsodium\crypto_kem_enc(input_ct input_ss input_pk)
  ```

  **Реализация C:** [crypto_kem.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fcrypto_kem.c&lang=ru#line-53)

  Источник: [crypto_kem.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem.h&lang=ru#line-57) · [LMX adapter: crypto.lm2:4663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4663)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2ce5feaa4a4b782f).

  <a id="reading-method-capi_2ce5feaa4a4b782f"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_kem_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L8308)

  **Форма вызова [`crypto_kem_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L8308):**

  ```lm2
  crypto.libsodium\crypto_kem_keypair(input_pk input_sk)
  ```

  **Реализация C:** [crypto_kem.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fcrypto_kem.c&lang=ru#line-47)

  Источник: [crypto_kem.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem.h&lang=ru#line-53) · [LMX adapter: crypto.lm2:8278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8278)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5de46926a51e1e7f).

  <a id="reading-method-capi_5de46926a51e1e7f"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_kem_mlkem768_ciphertextbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7209)

  **Форма вызова [`crypto_kem_mlkem768_ciphertextbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7209):**

  ```lm2
  crypto.libsodium\crypto_kem_mlkem768_ciphertextbytes()
  ```

  **Реализация C:** [kem_mlkem768.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fmlkem768%2Fkem_mlkem768.c&lang=ru#line-17)

  Источник: [crypto_kem_mlkem768.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_mlkem768.h&lang=ru#line-25) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b748aa34f98f4f3d).

  <a id="reading-method-capi_b748aa34f98f4f3d"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_kem_mlkem768_dec`](../../docs/core_catalog/bindings/crypto.lm2#L6070)

  **Форма вызова [`crypto_kem_mlkem768_dec`](../../docs/core_catalog/bindings/crypto.lm2#L6070):**

  ```lm2
  crypto.libsodium\crypto_kem_mlkem768_dec(input_ss input_ct input_sk)
  ```

  **Реализация C:** [kem_mlkem768.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fmlkem768%2Fkem_mlkem768.c&lang=ru#line-60)

  Источник: [crypto_kem_mlkem768.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_mlkem768.h&lang=ru#line-61) · [LMX adapter: crypto.lm2:6059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6059)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7a6c23682ed7acc3).

  <a id="reading-method-capi_7a6c23682ed7acc3"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_kem_mlkem768_enc`](../../docs/core_catalog/bindings/crypto.lm2#L6010)

  **Форма вызова [`crypto_kem_mlkem768_enc`](../../docs/core_catalog/bindings/crypto.lm2#L6010):**

  ```lm2
  crypto.libsodium\crypto_kem_mlkem768_enc(input_ct input_ss input_pk)
  ```

  **Реализация C:** [kem_mlkem768.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fmlkem768%2Fkem_mlkem768.c&lang=ru#line-47)

  Источник: [crypto_kem_mlkem768.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_mlkem768.h&lang=ru#line-47) · [LMX adapter: crypto.lm2:5999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5999)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_73cc8b943eab5831).

  <a id="reading-method-capi_73cc8b943eab5831"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_kem_mlkem768_enc_deterministic`](../../docs/core_catalog/bindings/crypto.lm2#L6027)

  **Форма вызова [`crypto_kem_mlkem768_enc_deterministic`](../../docs/core_catalog/bindings/crypto.lm2#L6027):**

  ```lm2
  crypto.libsodium\crypto_kem_mlkem768_enc_deterministic(input_ct input_ss input_pk input_seed)
  ```

  **Реализация C:** [kem_mlkem768.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fmlkem768%2Fkem_mlkem768.c&lang=ru#line-53)

  Источник: [crypto_kem_mlkem768.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_mlkem768.h&lang=ru#line-54) · [LMX adapter: crypto.lm2:6015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6015)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_103a5f7c66edaf53).

  <a id="reading-method-capi_103a5f7c66edaf53"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_kem_mlkem768_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L6054)

  **Форма вызова [`crypto_kem_mlkem768_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L6054):**

  ```lm2
  crypto.libsodium\crypto_kem_mlkem768_keypair(input_pk input_sk)
  ```

  **Реализация C:** [kem_mlkem768.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fmlkem768%2Fkem_mlkem768.c&lang=ru#line-41)

  Источник: [crypto_kem_mlkem768.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_mlkem768.h&lang=ru#line-42) · [LMX adapter: crypto.lm2:6047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6047)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0fdce1470adf3ae8).

  <a id="reading-method-capi_0fdce1470adf3ae8"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_kem_mlkem768_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7214)

  **Форма вызова [`crypto_kem_mlkem768_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7214):**

  ```lm2
  crypto.libsodium\crypto_kem_mlkem768_publickeybytes()
  ```

  **Реализация C:** [kem_mlkem768.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fmlkem768%2Fkem_mlkem768.c&lang=ru#line-5)

  Источник: [crypto_kem_mlkem768.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_mlkem768.h&lang=ru#line-17) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5c8c3cd9a31e69ae).

  <a id="reading-method-capi_5c8c3cd9a31e69ae"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_kem_mlkem768_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7219)

  **Форма вызова [`crypto_kem_mlkem768_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7219):**

  ```lm2
  crypto.libsodium\crypto_kem_mlkem768_secretkeybytes()
  ```

  **Реализация C:** [kem_mlkem768.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fmlkem768%2Fkem_mlkem768.c&lang=ru#line-11)

  Источник: [crypto_kem_mlkem768.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_mlkem768.h&lang=ru#line-21) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b8596708f69e6302).

  <a id="reading-method-capi_b8596708f69e6302"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_kem_mlkem768_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L6042)

  **Форма вызова [`crypto_kem_mlkem768_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L6042):**

  ```lm2
  crypto.libsodium\crypto_kem_mlkem768_seed_keypair(input_pk input_sk input_seed)
  ```

  **Реализация C:** [kem_mlkem768.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fmlkem768%2Fkem_mlkem768.c&lang=ru#line-35)

  Источник: [crypto_kem_mlkem768.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_mlkem768.h&lang=ru#line-36) · [LMX adapter: crypto.lm2:6032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6032)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f34c612a1c149b22).

  <a id="reading-method-capi_f34c612a1c149b22"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_kem_mlkem768_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7224)

  **Форма вызова [`crypto_kem_mlkem768_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7224):**

  ```lm2
  crypto.libsodium\crypto_kem_mlkem768_seedbytes()
  ```

  **Реализация C:** [kem_mlkem768.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fmlkem768%2Fkem_mlkem768.c&lang=ru#line-29)

  Источник: [crypto_kem_mlkem768.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_mlkem768.h&lang=ru#line-33) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_96bec7459757ed16).

  <a id="reading-method-capi_96bec7459757ed16"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_kem_mlkem768_sharedsecretbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7229)

  **Форма вызова [`crypto_kem_mlkem768_sharedsecretbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7229):**

  ```lm2
  crypto.libsodium\crypto_kem_mlkem768_sharedsecretbytes()
  ```

  **Реализация C:** [kem_mlkem768.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fmlkem768%2Fkem_mlkem768.c&lang=ru#line-23)

  Источник: [crypto_kem_mlkem768.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_mlkem768.h&lang=ru#line-29) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b0608a8673f2283a).

  <a id="reading-method-capi_b0608a8673f2283a"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_kem_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6332)

  **Форма вызова [`crypto_kem_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6332):**

  ```lm2
  crypto.libsodium\crypto_kem_primitive()
  ```

  **Реализация C:** [crypto_kem.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fcrypto_kem.c&lang=ru#line-34)

  Источник: [crypto_kem.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem.h&lang=ru#line-45) · [LMX adapter: crypto.lm2:6302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6302)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_60c050c7625725ca).

  <a id="reading-method-capi_60c050c7625725ca"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_kem_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7234)

  **Форма вызова [`crypto_kem_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7234):**

  ```lm2
  crypto.libsodium\crypto_kem_publickeybytes()
  ```

  **Реализация C:** [crypto_kem.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fcrypto_kem.c&lang=ru#line-4)

  Источник: [crypto_kem.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem.h&lang=ru#line-25) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_26e1642efecc152f).

  <a id="reading-method-capi_26e1642efecc152f"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_kem_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7239)

  **Форма вызова [`crypto_kem_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7239):**

  ```lm2
  crypto.libsodium\crypto_kem_secretkeybytes()
  ```

  **Реализация C:** [crypto_kem.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fcrypto_kem.c&lang=ru#line-10)

  Источник: [crypto_kem.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem.h&lang=ru#line-29) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b4c08504ed965d12).

  <a id="reading-method-capi_b4c08504ed965d12"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_kem_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4714)

  **Форма вызова [`crypto_kem_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4714):**

  ```lm2
  crypto.libsodium\crypto_kem_seed_keypair(input_pk input_sk input_seed)
  ```

  **Реализация C:** [crypto_kem.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fcrypto_kem.c&lang=ru#line-40)

  Источник: [crypto_kem.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem.h&lang=ru#line-48) · [LMX adapter: crypto.lm2:4676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4676)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4b8e12107d1e6f3b).

  <a id="reading-method-capi_4b8e12107d1e6f3b"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_kem_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7244)

  **Форма вызова [`crypto_kem_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7244):**

  ```lm2
  crypto.libsodium\crypto_kem_seedbytes()
  ```

  <a id="worked-capi_baa304d239a9b5b6"></a>
  **Пример на LMX · `crypto_kem_seedbytes`**

  Сколько знаков займёт шестнадцатеричная запись блока из `crypto_kem_seedbytes()` байтов?

  ```lm2
  size_t:
      bytes := crypto.libsodium\crypto_kem_seedbytes(), hexDigits := bytes * 2
  ```

  Один байт даёт два знака. Например, для 32 байтов понадобится 64 позиции.

  **Реализация C:** [crypto_kem.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fcrypto_kem.c&lang=ru#line-28)

  Источник: [crypto_kem.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem.h&lang=ru#line-41) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_baa304d239a9b5b6).

  <a id="reading-method-capi_baa304d239a9b5b6"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_kem_sharedsecretbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7249)

  **Форма вызова [`crypto_kem_sharedsecretbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7249):**

  ```lm2
  crypto.libsodium\crypto_kem_sharedsecretbytes()
  ```

  **Реализация C:** [crypto_kem.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fcrypto_kem.c&lang=ru#line-22)

  Источник: [crypto_kem.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem.h&lang=ru#line-37) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_386499b5508372e1).

  <a id="reading-method-capi_386499b5508372e1"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_kem_xwing_ciphertextbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7254)

  **Форма вызова [`crypto_kem_xwing_ciphertextbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7254):**

  ```lm2
  crypto.libsodium\crypto_kem_xwing_ciphertextbytes()
  ```

  **Реализация C:** [kem_xwing.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fxwing%2Fkem_xwing.c&lang=ru#line-66)

  Источник: [crypto_kem_xwing.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_xwing.h&lang=ru#line-25) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_bf8bf6376330ead4).

  <a id="reading-method-capi_bf8bf6376330ead4"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_kem_xwing_dec`](../../docs/core_catalog/bindings/crypto.lm2#L6144)

  **Форма вызова [`crypto_kem_xwing_dec`](../../docs/core_catalog/bindings/crypto.lm2#L6144):**

  ```lm2
  crypto.libsodium\crypto_kem_xwing_dec(input_ss input_ct input_sk)
  ```

  **Реализация C:** [kem_xwing.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fxwing%2Fkem_xwing.c&lang=ru#line-170)

  Источник: [crypto_kem_xwing.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_xwing.h&lang=ru#line-60) · [LMX adapter: crypto.lm2:6133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6133)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e249b994dbd2e30a).

  <a id="reading-method-capi_e249b994dbd2e30a"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_kem_xwing_enc`](../../docs/core_catalog/bindings/crypto.lm2#L6085)

  **Форма вызова [`crypto_kem_xwing_enc`](../../docs/core_catalog/bindings/crypto.lm2#L6085):**

  ```lm2
  crypto.libsodium\crypto_kem_xwing_enc(input_ct input_ss input_pk)
  ```

  **Реализация C:** [kem_xwing.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fxwing%2Fkem_xwing.c&lang=ru#line-155)

  Источник: [crypto_kem_xwing.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_xwing.h&lang=ru#line-47) · [LMX adapter: crypto.lm2:6075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6075)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c14754f4454be148).

  <a id="reading-method-capi_c14754f4454be148"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_kem_xwing_enc_deterministic`](../../docs/core_catalog/bindings/crypto.lm2#L6101)

  **Форма вызова [`crypto_kem_xwing_enc_deterministic`](../../docs/core_catalog/bindings/crypto.lm2#L6101):**

  ```lm2
  crypto.libsodium\crypto_kem_xwing_enc_deterministic(input_ct input_ss input_pk input_seed)
  ```

  **Реализация C:** [kem_xwing.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fxwing%2Fkem_xwing.c&lang=ru#line-118)

  Источник: [crypto_kem_xwing.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_xwing.h&lang=ru#line-53) · [LMX adapter: crypto.lm2:6090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6090)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_083a3b5cf25a3772).

  <a id="reading-method-capi_083a3b5cf25a3772"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_kem_xwing_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L6128)

  **Форма вызова [`crypto_kem_xwing_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L6128):**

  ```lm2
  crypto.libsodium\crypto_kem_xwing_keypair(input_pk input_sk)
  ```

  **Реализация C:** [kem_xwing.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fxwing%2Fkem_xwing.c&lang=ru#line-105)

  Источник: [crypto_kem_xwing.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_xwing.h&lang=ru#line-42) · [LMX adapter: crypto.lm2:6121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6121)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_955b1af980cf9e49).

  <a id="reading-method-capi_955b1af980cf9e49"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_kem_xwing_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7259)

  **Форма вызова [`crypto_kem_xwing_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7259):**

  ```lm2
  crypto.libsodium\crypto_kem_xwing_publickeybytes()
  ```

  **Реализация C:** [kem_xwing.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fxwing%2Fkem_xwing.c&lang=ru#line-54)

  Источник: [crypto_kem_xwing.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_xwing.h&lang=ru#line-17) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5f5bcde4486fcaab).

  <a id="reading-method-capi_5f5bcde4486fcaab"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_kem_xwing_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7264)

  **Форма вызова [`crypto_kem_xwing_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7264):**

  ```lm2
  crypto.libsodium\crypto_kem_xwing_secretkeybytes()
  ```

  **Реализация C:** [kem_xwing.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fxwing%2Fkem_xwing.c&lang=ru#line-60)

  Источник: [crypto_kem_xwing.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_xwing.h&lang=ru#line-21) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_384428c86de8222f).

  <a id="reading-method-capi_384428c86de8222f"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_kem_xwing_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L6116)

  **Форма вызова [`crypto_kem_xwing_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L6116):**

  ```lm2
  crypto.libsodium\crypto_kem_xwing_seed_keypair(input_pk input_sk input_seed)
  ```

  **Реализация C:** [kem_xwing.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fxwing%2Fkem_xwing.c&lang=ru#line-84)

  Источник: [crypto_kem_xwing.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_xwing.h&lang=ru#line-36) · [LMX adapter: crypto.lm2:6106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6106)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c44e11a3866f420b).

  <a id="reading-method-capi_c44e11a3866f420b"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_kem_xwing_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7269)

  **Форма вызова [`crypto_kem_xwing_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7269):**

  ```lm2
  crypto.libsodium\crypto_kem_xwing_seedbytes()
  ```

  **Реализация C:** [kem_xwing.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fxwing%2Fkem_xwing.c&lang=ru#line-78)

  Источник: [crypto_kem_xwing.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_xwing.h&lang=ru#line-33) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_93c3381bc75052d7).

  <a id="reading-method-capi_93c3381bc75052d7"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

- [`crypto.crypto_kem_xwing_sharedsecretbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7274)

  **Форма вызова [`crypto_kem_xwing_sharedsecretbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7274):**

  ```lm2
  crypto.libsodium\crypto_kem_xwing_sharedsecretbytes()
  ```

  **Реализация C:** [kem_xwing.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fxwing%2Fkem_xwing.c&lang=ru#line-72)

  Источник: [crypto_kem_xwing.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_xwing.h&lang=ru#line-29) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_39ab17741e8e32c1).

  <a id="reading-method-capi_39ab17741e8e32c1"></a>

  [По теме: Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru)

<a id="purpose-key-wrap"></a>
## Упаковка ключей

Key wrapping защищает материал ключа для хранения или передачи под другим ключом.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `cipher`, `key`, `keybits`, `is_wrap` | NIST-KW context подготавливается ключом упаковки; `keybits` — биты, `is_wrap` выбирает подготовку для wrap или unwrap. |
| `mode`, `input`, `in_len` | `mode` выбирает KW либо KWP; `input` содержит упаковываемые или распаковываемые байты, `in_len` — их число. |
| `output`, `out_size`, `out_len` | Выходной буфер имеет `out_size` байтов; `out_len` принимает длину полученного ключевого материала или упаковки. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto.mbedtls_nist_kw_free`](../../docs/core_catalog/bindings/crypto.lm2#L22293)

  Эта function освобождает и очищает указанный context переноса ключа и базовый подконтекст шифрования.

  **Форма вызова [`mbedtls_nist_kw_free`](../../docs/core_catalog/bindings/crypto.lm2#L22293):**

  ```lm2
  crypto.mbedtls\mbedtls_nist_kw_free(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Свободный context

  </details>

  **Реализация C:** [nist_kw.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnist_kw.c&lang=ru#line-103)

  Источник: [nist_kw.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnist_kw.c&lang=ru#line-100) · [nist_kw.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnist_kw.h&lang=ru#line-91) · [LMX adapter: crypto.lm2:22288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22288)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_fec3a4431fd517da).

  <a id="reading-method-capi_fec3a4431fd517da"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_nist_kw_init`](../../docs/core_catalog/bindings/crypto.lm2#L22300)

  Эта function инициализирует указанный context переноса ключей, чтобы сделать ссылки действительными и подготовить context для mbedtls_nist_kw_setkey() или mbedtls_nist_kw_free().

  **Форма вызова [`mbedtls_nist_kw_init`](../../docs/core_catalog/bindings/crypto.lm2#L22300):**

  ```lm2
  crypto.mbedtls\mbedtls_nist_kw_init(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Инициализировать context

  </details>

  **Реализация C:** [nist_kw.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnist_kw.c&lang=ru#line-46)

  Источник: [nist_kw.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnist_kw.c&lang=ru#line-43) · [nist_kw.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnist_kw.h&lang=ru#line-59) · [LMX adapter: crypto.lm2:22288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22288)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4348fb2694c57fc2).

  <a id="reading-method-capi_4348fb2694c57fc2"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_nist_kw_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10161)

  Процедура проверки упаковки ключей.

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_nist_kw_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10161):**

  ```lm2
  crypto.mbedtls\mbedtls_nist_kw_self_test(input_verbose)
  ```

  <a id="worked-capi_e823aa7929f9da55"></a>
  **Пример на LMX · `mbedtls_nist_kw_self_test`**

  Проверим `NIST_KW` без промежуточного вывода.

  ```lm2
  int:
      verbose := 0
      status := crypto.mbedtls\mbedtls_nist_kw_self_test(verbose)
      passed := status = 0
  ```

  Нулевой код даёт `passed = 1`. Сам код остаётся в `status` для диагностики.

  **Реализация C:** [nist_kw.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnist_kw.c&lang=ru#line-584)

  Источник: [nist_kw.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnist_kw.h&lang=ru#line-153) · [LMX adapter: crypto.lm2:10042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10042) · [nist_kw.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnist_kw.h&lang=ru#line-159) · [LMX adapter: crypto.lm2:10042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10042)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e823aa7929f9da55).

  <a id="reading-method-capi_e823aa7929f9da55"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_nist_kw_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L17402)

  Эта function инициализирует context переноса ключей, заданный в parameter ctx, и устанавливает cryptographic key.

  **Результат:** `0` об успехе.
  `MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA` для любого неверного ввода.
  `MBEDTLS_ERR_CIPHER_FEATURE_UNAVAILABLE` для битовых блочных шифров 128, которые не поддерживаются.
  специфичный для шифрования error code при сбое базового шифра.

  **Форма вызова [`mbedtls_nist_kw_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L17402):**

  ```lm2
  crypto.mbedtls\mbedtls_nist_kw_setkey(input_ctx input_cipher input_key input_keybits input_is_wrap)
  ```

  **Реализация C:** [nist_kw.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnist_kw.c&lang=ru#line-51)

  Источник: [nist_kw.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnist_kw.h&lang=ru#line-69) · [LMX adapter: crypto.lm2:17385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17385) · [nist_kw.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnist_kw.h&lang=ru#line-85) · [LMX adapter: crypto.lm2:17385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17385)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_829d6f6424cb7fd6).

  <a id="reading-method-capi_829d6f6424cb7fd6"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_nist_kw_unwrap`](../../docs/core_catalog/bindings/crypto.lm2#L17432)

  Эта function расшифровывает buffer, используя перенос ключей.

  **Результат:** `0` об успехе.
  `MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA` — недопустимая длина ввода.
  `MBEDTLS_ERR_CIPHER_AUTH_FAILED` — ошибка проверки зашифрованного текста.
  специфичный для шифрования error code при сбое базового шифра.

  **Форма вызова [`mbedtls_nist_kw_unwrap`](../../docs/core_catalog/bindings/crypto.lm2#L17432):**

  ```lm2
  crypto.mbedtls\mbedtls_nist_kw_unwrap(input_ctx input_mode input_input input_in_len input_output input_out_len input_out_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  KW-AD as определено в SP 800-38F разделе 6.2
  KWP-AD as определено в SP 800-38F разделе 6.3

  </details>

  **Реализация C:** [nist_kw.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnist_kw.c&lang=ru#line-323)

  Источник: [nist_kw.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnist_kw.c&lang=ru#line-319) · [nist_kw.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnist_kw.h&lang=ru#line-124) · [LMX adapter: crypto.lm2:17407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17407)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ca0270b9300e4117).

  <a id="reading-method-capi_ca0270b9300e4117"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_nist_kw_wrap`](../../docs/core_catalog/bindings/crypto.lm2#L17450)

  Эта function шифрует buffer, используя перенос ключей.

  **Результат:** `0` об успехе.
  `MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA` — недопустимая длина ввода.
  специфичный для шифрования error code при сбое базового шифра.

  **Форма вызова [`mbedtls_nist_kw_wrap`](../../docs/core_catalog/bindings/crypto.lm2#L17450):**

  ```lm2
  crypto.mbedtls\mbedtls_nist_kw_wrap(input_ctx input_mode input_input input_in_len input_output input_out_len input_out_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  KW-AE as определено в SP 800-38F разделе 6.2
  KWP-AE as определено в SP 800-38F разделе 6.3

  </details>

  **Реализация C:** [nist_kw.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnist_kw.c&lang=ru#line-129)

  Источник: [nist_kw.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnist_kw.c&lang=ru#line-125) · [nist_kw.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnist_kw.h&lang=ru#line-99) · [LMX adapter: crypto.lm2:17407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17407)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d87a0427be11e322).

  <a id="reading-method-capi_d87a0427be11e322"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

<a id="purpose-big-integers"></a>
## Многословная арифметика

Большие числа хранятся несколькими машинными словами; функции выполняют арифметику, сравнение и преобразование представления.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `X`, `A`, `B`, `Y`, `b`, `z`, `G`, `min` | MPI-объекты и целочисленные операнды. `X`/`G` принимает результат соответствующей арифметической операции; copy использует отдельные `X` и `Y`. |
| `Q`, `R`, `E`, `N`, `prec_RR` | Div записывает частное `Q` и остаток R; exp_mod получает показатель `E`, модуль `N` и необязательный кеш `prec_RR`. |
| `buf`, `buflen`, `olen`, `s`, `radix`, `fin` | Двоичное представление передаётся байтами; string/file использует `radix` 2…16. `olen` принимает требуемую/записанную длину строкового результата. |
| `size`, `nblimbs`, `nbits`, `f_rng`, `p_rng`, `flags` | `size` для binary/random — байты, `nbits` — биты, `nblimbs` — число внутренних limbs. Генерация передаёт RNG вместе с состоянием. |
| `swap`, `r`, `ret`, `verbose` | `swap` управляет conditional `swap`; r/`ret` принимает результат отдельных проверок, `verbose` включает вывод результатов самопроверки. |
| `count`, `p`, `fout` | `count` — число битов сдвига MPI. В `write_file` строка `p` задаёт префикс, `fout` — поток вывода; при `fout = NULL` используется стандартный вывод. |

- [`crypto.mbedtls_mpi_add_abs`](../../docs/core_catalog/bindings/crypto.lm2#L17097)

  Выполните unsigned сложение MPI: X = |A| + |Б|

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED, если не удалось выделить memory.
  Еще один отрицательный error code при разного рода сбоях.

  **Форма вызова [`mbedtls_mpi_add_abs`](../../docs/core_catalog/bindings/crypto.lm2#L17097):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_add_abs(input_X input_A input_B)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  unsigned сложение: X = |A| + |Б|  (HAC 14.7)

  </details>

  **Реализация C:** [bignum.c:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-1005)

  Источник: [bignum.c:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-1002) · [bignum.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-685) · [LMX adapter: crypto.lm2:17086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17086)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_fcea906db8a0f111).

  <a id="reading-method-capi_fcea906db8a0f111"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_add_int`](../../docs/core_catalog/bindings/crypto.lm2#L17022)

  Выполните signed сложение MPI и integer: X = A + b.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED, если не удалось выделить memory.
  Еще один отрицательный error code при разного рода сбоях.

  **Форма вызова [`mbedtls_mpi_add_int`](../../docs/core_catalog/bindings/crypto.lm2#L17022):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_add_int(input_X input_A input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  signed сложение: X = A + b

  </details>

  **Реализация C:** [bignum.c:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-1166)

  Источник: [bignum.c:1163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-1163) · [bignum.h:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-742) · [LMX adapter: crypto.lm2:17010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17010)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_748c10f26a48f6fa).

  <a id="reading-method-capi_748c10f26a48f6fa"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_add_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L17107)

  Выполните signed сложение MPI: X = A + B.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED, если не удалось выделить memory.
  Еще один отрицательный error code при разного рода сбоях.

  **Форма вызова [`mbedtls_mpi_add_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L17107):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_add_mpi(input_X input_A input_B)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  signed сложение: X = A + B

  </details>

  **Реализация C:** [bignum.c:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-1150)

  Источник: [bignum.c:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-1147) · [bignum.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-714) · [LMX adapter: crypto.lm2:17086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17086)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f1373396492825af).

  <a id="reading-method-capi_f1373396492825af"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L21387)

  Возвращает количество bit до старшего bit значения `1.` включительно.

  **Результат:** Число bit до старшего bit значения `1.` включительно.

  **Форма вызова [`mbedtls_mpi_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L21387):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_bitlen(input_X)
  ```

  <a id="worked-capi_5feb1e07ff2962e4"></a>
  **Пример на LMX · `mbedtls_mpi_bitlen`**

  Сверим ответ `mbedtls_mpi_bitlen` с контрольным значением `expected` того же типа.

  ```lm2
  observed :size_t crypto.mbedtls\mbedtls_mpi_bitlen(X)
  matches :int (observed = expected)
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  * \note Это то же самое, что и index старшего bit значения, начинающийся с единицы, `1.`.

  Вернуть количество bit

  </details>

  **Реализация C:** [bignum.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-478)

  Источник: [bignum.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-475) · [bignum.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-430) · [LMX adapter: crypto.lm2:21380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21380)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5feb1e07ff2962e4).

  <a id="reading-method-capi_5feb1e07ff2962e4"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_cmp_abs`](../../docs/core_catalog/bindings/crypto.lm2#L21368)

  Сравните абсолютные значения двух MPI.

  **Результат:** `1`, если `|X|` больше, чем `|Y|`.
  \c -1, если `|X|` меньше, чем `|Y|`.
  `0` , если `|X|` равен `|Y|`.

  **Форма вызова [`mbedtls_mpi_cmp_abs`](../../docs/core_catalog/bindings/crypto.lm2#L21368):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_cmp_abs(input_X input_Y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сравнить unsigned значения

  </details>

  **Реализация C:** [bignum.c:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-899)

  Источник: [bignum.c:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-896) · [bignum.h:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-631) · [LMX adapter: crypto.lm2:21360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21360)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_355462bba370480f).

  <a id="reading-method-capi_355462bba370480f"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_cmp_int`](../../docs/core_catalog/bindings/crypto.lm2#L12776)

  Сравните MPI с integer.

  **Результат:** `1`, если `X` больше, чем `z.` \c -1, если `X` меньше, чем `z.`
  `0` , если `X` равен `z.`

  **Форма вызова [`mbedtls_mpi_cmp_int`](../../docs/core_catalog/bindings/crypto.lm2#L12776):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_cmp_int(input_X input_z)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сравните значения со знаком

  </details>

  **Реализация C:** [bignum.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-989)

  Источник: [bignum.c:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-986) · [bignum.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-673) · [LMX adapter: crypto.lm2:12767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12767)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7a36eed3e5225042).

  <a id="reading-method-capi_7a36eed3e5225042"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_cmp_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L21376)

  Сравните два MPI.

  **Результат:** `1`, если `X` больше, чем `Y.` \c -1, если `X` меньше, чем `Y.`
  `0` , если `X` равен `Y.`

  **Форма вызова [`mbedtls_mpi_cmp_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L21376):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_cmp_mpi(input_X input_Y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сравните значения со знаком

  </details>

  **Реализация C:** [bignum.c:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-940)

  Источник: [bignum.c:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-937) · [bignum.h:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-643) · [LMX adapter: crypto.lm2:21360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21360)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_11dec85cdef97aea).

  <a id="reading-method-capi_11dec85cdef97aea"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_copy`](../../docs/core_catalog/bindings/crypto.lm2#L17005)

  Сделайте копию MPI.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED, если не удалось выделить memory.
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_mpi_copy`](../../docs/core_catalog/bindings/crypto.lm2#L17005):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_copy(input_X input_Y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Скопируйте содержимое Y в X.

  Эта function не является постоянной по времени. Ведущие нули в Y можно удалить.

  Убедитесь, что X не уменьшается. Это не гарантируется общедоступным API, но некоторый код в модуле bignum все еще может полагаться на это свойство.

  Примечание. buffer конечности в пункте назначения MPI увеличивается, если необходимо сохранить значение в источнике MPI.

  </details>

  **Реализация C:** [bignum.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-307)

  Источник: [bignum.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-299) · [bignum.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-293) · [LMX adapter: crypto.lm2:16995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16995)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d339b68b0049f6d8).

  <a id="reading-method-capi_d339b68b0049f6d8"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_div_int`](../../docs/core_catalog/bindings/crypto.lm2#L17219)

  Выполните деление с остатком MPI на integer: A = Q * b + R.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED, если не удалось выделить memory.
  #MBEDTLS_ERR_MPI_DIVISION_BY_ZERO, если `b` равен нулю.
  Еще один отрицательный error code при разного рода сбоях.

  **Форма вызова [`mbedtls_mpi_div_int`](../../docs/core_catalog/bindings/crypto.lm2#L17219):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_div_int(input_Q input_R input_A input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Деление на int: A = Q*b + R

  </details>

  **Реализация C:** [bignum.c:1521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-1521)

  Источник: [bignum.c:1518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-1518) · [bignum.h:823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-823) · [LMX adapter: crypto.lm2:17204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17204)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0aa474c5b82a2387).

  <a id="reading-method-capi_0aa474c5b82a2387"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_div_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L17238)

  Выполните деление с остатком двух MPI: A = Q * B + R.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED, если не удалось выделить memory.
  #MBEDTLS_ERR_MPI_DIVISION_BY_ZERO, если `B` равен нулю.
  Еще один отрицательный error code при разного рода сбоях.

  **Форма вызова [`mbedtls_mpi_div_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L17238):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_div_mpi(input_Q input_R input_A input_B)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Деление на mbedtls_mpi: A = Q*B + R (HAC 14.20)

  </details>

  **Реализация C:** [bignum.c:1398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-1398)

  Источник: [bignum.c:1395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-1395) · [bignum.h:802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-802) · [LMX adapter: crypto.lm2:17224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17224)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_95c298c7455e792f).

  <a id="reading-method-capi_95c298c7455e792f"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_exp_mod`](../../docs/core_catalog/bindings/crypto.lm2#L17181)

  Выполните модульное возведение в степень: X = A^E mod N

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED, если не удалось выделить memory.
  #MBEDTLS_ERR_MPI_BAD_INPUT_DATA, если `N` отрицательное или четное значение, или если `E` отрицательное значение.
  Еще один отрицательный error code при разного рода сбоях.

  **Форма вызова [`mbedtls_mpi_exp_mod`](../../docs/core_catalog/bindings/crypto.lm2#L17181):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_exp_mod(input_X input_A input_E input_N input_prec_RR)
  ```

  **Реализация C:** [bignum.c:1737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-1737)

  Источник: [bignum.h:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-883) · [LMX adapter: crypto.lm2:17161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17161) · [bignum.h:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-910) · [LMX adapter: crypto.lm2:17161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17161)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_dfe2b618e3f3969d).

  <a id="reading-method-capi_dfe2b618e3f3969d"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_fill_random`](../../docs/core_catalog/bindings/crypto.lm2#L17345)

  Заполните MPI количеством случайных byte.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED, если не удалось выделить memory.
  Еще один отрицательный error code при сбое.

  **Форма вызова [`mbedtls_mpi_fill_random`](../../docs/core_catalog/bindings/crypto.lm2#L17345):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_fill_random(input_X input_size input_f_rng input_p_rng)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NULL, если `f_rng` не требует argument context.

  примечание: byte, полученные из RNG, интерпретируются как представление MPI с обратным порядком byte; это может быть актуально в таких приложениях, как детерминированный ECDSA.

  </details>

  **Реализация C:** [bignum.c:1881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-1881)

  Источник: [bignum.h:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-914) · [LMX adapter: crypto.lm2:17331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17331) · [bignum.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-931) · [LMX adapter: crypto.lm2:17331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17331)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f937120edb841216).

  <a id="reading-method-capi_f937120edb841216"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_gcd`](../../docs/core_catalog/bindings/crypto.lm2#L17066)

  Вычислите наибольший общий делитель: G = НОД(A, B)

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED, если не удалось выделить memory.
  Еще один отрицательный error code при разного рода сбоях.

  **Форма вызова [`mbedtls_mpi_gcd`](../../docs/core_catalog/bindings/crypto.lm2#L17066):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_gcd(input_G input_A input_B)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Наибольший общий делитель: G = gcd(A, B) Обертка для mbedtls_mpi_gcd_modinv(), снимающая его ограничения.

  </details>

  **Реализация C:** [bignum.c:1825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-1825)

  Источник: [bignum.c:1821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-1821) · [bignum.h:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-973) · [LMX adapter: crypto.lm2:17054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17054)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d0883fb0a8ea18b6).

  <a id="reading-method-capi_d0883fb0a8ea18b6"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_gen_prime`](../../docs/core_catalog/bindings/crypto.lm2#L17326)

  Создайте простое число.

  **Результат:** `0` в случае успеха, и в этом случае `X` содержит, вероятно, простое число.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED, если не удалось выделить memory.
  #MBEDTLS_ERR_MPI_BAD_INPUT_DATA, если `nbits` не находится между

  **Форма вызова [`mbedtls_mpi_gen_prime`](../../docs/core_catalog/bindings/crypto.lm2#L17326):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_gen_prime(input_X input_nbits input_flags input_f_rng input_p_rng)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  3 и #MBEDTLS_MPI_MAX_BITS.

  </details>

  **Реализация C:** [bignum.c:2278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-2278)

  Источник: [bignum.h:1050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-1050) · [LMX adapter: crypto.lm2:17308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17308) · [bignum.h:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-1069) · [LMX adapter: crypto.lm2:17308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17308)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_35b605587a604d9c).

  <a id="reading-method-capi_35b605587a604d9c"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_grow`](../../docs/core_catalog/bindings/crypto.lm2#L17294)

  Увеличьте MPI до указанного количества конечностей.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED, если не удалось выделить memory.
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_mpi_grow`](../../docs/core_catalog/bindings/crypto.lm2#L17294):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_grow(input_X input_nblimbs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Увеличить до указанного количества конечностей

  Примечание. Эта function ничего не делает, если MPI уже достаточно велик.

  </details>

  **Реализация C:** [bignum.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-209)

  Источник: [bignum.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-206) · [bignum.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-261) · [LMX adapter: crypto.lm2:17284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17284)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e415d9c160193b5d).

  <a id="reading-method-capi_e415d9c160193b5d"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_inv_mod`](../../docs/core_catalog/bindings/crypto.lm2#L17156)

  Вычислите обратное модульное выражение: X = A^-1 mod N

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED, если не удалось выделить memory.
  #MBEDTLS_ERR_MPI_BAD_INPUT_DATA, если `N` меньше или равно единице.
  #MBEDTLS_ERR_MPI_NOT_ACCEPTABLE, если `A` не имеет обратного модуля по отношению к `N.`.

  **Форма вызова [`mbedtls_mpi_inv_mod`](../../docs/core_catalog/bindings/crypto.lm2#L17156):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_inv_mod(input_X input_A input_N)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Модульный инверсный: X = A^-1 mod N

  Обертка mbedtls_mpi_gcd_modinv_odd(), снимающая его ограничения.

  </details>

  **Реализация C:** [bignum.c:2042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-2042)

  Источник: [bignum.c:2037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-2037) · [bignum.h:988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-988) · [LMX adapter: crypto.lm2:17141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17141)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_39abd6dfe857908b).

  <a id="reading-method-capi_39abd6dfe857908b"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_lsb`](../../docs/core_catalog/bindings/crypto.lm2#L21394)

  Возвращает количество bit значения `0` перед младшим bit значения `1.`.

  **Результат:** Количество bit значения `0` перед младшим bit значения `1` в `X.`.

  **Форма вызова [`mbedtls_mpi_lsb`](../../docs/core_catalog/bindings/crypto.lm2#L21394):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_lsb(input_X)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает количество менее значимых нулевых bit

  примечание: это то же самое, что index младшего значащего bit значения `1.`, отсчитываемый от нуля.

  </details>

  **Реализация C:** [bignum.c:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-462)

  Источник: [bignum.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-459) · [bignum.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-416) · [LMX adapter: crypto.lm2:21380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21380)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_402fde8346fad707).

  <a id="reading-method-capi_402fde8346fad707"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_lt_mpi_ct`](../../docs/core_catalog/bindings/crypto.lm2#L12794)

  Проверьте, меньше ли MPI другого за постоянное время.

  **Результат:** 0 об успехе.
  MBEDTLS_ERR_MPI_BAD_INPUT_DATA, если выделенная длина двух входных MPI не одинакова.

  **Форма вызова [`mbedtls_mpi_lt_mpi_ct`](../../docs/core_catalog/bindings/crypto.lm2#L12794):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_lt_mpi_ct(input_X input_Y input_ret)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  1, если `X` меньше `Y.`
  0 , если `X` больше или равен `Y.`

  Сравнить значения со знаком в постоянное время

  </details>

  **Реализация C:** [bignum.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-57)

  Источник: [bignum.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-54) · [bignum.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-655) · [LMX adapter: crypto.lm2:12781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12781)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e81ccefa0a9816b7).

  <a id="reading-method-capi_e81ccefa0a9816b7"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_mod_int`](../../docs/core_catalog/bindings/crypto.lm2#L17380)

  Выполните модульное сокращение относительно integer. г = мод b

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED, если не удалось выделить memory.
  #MBEDTLS_ERR_MPI_DIVISION_BY_ZERO, если `b` равен нулю.
  #MBEDTLS_ERR_MPI_NEGATIVE_VALUE, если `b` отрицательный.
  Еще один отрицательный error code при разного рода сбоях.

  **Форма вызова [`mbedtls_mpi_mod_int`](../../docs/core_catalog/bindings/crypto.lm2#L17380):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_mod_int(input_r input_A input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  По модулю: r = A mod b

  </details>

  **Реализация C:** [bignum.c:1565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-1565)

  Источник: [bignum.c:1562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-1562) · [bignum.h:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-864) · [LMX adapter: crypto.lm2:17367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17367)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3e41074092fd2a68).

  <a id="reading-method-capi_3e41074092fd2a68"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_mod_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L17082)

  Выполните модульное сокращение. R = мод B

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED, если не удалось выделить memory.
  #MBEDTLS_ERR_MPI_DIVISION_BY_ZERO, если `B` равен нулю.
  #MBEDTLS_ERR_MPI_NEGATIVE_VALUE, если `B` отрицательный.
  Еще один отрицательный error code при разного рода сбоях.

  **Форма вызова [`mbedtls_mpi_mod_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L17082):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_mod_mpi(input_R input_A input_B)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  По модулю: R = A mod B

  </details>

  **Реализация C:** [bignum.c:1539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-1539)

  Источник: [bignum.c:1536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-1536) · [bignum.h:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-844) · [LMX adapter: crypto.lm2:17070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17070)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_69b8f440943f256d).

  <a id="reading-method-capi_69b8f440943f256d"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_mul_int`](../../docs/core_catalog/bindings/crypto.lm2#L17049)

  Выполните умножение MPI на integer без знака: X = A * b.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED, если не удалось выделить memory.
  Еще один отрицательный error code при разного рода сбоях.

  **Форма вызова [`mbedtls_mpi_mul_int`](../../docs/core_catalog/bindings/crypto.lm2#L17049):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_mul_int(input_X input_A input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовое умножение: X = A * b

  </details>

  **Реализация C:** [bignum.c:1258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-1258)

  Источник: [bignum.c:1255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-1255) · [bignum.h:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-786) · [LMX adapter: crypto.lm2:17037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17037)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7ea1952a7d2e5e40).

  <a id="reading-method-capi_7ea1952a7d2e5e40"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_mul_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L17117)

  Выполните умножение двух MPI: X = A * B.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED, если не удалось выделить memory.
  Еще один отрицательный error code при разного рода сбоях.

  **Форма вызова [`mbedtls_mpi_mul_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L17117):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_mul_mpi(input_X input_A input_B)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовое умножение: X = A * B (HAC 14.12)

  </details>

  **Реализация C:** [bignum.c:1198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-1198)

  Источник: [bignum.c:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-1195) · [bignum.h:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-771) · [LMX adapter: crypto.lm2:17086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17086)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f5c3a1b797c2bb96).

  <a id="reading-method-capi_f5c3a1b797c2bb96"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_random`](../../docs/core_catalog/bindings/crypto.lm2#L16990)

  Генерируйте случайное число равномерно в диапазоне.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED, если не удалось выделить memory.
  #MBEDTLS_ERR_MPI_BAD_INPUT_DATA, если `min` или `N` недействительны или они несовместимы.
  #MBEDTLS_ERR_MPI_NOT_ACCEPTABLE, если реализации не удалось найти подходящее значение за ограниченное количество попыток. Вероятность этого незначительна, если `N` значительно больше, чем `min`, что справедливо для всех обычных криптографических приложений.
  Еще один отрицательный error code при сбое.

  **Форма вызова [`mbedtls_mpi_random`](../../docs/core_catalog/bindings/crypto.lm2#L16990):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_random(input_X input_min input_N input_f_rng input_p_rng)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function генерирует случайное число от `min` включительно до N исключая.

  Процедура соответствует RFC 6979 §3.3 (детерминированный ECDSA), когда RNG является соответствующим образом параметризованным instance HMAC_DRBG, а `min` — `1.`.

  min можно достичь, но верхнюю границу `N` нельзя.

  N должно быть строго больше `min.`.

  Примечание. Возможные выходы `N - min`. Нижняя граница

  </details>

  **Реализация C:** [bignum.c:1900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-1900)

  Источник: [bignum.h:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-935) · [LMX adapter: crypto.lm2:16970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16970) · [bignum.h:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-967) · [LMX adapter: crypto.lm2:16970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16970)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8d0004d38eab3071).

  <a id="reading-method-capi_8d0004d38eab3071"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_read_binary`](../../docs/core_catalog/bindings/crypto.lm2#L16907)

  Импортируйте MPI из двоичных данных без знака с прямым порядком байтов.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED, если не удалось выделить memory.
  Еще один отрицательный error code при разного рода сбоях.

  **Форма вызова [`mbedtls_mpi_read_binary`](../../docs/core_catalog/bindings/crypto.lm2#L16907):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_read_binary(input_X input_buf input_buflen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  buflen byte.

  Импортировать X из unsigned двоичных данных, с прямым порядком byte.

  Эта function гарантированно вернет MPI с ровно необходимым количеством конечностей (в частности, она не пропускает 0 во входных данных).

  </details>

  **Реализация C:** [bignum.c:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-825)

  Источник: [bignum.c:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-819) · [bignum.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-539) · [LMX adapter: crypto.lm2:16895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16895)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c99ded3319ba39eb).

  <a id="reading-method-capi_c99ded3319ba39eb"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_read_binary_le`](../../docs/core_catalog/bindings/crypto.lm2#L16917)

  Импортировать X из unsigned двоичных данных, с прямым порядком байтов.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED, если не удалось выделить memory.
  Еще один отрицательный error code при разного рода сбоях.

  **Форма вызова [`mbedtls_mpi_read_binary_le`](../../docs/core_catalog/bindings/crypto.lm2#L16917):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_read_binary_le(input_X input_buf input_buflen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  buflen byte.

  Импортировать X из unsigned двоичных данных, с прямым порядком byte.

  Эта function гарантированно вернет MPI с ровно необходимым количеством конечностей (в частности, она не пропускает 0 во входных данных).

  </details>

  **Реализация C:** [bignum.c:798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-798)

  Источник: [bignum.c:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-792) · [bignum.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-554) · [LMX adapter: crypto.lm2:16895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16895)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c41d10f3b4b15ba4).

  <a id="reading-method-capi_c41d10f3b4b15ba4"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_read_file`](../../docs/core_catalog/bindings/crypto.lm2#L16950)

  Прочитайте MPI из строки открытого файла.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_MPI_BUFFER_TOO_SMALL, если buffer чтения файла слишком мал.
  Еще один отрицательный error code при сбое.

  **Форма вызова [`mbedtls_mpi_read_file`](../../docs/core_catalog/bindings/crypto.lm2#L16950):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_read_file(input_X input_radix input_fin)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Прочитать X из открытого файла

  Примечание. В случае успеха эта function перемещает stream файлов в конец текущей строки или на EOF.

  function возвращает `0` в пустой строке.

  Ведущие пробелы игнорируются, как и префикс «0x» для системы счисления `16.`.

  </details>

  **Реализация C:** [bignum.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-705)

  Источник: [bignum.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-702) · [bignum.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-497) · [LMX adapter: crypto.lm2:16938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16938)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f1d0d0f622aa706d).

  <a id="reading-method-capi_f1d0d0f622aa706d"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_read_string`](../../docs/core_catalog/bindings/crypto.lm2#L16933)

  Импортируйте MPI из string ASCII.

  **Результат:** `0` в случае успеха.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_mpi_read_string`](../../docs/core_catalog/bindings/crypto.lm2#L16933):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_read_string(input_X input_radix input_s)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Импорт из string ASCII.

  </details>

  **Реализация C:** [bignum.c:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-518)

  Источник: [bignum.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-515) · [bignum.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-459) · [LMX adapter: crypto.lm2:16922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16922)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_eda49634a1978efa).

  <a id="reading-method-capi_eda49634a1978efa"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_safe_cond_swap`](../../docs/core_catalog/bindings/crypto.lm2#L17255)

  Выполните безопасную условную замену, которая не показывает, было ли условие истинным или нет.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED, если не удалось выделить memory.
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_mpi_safe_cond_swap`](../../docs/core_catalog/bindings/crypto.lm2#L17255):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_safe_cond_swap(input_X input_Y input_swap)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Условно поменять местами X и Y, не теряя информации о том, был ли произведен обмен или нет.
  Здесь недопустимо просто менять местами pointer, это приведет к разным шаблонам доступа к memory при последующем использовании X и Y.

  Примечание. Эта function эквивалентна if( swap ) mbedtls_mpi_swap( X, Y ); за исключением того, что он позволяет избежать утечки любой информации о том, была ли произведена замена или нет (приведенный выше код может утечь информацию посредством прогнозирования ветвей и/или анализа шаблонов доступа к memory).

  предупреждение: если `swap` не является ни 0, ни 1, результат этой function неопределенен, и `X` и `Y` могут получить значения, отличные от исходных.

  </details>

  **Реализация C:** [bignum.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-149)

  Источник: [bignum.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-143) · [bignum.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-346) · [LMX adapter: crypto.lm2:17243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17243)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6df9453e93f4c975).

  <a id="reading-method-capi_6df9453e93f4c975"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10154)

  План осмотра

  **Результат:** 0 в случае успеха или 1, если тест не пройден.

  **Форма вызова [`mbedtls_mpi_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10154):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_self_test(input_verbose)
  ```

  **Реализация C:** [bignum.c:2412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-2412)

  Источник: [bignum.c:2409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-2409) · [bignum.h:1075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-1075) · [LMX adapter: crypto.lm2:10042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10042)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b1aae2e1518969bf).

  <a id="reading-method-capi_b1aae2e1518969bf"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_shift_l`](../../docs/core_catalog/bindings/crypto.lm2#L17271)

  Выполните сдвиг влево на счете MPI: X <<=

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED, если не удалось выделить memory.
  Еще один отрицательный error code при разного рода сбоях.

  **Форма вызова [`mbedtls_mpi_shift_l`](../../docs/core_catalog/bindings/crypto.lm2#L17271):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_shift_l(input_X input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сдвиг влево: X <<= счетчик

  </details>

  **Реализация C:** [bignum.c:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-866)

  Источник: [bignum.c:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-863) · [bignum.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-605) · [LMX adapter: crypto.lm2:17260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17260)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a92c77cf6ad3d8c6).

  <a id="reading-method-capi_a92c77cf6ad3d8c6"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_shift_r`](../../docs/core_catalog/bindings/crypto.lm2#L17280)

  Выполните сдвиг вправо на MPI: X >>= count

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED, если не удалось выделить memory.
  Еще один отрицательный error code при разного рода сбоях.

  **Форма вызова [`mbedtls_mpi_shift_r`](../../docs/core_catalog/bindings/crypto.lm2#L17280):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_shift_r(input_X input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сдвиг вправо: X >>= счетчик

  </details>

  **Реализация C:** [bignum.c:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-888)

  Источник: [bignum.c:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-885) · [bignum.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-619) · [LMX adapter: crypto.lm2:17260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17260)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_03df24a06517df84).

  <a id="reading-method-capi_03df24a06517df84"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_shrink`](../../docs/core_catalog/bindings/crypto.lm2#L17303)

  Эта function изменяет размер MPI вниз, сохраняя по крайней мере указанное количество конечностей.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED, если не удалось выделить memory (это может произойти только при увеличении размера).
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_mpi_shrink`](../../docs/core_catalog/bindings/crypto.lm2#L17303):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_shrink(input_X input_nblimbs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `X` меньше `nblimbs`, вместо этого его размер увеличивается.

  Уменьшите размер настолько, насколько это возможно, сохраняя при этом хотя бы указанное количество конечностей.

  </details>

  **Реализация C:** [bignum.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-240)

  Источник: [bignum.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-236) · [bignum.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-276) · [LMX adapter: crypto.lm2:17284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17284)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_91bb33584b4ca1fd).

  <a id="reading-method-capi_91bb33584b4ca1fd"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_sub_abs`](../../docs/core_catalog/bindings/crypto.lm2#L17127)

  Выполните unsigned вычитание MPI: X = |A| - |Б|

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_MPI_NEGATIVE_VALUE, если `B` больше, чем `A.`. Еще один отрицательный error code при различных видах сбоев.

  **Форма вызова [`mbedtls_mpi_sub_abs`](../../docs/core_catalog/bindings/crypto.lm2#L17127):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_sub_abs(input_X input_A input_B)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  unsigned вычитание: X = |A| - |Б|  (HAC 14.9, 14.10)

  </details>

  **Реализация C:** [bignum.c:1066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-1066)

  Источник: [bignum.c:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-1063) · [bignum.h:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-699) · [LMX adapter: crypto.lm2:17086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17086)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_12bf815d3a417183).

  <a id="reading-method-capi_12bf815d3a417183"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_sub_int`](../../docs/core_catalog/bindings/crypto.lm2#L17032)

  Выполните signed вычитание MPI и integer: X = A - b.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED, если не удалось выделить memory.
  Еще один отрицательный error code при разного рода сбоях.

  **Форма вызова [`mbedtls_mpi_sub_int`](../../docs/core_catalog/bindings/crypto.lm2#L17032):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_sub_int(input_X input_A input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  signed вычитание: X = A - b

  </details>

  **Реализация C:** [bignum.c:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-1182)

  Источник: [bignum.c:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-1179) · [bignum.h:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-756) · [LMX adapter: crypto.lm2:17010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17010)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_45056d62ff61be83).

  <a id="reading-method-capi_45056d62ff61be83"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_sub_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L17137)

  Выполните signed вычитание MPI: X = A - B.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED, если не удалось выделить memory.
  Еще один отрицательный error code при разного рода сбоях.

  **Форма вызова [`mbedtls_mpi_sub_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L17137):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_sub_mpi(input_X input_A input_B)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  signed вычитание: X = A - B

  </details>

  **Реализация C:** [bignum.c:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-1158)

  Источник: [bignum.c:1155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-1155) · [bignum.h:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-728) · [LMX adapter: crypto.lm2:17086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17086)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4cf3d2014a6af0f9).

  <a id="reading-method-capi_4cf3d2014a6af0f9"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_swap`](../../docs/core_catalog/bindings/crypto.lm2#L22267)

  Поменяйте местами содержимое двух MPI.

  **Форма вызова [`mbedtls_mpi_swap`](../../docs/core_catalog/bindings/crypto.lm2#L22267):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_swap(input_X input_Y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Поменяйте местами содержимое X и Y

  </details>

  **Реализация C:** [bignum.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-349)

  Источник: [bignum.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-346) · [bignum.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-308) · [LMX adapter: crypto.lm2:22261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22261)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_495c914916ec23a3).

  <a id="reading-method-capi_495c914916ec23a3"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_write_binary`](../../docs/core_catalog/bindings/crypto.lm2#L12812)

  Экспортируйте X в unsigned двоичные данные, с прямым порядком байтов. Всегда заполняет весь buffer, который начинается с нулей, если число меньше.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_MPI_BUFFER_TOO_SMALL, если размер `buf` недостаточно велик для хранения значения `X.`. Еще один отрицательный error code при различных видах сбоев.

  **Форма вызова [`mbedtls_mpi_write_binary`](../../docs/core_catalog/bindings/crypto.lm2#L12812):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_write_binary(input_X input_buf input_buflen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  buflen byte.

  Экспортировать X в unsigned двоичные данные, с прямым порядком byte

  </details>

  **Реализация C:** [bignum.c:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-857)

  Источник: [bignum.c:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-854) · [bignum.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-569) · [LMX adapter: crypto.lm2:12799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12799)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3eee7ac833f79937).

  <a id="reading-method-capi_3eee7ac833f79937"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_write_binary_le`](../../docs/core_catalog/bindings/crypto.lm2#L12823)

  Экспортируйте X в unsigned двоичные данные с прямым порядком байтов. Всегда заполняет весь buffer, который заканчивается нулями, если число меньше.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_MPI_BUFFER_TOO_SMALL, если размер `buf` недостаточно велик для хранения значения `X.`. Еще один отрицательный error code при различных видах сбоев.

  **Форма вызова [`mbedtls_mpi_write_binary_le`](../../docs/core_catalog/bindings/crypto.lm2#L12823):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_write_binary_le(input_X input_buf input_buflen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  buflen byte.

  Экспортировать X в unsigned двоичные данные, с прямым порядком byte.

  </details>

  **Реализация C:** [bignum.c:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-848)

  Источник: [bignum.c:845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-845) · [bignum.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-587) · [LMX adapter: crypto.lm2:12799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12799)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_04ff0c35135e84d1).

  <a id="reading-method-capi_04ff0c35135e84d1"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_write_file`](../../docs/core_catalog/bindings/crypto.lm2#L10539)

  Экспортируйте MPI в открытый файл.

  **Результат:** `0` в случае успеха.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_mpi_write_file`](../../docs/core_catalog/bindings/crypto.lm2#L10539):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_write_file(input_p input_X input_radix input_fout)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Запишите X в открытый файл (или в стандартный вывод, если fout == NULL)

  </details>

  **Реализация C:** [bignum.c:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-750)

  Источник: [bignum.c:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-747) · [bignum.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-520) · [LMX adapter: crypto.lm2:10525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10525)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_93d7c3d5d675dfa3).

  <a id="reading-method-capi_93d7c3d5d675dfa3"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_write_string`](../../docs/core_catalog/bindings/crypto.lm2#L12740)

  Экспортируйте MPI в string ASCII.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_MPI_BUFFER_TOO_SMALL, если целевой buffer `buf` слишком мал для хранения значения `X` в нужной базе.
  В этом случае `*olen`, тем не менее, обновляется и содержит размер `buf`, необходимый для успешного вызова.
  Еще один отрицательный error code при разного рода сбоях.

  **Форма вызова [`mbedtls_mpi_write_string`](../../docs/core_catalog/bindings/crypto.lm2#L12740):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_write_string(input_X input_radix input_buf input_buflen input_olen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Экспортировать в string ASCII.

  Примечание. Вы можете вызвать эту function с помощью `buflen == 0`, чтобы получить минимально необходимый размер buffer в `*olen`.

  </details>

  **Реализация C:** [bignum.c:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-620)

  Источник: [bignum.c:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-617) · [bignum.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-471) · [LMX adapter: crypto.lm2:12722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12722)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f8b6b4045787fa3d).

  <a id="reading-method-capi_f8b6b4045787fa3d"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`X` — MPI-объект, память которого освобождается `mbedtls_mpi_free`.

- [`crypto.mbedtls_mpi_free`](../../docs/core_catalog/bindings/crypto.lm2#L22277)

  Эта function освобождает компоненты context MPI.

  **Форма вызова [`mbedtls_mpi_free`](../../docs/core_catalog/bindings/crypto.lm2#L22277):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_free(input_X)
  ```

  <a id="worked-capi_45da6e3acb2b9ed0"></a>
  **Пример на LMX · `mbedtls_mpi_free`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      crypto.mbedtls\mbedtls_mpi_free(X)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `mbedtls_mpi_free`.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Отменить распределение одного MPI

  </details>

  **Реализация C:** [bignum.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-191)

  Источник: [bignum.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-188) · [bignum.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-252) · [LMX adapter: crypto.lm2:22271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22271)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_45da6e3acb2b9ed0).

  <a id="reading-method-capi_45da6e3acb2b9ed0"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `X`, `pos` | `X` — проверяемое целое; get_bit возвращает бит с номером `pos`, size — размер двоичного представления в байтах. |
| `rounds`, `f_rng`, `p_rng` | Проверка простоты использует заданное число раундов и RNG с его состоянием. |

- [`crypto.mbedtls_mpi_get_bit`](../../docs/core_catalog/bindings/crypto.lm2#L12838)

  Получите конкретный bit из MPI.

  **Результат:** `0` или `1` в случае успеха, в зависимости от того, установлен ли bit `pos` в `X`.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_mpi_get_bit`](../../docs/core_catalog/bindings/crypto.lm2#L12838):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_get_bit(input_X input_pos)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получите конкретный bit

  </details>

  **Реализация C:** [bignum.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-395)

  Источник: [bignum.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-392) · [bignum.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-387) · [LMX adapter: crypto.lm2:12828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12828)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e4d914bf8d041c59).

  <a id="reading-method-capi_e4d914bf8d041c59"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_is_prime_ext`](../../docs/core_catalog/bindings/crypto.lm2#L12762)

  Критерий простоты Миллера-Рабина.

  **Результат:** `0` в случае успеха, т.е. `X`, вероятно, является простым.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED, если не удалось выделить memory.
  #MBEDTLS_ERR_MPI_NOT_ACCEPTABLE, если `X` не является простым числом.
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_mpi_is_prime_ext`](../../docs/core_catalog/bindings/crypto.lm2#L12762):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_is_prime_ext(input_X input_rounds input_f_rng input_p_rng)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  раундов должна составлять не менее половины уровня безопасности криптографического алгоритма. С другой стороны, если `X` выбран равномерно или несостязательно (как в случае, когда mbedtls_mpi_gen_prime вызывает эту function), то количество раундов может быть значительно меньше.

  предупреждение: если `X` потенциально генерируется злоумышленником, например, при проверке криптографических parameter, которые вы не создавали самостоятельно и которые должны быть простыми, тогда

  </details>

  **Реализация C:** [bignum.c:2240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-2240)

  Источник: [bignum.h:1009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-1009) · [LMX adapter: crypto.lm2:12745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12745) · [bignum.h:1036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-1036) · [LMX adapter: crypto.lm2:12745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12745)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_59541f0c106566e3).

  <a id="reading-method-capi_59541f0c106566e3"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_size`](../../docs/core_catalog/bindings/crypto.lm2#L21401)

  Возвращает общий размер значения MPI в byte.

  **Результат:** Наименьшее количество byte, способное хранить абсолютное значение `X.`.

  **Форма вызова [`mbedtls_mpi_size`](../../docs/core_catalog/bindings/crypto.lm2#L21401):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_size(input_X)
  ```

  <a id="worked-capi_565d48b2b8aca765"></a>
  **Пример на LMX · `mbedtls_mpi_size`**

  Сверим ответ `mbedtls_mpi_size` с контрольным значением `expected` того же типа.

  ```lm2
  observed :size_t crypto.mbedtls\mbedtls_mpi_size(X)
  matches :int (observed = expected)
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вернуть общий размер в byte

  Примечание. Значение, возвращаемое этой function, может быть меньше количества byte, используемых для внутреннего хранения `X`.
  Это происходит тогда и только тогда, когда имеются конечные byte нулевого значения.

  </details>

  **Реализация C:** [bignum.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-486)

  Источник: [bignum.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-483) · [bignum.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-444) · [LMX adapter: crypto.lm2:21380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21380)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_565d48b2b8aca765).

  <a id="reading-method-capi_565d48b2b8aca765"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`X` — выделенное место под MPI-объект; init подготавливает пустое целое.

- [`crypto.mbedtls_mpi_init`](../../docs/core_catalog/bindings/crypto.lm2#L22283)

  Инициализируйте context MPI.

  **Форма вызова [`mbedtls_mpi_init`](../../docs/core_catalog/bindings/crypto.lm2#L22283):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_init(input_X)
  ```

  <a id="worked-capi_c25b4836965862f6"></a>
  **Пример на LMX · `mbedtls_mpi_init`**

  Вызовем `mbedtls_mpi_init` только при изменении настроек.

  ```lm2
  if: settingsChanged
      crypto.mbedtls\mbedtls_mpi_init(X)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это делает MPI готовым к установке или освобождению, но не определяет значение для MPI.

  Инициализируйте один MPI.

  </details>

  **Реализация C:** [bignum.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-181)

  Источник: [bignum.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-178) · [bignum.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-242) · [LMX adapter: crypto.lm2:22271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22271)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c25b4836965862f6).

  <a id="reading-method-capi_c25b4836965862f6"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `X`, `z` | Lset записывает целочисленное значение `z` в MPI `X`. |
| `pos`, `val` | `set_bit` задаёт бит `X` с номером `pos`; `val` равен 0 или 1. |

- [`crypto.mbedtls_mpi_lset`](../../docs/core_catalog/bindings/crypto.lm2#L16965)

  Сохраните integer значение в MPI.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED, если не удалось выделить memory.
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_mpi_lset`](../../docs/core_catalog/bindings/crypto.lm2#L16965):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_lset(input_X input_z)
  ```

  <a id="worked-capi_e9ebac3da49ab2a5"></a>
  **Пример на LMX · `mbedtls_mpi_lset`**

  Проверим, успешно ли завершился вызов `mbedtls_mpi_lset`.

  ```lm2
  int:
      status := crypto.mbedtls\mbedtls_mpi_lset(X z), succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установить значение из integer

  </details>

  **Реализация C:** [bignum.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-377)

  Источник: [bignum.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-374) · [bignum.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-375) · [LMX adapter: crypto.lm2:16955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16955)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e9ebac3da49ab2a5).

  <a id="reading-method-capi_e9ebac3da49ab2a5"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

- [`crypto.mbedtls_mpi_set_bit`](../../docs/core_catalog/bindings/crypto.lm2#L17362)

  Измените определенный bit в MPI.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED, если не удалось выделить memory.
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_mpi_set_bit`](../../docs/core_catalog/bindings/crypto.lm2#L17362):**

  ```lm2
  crypto.mbedtls\mbedtls_mpi_set_bit(input_X input_pos input_val)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите bit на определенное значение 0 или 1.

  Примечание. Эта function увеличит целевой MPI, если необходимо установить bit до `1` в еще не существующей конечности. Он не будет расти, если bit должен быть установлен на `0.`.

  </details>

  **Реализация C:** [bignum.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-407)

  Источник: [bignum.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=ru#line-404) · [bignum.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-399) · [LMX adapter: crypto.lm2:17350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17350)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2ace67c2b0a3affe).

  <a id="reading-method-capi_2ace67c2b0a3affe"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

<a id="purpose-session-identity"></a>
## Идентификаторы защищённого сеанса

Чтобы сравнить идентификаторы двух сеансов TLS, сначала узнайте длину каждого. Для доступа к самим байтам передайте методу `session_id_bytes` адрес сеанса `session`. Если идентификатор понадобится после закрытия сеанса, скопируйте его заранее.

- [`crypto.mbedtls\session_id_bytes`](../../docs/core_catalog/bindings/typed/crypto.lm2#L19)

  Возвращает адрес первого байта идентификатора сеанса TLS. Буфер принадлежит сеансу. Копируйте только байты в пределах длины, которую вернул `mbedtls_ssl_session_get_id_len`.

  **Форма вызова [`session_id_bytes`](../../docs/core_catalog/bindings/typed/crypto.lm2#L19):**

  ```lm2
  crypto.mbedtls\session_id_bytes(input_session)
  ```

  <a id="worked-capi_217fa96c0d098830"></a>
  **Пример на LMX · `session_id_bytes`**

  Узнаем, сколько символов займёт идентификатор сеанса в шестнадцатеричной записи.

  ```lm2
  const: data :@uchar crypto.mbedtls\session_id_bytes(session)
  size_t:
      used := net.tls\mbedtls\mbedtls_ssl_session_get_id_len(session)
      digits := used * 2
  ```

  В буфере 32 байта, но длина может быть меньше. При длине 12 достаточно 24 знаков. При нулевой длине читать `data` не нужно.

  **Реализация C** [session_id.h:8 (lmx_session_id_bytes)](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Fsession_id.h&lang=ru#line-8) · [LMX adapter: crypto.lm2:16](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Fcrypto.lm2&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_217fa96c0d098830).

  <a id="reading-method-capi_217fa96c0d098830"></a>

  [По теме: Как SSH и TLS проверяют identity и защищают обмен](../read.html?doc=html/reading/ssh-files.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md)
