# RUNTIME-SERVER-PORTS-20261228 (finder, для fifth: сверка с отладчиком)

Только факты: порты из `docs/runtime_server/src/ports.lmx`, строки API.md, строки `src/core.lmx`. Текст дословный.

## 1. Порты `LmxServerRuntimePort` (src/ports.lmx:40–49)

- `prepareText :@LmxServerPrepareTextAPI` (строка 41; подпись :14)
- `prepareGraph :@LmxServerPrepareGraphAPI` (42; подпись :16)
- `execute :@LmxServerExecuteAPI` (43; подпись :18)
- `present :@LmxServerPresentAPI` (44; подпись :20)
- `inspect :@LmxServerInspectAPI` (45; подпись :22)
- `insert :@LmxServerInsertAPI` (46; подпись :24)
- `copyTo :@LmxServerCopyToAPI` (47; подпись :26)
- `step :@LmxServerStepAPI` (48; подпись :28)
- `admitHandler :@LmxServerAdmitHandlerAPI` (49; подпись :30)

Прочие порты: `LmxServerModelPort` (53–54, `complete` строка 54, подпись :51); `LmxServerTransportPort` (60–62, `readDocument` :61, подпись :56; `writeDocument` :62, подпись :58); `LmxServerMcpPort` (73–75, `decodeCommand` :74, подпись :69; `encodeReceipt` :75, подпись :71); `LmxServerHandlerAPI` (:77); `LmxServerEventSinkAPI` (:79).

## 2. Полные подписи, дословно

- src/ports.lmx:22 — `LmxServerInspectAPI :: (@: scope target projection; return: @LmxServerReceipt; throws: copy(@LmxServerPortThrows))`
- src/ports.lmx:28 — `LmxServerStepAPI :: (@: scope execution; action :[]char; return: @LmxServerReceipt; throws: copy(@LmxServerPortThrows))`

Остальные подписи API (строки 14–71) имеют общий хвост `throws: copy(@LmxServerPortThrows)`; входы и return — по строкам, указанным выше.

## 3. Комментарии к портам (src/ports.lmx:32–39), дословно

> prepareText uses sys.fromLmx, producing the ordinary clean graph suitable for
> compilation, then the common command preparation and admission mechanism.
> present and inspect use sys.toLmx, the kernel codec for ANY ordinary Structure
> and ANY L3Thread. There is no server-specific AST, parser or serializer.
> admitHandler uses common input/result AND concrete Consumer admission, verifies
> actual finite throws are a subset of PortThrows, and checks owner/lifetime.
> It returns the SAME selected candidate CODE reference. No call-body execution,
> copy, reparenting, native invalidation or automatic recompilation is permitted.

## 4. Строки API.md (таблица), дословно

- API.md:14 — `| \`sys.fromLmx(text)\` и \`inspect(scope, target, projection)\` | Полный документ построен общим P0 и построителем. Просмотр читает разрешённые места. | Корень графа, полная выдача \`sys.toLmx(S)\` либо обозначенная проекция с границами и продолжением. При ошибке разбора возвращаются координаты. |`
- API.md:17 — `| \`step(scope, execution, action)\` | Продвигает один указанный интерпретируемый ход до поддерживаемой границы. Активный машинный участок сообщает доступную границу наблюдения. | Место следующей остановки, результат, выход или причина недоступности. У других Thread сохраняется их обычное расписание. |`
- API.md:18 — `| Поиск по L3Thread | До компиляции владелец предоставляет корень и фиксирует основу обхода. Выбранная публикация и текущий живой объект доступны разными запросами. | Страница с token, evidence и полнотой либо актуальное наблюдение через \`inspect\`. [Снимок](CATALOGUE.md#thread-capture) |`

В MCP.md и TEXT_API.md слов step, pause, breakpoint, inspect, observe, resume, continue не найдено (grep).

## 5. Строки src/core.lmx

- :78 — `# step acts on the supplied execution, not on an implicit global debugger.`
- :79 — `LmxServerInspect:`
- :83–85 — `inspect:` / `throws: copy(@(runtime\inspect\throws))` / `return: runtime\inspect(scope := scope, target := target, projection := projection)`
- :103 — `LmxServerStep:`
