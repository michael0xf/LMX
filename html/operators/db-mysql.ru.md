# MySQL · db.mysql

[Клиенты баз данных](db-client.ru.md) · [Базы данных SQL](db-sql.ru.md) · [Код пакета](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L174)

Пусть у магазина есть база MySQL, а у издательства — база PostgreSQL. Для чтения заказов из обеих баз годится один метод. Клиент `db.mysql` устанавливает соединение по протоколу MySQL с помощью библиотеки [Trilogy](#trilogy). Дальше SQL и результат передаются теми же [методами db.client](db-client.ru.md#methods), что и в [PostgreSQL](db-postgresql.ru.md).

<a id="open"></a>
## Соединение с сервером

**[`db.mysql\server\open(host port database user password ca)`](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L189) → `@`**

| Аргумент | Объявление | Назначение |
| --- | --- | --- |
| `host` | `const: host :@char` | Непустое имя сервера MySQL. Для защищённого подключения укажите имя из сертификата сервера. |
| `port` | `port :int` | Номер порта TCP от 1 до 65 535. Обычное значение — 3306. |
| `database` | `const: database :@char` | База по умолчанию для имён таблиц. Пустая строка оставляет выбор базы за программой. |
| `user` | `const: user :@char` | Имя учётной записи MySQL. |
| `password` | `const: password :@char` | Пароль для этой учётной записи. В примере программа получает его при вызове. |
| `ca` | `const: ca :@char` | Путь к файлу доверенных сертификатов. При подключении по TLS проверяются сертификат и имя сервера. Пустая строка явно выбирает соединение без TLS. |

Клиент использует кодировку `utf8mb4`. На установление соединения отводится 10 секунд, на чтение и запись — по 30 секунд.

При результате 0 клиент не создан. При ненулевом результате вызовите `db.client\state\ready(handle)`. Если соединение установить не удалось, прочтите `db.client\message\error(handle)` и закройте клиент.

**[`db.mysql\info\version()`](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L179) → `@char`** возвращает версию клиентской библиотеки. Для этого вызова соединение с сервером не требуется.

<a id="example"></a>
## Сколько книг в заказе

В базе `shop` таблица `orders` имеет поля `id` и `qty`. Номер заказа уникален. Метод читает количество книг в заказе `A17`. Вызов `query` отправляет команду, `next` получает строку, а `text` копирует значение первого столбца в память LMX.

```lm2
BookOrder:
    import: @layout
    import: @db.mysql
    import: @db.client
    server:
        const: host :@char
        const: user :@char
        const: password :@char
        const: ca :@char
        return: @char
        quantity:
            handle :@ db.mysql\server\open(host 3306 "shop" user password ca)
            if: handle = 0
                return: 0
            qty :@char 0
            if: db.client\state\ready(handle) = 1
                sql :@char "SELECT qty FROM orders WHERE id = 'A17'"
                if: db.client\sql\query(handle sql) = 0
                    if: db.client\state\next(handle) = 1
                        if: db.client\column\isNull(handle 0) = 0
                            qty := db.client\value\text(handle 0)
            db.client\release\close(handle)
            return: qty
```

Если заказано две книги, метод вернёт строку `"2"`. К этому времени соединение уже закрыто. Значение 0 здесь объединяет отсутствие заказа, SQL NULL и ошибку. Чтобы различать эти случаи, проверяйте [код каждого вызова](db-client.ru.md#methods) до закрытия соединения.

Если значение содержит нулевой байт, `text` вернёт 0 и у клиента можно будет прочитать ошибку. Для двоичного поля можно получить в запросе `HEX(data)`. После ошибки протокола проверьте `ready` и закройте потерявший готовность клиент.

<a id="trilogy"></a>
## От команды SQL к строкам Trilogy

Trilogy — клиентская библиотека MySQL под [лицензией MIT](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/trilogy/LICENSE). В её [интерфейсе C](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/trilogy/inc/trilogy.h) доступны как пошаговый обмен с сервером, так и вызовы, ожидающие ответа. У каждого уровня свои указатели. Значение `handle` предназначено для методов LMX.

| Действие | Функции Trilogy | Какие данные передаются |
| --- | --- | --- |
| Установить соединение | [`trilogy_init`](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/trilogy/inc/trilogy/client.h#L107), [`trilogy_connect`](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/trilogy/inc/trilogy/blocking.h#L33) | `trilogy_conn_t` хранит состояние соединения. `trilogy_sockopt_t` задаёт адрес, параметры входа и TLS. |
| Выполнить SQL | [`trilogy_query`](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/trilogy/inc/trilogy/blocking.h#L104) | Текст команды и длина в байтах. Для выборки библиотека возвращает число столбцов. |
| Прочитать ответ | [`trilogy_read_full_column`](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/trilogy/inc/trilogy/blocking.h#L126), [`trilogy_read_full_row`](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/trilogy/inc/trilogy/blocking.h#L150) | Сначала описания столбцов `trilogy_column_t`, затем массив значений `trilogy_value_t` для каждой строки. |
| Завершить работу | [`trilogy_close`](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/trilogy/inc/trilogy/blocking.h#L178), [`trilogy_free`](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/trilogy/inc/trilogy/client.h#L599) | Завершение обмена и освобождение памяти соединения. |

Пример содержит постоянный номер заказа. Когда номер вводит покупатель, передавайте его отдельным параметром. В [интерфейсе подготовленных запросов Trilogy](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/trilogy/inc/trilogy/blocking.h#L196) для этого служат `trilogy_stmt_prepare`, `trilogy_stmt_execute` и `trilogy_stmt_close`. Метод `db.client\sql\query` принимает только готовый текст и не подставляет значения вместо `?`.
