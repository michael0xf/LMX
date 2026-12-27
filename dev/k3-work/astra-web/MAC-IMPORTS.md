# Commander 226. Импорты macOS с клиентами баз данных

27 декабря 2026 года. Для [правил macOS](../../../docs/com.mtk.map/http/network/kit/portability/mac.json)
сопоставлены [прежний замер](../mac/kit-symbols/) и [замер с клиентами](../mac/kit-symbols-db/)
из `337052a7a`. Последний снят на arm64 с Apple clang 17 и SDK 15.5.
Для выпуска с GCC нужна проверка файлов, собранных самим GCC.

У `terminal/lmx_commander` число внешних символов выросло с 252 до 329.
Из 77 дополнительных имён восемь уже были разрешены этой программе
(`_execv`, `_feof`, `_log`, `_pow`, `_pthread_cond_timedwait`,
`_pthread_cond_wait`, `_pthread_equal`, `_sin`). Добавлены оставшиеся 69 имён
и одна библиотека. Для остальных пяти программ разрешения не изменились.
Им по-прежнему нужна только `/usr/lib/libSystem.B.dylib`.

## Откуда взялись импорты

| Источник | Что проверено |
|---|---|
| [Список томов](../../../docs/com.mtk.map/lmx_commander/native/port_roots_posix.h) и [установщик](../../../lmx-dev/libraries/install/port_install_files.h) | `getmntinfo_r_np` получает снимок подключённых томов. `execv` запускает установленную программу. Оба изменения независимы от клиентов БД. |
| [Сборка клиентов](../../../lmx-dev/libraries/db/clients/CMakeLists.txt) и [MongoDB](../../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-client.c) | На Mac по умолчанию используется `-lresolv`. Для запросов DNS SRV и TXT в `/usr/lib/libresolv.9.dylib` вызываются `dn_expand`, `res_ndestroy`, `res_ninit`, `ns_initparse`, `ns_parserr`, `res_nsearch`. В правилах записаны шесть точных имён с префиксом `_res_9_`. |
| [libmongoc](../../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/) и [BSON](../../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/) | Сокеты, векторный ввод-вывод, локальные данные потоков, идентификатор потока в журнале и преобразования строк. |
| [libpq](../../../third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/) и [переносимый код PostgreSQL](../../../third_party/lmx_c99_compact/vendor/postgresql/src/port/) | Обработка сигналов при записи, адреса, локали, регистр символов, `timingsafe_bcmp` при аутентификации. |
| [OpenSSL](../../../third_party/lmx_c99_compact/vendor/openssl/crypto/) и [источник случайных данных](../../../third_party/lmx_c99_compact/vendor/openssl/providers/implementations/rands/seeding/rand_unix.c) | `CCRandomGenerateBytes`, переключение контекстов, блокировки потоков, сокеты, выделение памяти и проверка идентификаторов пользователя и группы. |

## Проверка правил

На Linux готовая программа проверки получила сохранённый вывод `otool -L`
и `nm -u -j` по всем шести программам. Прошли 923 пары «программа и символ»
и девять пар «программа и библиотека». Дополнительно проверено, что
`client/lmx` не может импортировать `libresolv.9.dylib`, `mix` не может
импортировать `_res_9_ninit` или `_getmntinfo_r_np`, а неизвестное имя
с префиксом `_res_9_` отклоняется и для самого Commander.
