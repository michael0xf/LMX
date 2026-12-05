# Защищённые соединения TLS

Защищённые соединения TLS — библиотека Mbed TLS.

[Все группы операторов](../operators.ru.md)

Группа: `net\tls`.

TLS защищает уже выбранное транспортное соединение. Подготовьте настройки и доверенные сертификаты, создайте сеанс, выполните handshake и затем передавайте данные. Повторное использование сессии позволяет возобновить согласованные параметры.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_mbedtls.lm3) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |

## Содержание

- [Контексты, протоколы и настройки](#purpose-configuration)
- [Сертификаты и проверка узла](#purpose-identity)
- [Установление защищённого соединения](#purpose-handshake)
- [Сессии и возобновление](#purpose-sessions)
- [Защищённая передача данных](#purpose-io)

<a id="purpose-configuration"></a>
## Контексты, протоколы и настройки

Конфигурация выбирает протоколы, алгоритмы и callback транспорта до начала handshake.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `net\tls\mbedtls_ssl_ciphersuite_from_id`
- `net\tls\mbedtls_ssl_ciphersuite_from_string`
- `net\tls\mbedtls_ssl_conf_alpn_protocols` — Задать поддерживаемые протоколы прикладного уровня.
- `net\tls\mbedtls_ssl_conf_async_private_cb`
- `net\tls\mbedtls_ssl_conf_ca_cb` — Задать callback доверенных сертификатов.
- `net\tls\mbedtls_ssl_conf_ca_chain` — Задать данные для проверки сертификата другой стороны.
- `net\tls\mbedtls_ssl_conf_cid` — Задать длину идентификаторов соединения во входящих зашифрованных записях DTLS и поведение при неожиданном CID.
- `net\tls\mbedtls_ssl_conf_ciphersuites` — Задать допустимые наборы шифров и порядок предпочтения.
- `net\tls\mbedtls_ssl_conf_curves`
- `net\tls\mbedtls_ssl_conf_dbg` — Задать отладочный callback.
- `net\tls\mbedtls_ssl_conf_dh_param_bin` — Задать открытые параметры Диффи — Хеллмана P и G из двоичного представления big-endian. По умолчанию `MBEDTLS_DHM_RFC3526_MODP_2048_[PG]_BIN`.
- `net\tls\mbedtls_ssl_conf_dh_param_ctx` — Задать открытые параметры Диффи — Хеллмана P и G из существующего контекста; только на сервере.
- `net\tls\mbedtls_ssl_conf_dhm_min_bitlen` — Задать минимальную длину параметров Диффи — Хеллмана на клиенте; по умолчанию 1024 бита.
- `net\tls\mbedtls_ssl_conf_dn_hints` — Задать подсказки DN, отправляемые клиенту в `CertificateRequest`.
- `net\tls\mbedtls_ssl_conf_dtls_anti_replay` — Включить или выключить защиту DTLS от повторного воспроизведения; на TLS не влияет.
- `net\tls\mbedtls_ssl_conf_dtls_badmac_limit` — Задать предел числа записей с неверным MAC до завершения соединения; только DTLS, на TLS не влияет.
- `net\tls\mbedtls_ssl_conf_dtls_cookies` — Зарегистрировать callback cookie для сервера DTLS.
- `net\tls\mbedtls_ssl_conf_dtls_srtp_protection_profiles`
- `net\tls\mbedtls_ssl_conf_early_data` — Задать режим ранних данных.
- `net\tls\mbedtls_ssl_conf_endpoint` — Задать текущий тип конечной точки.
- `net\tls\mbedtls_ssl_conf_extended_master_secret` — Включить или выключить согласование Extended Master Secret; по умолчанию `MBEDTLS_SSL_EXTENDED_MS_ENABLED`.
- `net\tls\mbedtls_ssl_conf_groups`
- `net\tls\mbedtls_ssl_conf_max_frag_len` — Задать максимальную длину исходящего или согласуемого фрагмента. Обычно это минимум `MBEDTLS_SSL_IN_CONTENT_LEN` и `MBEDTLS_SSL_OUT_CONTENT_LEN`, часто `2^14` байтов. Сервер задаёт предел отправки, клиент также согласует его при установлении соединения. По умолчанию `MBEDTLS_SSL_MAX_FRAG_LEN_NONE`.
- `net\tls\mbedtls_ssl_conf_preference_order` — Выбрать порядок наборов шифров по второму параметру модуля SSL-сервера `MBEDTLS_SSL_SRV_C`. По умолчанию `MBEDTLS_SSL_SRV_CIPHERSUITE_ORDER_SERVER`.
- `net\tls\mbedtls_ssl_conf_rng` — Задать callback генератора случайных чисел.
- `net\tls\mbedtls_ssl_conf_sig_algs` — Настроить допустимые алгоритмы подписи для обмена ключами TLS.
- `net\tls\mbedtls_ssl_conf_sig_hashes`
- `net\tls\mbedtls_ssl_conf_transport` — Задать тип транспорта: TLS или DTLS.
- `net\tls\mbedtls_ssl_context_load` — Загрузить сериализованные данные соединения в SSL-контекст.
- `net\tls\mbedtls_ssl_context_save` — Сериализовать действующее соединение в буфер.
- `net\tls\mbedtls_ssl_list_ciphersuites`
- `net\tls\mbedtls_ssl_tls_prf` — Вывести ключи с помощью TLS-PRF.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `net\tls\mbedtls_ssl_ciphersuite_get_id`
- `net\tls\mbedtls_ssl_ciphersuite_get_name`
- `net\tls\mbedtls_ssl_conf_get_async_config_data` — Получить конфигурацию, заданную `mbedtls_ssl_conf_async_private_cb()`.
- `net\tls\mbedtls_ssl_conf_get_endpoint` — Получить текущий тип конечной точки.
- `net\tls\mbedtls_ssl_conf_get_user_data_n` — Получить пользовательские данные конфигурации SSL как целое.
- `net\tls\mbedtls_ssl_conf_get_user_data_p` — Получить пользовательские данные конфигурации SSL как указатель.
- `net\tls\mbedtls_ssl_conf_max_early_data_size` — Задать максимальное число байтов данных 0-RTT.
- `net\tls\mbedtls_ssl_conf_max_tls_version` — Задать максимальную поддерживаемую версию, отправляемую клиентом или принимаемую сервером.
- `net\tls\mbedtls_ssl_conf_max_version`
- `net\tls\mbedtls_ssl_conf_min_tls_version` — Задать минимальную поддерживаемую версию, отправляемую клиентом или принимаемую сервером.
- `net\tls\mbedtls_ssl_conf_min_version`
- `net\tls\mbedtls_ssl_conf_srtp_mki_value_supported` — Настроить поддержку идентификатора главного ключа `mki` в расширении `use_srtp`.
- `net\tls\mbedtls_ssl_context_get_config` — Получить структуру конфигурации SSL, связанную с SSL-контекстом.
- `net\tls\mbedtls_ssl_dtls_srtp_set_mki_value` — Задать `mki_value` текущей сессии DTLS-SRTP.
- `net\tls\mbedtls_ssl_get_alpn_protocol` — Получить имя согласованного протокола прикладного уровня.
- `net\tls\mbedtls_ssl_get_async_operation_data` — Получить пользовательский контекст асинхронной операции.
- `net\tls\mbedtls_ssl_get_bytes_avail` — Получить число байтов прикладных данных, оставшихся для чтения в текущей записи.
- `net\tls\mbedtls_ssl_get_ciphersuite` — Получить имя текущего набора шифров.
- `net\tls\mbedtls_ssl_get_ciphersuite_id` — Получить идентификатор набора шифров по имени.
- `net\tls\mbedtls_ssl_get_ciphersuite_id_from_ssl` — Получить идентификатор текущего набора шифров.
- `net\tls\mbedtls_ssl_get_ciphersuite_name` — Получить имя набора шифров по идентификатору.
- `net\tls\mbedtls_ssl_get_early_data_status` — Получить состояние согласования ранних данных.
- `net\tls\mbedtls_ssl_get_own_cid` — Получить сведения о нашем запросе использования расширения CID в текущем соединении.
- `net\tls\mbedtls_ssl_get_srtp_profile_as_string`
- `net\tls\mbedtls_ssl_get_user_data_n` — Получить пользовательские данные SSL-контекста как целое.
- `net\tls\mbedtls_ssl_get_user_data_p` — Получить пользовательские данные SSL-контекста как указатель.
- `net\tls\mbedtls_ssl_get_version` — Получить текущую версию TLS.
- `net\tls\mbedtls_ssl_get_version_number` — Получить версию протокола TLS или DTLS, согласованную в соединении.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

- `net\tls\mbedtls_ssl_conf_set_user_data_n` — Сохранить целое число в пользовательских данных конфигурации SSL.
- `net\tls\mbedtls_ssl_conf_set_user_data_p` — Сохранить указатель в пользовательских данных конфигурации SSL.
- `net\tls\mbedtls_ssl_config_defaults` — Загрузить настройки SSL по умолчанию; предварительно требуется `mbedtls_ssl_config_init()`.
- `net\tls\mbedtls_ssl_cookie_set_timeout` — Задать срок действия cookie; по умолчанию `MBEDTLS_SSL_COOKIE_TIMEOUT`.
- `net\tls\mbedtls_ssl_cookie_setup` — Подготовить контекст cookie и сгенерировать ключи.
- `net\tls\mbedtls_ssl_set_async_operation_data` — Получить пользовательский контекст асинхронной операции.
- `net\tls\mbedtls_ssl_set_bio` — Задать callback BIO для записи, чтения и чтения с тайм-аутом.
- `net\tls\mbedtls_ssl_set_cid` — Настроить использование расширения Connection ID, CID, в последующих согласованиях.
- `net\tls\mbedtls_ssl_set_client_transport_id` — Задать сведения идентификации клиента транспортного уровня; только для сервера DTLS.
- `net\tls\mbedtls_ssl_set_datagram_packing` — Разрешить или запретить упаковку нескольких записей согласования в одну датаграмму.
- `net\tls\mbedtls_ssl_set_hs_ca_chain` — Задать данные для проверки сертификата другой стороны в текущем согласовании.
- `net\tls\mbedtls_ssl_set_hs_dn_hints` — Задать подсказки DN, отправляемые клиенту в `CertificateRequest`.
- `net\tls\mbedtls_ssl_set_hs_ecjpake_password` — Задать пароль EC J-PAKE для текущего согласования.
- `net\tls\mbedtls_ssl_set_hs_ecjpake_password_opaque` — Задать непрозрачный пароль EC J-PAKE для текущего согласования.
- `net\tls\mbedtls_ssl_set_mtu` — Задать максимальную единицу передачи MTU.
- `net\tls\mbedtls_ssl_set_timer_cb` — Задать callback таймера; для DTLS это обязательно.
- `net\tls\mbedtls_ssl_set_user_data_n` — Сохранить целое число в пользовательских данных контекста SSL.
- `net\tls\mbedtls_ssl_set_user_data_p` — Сохранить указатель в пользовательских данных контекста SSL.
- `net\tls\mbedtls_ssl_setup` — Подготовить контекст SSL к использованию.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

- `net\tls\mbedtls_ssl_config_free` — Освободить контекст конфигурации SSL.
- `net\tls\mbedtls_ssl_cookie_free`
- `net\tls\mbedtls_ssl_free` — Освободить объекты, на которые ссылается SSL-контекст, и очистить память.

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

- `net\tls\mbedtls_ssl_config_init` — Инициализировать контекст конфигурации SSL для `mbedtls_ssl_config_defaults()` или `mbedtls_ssl_config_free()`.
- `net\tls\mbedtls_ssl_cookie_init`
- `net\tls\mbedtls_ssl_init` — Инициализировать SSL-контекст для `mbedtls_ssl_setup()` или `mbedtls_ssl_free()`.

<a id="purpose-identity"></a>
## Сертификаты и проверка узла

Доверенные сертификаты и ожидаемое имя узла задают требования к удалённой стороне.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `net\tls\mbedtls_ssl_ciphersuite_get_cipher_key_bitlen`
- `net\tls\mbedtls_ssl_get_hostname` — Получить имя узла, сверяемое с принятым сертификатом сервера.
- `net\tls\mbedtls_ssl_get_hs_sni` — Получить значение расширения SNI для текущего согласования.
- `net\tls\mbedtls_ssl_get_peer_cert` — Получить сертификат другой стороны текущего соединения.
- `net\tls\mbedtls_ssl_get_peer_cid` — Получить сведения об использовании расширения CID в текущем соединении.
- `net\tls\mbedtls_ssl_get_verify_result` — Получить результат проверки сертификата.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `net\tls\mbedtls_ssl_conf_authmode` — Задать режим проверки сертификата.
- `net\tls\mbedtls_ssl_conf_cert_cb` — Задать серверный callback выбора сертификата.
- `net\tls\mbedtls_ssl_conf_cert_profile` — Задать профиль безопасности X.509 для проверки.
- `net\tls\mbedtls_ssl_conf_cert_req_ca_list` — Задать отправку списка допустимых CA в сообщениях `CertificateRequest`; по умолчанию список отправляется.
- `net\tls\mbedtls_ssl_conf_own_cert`
- `net\tls\mbedtls_ssl_conf_psk` — Настроить предварительно согласованные ключи PSK и их идентификаторы для наборов шифров на основе PSK.
- `net\tls\mbedtls_ssl_conf_psk_cb` — Задать callback PSK на сервере.
- `net\tls\mbedtls_ssl_conf_psk_opaque` — Настроить один или несколько непрозрачных предварительно согласованных ключей PSK и их идентификаторы для наборов шифров на основе PSK.
- `net\tls\mbedtls_ssl_conf_sni` — Задать необязательный серверный callback расширения TLS `ServerName`.
- `net\tls\mbedtls_ssl_conf_tls13_key_exchange_modes` — Задать поддерживаемые режимы обмена ключами соединений TLS 1.3.
- `net\tls\mbedtls_ssl_conf_verify` — Задать необязательный callback проверки.
- `net\tls\mbedtls_ssl_export_keying_material` — Вывести общие симметричные ключи сервера и клиента с помощью TLS-Exporter.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

- `net\tls\mbedtls_ssl_set_export_keys_cb` — Настроить callback экспорта ключей; по умолчанию отсутствует.
- `net\tls\mbedtls_ssl_set_hostname` — Задать или сбросить имя узла для сверки с принятым сертификатом другой стороны.
- `net\tls\mbedtls_ssl_set_hs_authmode` — Задать `authmode` текущего согласования.
- `net\tls\mbedtls_ssl_set_hs_own_cert`
- `net\tls\mbedtls_ssl_set_hs_psk` — Задать предварительно согласованный ключ PSK для текущего согласования.
- `net\tls\mbedtls_ssl_set_hs_psk_opaque` — Задать непрозрачный предварительно согласованный ключ PSK для текущего согласования.
- `net\tls\mbedtls_ssl_set_verify` — Задать необязательный callback проверки для конкретного соединения.

<a id="purpose-handshake"></a>
## Установление защищённого соединения

Handshake согласует параметры и проверяет стороны; его продолжают по запросам чтения или записи транспорта.

- `net\tls\mbedtls_ssl_conf_handshake_timeout` — Задать тайм-ауты повторной передачи при согласовании DTLS; на TLS не влияет.
- `net\tls\mbedtls_ssl_conf_legacy_renegotiation` — Разрешить или запретить устаревший протокол повторного согласования; по умолчанию `MBEDTLS_SSL_LEGACY_NO_RENEGOTIATION`.
- `net\tls\mbedtls_ssl_conf_renegotiation` — Включить или выключить повторное согласование по инициативе другой стороны; по умолчанию `MBEDTLS_SSL_RENEGOTIATION_DISABLED`.
- `net\tls\mbedtls_ssl_conf_renegotiation_enforced` — Настроить обязательность повторного согласования; по умолчанию обязательно, `max_records = 16`.
- `net\tls\mbedtls_ssl_conf_renegotiation_period` — Задать порог счётчика записей для периодического повторного согласования; по умолчанию `2^48 - 1`.
- `net\tls\mbedtls_ssl_get_dtls_srtp_negotiation_result` — Получить согласованные параметры DTLS-SRTP: профиль защиты и значение MKI.
- `net\tls\mbedtls_ssl_handshake` — Выполнить согласование SSL.
- `net\tls\mbedtls_ssl_handshake_step`
- `net\tls\mbedtls_ssl_is_handshake_over` — Проверить завершение согласования SSL-контекста, начатого через `mbedtls_ssl_handshake()`.
- `net\tls\mbedtls_ssl_renegotiate` — Начать повторное согласование SSL на действующем соединении.

<a id="purpose-sessions"></a>
## Сессии и возобновление

Сохранённые данные сессии используются для допустимого возобновления защищённого соединения.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

- `net\tls\mbedtls_ssl_cache_free` — Освободить объекты, на которые ссылается контекст кеша, и очистить память.
- `net\tls\mbedtls_ssl_session_free` — Освободить объекты SSL-сессии, включая сертификат другой стороны, и очистить память.
- `net\tls\mbedtls_ssl_ticket_free` — Освободить содержимое контекста и обнулить его.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `net\tls\mbedtls_ssl_cache_get` — Callback чтения кеша; потокобезопасен при включённом `MBEDTLS_THREADING_C`.
- `net\tls\mbedtls_ssl_cache_get_timeout` — Получить тайм-аут кеша.
- `net\tls\mbedtls_ssl_get_session` — Экспортировать сессию для последующего возобновления.
- `net\tls\mbedtls_ssl_session_get_ciphersuite_id`
- `net\tls\mbedtls_ssl_session_get_id_len` — Получить размер идентификатора сессии.
- `net\tls\mbedtls_ssl_session_get_ticket_creation_time` — Получить время создания билета сессии.

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

- `net\tls\mbedtls_ssl_cache_init` — Инициализировать контекст SSL-кеша.
- `net\tls\mbedtls_ssl_conf_new_session_tickets` — Задать число сообщений `NewSessionTicket`, отправляемых сервером после согласования.
- `net\tls\mbedtls_ssl_conf_tls13_enable_signal_new_session_tickets` — Включить или выключить обработку `NewSessionTicket`; только для клиента TLS 1.3.
- `net\tls\mbedtls_ssl_session_init` — Инициализировать структуру SSL-сессии.
- `net\tls\mbedtls_ssl_session_reset` — Сбросить инициализированный SSL-контекст для повторного использования, сохранив заданные приложением переменные, указатели функций и данные.
- `net\tls\mbedtls_ssl_ticket_init` — Инициализировать контекст билетов для `mbedtls_ssl_ticket_setup()` или `mbedtls_ssl_ticket_free()`.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `net\tls\mbedtls_ssl_cache_remove` — Удалить запись кеша по идентификатору сессии; потокобезопасно при включённом `MBEDTLS_THREADING_C`.
- `net\tls\mbedtls_ssl_conf_session_cache` — Задать серверные callback кеша сессий. Без них возобновление сессий доступно только при включённых билетах сессий.
- `net\tls\mbedtls_ssl_conf_session_tickets` — Включить или выключить билеты сессии TLS 1.2; только для клиента TLS 1.2.
- `net\tls\mbedtls_ssl_conf_session_tickets_cb` — Настроить callback билетов SSL-сессии на сервере; по умолчанию отсутствуют.
- `net\tls\mbedtls_ssl_session_load` — Загрузить сериализованные данные сессии в структуру сессии.
- `net\tls\mbedtls_ssl_session_save` — Сериализовать структуру сессии в буфер.
- `net\tls\mbedtls_ssl_ticket_rotate` — Сменить ключ шифрования билетов сессии на указанный новый ключ.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

- `net\tls\mbedtls_ssl_cache_set` — Callback записи кеша; потокобезопасен при включённом `MBEDTLS_THREADING_C`.
- `net\tls\mbedtls_ssl_cache_set_max_entries` — Задать максимальное число записей кеша; по умолчанию `MBEDTLS_SSL_CACHE_DEFAULT_MAX_ENTRIES`, 50.
- `net\tls\mbedtls_ssl_cache_set_timeout` — Задать тайм-аут кеша; по умолчанию `MBEDTLS_SSL_CACHE_DEFAULT_TIMEOUT`, 1 день.
- `net\tls\mbedtls_ssl_set_session` — Загрузить сессию для возобновления.
- `net\tls\mbedtls_ssl_ticket_setup` — Подготовить контекст к непосредственному использованию.

<a id="purpose-io"></a>
## Защищённая передача данных

Read и write обрабатывают прикладные байты через установленный TLS-сеанс.

- `net\tls\mbedtls_ssl_check_pending` — Проверить наличие данных, уже прочитанных из транспорта, но ещё не обработанных.
- `net\tls\mbedtls_ssl_check_record` — Проверить, содержит ли буфер корректную подлинную запись, которая ещё не встречалась; только DTLS.
- `net\tls\mbedtls_ssl_close_notify` — Уведомить другую сторону о закрытии соединения.
- `net\tls\mbedtls_ssl_conf_encrypt_then_mac` — Включить или выключить Encrypt-then-MAC; по умолчанию `MBEDTLS_SSL_ETM_ENABLED`.
- `net\tls\mbedtls_ssl_conf_read_timeout` — Задать тайм-аут `mbedtls_ssl_read()`. По умолчанию время ожидания не ограничено.
- `net\tls\mbedtls_ssl_get_max_in_record_payload` — Получить текущий максимальный размер полезных данных входящей записи в байтах.
- `net\tls\mbedtls_ssl_get_max_out_record_payload` — Получить текущий максимальный размер полезных данных исходящей записи в байтах.
- `net\tls\mbedtls_ssl_get_record_expansion` — Получить максимальное число байтов, добавляемых записью.
- `net\tls\mbedtls_ssl_read` — Прочитать не более `len` байтов прикладных данных.
- `net\tls\mbedtls_ssl_read_early_data` — Прочитать не более `len` байтов ранних данных.
- `net\tls\mbedtls_ssl_send_alert_message` — Отправить сообщение предупреждения.
- `net\tls\mbedtls_ssl_write` — Попытаться записать ровно `len` байтов данных приложения.
- `net\tls\mbedtls_ssl_write_early_data` — Попытаться записать ровно `len` байтов ранних данных приложения во время согласования соединения.

[Все группы операторов](../operators.ru.md)
