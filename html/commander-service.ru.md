# Справочник по клавишам Commander

[Поручение агенту](commander.ru.md#service) · [Подключение по MCP](agents.ru.md#mcp)

Статьи хранятся в документе [keys.lmx](../docs/com.mtk.map/lmx_commander/examples/keys.lmx). При запуске программа выбирает вторую строку списка и печатает статью о клавише **F5**, затем номер порта HTTP-сервера и адрес для связи с агентом. Выбор строки выполняет модуль Commander. В этом примере вместо вывода второй панели результат печатается в терминале.

## Выбор статьи

```lmx
document:
    title: "LMX Commander"
    item:
        key: "view"
        caption: "F3"
        payload:
            text: "F3 — Просмотр файла в другой панели."
    item:
        key: "copy"
        caption: "F5"
        payload:
            text: "F5 — Копирование в каталог другой панели."
```

В [модуле списка](../docs/com.mtk.map/lmx_commander/list.lm2) вызов `MixaList\move\apply(view 10)` устанавливает курсор на первую строку. Вызов `MixaList\move\apply(view 2)` сдвигает его вниз. На экране строки пронумерованы с единицы, поэтому второй строке соответствует `view\focus = 1`.

[Программа](../docs/com.mtk.map/lmx_commander/examples/demo.lm2) передаёт этот индекс в `MixaData\lookup\get` и получает второе вхождение `item`. При запросе `GET /help/copy` [метод поиска](../docs/com.mtk.map/lmx_commander/examples/article.lm2) сравнивает ключи строк со словом `copy`. Если поменять строки местами, тот же адрес по-прежнему ведёт к статье о копировании.

Оба пути сходятся в `HelpArticle\row\read`. Метод находит `payload`, а затем читает строку `text` средствами [просмотрщика документов](../docs/com.mtk.map/lmx_commander/document.lm2).

## Обработчик HTTP

[Модуль service.lm2](../docs/com.mtk.map/lmx_commander/examples/service.lm2) пользуется [пакетом http](../docs/com.mtk.map/http/app/http.lm2). Метод `http.route\getUnder` отделяет префикс `/help/`. Остаток адреса служит ключом статьи. Имя файла всегда одно и то же.

```lm2
HelpSite:
    import: @layout
    import: http.*
    raw :@
    return: int
    handle:
        req :@Request http.request\read(raw)
        if: http.route\post(req "/finish")
            http.control\drain(req)
            return: http.reply\text(req 200 "finished")
        key :@char http.route\getUnder(req "/help/")
        if: key != 0
            return: HelpDemo\source\use(0 req key 0)
        return: HelpMcp\request\serve(req)
    ---
    article:
        req :@Request
        arena :@KernelArena
        page :@KernelLmx
        key :@char
        return: int
        send:
            text :@KernelLmx HelpArticle\page\find(arena page key)
            if: text = 0
                return: http.reply\text(req 404 "Unknown article")
            bytes :@char (cast: (@char) text\storage)
            return: http.bytes\send(req 200 "text/plain; charset=utf-8" bytes length(text))
```

При каждом таком запросе `HelpDemo\source\use` заново читает `keys.lmx`, строит граф и вызывает `HelpSite\article\send`. Строка хранится в графе вместе со своей длиной. Метод `http.bytes\send` получает адрес и точное число байтов. В тексте о клавише F5 их 74 с учётом кодировки UTF-8. После передачи в буфер соединения программа освобождает граф.

<a id="run"></a>
## Сборка и проверка

В Linux из корня проекта [соберите Tool](https://github.com/michael0xf/LMX/blob/main/docs/com.mtk.map/validation/native/README.md#получение-tool-из-seed). Сохраните значение переменной `D`. Выполните `CC=gcc sh docs/com.mtk.map/validation/temporary/commander_help.sh "$D/tool" "$D/help"`. Второй каталог должен быть новым. [Сценарий](https://github.com/michael0xf/LMX/blob/main/docs/com.mtk.map/validation/temporary/commander_help.sh) собирает [точку входа](https://github.com/michael0xf/LMX/blob/main/docs/runtime_server/native/program.lm2) с модулями Commander и HTTP и запускает проверку на копии документа.

Для самостоятельного запуска перейдите в каталог сборки командой `cd "$D/help"` и выполните `./product/lmx`. Здесь находятся справочник, описание интерфейса и две базы SQLite. Во второй строке вывода указан порт. При запуске без дополнительных настроек откройте в браузере `http://127.0.0.1:ПОРТ/help/copy`, подставив это число. В другом терминале запрос `curl -X POST http://127.0.0.1:ПОРТ/finish` завершает пример.

В третьей строке программа печатает полный адрес для [клиента агента](agents.ru.md#chat). Вызов `http.endpoint\listen` открывает порт и связывает его с представлением списка. Поэтому `select` передвигает курсор в том же списке, который видит пользователь.

[Обработчик](https://github.com/michael0xf/LMX/blob/main/docs/runtime_server/native/server.lm2) принимает на `/mcp` запрос описания и сообщения LMX. [Пакет `mcp`](operators/basic.ru.md#mcp-api) разбирает каждое сообщение. Программа на L3 проверяет, можно ли выполнить запрос и есть ли уже ответ с таким идентификатором. Запросы статей и выгрузок обслуживает показанный выше метод `HelpSite\handle`.

В [параметрах запуска](https://github.com/michael0xf/LMX/blob/main/docs/runtime_server/native/README.md) можно указать сетевой адрес, порт и команду запуска поставщика MCP. Приложение само открывает соединение с поставщиком. Адрес для агента остаётся прежним.

Для следующего задания попросите агента добавить в конец списка пункт с ключом `move`, подписью `F6` и текстом «F6 — Перемещение.». Сохраните `keys.lmx` в каталоге сборки и откройте `/help/move`. Программу перезапускать не требуется. Проверьте также старый адрес `/help/copy` и неизвестный ключ `/help/missing`. В последнем случае сервер вернёт 404.

[Язык LMX](language.ru.md) · [Создание микросервиса](microservice.ru.md) · [Все документы проекта](index.ru.md#project-documents)
