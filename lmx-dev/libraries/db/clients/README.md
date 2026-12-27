# Серверные клиенты пакета db

[Пакет db](../db.lm2) · [Справочник LMX](../../../../html/operators/db-client.ru.md) · [Сборка Commander](../../../../docs/com.mtk.map/lmx_commander/native/build.sh)

В одном процессе можно открыть независимые соединения с разными серверами. Каждому клиенту принадлежит один результат. Для двух одновременно открытых выборок нужны два клиента. У SQLite остаётся собственный интерфейс подготовленных запросов.

| Пакет | Реализация в ядре приложения | Справочник |
| --- | --- | --- |
| db.mysql | Trilogy, протокол MySQL, C99, MIT | [Соединение и выборка](../../../../html/operators/db-mysql.ru.md) |
| db.postgresql | libpq из исходников PostgreSQL 18.7 | [Соединение и чтение NULL](../../../../html/operators/db-postgresql.ru.md) |
| db.mongodb | libmongoc и libbson 2.5.9 | [Документы и Extended JSON](../../../../html/operators/db-mongodb.ru.md) |

## Сборка

В каталоге репозитория выполните команды с путём к готовому Tool в переменной TOOL. Рядом с ним нужен lmx.build.

```sh
D=$(mktemp -d)
sh lmx-dev/libraries/db/clients/check.sh "$TOOL" "$D/check"
sh docs/com.mtk.map/lmx_commander/native/build.sh "$TOOL" "$D/bin"
"$D/bin/lmx_commander" --db-clients
```

Первая команда проверки переводит [пример L2](check.lm2), собирает его и проверяет некорректные параметры SQL, создание клиента MongoDB с TLS, обработку фильтра, метаданные и срок жизни курсора. Та же проверка в Commander выводит версии библиотек и возвращает ноль при успехе. Обе команды работают без сервера. Проверка обмена с сервером требует отдельной тестовой базы.

Для библиотек нужны нативные GCC или Clang, CMake от 3.26, GNU Make, nm и Python от 3.8. При наличии Ninja сборщик выбирает его для нового каталога. При сборке приложения переменная CC выбирает компилятор сгенерированного C, а LMX_DB_CC — компилятор клиентских библиотек. Для macOS укажите CC=clang при отдельном запуске check.sh.

В Linux и macOS [сборка OpenSSL](../../../../third_party/lmx_c99_compact/cmake/BundledOpenSSL.cmake) готовит из [исходников 3.5.10](../../../../third_party/lmx_c99_compact/vendor/openssl/) заголовки, libssl.a и libcrypto.a в подкаталоге `lmx-openssl/stage` каталога сборки. Все три клиента и их проверки используют этот комплект. Системный SDK OpenSSL, команда openssl, Perl и libzstd для этого не нужны. Zlib также входит в исходное дерево.

При отдельной сборке коллекции `third_party/lmx_c99_compact` параметр `-DLMX_DB_OPENSSL=ON` включает TLS для выбранных групп PostgreSQL и MongoDB. По умолчанию в коллекции эти группы собираются без TLS. Trilogy всегда использует встроенный OpenSSL. Отключить Trilogy можно через `-DLMX_WITH_MYSQL=OFF`.

Для libpq в Linux и macOS [подготовка клиентской сборки](../../../../third_party/lmx_c99_compact/extensions/postgresql/cmake/build_libpq.py) исключает проверки Bison, Flex, M4 и Perl и создание таблицы ключевых слов сервера. Объект этой таблицы не входит в конечный архив клиента. Исходные configure и Makefile поставщика сохраняются. Для самостоятельной сборки PostgreSQL и отдельного варианта MinGW действуют их собственные требования.

В Linux и macOS обе версии Commander, терминальная и оконная, подключают клиенты по умолчанию. Архивы компонуются с программой. Пользователю не нужны команды mysql, psql или mongosh. Файлы центров сертификации и реквизиты соединения задаёт приложение. Профиль Windows сохраняет SQLite. Для переноса общего комплекта на Windows нужен порт POSIX-сокетов Trilogy и соответствующая сборка остальных архивов.

Временные файлы и архивы хранятся в build/db-clients-ОС-архитектура. Переменная LMX_DB_BUILD меняет каталог, LMX_DB_JOBS задаёт число параллельных заданий для OpenSSL и клиентов (по умолчанию два). При смене компилятора выберите новый каталог. Для короткой разработки Commander без серверных клиентов служит LMX_DB_CLIENTS=0.

## Поиск серверов MongoDB

В Linux клиент `mongodb+srv://` запрашивает SRV и TXT через статическую [c-ares 1.34.9](https://github.com/c-ares/c-ares/releases/download/v1.34.9/c-ares-1.34.9.tar.gz) из [дерева проекта](../../../../third_party/lmx_c99_compact/vendor/cares). [Адаптер C99](../../../../third_party/lmx_c99_compact/extensions/databases/cmake/mongoc_cares.h) передаёт драйверу адреса, порты, минимальный TTL из SRV и параметры одной записи TXT. Проверку доменов и применение параметров выполняет libmongoc. Для работы нужны настройки DNS и доступ к серверу DNS. Системные библиотеки libcares и libresolv в Linux для этой сборки не нужны.

Для системного механизма укажите `LMX_DB_CARES=OFF` при запуске сборки. В macOS это исходный режим. Включить встроенный вариант можно через `LMX_DB_CARES=ON`. Переменную принимает [сценарий сборки](build.sh), для прямого вызова CMake служит `-DLMX_DB_CARES=ON` или `OFF`. SQLite, PostgreSQL и MySQL этим переключателем не управляются.

Основная [лицензия c-ares](../../../../third_party/lmx_c99_compact/vendor/cares/LICENSE.md) — MIT. Дополнительные условия ISC из `inet_ntop.c` и `inet_net_pton.c` и BSD-3-Clause из `ares_sortaddrinfo.c` включены в [уведомления комплекта](../../../../docs/com.mtk.map/http/network/kit/licenses.sh). При включении c-ares в macOS используется также заголовок Apple `dnsinfo.h` под APSL 2.0.

## Своё приложение

Добавьте db к packages рецепта. После перевода передайте в packages_apply файл строк пакетов и путь к сгенерированному C, как в [check.sh](check.sh). Если Tool вывел включение lmx_clients.h, сборщик добавит нужные архивы в LIBS. Программа, использующая только db.sqlite, обходится без дополнительной сборки. При собственной компоновке добавьте путь к этой папке в заголовочные пути и подставьте вывод sh lmx-dev/libraries/db/clients/build.sh после объектов программы. Для CMake предусмотрена цель lmx_server_clients.

Профиль включает TLS во всех трёх библиотеках. Для MySQL непустой ca требует проверки сертификата и имени узла. Пустая строка задаёт режим без TLS. PostgreSQL принимает параметры libpq, MongoDB — URI драйвера. Для MongoDB проверяйте результат первого чтения, поскольку создание клиента и курсора ещё не требует ответа сервера.

## Почему отдельный клиент MySQL

[Первоначальный профиль APR](https://github.com/michael0xf/LMX/blob/cfe975f230111caafdbb7a5948ccd26f248f9d6c/third_party/lmx_c99_compact/extensions/platform_extra/README.ru.md#L53-L57) откладывал серверные модули DBD. В [настройках APR-util](../../../../third_party/lmx_c99_compact/extensions/platform_extra/CMakeLists.txt) ключ --without-mysql относится к этому модулю. Переключение на --with-mysql требует отдельной реализации клиентского API. Профиль LMX использует [Trilogy](../../../../third_party/lmx_c99_compact/vendor/trilogy/UPSTREAM.md) напрямую и сохраняет независимость от APR и системной установки MySQL.
