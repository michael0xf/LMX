# Защищённые соединения TLS

Защищённые соединения TLS — библиотека Mbed TLS.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\tls`.

TLS защищает уже выбранное транспортное соединение. Подготовьте настройки и доверенные сертификаты, создайте сеанс, выполните handshake и затем передавайте данные. Повторное использование сессии позволяет возобновить согласованные параметры.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L34837) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |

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

| Аргументы | Назначение и применение |
| --- | --- |
| `conf`, `ssl`, `ciphersuite_id`, `ciphersuite_name` | conf хранит общую конфигурацию, ssl — состояние соединения. Числовой идентификатор или имя выбирает описание набора шифров. |
| `protos`, `ciphersuites`, `curves`, `groups`, `sig_algs`, `hashes`, `profiles`, `order` | Списки задают протоколы ALPN, наборы шифров, группы обмена ключами, алгоритмы подписей/хешей и профили SRTP. Используйте завершающий элемент, указанный для соответствующего списка; order выбирает порядок предпочтений. |
| `endpoint`, `transport`, `mode`, `limit`, `early_data_enabled`, `ems`, `mfl_code`, `ignore_other_cids`, `len` | endpoint выбирает клиент/сервер, transport — TLS/DTLS; остальные параметры управляют anti-replay, пределом неверных MAC, early data, extended master secret и размером фрагмента. У conf_cid len — длина CID, ignore_other_cids — обработка чужих CID. |
| `f_async_sign`, `f_async_decrypt`, `f_async_resume`, `f_async_cancel`, `config_data`, `f_ca_cb`, `p_ca_cb`, `f_cookie_write`, `f_cookie_check`, `p_cookie`, `f_dbg`, `p_dbg`, `f_rng`, `p_rng` | Обработчики выполняют асинхронные операции с ключом, поиск CA, запись/проверку cookie, вывод диагностики и генерацию случайных байтов. Парные p_* и config_data сохраняют пользовательское состояние. |
| `ca_chain`, `ca_crl`, `crt`, `dhm_P`, `P_len`, `dhm_G`, `G_len`, `dhm_ctx`, `bitlen` | CA chain/CRL задают доверие и отзыв, crt — подсказки имён CA. DH получает модуль P и генератор G с байтовыми длинами либо готовый dhm_ctx; bitlen — минимальная длина DH в битах. |
| `buf`, `buf_len`, `olen` | Context_save пишет состояние в buf ёмкостью buf_len и сообщает необходимую/записанную длину через olen; после успеха ssl сбрасывается и больше не представляет сохранённое соединение. Context_load читает len байтов buf. |
| `prf`, `secret`, `slen`, `label`, `random`, `rlen`, `dstbuf`, `dlen` | PRF читает secret длиной slen, метку label и случайные данные длиной rlen; prf выбирает алгоритм, dstbuf получает dlen байтов. |

- [`net\tls\mbedtls_ssl_ciphersuite_from_id`](../../docs/core_catalog/bindings/net.lm2#L34843)
- [`net\tls\mbedtls_ssl_ciphersuite_from_string`](../../docs/core_catalog/bindings/net.lm2#L35869)
- [`net\tls\mbedtls_ssl_conf_alpn_protocols`](../../docs/core_catalog/bindings/net.lm2#L36043) — Задать поддерживаемые протоколы прикладного уровня.
- [`net\tls\mbedtls_ssl_conf_async_private_cb`](../../docs/core_catalog/bindings/net.lm2#L35166)
- [`net\tls\mbedtls_ssl_conf_ca_cb`](../../docs/core_catalog/bindings/net.lm2#L35206) — Задать callback доверенных сертификатов.
- [`net\tls\mbedtls_ssl_conf_ca_chain`](../../docs/core_catalog/bindings/net.lm2#L35921) — Задать данные для проверки сертификата другой стороны.
- [`net\tls\mbedtls_ssl_conf_cid`](../../docs/core_catalog/bindings/net.lm2#L35662) — Задать длину идентификаторов соединения во входящих зашифрованных записях DTLS и поведение при неожиданном CID.
- [`net\tls\mbedtls_ssl_conf_ciphersuites`](../../docs/core_catalog/bindings/net.lm2#L35932) — Задать допустимые наборы шифров и порядок предпочтения.
- [`net\tls\mbedtls_ssl_conf_curves`](../../docs/core_catalog/bindings/net.lm2#L35954)
- [`net\tls\mbedtls_ssl_conf_dbg`](../../docs/core_catalog/bindings/net.lm2#L35218) — Задать отладочный callback.
- [`net\tls\mbedtls_ssl_conf_dh_param_bin`](../../docs/core_catalog/bindings/net.lm2#L35622) — Задать открытые параметры Диффи — Хеллмана P и G из двоичного представления big-endian. По умолчанию `MBEDTLS_DHM_RFC3526_MODP_2048_[PG]_BIN`.
- [`net\tls\mbedtls_ssl_conf_dh_param_ctx`](../../docs/core_catalog/bindings/net.lm2#L35965) — Задать открытые параметры Диффи — Хеллмана P и G из существующего контекста; только на сервере.
- [`net\tls\mbedtls_ssl_conf_dhm_min_bitlen`](../../docs/core_catalog/bindings/net.lm2#L35806) — Задать минимальную длину параметров Диффи — Хеллмана на клиенте; по умолчанию 1024 бита.
- [`net\tls\mbedtls_ssl_conf_dn_hints`](../../docs/core_catalog/bindings/net.lm2#L35943) — Задать подсказки DN, отправляемые клиенту в `CertificateRequest`.
- [`net\tls\mbedtls_ssl_conf_dtls_anti_replay`](../../docs/core_catalog/bindings/net.lm2#L34911) — Включить или выключить защиту DTLS от повторного воспроизведения; на TLS не влияет.
- [`net\tls\mbedtls_ssl_conf_dtls_badmac_limit`](../../docs/core_catalog/bindings/net.lm2#L35817) — Задать предел числа записей с неверным MAC до завершения соединения; только DTLS, на TLS не влияет.
- [`net\tls\mbedtls_ssl_conf_dtls_cookies`](../../docs/core_catalog/bindings/net.lm2#L35180) — Зарегистрировать callback cookie для сервера DTLS.
- [`net\tls\mbedtls_ssl_conf_dtls_srtp_protection_profiles`](../../docs/core_catalog/bindings/net.lm2#L36032)
- [`net\tls\mbedtls_ssl_conf_early_data`](../../docs/core_catalog/bindings/net.lm2#L34967) — Задать режим ранних данных.
- [`net\tls\mbedtls_ssl_conf_endpoint`](../../docs/core_catalog/bindings/net.lm2#L34978) — Задать текущий тип конечной точки.
- [`net\tls\mbedtls_ssl_conf_extended_master_secret`](../../docs/core_catalog/bindings/net.lm2#L34889) — Включить или выключить согласование Extended Master Secret; по умолчанию `MBEDTLS_SSL_EXTENDED_MS_ENABLED`.
- [`net\tls\mbedtls_ssl_conf_groups`](../../docs/core_catalog/bindings/net.lm2#L35976)
- [`net\tls\mbedtls_ssl_conf_max_frag_len`](../../docs/core_catalog/bindings/net.lm2#L35769) — Задать максимальную длину исходящего или согласуемого фрагмента. Обычно это минимум `MBEDTLS_SSL_IN_CONTENT_LEN` и `MBEDTLS_SSL_OUT_CONTENT_LEN`, часто `2^14` байтов. Сервер задаёт предел отправки, клиент также согласует его при установлении соединения. По умолчанию `MBEDTLS_SSL_MAX_FRAG_LEN_NONE`.
- [`net\tls\mbedtls_ssl_conf_preference_order`](../../docs/core_catalog/bindings/net.lm2#L35011) — Выбрать порядок наборов шифров по второму параметру модуля SSL-сервера `MBEDTLS_SSL_SRV_C`. По умолчанию `MBEDTLS_SSL_SRV_CIPHERSUITE_ORDER_SERVER`.
- [`net\tls\mbedtls_ssl_conf_rng`](../../docs/core_catalog/bindings/net.lm2#L35242) — Задать callback генератора случайных чисел.
- [`net\tls\mbedtls_ssl_conf_sig_algs`](../../docs/core_catalog/bindings/net.lm2#L36054) — Настроить допустимые алгоритмы подписи для обмена ключами TLS.
- [`net\tls\mbedtls_ssl_conf_sig_hashes`](../../docs/core_catalog/bindings/net.lm2#L35987)
- [`net\tls\mbedtls_ssl_conf_transport`](../../docs/core_catalog/bindings/net.lm2#L35055) — Задать тип транспорта: TLS или DTLS.
- [`net\tls\mbedtls_ssl_context_load`](../../docs/core_catalog/bindings/net.lm2#L35472) — Загрузить сериализованные данные соединения в SSL-контекст.
- [`net\tls\mbedtls_ssl_context_save`](../../docs/core_catalog/bindings/net.lm2#L35607) — Сериализовать действующее соединение в буфер.
- [`net\tls\mbedtls_ssl_list_ciphersuites`](../../docs/core_catalog/bindings/net.lm2#L35838)
- [`net\tls\mbedtls_ssl_tls_prf`](../../docs/core_catalog/bindings/net.lm2#L34866) — Вывести ключи с помощью TLS-PRF.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `conf`, `ssl`, `info`, `ciphersuite_name`, `ciphersuite_id`, `profile` | conf/ssl выбирает конфигурацию или соединение; info — описание набора шифров. Имена/идентификаторы шифра и profile преобразуются в соответствующее описание. |
| `tls_version`, `major`, `minor`, `max_early_data_size` | Функции conf_min/max задают границы версии: tls_version — значение enum, major/minor — прежнее представление. max_early_data_size ограничивает early data в байтах. |
| `support_mki_value`, `mki_value`, `mki_len` | support_mki_value разрешает SRTP MKI; mki_value содержит идентификатор ключа длиной mki_len байтов. |
| `enabled`, `own_cid`, `own_cid_len` | Выходы get_own_cid получают признак включения CID, его байты и длину. Буфер own_cid имеет размер MBEDTLS_SSL_CID_IN_LEN_MAX. |

- [`net\tls\mbedtls_ssl_ciphersuite_get_id`](../../docs/core_catalog/bindings/net.lm2#L36094)
- [`net\tls\mbedtls_ssl_ciphersuite_get_name`](../../docs/core_catalog/bindings/net.lm2#L36099)
- [`net\tls\mbedtls_ssl_conf_get_async_config_data`](../../docs/core_catalog/bindings/net.lm2#L35884) — Получить конфигурацию, заданную `mbedtls_ssl_conf_async_private_cb()`.
- [`net\tls\mbedtls_ssl_conf_get_endpoint`](../../docs/core_catalog/bindings/net.lm2#L35889) — Получить текущий тип конечной точки.
- [`net\tls\mbedtls_ssl_conf_get_user_data_n`](../../docs/core_catalog/bindings/net.lm2#L35894) — Получить пользовательские данные конфигурации SSL как целое.
- [`net\tls\mbedtls_ssl_conf_get_user_data_p`](../../docs/core_catalog/bindings/net.lm2#L35899) — Получить пользовательские данные конфигурации SSL как указатель.
- [`net\tls\mbedtls_ssl_conf_max_early_data_size`](../../docs/core_catalog/bindings/net.lm2#L35697) — Задать максимальное число байтов данных 0-RTT.
- [`net\tls\mbedtls_ssl_conf_max_tls_version`](../../docs/core_catalog/bindings/net.lm2#L35349) — Задать максимальную поддерживаемую версию, отправляемую клиентом или принимаемую сервером.
- [`net\tls\mbedtls_ssl_conf_max_version`](../../docs/core_catalog/bindings/net.lm2#L35090)
- [`net\tls\mbedtls_ssl_conf_min_tls_version`](../../docs/core_catalog/bindings/net.lm2#L35354) — Задать минимальную поддерживаемую версию, отправляемую клиентом или принимаемую сервером.
- [`net\tls\mbedtls_ssl_conf_min_version`](../../docs/core_catalog/bindings/net.lm2#L35095)
- [`net\tls\mbedtls_ssl_conf_srtp_mki_value_supported`](../../docs/core_catalog/bindings/net.lm2#L35044) — Настроить поддержку идентификатора главного ключа `mki` в расширении `use_srtp`.
- [`net\tls\mbedtls_ssl_context_get_config`](../../docs/core_catalog/bindings/net.lm2#L36155) — Получить структуру конфигурации SSL, связанную с SSL-контекстом.
- [`net\tls\mbedtls_ssl_dtls_srtp_set_mki_value`](../../docs/core_catalog/bindings/net.lm2#L35649) — Задать `mki_value` текущей сессии DTLS-SRTP.
- [`net\tls\mbedtls_ssl_get_alpn_protocol`](../../docs/core_catalog/bindings/net.lm2#L36165) — Получить имя согласованного протокола прикладного уровня.
- [`net\tls\mbedtls_ssl_get_async_operation_data`](../../docs/core_catalog/bindings/net.lm2#L36170) — Получить пользовательский контекст асинхронной операции.
- [`net\tls\mbedtls_ssl_get_bytes_avail`](../../docs/core_catalog/bindings/net.lm2#L36175) — Получить число байтов прикладных данных, оставшихся для чтения в текущей записи.
- [`net\tls\mbedtls_ssl_get_ciphersuite`](../../docs/core_catalog/bindings/net.lm2#L36180) — Получить имя текущего набора шифров.
- [`net\tls\mbedtls_ssl_get_ciphersuite_id`](../../docs/core_catalog/bindings/net.lm2#L35874) — Получить идентификатор набора шифров по имени.
- [`net\tls\mbedtls_ssl_get_ciphersuite_id_from_ssl`](../../docs/core_catalog/bindings/net.lm2#L36185) — Получить идентификатор текущего набора шифров.
- [`net\tls\mbedtls_ssl_get_ciphersuite_name`](../../docs/core_catalog/bindings/net.lm2#L34848) — Получить имя набора шифров по идентификатору.
- [`net\tls\mbedtls_ssl_get_early_data_status`](../../docs/core_catalog/bindings/net.lm2#L36190) — Получить состояние согласования ранних данных.
- [`net\tls\mbedtls_ssl_get_own_cid`](../../docs/core_catalog/bindings/net.lm2#L35410) — Получить сведения о нашем запросе использования расширения CID в текущем соединении.
- [`net\tls\mbedtls_ssl_get_srtp_profile_as_string`](../../docs/core_catalog/bindings/net.lm2#L36398)
- [`net\tls\mbedtls_ssl_get_user_data_n`](../../docs/core_catalog/bindings/net.lm2#L36220) — Получить пользовательские данные SSL-контекста как целое.
- [`net\tls\mbedtls_ssl_get_user_data_p`](../../docs/core_catalog/bindings/net.lm2#L36225) — Получить пользовательские данные SSL-контекста как указатель.
- [`net\tls\mbedtls_ssl_get_version`](../../docs/core_catalog/bindings/net.lm2#L36235) — Получить текущую версию TLS.
- [`net\tls\mbedtls_ssl_get_version_number`](../../docs/core_catalog/bindings/net.lm2#L36240) — Получить версию протокола TLS или DTLS, согласованную в соединении.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `conf`, `ssl`, `endpoint`, `transport`, `preset` | Config_defaults заполняет конфигурацию по роли, транспорту и набору стандартных настроек; setup связывает инициализированный ssl с conf. |
| `n`, `p`, `ctx` | n/p задаёт пользовательское число или указатель у конфигурации/соединения. В set_async_operation_data ctx — состояние операции; в cookie-функциях ctx — контекст DTLS cookie. |
| `f_rng`, `p_rng`, `delay` | Cookie_setup получает генератор случайных байтов и его состояние. delay — срок cookie: секунды при наличии времени, иначе число выданных cookie; 0 отключает истечение. |
| `p_bio`, `f_send`, `f_recv`, `f_recv_timeout`, `p_timer`, `f_set_timer`, `f_get_timer` | Транспортные обработчики отправляют/принимают зашифрованные данные с p_bio; обработчики таймера обслуживают тайм-ауты DTLS с p_timer. |
| `enable`, `own_cid`, `own_cid_len`, `info`, `ilen`, `allow_packing`, `mtu` | enable и own_cid задают собственный CID. info/ilen — идентификатор транспорта клиента для DTLS cookie. allow_packing разрешает упаковку записей, mtu ограничивает размер датаграммы в байтах. |
| `ca_chain`, `ca_crl`, `crt`, `pw`, `pw_len`, `pwd` | Для текущего handshake задаются цепочка доверия/CRL и подсказки CA. EC-JPAKE получает пароль pw длиной pw_len байтов либо идентификатор непрозрачного ключа pwd. |

- [`net\tls\mbedtls_ssl_conf_set_user_data_n`](../../docs/core_catalog/bindings/net.lm2#L35314) — Сохранить целое число в пользовательских данных конфигурации SSL.
- [`net\tls\mbedtls_ssl_conf_set_user_data_p`](../../docs/core_catalog/bindings/net.lm2#L36010) — Сохранить указатель в пользовательских данных конфигурации SSL.
- [`net\tls\mbedtls_ssl_config_defaults`](../../docs/core_catalog/bindings/net.lm2#L35109) — Загрузить настройки SSL по умолчанию; предварительно требуется `mbedtls_ssl_config_init()`.
- [`net\tls\mbedtls_ssl_cookie_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L35794) — Задать срок действия cookie; по умолчанию `MBEDTLS_SSL_COOKIE_TIMEOUT`.
- [`net\tls\mbedtls_ssl_cookie_setup`](../../docs/core_catalog/bindings/net.lm2#L35278) — Подготовить контекст cookie и сгенерировать ключи.
- [`net\tls\mbedtls_ssl_set_async_operation_data`](../../docs/core_catalog/bindings/net.lm2#L36315) — Получить пользовательский контекст асинхронной операции.
- [`net\tls\mbedtls_ssl_set_bio`](../../docs/core_catalog/bindings/net.lm2#L35396) — Задать callback BIO для записи, чтения и чтения с тайм-аутом.
- [`net\tls\mbedtls_ssl_set_cid`](../../docs/core_catalog/bindings/net.lm2#L35123) — Настроить использование расширения Connection ID, CID, в последующих согласованиях.
- [`net\tls\mbedtls_ssl_set_client_transport_id`](../../docs/core_catalog/bindings/net.lm2#L35504) — Задать сведения идентификации клиента транспортного уровня; только для сервера DTLS.
- [`net\tls\mbedtls_ssl_set_datagram_packing`](../../docs/core_catalog/bindings/net.lm2#L35828) — Разрешить или запретить упаковку нескольких записей согласования в одну датаграмму.
- [`net\tls\mbedtls_ssl_set_hs_ca_chain`](../../docs/core_catalog/bindings/net.lm2#L36282) — Задать данные для проверки сертификата другой стороны в текущем согласовании.
- [`net\tls\mbedtls_ssl_set_hs_dn_hints`](../../docs/core_catalog/bindings/net.lm2#L36304) — Задать подсказки DN, отправляемые клиенту в `CertificateRequest`.
- [`net\tls\mbedtls_ssl_set_hs_ecjpake_password`](../../docs/core_catalog/bindings/net.lm2#L35528) — Задать пароль EC J-PAKE для текущего согласования.
- [`net\tls\mbedtls_ssl_set_hs_ecjpake_password_opaque`](../../docs/core_catalog/bindings/net.lm2#L35730) — Задать непрозрачный пароль EC J-PAKE для текущего согласования.
- [`net\tls\mbedtls_ssl_set_mtu`](../../docs/core_catalog/bindings/net.lm2#L35685) — Задать максимальную единицу передачи MTU.
- [`net\tls\mbedtls_ssl_set_timer_cb`](../../docs/core_catalog/bindings/net.lm2#L35381) — Задать callback таймера; для DTLS это обязательно.
- [`net\tls\mbedtls_ssl_set_user_data_n`](../../docs/core_catalog/bindings/net.lm2#L35325) — Сохранить целое число в пользовательских данных контекста SSL.
- [`net\tls\mbedtls_ssl_set_user_data_p`](../../docs/core_catalog/bindings/net.lm2#L36371) — Сохранить указатель в пользовательских данных контекста SSL.
- [`net\tls\mbedtls_ssl_setup`](../../docs/core_catalog/bindings/net.lm2#L36293) — Подготовить контекст SSL к использованию.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`conf`, `ctx` и `ssl` — соответственно конфигурация TLS, контекст cookie и соединение. Соответствующая free-функция освобождает принадлежащие им ресурсы.

- [`net\tls\mbedtls_ssl_config_free`](../../docs/core_catalog/bindings/net.lm2#L35904) — Освободить контекст конфигурации SSL.
- [`net\tls\mbedtls_ssl_cookie_free`](../../docs/core_catalog/bindings/net.lm2#L36064)
- [`net\tls\mbedtls_ssl_free`](../../docs/core_catalog/bindings/net.lm2#L36160) — Освободить объекты, на которые ссылается SSL-контекст, и очистить память.

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`conf`, `ctx` и `ssl` — выделенные вызывающим структуры конфигурации, cookie и соединения. Init подготавливает их перед дальнейшей настройкой и использованием.

- [`net\tls\mbedtls_ssl_config_init`](../../docs/core_catalog/bindings/net.lm2#L35909) — Инициализировать контекст конфигурации SSL для `mbedtls_ssl_config_defaults()` или `mbedtls_ssl_config_free()`.
- [`net\tls\mbedtls_ssl_cookie_init`](../../docs/core_catalog/bindings/net.lm2#L36069)
- [`net\tls\mbedtls_ssl_init`](../../docs/core_catalog/bindings/net.lm2#L36255) — Инициализировать SSL-контекст для `mbedtls_ssl_setup()` или `mbedtls_ssl_free()`.

<a id="purpose-identity"></a>
## Сертификаты и проверка узла

Доверенные сертификаты и ожидаемое имя узла задают требования к удалённой стороне.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `ssl`, `info` | ssl — проверяемое соединение; запросы возвращают имя узла, сертификат партнёра или флаги проверки. info выбирает набор шифров для получения длины ключа в битах. |
| `name_len`, `enabled`, `peer_cid`, `peer_cid_len` | Get_hs_sni возвращает байты имени SNI и записывает длину в name_len. Get_peer_cid заполняет признак enabled, буфер peer_cid и его длину; ёмкость буфера — MBEDTLS_SSL_CID_OUT_LEN_MAX. |

- [`net\tls\mbedtls_ssl_ciphersuite_get_cipher_key_bitlen`](../../docs/core_catalog/bindings/net.lm2#L36089)
- [`net\tls\mbedtls_ssl_get_hostname`](../../docs/core_catalog/bindings/net.lm2#L36195) — Получить имя узла, сверяемое с принятым сертификатом сервера.
- [`net\tls\mbedtls_ssl_get_hs_sni`](../../docs/core_catalog/bindings/net.lm2#L36348) — Получить значение расширения SNI для текущего согласования.
- [`net\tls\mbedtls_ssl_get_peer_cert`](../../docs/core_catalog/bindings/net.lm2#L36210) — Получить сертификат другой стороны текущего соединения.
- [`net\tls\mbedtls_ssl_get_peer_cid`](../../docs/core_catalog/bindings/net.lm2#L35423) — Получить сведения об использовании расширения CID в текущем соединении.
- [`net\tls\mbedtls_ssl_get_verify_result`](../../docs/core_catalog/bindings/net.lm2#L36230) — Получить результат проверки сертификата.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `conf`, `ssl`, `authmode`, `profile`, `cert_req_ca_list`, `own_cert`, `pk_key`, `kex_modes` | conf/ssl выбирает конфигурацию или соединение. authmode задаёт обязательность проверки сертификата; profile ограничивает допустимые сертификаты, cert_req_ca_list включает список CA. own_cert/pk_key — собственный сертификат и ключ; kex_modes — режимы обмена TLS 1.3. |
| `psk`, `psk_len`, `psk_identity`, `psk_identity_len` | PSK и его идентификатор передаются как байты с длинами; в conf_psk_opaque psk — идентификатор ключа PSA вместо адреса байтов. |
| `f_cert_cb`, `f_psk`, `p_psk`, `f_sni`, `p_sni`, `f_vrfy`, `p_vrfy` | Обработчики выбирают сертификат, PSK по идентификатору, настройки по SNI и результат проверки; p_psk/p_sni/p_vrfy содержат пользовательское состояние. |
| `out`, `key_len`, `label`, `label_len`, `context`, `context_len`, `use_context` | Export_keying_material записывает key_len байтов в out. Метка label с длиной отделяет назначение ключа; use_context включает дополнительные context/context_len. |

- [`net\tls\mbedtls_ssl_conf_authmode`](../../docs/core_catalog/bindings/net.lm2#L34956) — Задать режим проверки сертификата.
- [`net\tls\mbedtls_ssl_conf_cert_cb`](../../docs/core_catalog/bindings/net.lm2#L35135) — Задать серверный callback выбора сертификата.
- [`net\tls\mbedtls_ssl_conf_cert_profile`](../../docs/core_catalog/bindings/net.lm2#L36021) — Задать профиль безопасности X.509 для проверки.
- [`net\tls\mbedtls_ssl_conf_cert_req_ca_list`](../../docs/core_catalog/bindings/net.lm2#L34878) — Задать отправку списка допустимых CA в сообщениях `CertificateRequest`; по умолчанию список отправляется.
- [`net\tls\mbedtls_ssl_conf_own_cert`](../../docs/core_catalog/bindings/net.lm2#L35999)
- [`net\tls\mbedtls_ssl_conf_psk`](../../docs/core_catalog/bindings/net.lm2#L35636) — Настроить предварительно согласованные ключи PSK и их идентификаторы для наборов шифров на основе PSK.
- [`net\tls\mbedtls_ssl_conf_psk_cb`](../../docs/core_catalog/bindings/net.lm2#L35230) — Задать callback PSK на сервере.
- [`net\tls\mbedtls_ssl_conf_psk_opaque`](../../docs/core_catalog/bindings/net.lm2#L35744) — Настроить один или несколько непрозрачных предварительно согласованных ключей PSK и их идентификаторы для наборов шифров на основе PSK.
- [`net\tls\mbedtls_ssl_conf_sni`](../../docs/core_catalog/bindings/net.lm2#L35254) — Задать необязательный серверный callback расширения TLS `ServerName`.
- [`net\tls\mbedtls_ssl_conf_tls13_key_exchange_modes`](../../docs/core_catalog/bindings/net.lm2#L34989) — Задать поддерживаемые режимы обмена ключами соединений TLS 1.3.
- [`net\tls\mbedtls_ssl_conf_verify`](../../docs/core_catalog/bindings/net.lm2#L35266) — Задать необязательный callback проверки.
- [`net\tls\mbedtls_ssl_export_keying_material`](../../docs/core_catalog/bindings/net.lm2#L35562) — Вывести общие симметричные ключи сервера и клиента с помощью TLS-Exporter.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `ssl`, `hostname`, `authmode`, `own_cert`, `pk_key` | Настройки относятся к одному соединению или текущему handshake: hostname задаёт имя узла, authmode — режим проверки, own_cert/pk_key — сертификат с ключом. |
| `psk`, `psk_len` | Set_hs_psk получает psk_len байтов секрета; set_hs_psk_opaque получает идентификатор ключа PSA в psk. |
| `f_export_keys`, `p_export_keys`, `f_vrfy`, `p_vrfy` | Обработчик экспорта ключей и обработчик проверки получают соответствующее пользовательское состояние. |

- [`net\tls\mbedtls_ssl_set_export_keys_cb`](../../docs/core_catalog/bindings/net.lm2#L35290) — Настроить callback экспорта ключей; по умолчанию отсутствует.
- [`net\tls\mbedtls_ssl_set_hostname`](../../docs/core_catalog/bindings/net.lm2#L36337) — Задать или сбросить имя узла для сверки с принятым сертификатом другой стороны.
- [`net\tls\mbedtls_ssl_set_hs_authmode`](../../docs/core_catalog/bindings/net.lm2#L35077) — Задать `authmode` текущего согласования.
- [`net\tls\mbedtls_ssl_set_hs_own_cert`](../../docs/core_catalog/bindings/net.lm2#L36360)
- [`net\tls\mbedtls_ssl_set_hs_psk`](../../docs/core_catalog/bindings/net.lm2#L35516) — Задать предварительно согласованный ключ PSK для текущего согласования.
- [`net\tls\mbedtls_ssl_set_hs_psk_opaque`](../../docs/core_catalog/bindings/net.lm2#L35719) — Задать непрозрачный предварительно согласованный ключ PSK для текущего согласования.
- [`net\tls\mbedtls_ssl_set_verify`](../../docs/core_catalog/bindings/net.lm2#L35302) — Задать необязательный callback проверки для конкретного соединения.

<a id="purpose-handshake"></a>
## Установление защищённого соединения

Handshake согласует параметры и проверяет стороны; его продолжают по запросам чтения или записи транспорта.

| Аргументы | Назначение и применение |
| --- | --- |
| `conf`, `ssl` | conf задаёт правила согласования; ssl хранит ход handshake/renegotiation. Handshake_step выполняет один шаг, is_handshake_over проверяет завершение. |
| `min`, `max`, `allow_legacy`, `renegotiation`, `max_records`, `period` | min/max — границы тайм-аута DTLS в миллисекундах. Флаги управляют повторным согласованием; max_records ограничивает ожидание реакции партнёра. period — порог счётчика записей как 64-битное число в big-endian, не интервал времени. |
| `dtls_srtp_info` | Выходная структура с согласованным профилем DTLS-SRTP и связанными параметрами. |

- [`net\tls\mbedtls_ssl_conf_handshake_timeout`](../../docs/core_catalog/bindings/net.lm2#L35757) — Задать тайм-ауты повторной передачи при согласовании DTLS; на TLS не влияет.
- [`net\tls\mbedtls_ssl_conf_legacy_renegotiation`](../../docs/core_catalog/bindings/net.lm2#L34945) — Разрешить или запретить устаревший протокол повторного согласования; по умолчанию `MBEDTLS_SSL_LEGACY_NO_RENEGOTIATION`.
- [`net\tls\mbedtls_ssl_conf_renegotiation`](../../docs/core_catalog/bindings/net.lm2#L35022) — Включить или выключить повторное согласование по инициативе другой стороны; по умолчанию `MBEDTLS_SSL_RENEGOTIATION_DISABLED`.
- [`net\tls\mbedtls_ssl_conf_renegotiation_enforced`](../../docs/core_catalog/bindings/net.lm2#L35000) — Настроить обязательность повторного согласования; по умолчанию обязательно, `max_records = 16`.
- [`net\tls\mbedtls_ssl_conf_renegotiation_period`](../../docs/core_catalog/bindings/net.lm2#L35337) — Задать порог счётчика записей для периодического повторного согласования; по умолчанию `2^48 - 1`.
- [`net\tls\mbedtls_ssl_get_dtls_srtp_negotiation_result`](../../docs/core_catalog/bindings/net.lm2#L36326) — Получить согласованные параметры DTLS-SRTP: профиль защиты и значение MKI.
- [`net\tls\mbedtls_ssl_handshake`](../../docs/core_catalog/bindings/net.lm2#L36245) — Выполнить согласование SSL.
- [`net\tls\mbedtls_ssl_handshake_step`](../../docs/core_catalog/bindings/net.lm2#L36250)
- [`net\tls\mbedtls_ssl_is_handshake_over`](../../docs/core_catalog/bindings/net.lm2#L36260) — Проверить завершение согласования SSL-контекста, начатого через `mbedtls_ssl_handshake()`.
- [`net\tls\mbedtls_ssl_renegotiate`](../../docs/core_catalog/bindings/net.lm2#L36265) — Начать повторное согласование SSL на действующем соединении.

<a id="purpose-sessions"></a>
## Сессии и возобновление

Сохранённые данные сессии используются для допустимого возобновления защищённого соединения.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`cache`, `ctx` и `session` — освобождаемые кэш сеансов, контекст билетов и сохранённая сессия соответственно.

- [`net\tls\mbedtls_ssl_cache_free`](../../docs/core_catalog/bindings/net.lm2#L35849) — Освободить объекты, на которые ссылается контекст кеша, и очистить память.
- [`net\tls\mbedtls_ssl_session_free`](../../docs/core_catalog/bindings/net.lm2#L36109) — Освободить объекты SSL-сессии, включая сертификат другой стороны, и очистить память.
- [`net\tls\mbedtls_ssl_ticket_free`](../../docs/core_catalog/bindings/net.lm2#L36074) — Освободить содержимое контекста и обнулить его.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `cache`, `data`, `session_id`, `session_id_len` | cache/data выбирает кэш; cache_get ищет запись по session_id длиной session_id_len байтов. Get_timeout возвращает срок хранения кэша в секундах. |
| `ssl`, `session`, `ticket_creation_time` | Get_session копирует сессию соединения ssl в session; cache_get тоже заполняет session. Остальные запросы читают её; ticket_creation_time получает время создания билета в миллисекундах. |

- [`net\tls\mbedtls_ssl_cache_get`](../../docs/core_catalog/bindings/net.lm2#L35576) — Callback чтения кеша; потокобезопасен при включённом `MBEDTLS_THREADING_C`.
- [`net\tls\mbedtls_ssl_cache_get_timeout`](../../docs/core_catalog/bindings/net.lm2#L35854) — Получить тайм-аут кеша.
- [`net\tls\mbedtls_ssl_get_session`](../../docs/core_catalog/bindings/net.lm2#L36382) — Экспортировать сессию для последующего возобновления.
- [`net\tls\mbedtls_ssl_session_get_ciphersuite_id`](../../docs/core_catalog/bindings/net.lm2#L36114)
- [`net\tls\mbedtls_ssl_session_get_id_len`](../../docs/core_catalog/bindings/net.lm2#L36119) — Получить размер идентификатора сессии.
- [`net\tls\mbedtls_ssl_session_get_ticket_creation_time`](../../docs/core_catalog/bindings/net.lm2#L36135) — Получить время создания билета сессии.

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `cache`, `ctx`, `session`, `ssl` | Init подготавливает структуры кэша, билетов или сессии. Session_reset очищает состояние соединения ssl для повторного использования, сохраняя установленные приложением переменные и обработчики. |
| `conf`, `num_tickets`, `signal_new_session_tickets` | В конфигурации num_tickets задаёт число новых билетов TLS 1.3; signal_new_session_tickets включает уведомление приложения об их получении. |

- [`net\tls\mbedtls_ssl_cache_init`](../../docs/core_catalog/bindings/net.lm2#L35859) — Инициализировать контекст SSL-кеша.
- [`net\tls\mbedtls_ssl_conf_new_session_tickets`](../../docs/core_catalog/bindings/net.lm2#L35674) — Задать число сообщений `NewSessionTicket`, отправляемых сервером после согласования.
- [`net\tls\mbedtls_ssl_conf_tls13_enable_signal_new_session_tickets`](../../docs/core_catalog/bindings/net.lm2#L35033) — Включить или выключить обработку `NewSessionTicket`; только для клиента TLS 1.3.
- [`net\tls\mbedtls_ssl_session_init`](../../docs/core_catalog/bindings/net.lm2#L36124) — Инициализировать структуру SSL-сессии.
- [`net\tls\mbedtls_ssl_session_reset`](../../docs/core_catalog/bindings/net.lm2#L36270) — Сбросить инициализированный SSL-контекст для повторного использования, сохранив заданные приложением переменные, указатели функций и данные.
- [`net\tls\mbedtls_ssl_ticket_init`](../../docs/core_catalog/bindings/net.lm2#L36079) — Инициализировать контекст билетов для `mbedtls_ssl_ticket_setup()` или `mbedtls_ssl_ticket_free()`.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `data`, `session_id`, `session_id_len`, `conf`, `use_tickets` | data выбирает кэш, session_id с байтовой длиной — удаляемую запись. conf/use_tickets включает билеты в настройках соединения. |
| `p_cache`, `f_get_cache`, `f_set_cache`, `p_ticket`, `f_ticket_write`, `f_ticket_parse` | Обработчики читают/записывают кэш либо создают/разбирают билеты; p_cache/p_ticket — их пользовательское состояние. |
| `session`, `buf`, `len`, `buf_len`, `olen` | Session_load читает len байтов buf в session; save записывает её в buf ёмкостью buf_len и сообщает необходимую/записанную длину через olen. |
| `ctx`, `name`, `nlength`, `k`, `klength`, `lifetime` | Ticket_rotate меняет ключ контекста ctx: name/nlength — имя ключа, k/klength — его байты. lifetime — срок действия билета в секундах. |

- [`net\tls\mbedtls_ssl_cache_remove`](../../docs/core_catalog/bindings/net.lm2#L35436) — Удалить запись кеша по идентификатору сессии; потокобезопасно при включённом `MBEDTLS_THREADING_C`.
- [`net\tls\mbedtls_ssl_conf_session_cache`](../../docs/core_catalog/bindings/net.lm2#L35368) — Задать серверные callback кеша сессий. Без них возобновление сессий доступно только при включённых билетах сессий.
- [`net\tls\mbedtls_ssl_conf_session_tickets`](../../docs/core_catalog/bindings/net.lm2#L35066) — Включить или выключить билеты сессии TLS 1.2; только для клиента TLS 1.2.
- [`net\tls\mbedtls_ssl_conf_session_tickets_cb`](../../docs/core_catalog/bindings/net.lm2#L35193) — Настроить callback билетов SSL-сессии на сервере; по умолчанию отсутствуют.
- [`net\tls\mbedtls_ssl_session_load`](../../docs/core_catalog/bindings/net.lm2#L35448) — Загрузить сериализованные данные сессии в структуру сессии.
- [`net\tls\mbedtls_ssl_session_save`](../../docs/core_catalog/bindings/net.lm2#L35594) — Сериализовать структуру сессии в буфер.
- [`net\tls\mbedtls_ssl_ticket_rotate`](../../docs/core_catalog/bindings/net.lm2#L35544) — Сменить ключ шифрования билетов сессии на указанный новый ключ.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `data`, `session_id`, `session_id_len`, `session`, `ssl` | Cache_set сохраняет session под идентификатором session_id заданной длины в кэше data. Set_session задаёт ssl сохранённую сессию для возобновления. |
| `cache`, `max`, `timeout` | max ограничивает число записей кэша; timeout задаёт срок хранения в секундах. |
| `ctx`, `f_rng`, `p_rng`, `cipher`, `lifetime` | Ticket_setup получает генератор случайных байтов и его состояние, алгоритм защиты билетов cipher и срок действия lifetime в секундах. |

- [`net\tls\mbedtls_ssl_cache_set`](../../docs/core_catalog/bindings/net.lm2#L35581) — Callback записи кеша; потокобезопасен при включённом `MBEDTLS_THREADING_C`.
- [`net\tls\mbedtls_ssl_cache_set_max_entries`](../../docs/core_catalog/bindings/net.lm2#L34923) — Задать максимальное число записей кеша; по умолчанию `MBEDTLS_SSL_CACHE_DEFAULT_MAX_ENTRIES`, 50.
- [`net\tls\mbedtls_ssl_cache_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L34934) — Задать тайм-аут кеша; по умолчанию `MBEDTLS_SSL_CACHE_DEFAULT_TIMEOUT`, 1 день.
- [`net\tls\mbedtls_ssl_set_session`](../../docs/core_catalog/bindings/net.lm2#L36387) — Загрузить сессию для возобновления.
- [`net\tls\mbedtls_ssl_ticket_setup`](../../docs/core_catalog/bindings/net.lm2#L35150) — Подготовить контекст к непосредственному использованию.

<a id="purpose-io"></a>
## Защищённая передача данных

Read и write обрабатывают прикладные байты через установленный TLS-сеанс.

| Аргументы | Назначение и применение |
| --- | --- |
| `ssl`, `conf`, `etm`, `timeout` | ssl — соединение, conf — его настройки. etm выбирает Encrypt-then-MAC, timeout задаёт тайм-аут чтения в миллисекундах. |
| `buf`, `len`, `buflen` | Read заполняет buf ёмкостью len, write читает len байтов; успешный результат сообщает фактическое число байтов. Check_record проверяет первую запись DTLS в буфере длиной buflen и изменяет этот буфер. |
| `level`, `message` | Уровень и код TLS alert, отправляемого партнёру; close_notify посылает уведомление о завершении соединения. |

- [`net\tls\mbedtls_ssl_check_pending`](../../docs/core_catalog/bindings/net.lm2#L36145) — Проверить наличие данных, уже прочитанных из транспорта, но ещё не обработанных.
- [`net\tls\mbedtls_ssl_check_record`](../../docs/core_catalog/bindings/net.lm2#L35460) — Проверить, содержит ли буфер корректную подлинную запись, которая ещё не встречалась; только DTLS.
- [`net\tls\mbedtls_ssl_close_notify`](../../docs/core_catalog/bindings/net.lm2#L36150) — Уведомить другую сторону о закрытии соединения.
- [`net\tls\mbedtls_ssl_conf_encrypt_then_mac`](../../docs/core_catalog/bindings/net.lm2#L34900) — Включить или выключить Encrypt-then-MAC; по умолчанию `MBEDTLS_SSL_ETM_ENABLED`.
- [`net\tls\mbedtls_ssl_conf_read_timeout`](../../docs/core_catalog/bindings/net.lm2#L35708) — Задать тайм-аут `mbedtls_ssl_read()`. По умолчанию время ожидания не ограничено.
- [`net\tls\mbedtls_ssl_get_max_in_record_payload`](../../docs/core_catalog/bindings/net.lm2#L36200) — Получить текущий максимальный размер полезных данных входящей записи в байтах.
- [`net\tls\mbedtls_ssl_get_max_out_record_payload`](../../docs/core_catalog/bindings/net.lm2#L36205) — Получить текущий максимальный размер полезных данных исходящей записи в байтах.
- [`net\tls\mbedtls_ssl_get_record_expansion`](../../docs/core_catalog/bindings/net.lm2#L36215) — Получить максимальное число байтов, добавляемых записью.
- [`net\tls\mbedtls_ssl_read`](../../docs/core_catalog/bindings/net.lm2#L35477) — Прочитать не более `len` байтов прикладных данных.
- [`net\tls\mbedtls_ssl_read_early_data`](../../docs/core_catalog/bindings/net.lm2#L35482) — Прочитать не более `len` байтов ранних данных.
- [`net\tls\mbedtls_ssl_send_alert_message`](../../docs/core_catalog/bindings/net.lm2#L35782) — Отправить сообщение предупреждения.
- [`net\tls\mbedtls_ssl_write`](../../docs/core_catalog/bindings/net.lm2#L35487) — Попытаться записать ровно `len` байтов данных приложения.
- [`net\tls\mbedtls_ssl_write_early_data`](../../docs/core_catalog/bindings/net.lm2#L35492) — Попытаться записать ровно `len` байтов ранних данных приложения во время согласования соединения.

[Все группы операторов](../operators.ru.md)
