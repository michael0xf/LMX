# PostgreSQL · db.postgresql

[Клиенты баз данных](db-client.ru.md) · [Базы данных SQL](db-sql.ru.md) · [Код пакета](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L191)

Можно ли отличить отсутствующую цену книги от пустого примечания? В результате SQL у первой ячейки стоит признак NULL, во второй хранится строка длиной ноль. Клиент `db.postgresql` использует библиотеку libpq, а [`db.client`](db-client.ru.md#methods) позволяет проверить этот признак до преобразования значения в текст.

<a id="open"></a>
## Соединение с сервером

**[`db.postgresql\server\open(conninfo)`](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L201) → `@`**

Единственный аргумент `const: conninfo :@char` — непустая строка. Она содержит [параметры соединения libpq](db-sql--connection.ru.md). Например, `host=db.example.org port=5432 dbname=shop user=reader connect_timeout=5`. Вместо списка параметров можно передать адрес вида `postgresql://reader@db.example.org:5432/shop`.

| Параметр | Значение |
| --- | --- |
| `host`, `port` | Имя сервера и порт PostgreSQL. |
| `dbname`, `user` | База данных и роль, от имени которой выполняются команды. |
| `connect_timeout` | Время ожидания подключения в секундах. |
| `sslmode`, `sslrootcert` | Для соединения по TLS с проверкой сертификата и имени сервера укажите `sslmode=verify-full`. Путь к файлу доверенных корневых сертификатов задаёт `sslrootcert`. |

После `open` проверьте, что указатель отличен от 0. Затем проверьте `db.client\state\ready(handle)`. При отказе получите сообщение `db.client\message\error(handle)` перед закрытием клиента.

**[`db.postgresql\info\version()`](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L196) → `@char`** возвращает версию libpq. Для чтения версии клиентской библиотеки соединение не требуется.

<a id="example"></a>
## NULL и пустая строка

Для проверки достаточно подключения к любой доступной базе PostgreSQL. Запрос сам составляет строку из двух столбцов.

```lm2
MissingValue:
    import: @layout
    import: @db.postgresql
    import: @db.client
    server:
        const: conninfo :@char
        return: int
        check:
            handle :@ db.postgresql\server\open(conninfo)
            if: handle = 0
                return: -1
            result :int -1
            if: db.client\state\ready(handle) = 1
                sql :@char "SELECT NULL AS missing, '' AS empty_text"
                if: db.client\sql\query(handle sql) = 0
                    if: db.client\state\next(handle) = 1
                        left :int db.client\column\isNull(handle 0)
                        right :int db.client\column\isNull(handle 1)
                        if: left = 1 && right = 0
                            result := 1
            db.client\release\close(handle)
            return: result
```

Метод возвращает 1, если оба признака совпали с ожидаемыми, и −1 в остальных случаях. Пока выбрана эта строка, можно прочитать имена и значения столбцов.

| Вызов для полученной строки | Результат |
| --- | --- |
| `db.client\state\columns(handle)` | 2 |
| `db.client\value\name(handle 0)` | `"missing"` |
| `db.client\column\isNull(handle 0)` | 1 |
| `db.client\value\name(handle 1)` | `"empty_text"` |
| `db.client\column\isNull(handle 1)` | 0 |
| `db.client\value\text(handle 1)` | `""` |

Метод `query` передаёт libpq одну команду без параметров. Весь результат хранится в памяти клиента, а `next` выбирает очередную строку. Для больших выборок ограничьте результат в SQL. Потоковый режим `COPY` требует отдельного интерфейса libpq.

<a id="libpq"></a>
## Методы libpq

Для одинакового обхода строк MySQL и PostgreSQL достаточно [общего интерфейса](db-client.ru.md#lifetime). Если приложению нужны параметры SQL, двоичные поля или доступ к строке по её номеру, у libpq есть собственный [набор методов](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md). Указатель `PGconn` принадлежит этому интерфейсу. Подставлять вместо него `handle` из `db.client` нельзя.

| Задача | Функции и объекты libpq |
| --- | --- |
| Проверить соединение | [`PQconnectdb`](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_2ddfc3605fd1818d) создаёт соединение `PGconn` по строке параметров. [`PQstatus`](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_9b2050117e282cc1) сообщает состояние, [`PQerrorMessage`](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_54127c46fd5b2190) — причину ошибки. |
| Передать параметры отдельно | [`PQexecParams`](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_7cca44c86807a073) принимает команду с позициями `$1`, `$2` и массивы значений, их типов, размеров и форматов. В [`PQexec`](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_d8646e2ff435cf8c) передаётся готовый текст. |
| Прочитать результат | [`PQresultStatus`](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_7caee68362a66b3e) проверяет состояние `PGresult`. [`PQgetisnull`](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_90da7a1ea658bc17), [`PQgetlength`](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_7901027b43865f89) и [`PQgetvalue`](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_71f5881f91148b30) принимают номер строки и столбца, начиная с 0. |
| Освободить ресурсы | [`PQclear`](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_90fbffab2fd99ea4) освобождает результат, [`PQfinish`](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_135fd64ce24116bc) закрывает соединение. |

[Разобрать параметры без подключения к серверу](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#scenario-more_data_libpq_conninfo) · [Строки и столбцы](db-sql--results.ru.md) · [Транзакции](db-sql--transactions.ru.md)
