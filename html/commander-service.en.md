# Commander keyboard reference

[Assignment for the agent](commander.en.md#service) · [MCP connection](agents.en.md#mcp)

The articles come from [keys.lmx](../docs/com.mtk.map/lmx_commander/examples/keys.lmx). On startup, the program selects the second row of the list, prints the article on **F5**, then prints the HTTP port number and the address for the agent. Commander’s list module selects the row. This example displays the result in the terminal in place of the second panel.

## Selecting an article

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

In the [list module](../docs/com.mtk.map/lmx_commander/list.lm2), `MixaList\move\apply(view 10)` selects the first row. The call `MixaList\move\apply(view 2)` moves down one row. Visible row numbers start at one, so the second row has `view\focus = 1`.

The [program](../docs/com.mtk.map/lmx_commander/examples/demo.lm2) passes this index to `MixaData\lookup\get` to obtain the second occurrence of `item`. For `GET /help/copy`, the [lookup method](../docs/com.mtk.map/lmx_commander/examples/article.lm2) compares each key with `copy`. If you reverse the two rows, the same URL still returns the article on copying.

Both operations call `HelpArticle\row\read`. The method finds `payload` and reads its `text` field through the [document reader](../docs/com.mtk.map/lmx_commander/document.lm2).

## The HTTP handler

The [service.lm2 module](../docs/com.mtk.map/lmx_commander/examples/service.lm2) uses the [http package](../docs/com.mtk.map/http/app/http.lm2). The method `http.route\getUnder` strips the `/help/` prefix. The rest of the path identifies the article. The filename stays fixed.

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

For each article request, `HelpDemo\source\use` reads `keys.lmx` again, builds the graph and calls `HelpSite\article\send`. The graph stores the string together with its length. The method `http.bytes\send` takes the address and the exact number of bytes. The Russian text for F5 occupies 74 bytes in UTF-8. Once the connection has buffered the reply, the program releases the graph.

<a id="run"></a>
## Building and testing

On Linux, [build the Tool](https://github.com/michael0xf/LMX/blob/main/docs/com.mtk.map/validation/native/README.md#получение-tool-из-seed) from the repository root. Keep the variable `D` set. Run `CC=gcc sh docs/com.mtk.map/validation/temporary/commander_help.sh "$D/tool" "$D/help"`. The second directory must be new. The [script](https://github.com/michael0xf/LMX/blob/main/docs/com.mtk.map/validation/temporary/commander_help.sh) builds the [entry point](https://github.com/michael0xf/LMX/blob/main/docs/runtime_server/native/program.lm2) with the Commander and HTTP modules and runs the checks on a copy of the document.

To run the application yourself, use `cd "$D/help"` and run `./product/lmx`. The build directory contains the articles, interface description and both SQLite databases. The second output line gives the port number. With the default settings, substitute it for PORT in `http://127.0.0.1:PORT/help/copy` and open the URL in a browser. To stop this example, run `curl -X POST http://127.0.0.1:PORT/finish` in a second terminal.

The third line is the complete URL for the [agent client](agents.en.md#chat). The call to `http.endpoint\listen` opens the port and associates it with the list view. Thus `select` moves the cursor in the list the user sees.

The [handler](https://github.com/michael0xf/LMX/blob/main/docs/runtime_server/native/server.lm2) serves the description and accepts LMX messages at `/mcp`. The [`mcp` package](operators/basic.en.md#mcp-api) parses each message. The L3 program checks whether the operation may proceed and whether an answer already exists for this request ID. The `HelpSite\handle` method shown above serves articles and exports.

The [startup settings](https://github.com/michael0xf/LMX/blob/main/docs/runtime_server/native/README.md) let you specify the network address, port and command that launches an MCP provider. The application connects to the provider itself. The agent keeps using the same URL.

For the next assignment, ask the agent to append an item with key `move`, caption `F6` and text «F6 — Перемещение.». Save `keys.lmx` in the build directory and open `/help/move`. The service reads the new article without a restart. Check the original path `/help/copy` and an unknown key `/help/missing` as well. The latter returns 404.

[The LMX language](language.en.md) · [Building a microservice](microservice.en.md) · [All project documents](index.en.md#project-documents)
