# MongoDB · db.mongodb

[Клиенты баз данных](db-client.ru.md) · [Документные базы данных](db-document.ru.md) · [Код пакета](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L203)

У книги может быть один автор или целый список авторов, у многотомника — ещё и оглавление каждого тома. Как прочитать такую карточку в одной строке? Клиент `db.mongodb` возвращает весь документ в столбце `document`. Вложенные поля и массивы остаются на своих местах.

Библиотека **libmongoc** связывается с MongoDB. Библиотека **libbson** работает с BSON — двоичным представлением документов MongoDB. При передаче в LMX документ записывается в каноническом формате **Extended JSON**. Он сохраняет различия между типами, для которых в обычном JSON есть одно общее обозначение.

<a id="open"></a>
## Открытие клиента

**[`db.mongodb\server\open(uri)`](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L213) → `@`** принимает непустую строку `const: uri :@char` с адресом и [параметрами подключения](db-document--connection.ru.md). Пример адреса для локального сервера — `mongodb://localhost:27017/`. Параметр `authSource` выбирает базу учётных записей. Базу с нужной коллекцией указывают при поиске.

Для подключения по TLS добавьте к адресу параметр `tls=true`. Путь к файлу доверенных сертификатов задаёт `tlsCAFile`. Например, `mongodb://db.example.org:27017/?tls=true&tlsCAFile=/etc/shop/ca.pem`.

Проверьте, что `open` вернул ненулевой указатель. Успешная проверка `db.client\state\ready(handle)` означает, что клиент создан. Драйвер устанавливает соединение по мере необходимости. При недоступном сервере ошибка может обнаружиться при первом чтении.

**[`db.mongodb\info\version()`](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L208) → `@char`** возвращает версию libmongoc без обращения к серверу.

<a id="find"></a>
## Поиск в коллекции

**[`db.mongodb\documents\find(handle database collection filter limit)`](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L222) → `int`**

| Аргумент | Объявление | Назначение |
| --- | --- | --- |
| `handle` | `handle :@` | Клиент, созданный методом `db.mongodb\server\open`. |
| `database` | `const: database :@char` | Непустое имя базы, например `shop`. |
| `collection` | `const: collection :@char` | Непустое имя коллекции, например `books`. |
| `filter` | `const: filter :@char` | Документ с условием поиска в формате Extended JSON. Условие `{"sku":"B42"}` отбирает книги по коду, `{}` подходит ко всем документам. |
| `limit` | `limit :int` | Максимальное число документов от 1 до 10 000 включительно. |

Результат 0 означает, что создан курсор для последовательного чтения. При ошибке `find` возвращает −1. При обходе можно сосчитать возвращённые документы в пределах `limit`. Порядок сортировки этот метод не задаёт.

<a id="example"></a>
## Карточка книги

Метод находит одну карточку по коду `B42`. В строке LMX кавычки внутри фильтра записаны как `\"`.

```lm2
Books:
    import: @layout
    import: @db.mongodb
    import: @db.client
    server:
        const: uri :@char
        return: @char
        first:
            handle :@ db.mongodb\server\open(uri)
            if: handle = 0
                return: 0
            item :@char 0
            if: db.client\state\ready(handle) = 1
                filter :@char "{\"sku\":\"B42\"}"
                if: db.mongodb\documents\find(handle "shop" "books" filter 1) = 0
                    if: db.client\state\next(handle) = 1
                        item := db.client\value\text(handle 0)
            db.client\release\close(handle)
            return: item
```

В случае успеха возвращается копия документа. Например, поле `pages` типа BSON Int32 со значением 320 запишется как `"pages":{"$numberInt":"320"}`. Значение `null` внутри карточки остаётся значением поля. Для самого полученного документа `db.client\column\isNull(handle 0)` возвращает 0.

В примере и отсутствие книги, и ошибка дают нулевой указатель. Чтобы различить их, сохраните ответ `db.client\state\next(handle)`. При 0 документов больше нет. При −1 прочитайте `db.client\message\error(handle)` до закрытия. При ответе 1 можно получить документ и продолжить [обход выборки](db-client.ru.md#example).

<a id="native"></a>
## Работа с BSON и курсором

| Задача | Функции libmongoc и libbson |
| --- | --- |
| Подготовить клиент | [`mongoc_uri_new_with_error`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e33c45ffe6c1d02d) разбирает адрес. [`mongoc_client_new_from_uri_with_error`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_81855399b14df7b7) создаёт клиент по разобранному адресу. |
| Выбрать коллекцию | [`mongoc_client_get_collection`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b475af40113d07e6) принимает имена базы и коллекции. [`bson_new_from_json`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c49ec1d0553b01ab) преобразует фильтр в документ `bson_t`. |
| Выполнить поиск | [`mongoc_collection_find_with_opts`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bdd1c714b8d57024) принимает отдельно фильтр и параметры, в том числе ограничение числа документов. |
| Прочитать результат | [`mongoc_cursor_next`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a57a185d111ebbbc) получает очередной документ, [`mongoc_cursor_error`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_509a5949dbd3451c) отличает ошибку от конца выборки, [`bson_as_canonical_extended_json`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_25d289b90608df01) сохраняет типы полей при записи. |

Клиент LMX освобождает курсор и его данные при закрытии. Для записи, сортировки, работы с индексами и отдельными полями см. [методы коллекций](db-document--collections.ru.md), [операции с BSON](document-bson.ru.md) и [полный справочник MongoDB C Driver](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md).
