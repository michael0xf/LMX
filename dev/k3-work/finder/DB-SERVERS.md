# Настоящие серверы баз для проверки панелей (WSL Ubuntu 22.04, 27 декабря 2026)

Только просмотр: ничего не установлено, не запущено и не изменено. Сведения сняты через `apt-cache`, `dpkg -l`, `ss`, `which`, чтение репозитория.

## 1. Серверы

| Сервер | Версия | Размер (Installed-Size) | Как поставить без root | Команда запуска (своя папка, 127.0.0.1) | Что нужно нашему клиенту |
|---|---|---|---|---|---|
| **PostgreSQL** | 14.25 уже установлен (`postgresql-14`, 43 712 КиБ) | — | не нужно: бинарники есть в `/usr/lib/postgresql/14/bin` | свой кластер: `/usr/lib/postgresql/14/bin/initdb -D ~/.local/db/pg14 --auth=scram-sha-256 -U lmx_admin` (пароль — из файла, не в командной строке), затем `pg_ctl -D ~/.local/db/pg14 -o "-p 55432 -c listen_addresses=127.0.0.1 -k ~/.local/db/pg14" -l ~/.local/db/pg14.log start` | libpq 18.7 из исходников (`vendor/postgresql`, `PACKAGE_VERSION='18.7'`). Вход по SCRAM-SHA-256 (по умолчанию в 14). TLS для `sslmode=verify-full` нужен сертификат; **не проверено, есть ли у нас ключ и сертификат** |
| **MySQL** | 8.0.46 (кандидат jammy-updates; `mysql-server-core-8.0`, 118 820 КиБ) | нет установки | `apt-get download mysql-server-core-8.0 mysql-server-8.0` в `~/.local/opt/lmx-mysql/debs`, затем `dpkg -x` в `root/`, как `lmx-clang14` | `mysqld --no-defaults --datadir=~/.local/db/mysql8 --initialize-insecure`, затем `mysqld --no-defaults --datadir=~/.local/db/mysql8 --port=33306 --bind-address=127.0.0.1 --socket=~/.local/db/mysql8/sock` | Trilogy (коммит `1d57606`) знает только `mysql_native_password`, `caching_sha2_password` и `mysql_clear_password` (`vendor/trilogy/src/client.c:326–328`). Сервер 8.0 по умолчанию выдаёт `caching_sha2_password`: нужен либо TLS, либо открытый ключ сервера. **Зависимости deb (библиотеки для mysqld) не проверены** |
| **MariaDB** | 10.6.23 (кандидат jammy-updates; `mariadb-server-core-10.6`, 41 462 КиБ; `mariadb-server-10.6`, 67 432 КиБ) | нет установки | как MySQL: `apt-get download` и `dpkg -x` | `mariadbd --no-defaults --datadir=~/.local/db/maria --port=33307 --bind-address=127.0.0.1 --socket=~/.local/db/maria/sock` | Trilogy не знает `unix_socket` и `ed25519`, которые MariaDB ставит по умолчанию: пользователь нужен с `mysql_native_password`. Совместимость Trilogy с MariaDB **не проверена** |
| **MongoDB** | **нет**: в `apt-cache policy mongodb` кандидата нет; `mongod` на машине не найден | — | не поставить из архива Ubuntu. Нужен репозиторий MongoDB (root и интернет) или архив с сайта MongoDB: **требует разрешения автора** | после установки, например, `mongod --dbpath ~/.local/db/mongo --port 27017 --bind_ip 127.0.0.1 --tlsMode requireTLS --tlsCertificateKeyFile ...` | libmongoc 2.5.9. Минимальная версия сервера по коду: `WIRE_VERSION_MIN = WIRE_VERSION_4_2` (`vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-client-private.h:94`), то есть MongoDB 4.2 и новее. Заголовок `client_internal.h:9` требует TLS и парольную аутентификацию. Какая версия сервера нужна для SCRAM, **не проверено** |

## 2. Что уже работает на машине

- PostgreSQL 14.25 **запущен системной службой**: pid 812, `postgres -D /var/lib/postgresql/14/main`, слушает `127.0.0.1:5432`. Это чужой сервис. Для проверок его не трогаем: роли и базы в нём не создаём.
- `/etc/postgresql/14/main/pg_hba.conf` нашему пользователю не читается: способ входа по умолчанию неизвестен.
- Для `sudo` требуется пароль, поэтому root недоступен.
- Образец установки без root: `~/.local/opt/lmx-clang14/` (папка `debs` с пакетами `.deb`, `root/` после `dpkg -x`, скрипт `clang` с `LD_LIBRARY_PATH`). Тот же порядок подойдёт для MySQL и MariaDB.
- `~/.local/opt/` уже содержит `cmake3`, `lmx-clang14`, `lmx-cmake`, `lmx-m32`, `lmx-pages-node`, `lmx-tcc-jammy`, `lmx-tcc-win32`.

## 3. Наши клиенты (lmx-dev/libraries/db/clients)

- `db.mysql` — Trilogy 1d57606, MIT (`UPSTREAM.md`). Вход: `mysql_native_password`, `caching_sha2_password`, `mysql_clear_password`.
- `db.postgresql` — libpq 18.7 из исходников PostgreSQL 18.7.
- `db.mongodb` — libmongoc 2.5.9 и libbson 2.5.9. Минимальный wire version — 4.2.
- TLS в сборке: OpenSSL 3 (`extensions/mysql/CMakeLists.txt`). Для PostgreSQL навигатор по умолчанию требует `sslmode=verify-full`; `sslmode=disable` допустим явно.
- Документация клиентов (`html/operators/db-*.ru.md`) не называет поддерживаемые версии серверов.

## 4. Десять пар драйверов (docs/tasks/LMX_DB.ru.md, приёмка, пункт 3)

Четыре драйвера: SQLite, PostgreSQL, MySQL, MongoDB. Пар с повторениями 10: SQLite–SQLite, SQLite–PostgreSQL, SQLite–MySQL, SQLite–MongoDB, PostgreSQL–PostgreSQL, PostgreSQL–MySQL, PostgreSQL–MongoDB, MySQL–MySQL, MySQL–MongoDB, MongoDB–MongoDB.

Нужно каждому серверному драйверу (SQLite не требует сервера):

| Драйвер | База | Пользователь | Таблица / коллекция с составным ключом |
|---|---|---|---|
| PostgreSQL | `lmx_pair` (в ней же вторая схема с одноимённой таблицей, пункт 4) | `lmx_test`, SCRAM-SHA-256 | `orders.order_lines (order_no text, line_no int, qty int, PRIMARY KEY (order_no, line_no))` |
| MySQL | `lmx_pair` | `lmx_test`, `mysql_native_password` (или `caching_sha2_password` через TLS) | `order_lines (order_no VARCHAR(32), line_no INT, qty INT, PRIMARY KEY (order_no, line_no))` |
| MongoDB | `lmx_pair` | `lmx_test`, SCRAM | коллекция `shipments` с уникальным составным индексом `{order_no: 1, line_no: 1}` (у MongoDB нет ключа в SQL-смысле) |
| SQLite | файл в своей папке | — | таблица с `PRIMARY KEY (order_no, line_no)` |

Для пар одинаковых драйверов нужен один источник, открытый дважды (пункт 3). Поэтому для PostgreSQL, MySQL и MongoDB достаточно по одному серверу с одной базой.

## 5. Что неизвестно

- Нет ключа и сертификата TLS для тестовых серверов.
- Нет информации о том, какие методы входа по умолчанию у системного PostgreSQL.
- Нет проверки зависимостей deb-пакетов MySQL и MariaDB.
- Нет проверки совместимости Trilogy с MariaDB.
- Нет минимальной версии сервера, которую требует SCRAM в libmongoc 2.5.9.
- MongoDB на WSL не ставится без разрешения автора (нет пакета в архиве Ubuntu 22.04).
