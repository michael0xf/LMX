# Клиенты баз данных LMX

[Хранилища данных](db.ru.md) · [Навигатор Commander](../db-navigator.ru.md) · [Все группы операторов](../operators.ru.md) · [Код пакета](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L224)

**Один и тот же цикл читает строки MySQL и PostgreSQL и документы MongoDB.** Соединение открывает клиент выбранной базы. Он же определяет, что считать строкой. В SQL это набор столбцов, а в MongoDB — документ целиком, со всеми вложенными полями и массивами.

| База | Клиент и библиотека | Что передать | Пример |
| --- | --- | --- | --- |
| MySQL | [`db.mysql` и Trilogy](db-mysql.ru.md) | Адрес, порт, базу, имя пользователя, пароль и путь к сертификатам | [Прочитать количество книг](db-mysql.ru.md#example) |
| PostgreSQL | [`db.postgresql` и libpq](db-postgresql.ru.md) | Строку подключения libpq | [Отличить NULL от пустой строки](db-postgresql.ru.md#example) |
| MongoDB | [`db.mongodb`, libmongoc и libbson](db-mongodb.ru.md) | Адрес подключения, затем базу, коллекцию, фильтр и предел выборки | [Найти карточку книги](db-mongodb.ru.md#example) |

Для базы в одном файле есть отдельный пакет [`db.sqlite`](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L9). Его подготовленный запрос и соединение SQLite имеют собственные методы. Передавать их в `db.client` нельзя.

В Linux и macOS команда `lmx_commander --db-clients` выводит версии трёх встроенных клиентов и проверяет их работу без обращения к серверам.

<a id="methods"></a>
## Методы db.client

Запишите `import: @db.client` рядом с импортом пакета выбранной базы. Параметр `handle` имеет тип `@`. Это непрозрачный указатель, полученный от `server\open`. Он принадлежит открывшему его потоку. Параметр `column` имеет тип `int`. Нумерация столбцов начинается с нуля.

| Вызов | Результат | Назначение |
| --- | --- | --- |
| [`db.client\state\ready(handle)`](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L230) | `int` | 1 для готового клиента, 0 в остальных случаях. Для MongoDB связь с сервером устанавливается по мере необходимости. |
| [`db.client\sql\query(handle sql)`](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L240) | `int` | Выполнить готовую команду SQL в MySQL или PostgreSQL. Текст команды передаётся в `const: sql :@char`. 0 при успехе, −1 при ошибке. Для MongoDB служит [`find`](db-mongodb.ru.md#find). |
| [`db.client\state\next(handle)`](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L232) | `int` | 1 — получена очередная строка, 0 — результат исчерпан, −1 — ошибка чтения. |
| [`db.client\state\columns(handle)`](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L234) | `int` | Число столбцов результата, 0 для команды без выборки, −1 для неготового клиента. Для документа MongoDB это 1. |
| [`db.client\value\name(handle column)`](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L260) | `@char` | Имя столбца или 0 при ошибке. В SQL можно назначить его через `AS`. В MongoDB единственный столбец называется `document`. |
| [`db.client\column\isNull(handle column)`](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L246) | `int` | Для текущей строки возвращает 1 при SQL NULL, 0 при наличии значения, −1 при ошибке. |
| [`db.client\value\text(handle column)`](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L262) | `@char` | Текст значения в текущей строке, 0 при SQL NULL или ошибке. У документа MongoDB сохраняются типы BSON в записи Extended JSON. |
| [`db.client\message\error(handle)`](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L267) | `@char` | Описание последней ошибки. Получите его до следующей операции с клиентом. |
| [`db.client\release\close(handle)`](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L271) | — | Освободить результат и закрыть клиент. После закрытия указатель недействителен. |

<a id="lifetime"></a>
## От открытия до закрытия

Если `open` вернул 0, проверьте входные параметры и наличие памяти. При любом другом результате проверьте `ready`. Даже отказ сервера может оставить клиент, у которого можно прочитать причину отказа. Закройте его и в этом случае.

На одном соединении одновременно читается один результат. Если открыть вторую выборку до завершения первой, операция вернёт −1. После успешного `query` или `find` вызывайте `next` до нуля. За каждой единицей можно читать столбцы полученной строки. Код −1 означает ошибку, даже если часть строк уже получена. При досрочном выходе закройте клиент. Для независимого чтения двух выборок откройте два клиента.

Методы `name`, `text` и `error` копируют строки в арену текущего потока — область памяти, где LMX хранит данные этого потока. Копия остаётся доступной после перехода к следующей строке и закрытия клиента, пока жива арена. Проверяйте указатель перед обращением к тексту. Пустую строку от SQL NULL отличает `isNull`. Для произвольных двоичных данных нужен интерфейс, передающий также длину.

<a id="example"></a>
## Сколько строк вернул запрос

Метод принимает уже открытый клиент после успешного `query` или `find`. Если сервер не вернул ни одной строки, результат равен 0. При ошибке чтения метод возвращает −1. Закрытие остаётся за вызывающей программой.

```lm2
Rows:
    import: @layout
    import: @db.client
    input:
        handle :@
        return: int
        count:
            total :int 0
            status :int db.client\state\next(handle)
            while: status = 1
                total += 1
                status := db.client\state\next(handle)
            if: status != 0
                return: -1
            return: total
```

Метод считает полученные строки. Например, команда `SELECT COUNT(*) FROM orders` возвращает одну строку с числом заказов. Чтобы узнать само число, прочтите её первый столбец методом `text(handle 0)`.

## Значения в запросе

В `query` передаётся непустой текст одной команды SQL. Значения из формы или запроса HTTP следует передавать отдельно через параметры подготовленного запроса. См. [`PQexecParams` для PostgreSQL](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_7cca44c86807a073), [подготовленные запросы Trilogy](db-mysql.ru.md#trilogy) и [параметры SQLite](../reading/sql.ru.md#reading-example-sql-prepare). Для MongoDB составьте фильтр как документ с полями нужных типов.

[Проверка трёх клиентов без сервера](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/clients/check.lm2) · [Реализация на C](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/clients/clients.c)
