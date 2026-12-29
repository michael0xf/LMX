# COMMANDER-CASTS-20261228 (finder; срочно для выпуска 231)

Где: docs/com.mtk.map (все .lm2, .lmx, .c, .h, .md, .sh). Что: каждый `cast:`, чей TYPE — не одно простое системное имя (`int`, `size_t`, `char`, `byte`, `double` и т.п.).
Как считал: TYPE — текст внутри скобок после `cast:`; простыми считались имена из списка системных типов (int, uint, long, ulong, longlong, ulonglong, short, ushort, char, uchar, byte, size_t, double, float, ldouble, void, bool, uintptr_t, intptr_t, ptrdiff_t, ssize_t, int8_t … uint64_t, time_t, off_t). Всё остальное попало в список.

Всего не-простых cast: **1032**. По виду TYPE: pointer=1027, other=4, qualified=1.
- pointer — TYPE начинается с `@` (указатель, в т.ч. голый `@` = указатель без типа);
- qualified — TYPE содержит `\` (путь группы);
- other — прочее (4 строки, см. таблицу).

| файл | строка | вид | TYPE | текст строки |
|---|---|---|---|---|
| docs/com.mtk.map/http/app/http.lm2 | 71 | pointer | `@c.llhttp_settings_t` | `cfg :@c.llhttp_settings_t (cast: (@c.llhttp_settings_t) c.calloc(1U sizeof(c.llhttp_settings_t)))` |
| docs/com.mtk.map/http/app/http.lm2 | 89 | pointer | `@` | `req\listener := (cast: (@) stream)` |
| docs/com.mtk.map/http/app/http.lm2 | 90 | pointer | `@` | `req\settings := (cast: (@) cfg)` |
| docs/com.mtk.map/http/app/http.lm2 | 91 | pointer | `@` | `req\handler := (cast: (@) serve)` |
| docs/com.mtk.map/http/app/http.lm2 | 125 | pointer | `@c.dyad_Stream` | `c.dyad_close((cast: (@c.dyad_Stream) req\listener))` |
| docs/com.mtk.map/http/app/http.lm2 | 147 | pointer | `@Request` | `return: (cast: (@Request) raw)` |
| docs/com.mtk.map/http/app/http.lm2 | 361 | pointer | `@char` | `saved :@char (cast: (@char) c.malloc(size + 1U))` |
| docs/com.mtk.map/http/app/http.lm2 | 371 | pointer | `@c.dyad_Stream` | `stream :@c.dyad_Stream (cast: (@c.dyad_Stream) req\stream)` |
| docs/com.mtk.map/http/app/http.lm2 | 498 | pointer | `@Request` | `req :@Request (cast: (@Request) e\udata)` |
| docs/com.mtk.map/http/app/http.lm2 | 504 | pointer | `@c.llhttp_t` | `parser :@c.llhttp_t (cast: (@c.llhttp_t) c.malloc(sizeof(c.llhttp_t) + sizeof(int) + (cast: (size_t) limit) + 1U))` |
| docs/com.mtk.map/http/app/http.lm2 | 508 | pointer | `@c.llhttp_settings_t` | `c.llhttp_init(parser c.HTTP_REQUEST (cast: (@c.llhttp_settings_t) req\settings))` |
| docs/com.mtk.map/http/app/http.lm2 | 509 | pointer | `@int` | `bound :@int (cast: (@int) (parser + 1U))` |
| docs/com.mtk.map/http/app/http.lm2 | 511 | pointer | `@` | `parser\data := (cast: (@) req)` |
| docs/com.mtk.map/http/app/http.lm2 | 518 | pointer | `@c.llhttp_t` | `parser :@c.llhttp_t (cast: (@c.llhttp_t) e\udata)` |
| docs/com.mtk.map/http/app/http.lm2 | 519 | pointer | `@Request` | `req :@Request (cast: (@Request) parser\data)` |
| docs/com.mtk.map/http/app/http.lm2 | 521 | pointer | `@int` | `bound :@int (cast: (@int) (parser + 1U))` |
| docs/com.mtk.map/http/app/http.lm2 | 525 | pointer | `@char` | `packet :@char (cast: (@char) (bound + 1U))` |
| docs/com.mtk.map/http/app/http.lm2 | 542 | pointer | `@` | `req\stream := (cast: (@) e\stream)` |
| docs/com.mtk.map/http/app/http.lm2 | 547 | pointer | `@` | `handled :int callback((cast: (@) req))` |
| docs/com.mtk.map/http/app/check/actors.lm2 | 13 | pointer | `@char` | `return: http.reply\text(req 200 (cast: (@char) req\userData))` |
| docs/com.mtk.map/http/app/check/actors.lm2 | 19 | pointer | `@Request` | `req :@Request (cast: (@Request) model)` |
| docs/com.mtk.map/http/network/channel.lm2 | 66 | pointer | `@Service` | `s :@Service (cast: (@Service) client)` |
| docs/com.mtk.map/http/network/channel.lm2 | 75 | pointer | `@Apply` | `run :@Apply (cast: (@Apply) State\apply)` |
| docs/com.mtk.map/http/network/channel.lm2 | 76 | pointer | `@` | `State\output := run((cast: (@) s) id args State\input)` |
| docs/com.mtk.map/http/network/channel.lm2 | 136 | pointer | `@` | `rc :int door.message\send(request c.strlen(request) (cast: (@) s) @(TreeChannel.message\handle))` |
| docs/com.mtk.map/http/network/channel.lm2 | 154 | pointer | `@c.dyad_Stream` | `State\stream := (cast: (@c.dyad_Stream) req\stream)` |
| docs/com.mtk.map/http/network/channel.lm2 | 165 | pointer | `@Job` | `job :@Job (cast: (@Job) s\job)` |
| docs/com.mtk.map/http/network/channel.lm2 | 191 | pointer | `@` | `State\apply := (cast: (@) callback)` |
| docs/com.mtk.map/http/network/channel.lm2 | 193 | pointer | `@` | `MixLink\State\handler := (cast: (@) @(TreeChannel.inbound\run))` |
| docs/com.mtk.map/http/network/channel.lm2 | 194 | pointer | `@` | `exchange.MixExchange\Channel\handler := (cast: (@) @(TreeChannel.site\handle))` |
| docs/com.mtk.map/http/network/channel.lm2 | 216 | pointer | `@c.LmxTreeRelay` | `hop :@c.LmxTreeRelay (cast: (@c.LmxTreeRelay) c.calloc(1U sizeof(c.LmxTreeRelay)))` |
| docs/com.mtk.map/http/network/channel.lm2 | 219 | pointer | `@` | `hop\link := (cast: (@) link)` |
| docs/com.mtk.map/http/network/channel.lm2 | 269 | pointer | `@Link` | `link :@Link (cast: (@Link) hop\link)` |
| docs/com.mtk.map/http/network/channel.lm2 | 305 | pointer | `@c.LmxTreeRelay` | `hop :@c.LmxTreeRelay (cast: (@c.LmxTreeRelay) e\udata)` |
| docs/com.mtk.map/http/network/channel.lm2 | 309 | pointer | `@c.LmxTreeRelay` | `hop :@c.LmxTreeRelay (cast: (@c.LmxTreeRelay) e\udata)` |
| docs/com.mtk.map/http/network/check_receipt_memory.sh | 16 | pointer | `@byte` | `flags := (cast: (@byte) c.calloc(n 1U))\` |
| docs/com.mtk.map/http/network/journal.lm2 | 63 | pointer | `@byte` | `cipher :@byte (cast: (@byte) c.malloc(size + 16U))` |
| docs/com.mtk.map/http/network/journal.lm2 | 66 | pointer | `@byte` | `context :@byte (cast: (@byte) "wwm:page:1")` |
| docs/com.mtk.map/http/network/journal.lm2 | 68 | pointer | `@byte` | `ok :int MixSodium\field\seal(MixVault\State\key @nonce[0] (cast: (@byte) data) size context 10U cipher (size + 16U))` |
| docs/com.mtk.map/http/network/journal.lm2 | 99 | pointer | `@byte` | `cipher :@byte (cast: (@byte) c.malloc(size + 16U))` |
| docs/com.mtk.map/http/network/journal.lm2 | 102 | pointer | `@char` | `out :@char (cast: (@char) c.malloc(size + 1U))` |
| docs/com.mtk.map/http/network/journal.lm2 | 103 | pointer | `@byte` | `context :@byte (cast: (@byte) "wwm:page:1")` |
| docs/com.mtk.map/http/network/journal.lm2 | 104 | pointer | `@byte` | `ok := ok && MixSodium\field\open(MixVault\State\key @nonce[0] cipher (size + 16U) context 10U (cast: (@byte) out) size)` |
| docs/com.mtk.map/http/network/journal.lm2 | 119 | pointer | `@c.cJSON` | `old :@c.cJSON (cast: (@c.cJSON) history.MixHistory\State\current)` |
| docs/com.mtk.map/http/network/tree.lm2 | 364 | pointer | `@Service` | `result :@c.cJSON TreeShare.request\serve((cast: (@Service) raw) op args)` |
| docs/com.mtk.map/http/network/tree.lm2 | 366 | pointer | `@Service` | `return: wwm.MapDocumentMessage\request\send((cast: (@Service) raw) id args input)` |
| docs/com.mtk.map/http/network/tree.lm2 | 370 | pointer | `@` | `if: TreeChannel.listener\setup((cast: (@) @(TreeOwner.action\run)) 65536U) = 0` |
| docs/com.mtk.map/http/network/business/owner.lm2 | 199 | pointer | `@Service` | `s :@Service (cast: (@Service) raw)` |
| docs/com.mtk.map/http/network/business/owner.lm2 | 212 | pointer | `@Service` | `s :@Service (cast: (@Service) req\userData)` |
| docs/com.mtk.map/http/network/business/owner.lm2 | 233 | pointer | `@Service` | `s :@Service (cast: (@Service) req\userData)` |
| docs/com.mtk.map/http/network/business/owner.lm2 | 250 | pointer | `@` | `rc :int door.message\send(req\body, req\size, (cast: (@) req), @(BusinessOwner\message\handle))` |
| docs/com.mtk.map/http/network/business/owner.lm2 | 261 | pointer | `@` | `if: TreeChannel.listener\setup((cast: (@) @(BusinessOwner.protected\run)) 8192U) = 0 \|\| directory.MixDirectory\setup\start(s) = 0` |
| docs/com.mtk.map/http/network/business/owner.lm2 | 270 | pointer | `@` | `port :int http.endpoint\listen(s\ip, s\port, @(BusinessOwner\site\handle), (cast: (@) s))` |
| docs/com.mtk.map/http/network/checks/damage.lm2 | 113 | pointer | `@c.cJSON` | `receipt\same((cast: (@c.cJSON) State\receipt) patch\write("accepted" "0" 0 3 "ONE" "agent"))` |
| docs/com.mtk.map/http/network/checks/damage.lm2 | 132 | pointer | `@c.cJSON` | `env :@c.cJSON (cast: (@c.cJSON) State\env)` |
| docs/com.mtk.map/http/network/checks/damage.lm2 | 144 | pointer | `@c.cJSON` | `CheckFixture.truncated\refuse(path MixSession\State\exe (cast: (@c.cJSON) State\env) reason)` |
| docs/com.mtk.map/http/network/checks/damage.lm2 | 260 | pointer | `@c.cJSON` | `CheckFixture.capture\start(0 MixSession\State\exe (cast: (@c.cJSON) State\env))` |
| docs/com.mtk.map/http/network/checks/damage.lm2 | 285 | pointer | `@c.cJSON` | `env :@c.cJSON (cast: (@c.cJSON) State\env)` |
| docs/com.mtk.map/http/network/checks/link.lm2 | 94 | pointer | `@c.cJSON` | `c.cJSON_Delete((cast: (@c.cJSON) State\row))` |
| docs/com.mtk.map/http/network/checks/link.lm2 | 275 | pointer | `@c.cJSON` | `fault := c.cJSON_GetStringValue(c.cJSON_GetArrayItem((cast: (@c.cJSON) State\faults) (rev - 1)))` |
| docs/com.mtk.map/http/network/checks/mix.lm2 | 70 | pointer | `@char` | `data :@char (cast: (@char) c.malloc(n + c.strlen(prefix) + c.strlen(tail) + 1U))` |
| docs/com.mtk.map/http/network/checks/mix.lm2 | 180 | pointer | `@char` | `bytes :@char (cast: (@char) c.malloc(size))` |
| docs/com.mtk.map/http/network/checks/mix.lm2 | 183 | pointer | `@c.cJSON` | `ok := c.truncate(path n - 1) = 0 && check.refusal\silent(3 MixSession\State\exe (cast: (@c.cJSON) MixSession\State\owner) 6) && check.file\same(path bytes size - 1U)` |
| docs/com.mtk.map/http/network/checks/mix.lm2 | 211 | pointer | `@char` | `bytes :@char (cast: (@char) c.malloc(size))` |
| docs/com.mtk.map/http/network/checks/mix.lm2 | 300 | pointer | `@c.cJSON` | `if: c.cJSON_ReplaceItemInObjectCaseSensitive((cast: (@c.cJSON) MixSession\State\owner) "LMX_TREE_COMPACT" c.cJSON_CreateString(interval)) = 0` |
| docs/com.mtk.map/http/network/checks/mix.lm2 | 305 | pointer | `@c.cJSON` | `if: c.cJSON_IsTrue(MixSession.field\get(info "alternate")) && MixSession.string\get((cast: (@c.cJSON) MixSession\State\owner) "LMX_TREE_COMPACT") != 0` |
| docs/com.mtk.map/http/network/checks/mix.lm2 | 706 | pointer | `@c.cJSON` | `c.cJSON_Delete((cast: (@c.cJSON) MixSession\State\owner))` |
| docs/com.mtk.map/http/network/checks/mix_session.lm2 | 56 | pointer | `@c.cJSON` | `if: check.program\restart(0 State\exe (cast: (@c.cJSON) State\owner)) = 0` |
| docs/com.mtk.map/http/network/checks/mix_session.lm2 | 97 | pointer | `@c.cJSON` | `return: c.cJSON_AddStringToObject((cast: (@c.cJSON) State\owner) "LMX_WWM_LINKS" @address[0]) != 0` |
| docs/com.mtk.map/http/network/checks/mix_session.lm2 | 231 | pointer | `@char` | `body :@char (cast: (@char) c.malloc(size))` |
| docs/com.mtk.map/http/network/checks/model.lm2 | 38 | pointer | `@c.cJSON` | `raw :@char c.cJSON_PrintUnformatted((cast: (@c.cJSON) State\reply))` |
| docs/com.mtk.map/http/network/checks/model.lm2 | 97 | pointer | `@c.cJSON` | `msg :@c.cJSON (cast: (@c.cJSON) State\msg)` |
| docs/com.mtk.map/http/network/checks/model.lm2 | 98 | pointer | `@c.cJSON` | `c.cJSON_Delete((cast: (@c.cJSON) State\reply))` |
| docs/com.mtk.map/http/network/checks/relay.lm2 | 225 | pointer | `@char` | `request :@char (cast: (@char) c.malloc(4194305U))` |
| docs/com.mtk.map/http/network/checks/relay.lm2 | 226 | pointer | `@char` | `response :@char (cast: (@char) c.malloc(4194305U))` |
| docs/com.mtk.map/http/network/checks/relay.lm2 | 227 | pointer | `@char` | `replay :@char (cast: (@char) c.malloc(4194305U))` |
| docs/com.mtk.map/http/network/checks/relay.lm2 | 257 | pointer | `@` | `saved :@ (cast: (@) c.signal(c.SIGPIPE c.SIG_IGN))` |
| docs/com.mtk.map/http/network/checks/network/network.lm2 | 37 | pointer | `@c.cJSON` | `want := (cast: (@c.cJSON) Owners\State\layout)` |
| docs/com.mtk.map/http/network/checks/network/network.lm2 | 144 | pointer | `@c.cJSON` | `c.cJSON_Delete((cast: (@c.cJSON) Owners\State\layout))` |
| docs/com.mtk.map/http/network/kit/check_window.lm2 | 34 | pointer | `@char` | `driver :@char (cast: (@char) c.SDL_GetCurrentVideoDriver())` |
| docs/com.mtk.map/http/network/kit/check_window.lm2 | 70 | pointer | `@char` | `driver :@char (cast: (@char) c.SDL_GetVideoDriver(i))` |
| docs/com.mtk.map/http/network/kit/kit_check.lm2 | 30 | pointer | `@c.cJSON` | `peer :@char text\get((cast: (@c.cJSON) State\peers) label)` |
| docs/com.mtk.map/http/network/kit/kit_check.lm2 | 36 | pointer | `@c.cJSON` | `ids :@c.cJSON (cast: (@c.cJSON) State\peers)` |
| docs/com.mtk.map/http/network/kit/kit_check.lm2 | 165 | pointer | `@c.cJSON` | `c.cJSON_Delete((cast: (@c.cJSON) State\peers))` |
| docs/com.mtk.map/http/network/kit/portability/dependencies.lm2 | 225 | pointer | `@char` | `body :@char (cast: (@char) c.malloc(262145U))` |
| docs/com.mtk.map/http/network/kit/upgrade/upgrade.lm2 | 132 | pointer | `@c.cJSON` | `if: c.fgetc(c.stdin) != c.EOF \|\| c.ferror(c.stdin) \|\| State\count = 0 \|\| c.cJSON_Compare((cast: (@c.cJSON) State\contacts) (cast: (@c.cJSON) KitCheck\State\peers) 1) = 0` |
| docs/com.mtk.map/http/network/kit/upgrade/upgrade.lm2 | 132 | pointer | `@c.cJSON` | `if: c.fgetc(c.stdin) != c.EOF \|\| c.ferror(c.stdin) \|\| State\count = 0 \|\| c.cJSON_Compare((cast: (@c.cJSON) State\contacts) (cast: (@c.cJSON) KitCheck\State\peers) 1) = 0` |
| docs/com.mtk.map/http/network/mcp/check_http.lm2 | 96 | pointer | `@c.cJSON` | `c.cJSON_Delete((cast: (@c.cJSON) MixSession\State\owner))` |
| docs/com.mtk.map/http/network/pair/pair.lm2 | 93 | pointer | `@byte` | `if: MixSodium.field\seal(State\tx @wire[0] (cast: (@byte) @phase) 1U State\transcript 140U @wire[24] 17U) = 0` |
| docs/com.mtk.map/http/network/pair/pair.lm2 | 174 | pointer | `@byte` | `block :@byte (cast: (@byte) c.sodium_malloc(96U))` |
| docs/com.mtk.map/http/network/share/policy.lm2 | 22 | pointer | `@@` | `fields :@@ (cast: (@@) share\storage)` |
| docs/com.mtk.map/http/network/share/policy.lm2 | 53 | pointer | `@@` | `fields := (cast: (@@) group\storage)` |
| docs/com.mtk.map/http/network/share/policy.lm2 | 63 | pointer | `@KernelLmx` | `app :@KernelLmx (cast: (@KernelLmx) row\value)` |
| docs/com.mtk.map/http/network/share/policy.lm2 | 112 | pointer | `@c.NtPrograms` | `if: (mask & 8) && programs\read(arena share (cast: (@c.NtPrograms) raw)) = 0` |
| docs/com.mtk.map/http/network/share/policy.lm2 | 125 | pointer | `@` | `rights :int door.message\send(@buf[0] size (cast: (@) rules) @(policy\read))` |
| docs/com.mtk.map/http/network/share/policy.lm2 | 149 | pointer | `@Link` | `link := (cast: (@Link) link\next)` |
| docs/com.mtk.map/http/orders/service_actions.lm2 | 32 | pointer | `@Order` | `item :@Order (cast: (@Order) AppActions\current)` |
| docs/com.mtk.map/http/shared/check_cursor.lm2 | 21 | pointer | `@` | `extra[n] := (cast: (@) MapCursorCreate\create(d 0 (n % 2)))` |
| docs/com.mtk.map/http/shared/check_cursor.lm2 | 28 | pointer | `@` | `cells[i] := (cast: (@) d)` |
| docs/com.mtk.map/http/shared/check_cursor.lm2 | 50 | pointer | `@Anchor` | `watch :@Anchor (cast: (@Anchor) extra[n])` |
| docs/com.mtk.map/http/shared/check_cursor.lm2 | 57 | pointer | `@Anchor` | `watch :@Anchor (cast: (@Anchor) extra[n])` |
| docs/com.mtk.map/http/shared/secure/guard.lm2 | 38 | pointer | `@@char` | `State\history := (cast: (@@char) c.calloc(4097U sizeof(@)))` |
| docs/com.mtk.map/http/shared/secure/guard.lm2 | 174 | pointer | `@Service` | `s :@Service (cast: (@Service) State\service)` |
| docs/com.mtk.map/http/shared/secure/guard.lm2 | 175 | pointer | `@Doc` | `doc :@Doc (cast: (@Doc) s\root)` |
| docs/com.mtk.map/http/shared/secure/guard.lm2 | 219 | pointer | `@Service` | `s :@Service (cast: (@Service) State\service)` |
| docs/com.mtk.map/http/shared/secure/guard.lm2 | 239 | pointer | `@receipts.MixReceipts\Ledger` | `ledger :@receipts.MixReceipts\Ledger (cast: (@receipts.MixReceipts\Ledger) s\ledger)` |
| docs/com.mtk.map/http/shared/secure/guard.lm2 | 258 | pointer | `@char` | `tmp :@char (cast: (@char) c.malloc(space))` |
| docs/com.mtk.map/http/shared/secure/keys.lm2 | 78 | pointer | `@byte` | `secret :@byte (cast: (@byte) c.sodium_malloc(32U))` |
| docs/com.mtk.map/http/shared/secure/keys.lm2 | 138 | pointer | `@char` | `out :@char (cast: (@char) c.malloc(65U))` |
| docs/com.mtk.map/http/shared/secure/keys.lm2 | 144 | pointer | `@char` | `State\names := (cast: (@char) c.malloc(165U))` |
| docs/com.mtk.map/http/shared/secure/keys.lm2 | 179 | pointer | `@byte` | `block :@byte (cast: (@byte) c.sodium_malloc(320U))` |
| docs/com.mtk.map/http/shared/secure/keys.lm2 | 181 | pointer | `@byte` | `secret :@byte (cast: (@byte) c.sodium_malloc(32U))` |
| docs/com.mtk.map/http/shared/secure/link.lm2 | 22 | pointer | `@char` | `out :@char (cast: (@char) c.malloc(capacity + 1U))` |
| docs/com.mtk.map/http/shared/secure/link.lm2 | 40 | pointer | `@byte` | `raw :@byte (cast: (@byte) c.malloc(limit))` |
| docs/com.mtk.map/http/shared/secure/link.lm2 | 82 | pointer | `@byte` | `raw :@byte (cast: (@byte) c.malloc(size))` |
| docs/com.mtk.map/http/shared/secure/link.lm2 | 89 | pointer | `@byte` | `if: MixSodium.field\seal(tx nonce (cast: (@byte) text) length @ad[0] (7U + n) nonce + 24U length + 16U)` |
| docs/com.mtk.map/http/shared/secure/link.lm2 | 109 | pointer | `@char` | `out :@char (cast: (@char) c.malloc(length + 1U))` |
| docs/com.mtk.map/http/shared/secure/link.lm2 | 112 | pointer | `@byte` | `if: MixSodium.field\open(rx nonce nonce + 24U size - 24U @ad[0] (7U + n) (cast: (@byte) out) length) = 0 \|\| c.memchr(out 0 length) != 0` |
| docs/com.mtk.map/http/shared/secure/link.lm2 | 165 | pointer | `@byte` | `State\tags := (cast: (@byte) c.calloc(320U 49U))` |
| docs/com.mtk.map/http/shared/secure/link.lm2 | 166 | pointer | `@uint64_t` | `State\until := (cast: (@uint64_t) c.calloc(320U sizeof(uint64_t)))` |
| docs/com.mtk.map/http/shared/secure/link.lm2 | 254 | pointer | `@Receiver` | `receive :@Receiver (cast: (@Receiver) State\handler)` |
| docs/com.mtk.map/http/shared/secure/link.lm2 | 319 | pointer | `@char` | `wrapped :@char (cast: (@char) c.malloc(cap))` |
| docs/com.mtk.map/http/shared/secure/registry.lm2 | 22 | pointer | `@@` | `rows :@@ (cast: (@@) State\first)` |
| docs/com.mtk.map/http/shared/secure/registry.lm2 | 23 | pointer | `@Ticket` | `return: (cast: (@Ticket) rows[subject])` |
| docs/com.mtk.map/http/shared/secure/registry.lm2 | 50 | pointer | `@Ticket` | `ticket :@Ticket (cast: (@Ticket) Arrays.duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @(MixAuthority\Ticket))))` |
| docs/com.mtk.map/http/shared/secure/registry.lm2 | 50 | pointer | `@KernelLmx` | `ticket :@Ticket (cast: (@Ticket) Arrays.duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @(MixAuthority\Ticket))))` |
| docs/com.mtk.map/http/shared/secure/registry.lm2 | 64 | pointer | `@@` | `rows :@@ (cast: (@@) State\first)` |
| docs/com.mtk.map/http/shared/secure/shared.lm2 | 139 | pointer | `@` | `MixLink\State\handler := (cast: (@) @(MixGuard.request\dispatch))` |
| docs/com.mtk.map/http/shared/secure/vault.lm2 | 118 | pointer | `@byte` | `context :@byte (cast: (@byte) "wwm:head:1")` |
| docs/com.mtk.map/http/shared/secure/vault.lm2 | 120 | pointer | `@byte` | `context := (cast: (@byte) "wwm:head:2")` |
| docs/com.mtk.map/http/shared/secure/vault.lm2 | 135 | pointer | `@byte` | `context :@byte (cast: (@byte) "wwm:head:1")` |
| docs/com.mtk.map/http/shared/secure/vault.lm2 | 139 | pointer | `@byte` | `context := (cast: (@byte) "wwm:head:2")` |
| docs/com.mtk.map/http/shared/secure/vault.lm2 | 165 | pointer | `@char` | `row :@char (cast: (@char) c.malloc(size + 1U))` |
| docs/com.mtk.map/http/shared/secure/vault.lm2 | 169 | pointer | `@byte` | `if: MixSodium\field\open(State\key (packet + 4) (packet + 28) (size + 16U) State\tip 52U (cast: (@byte) row) size) && c.memchr(row 0 size) = 0 && chain\advance(n)` |
| docs/com.mtk.map/http/shared/secure/vault.lm2 | 218 | pointer | `@byte` | `State\key := (cast: (@byte) c.sodium_malloc(32U))` |
| docs/com.mtk.map/http/shared/secure/vault.lm2 | 239 | pointer | `@byte` | `State\head := (cast: (@byte) c.calloc(52U 1U))` |
| docs/com.mtk.map/http/shared/secure/vault.lm2 | 240 | pointer | `@byte` | `State\tip := (cast: (@byte) c.calloc(52U 1U))` |
| docs/com.mtk.map/http/shared/secure/vault.lm2 | 241 | pointer | `@byte` | `State\packet := (cast: (@byte) c.malloc(500044U))` |
| docs/com.mtk.map/http/shared/secure/vault.lm2 | 363 | pointer | `@byte` | `if: MixSodium\field\seal(State\key (packet + 4) (cast: (@byte) text) size State\tip 52U (packet + 28) (size + 16U)) = 0` |
| docs/com.mtk.map/http/shared/secure/tests/link_test.lm2 | 132 | pointer | `@` | `MixLink\State\handler := (cast: (@) @(MixGuard.request\dispatch))` |
| docs/com.mtk.map/http/shared/secure/tests/link_test.lm2 | 138 | pointer | `@char` | `longText :@char (cast: (@char) c.malloc(65538U))` |
| docs/com.mtk.map/http/shared/secure/tests/race.lm2 | 41 | pointer | `@c.cJSON` | `ok :int check.answer\same("repeated edit" State\round (cast: (@c.cJSON) State\answer[actor]) again)` |
| docs/com.mtk.map/http/shared/secure/tests/race.lm2 | 51 | pointer | `@c.cJSON` | `ok :int c.cJSON_IsNumber(rev) && rev\valueint = State\revision && check.answer\same("snapshot" actor (cast: (@c.cJSON) State\cells) field\get(reply "cells"))` |
| docs/com.mtk.map/http/shared/secure/tests/race.lm2 | 58 | pointer | `@c.cJSON` | `cells :@c.cJSON (cast: (@c.cJSON) State\cells)` |
| docs/com.mtk.map/http/shared/secure/tests/race.lm2 | 86 | pointer | `@c.cJSON` | `c.cJSON_Delete((cast: (@c.cJSON) State\answer[actor]))` |
| docs/com.mtk.map/http/shared/secure/tests/race.lm2 | 192 | pointer | `@c.cJSON` | `c.cJSON_Delete((cast: (@c.cJSON) State\answer[actor]))` |
| docs/com.mtk.map/http/shared/secure/tests/race.lm2 | 194 | pointer | `@c.cJSON` | `c.cJSON_Delete((cast: (@c.cJSON) State\cells))` |
| docs/com.mtk.map/http/shared/secure/tests/vault_test.lm2 | 183 | pointer | `@char` | `row :@char (cast: (@char) c.malloc(500002U))` |
| docs/com.mtk.map/lmx_commander/document.lm2 | 14 | pointer | `@@` | `slots :@@ (cast: (@@) node\storage)` |
| docs/com.mtk.map/lmx_commander/document.lm2 | 22 | pointer | `@KernelLmx` | `return: (cast: (@KernelLmx) slots[i])` |
| docs/com.mtk.map/lmx_commander/document.lm2 | 36 | pointer | `@@` | `Graph\cell_asked\fill(arena (cast: (@@) field\storage) @asked)` |
| docs/com.mtk.map/lmx_commander/document.lm2 | 39 | pointer | `@KernelLmx` | `return: (cast: (@KernelLmx) asked\value)` |
| docs/com.mtk.map/lmx_commander/document.lm2 | 60 | pointer | `@char` | `bytes :@char (cast: (@char) word\storage)` |
| docs/com.mtk.map/lmx_commander/examples/catalogue.lm2 | 46 | pointer | `@char` | `if: HelpCatalogue\field\quoted(writer (cast: (@char) c.sqlite3_column_text(statement 0))) = 0` |
| docs/com.mtk.map/lmx_commander/examples/catalogue.lm2 | 52 | pointer | `@char` | `if: HelpCatalogue\field\quoted(writer (cast: (@char) c.sqlite3_column_text(statement 2))) = 0` |
| docs/com.mtk.map/lmx_commander/examples/catalogue.lm2 | 55 | pointer | `@char` | `if: HelpCatalogue\field\quoted(writer (cast: (@char) c.sqlite3_column_text(statement 3))) = 0` |
| docs/com.mtk.map/lmx_commander/examples/catalogue.lm2 | 58 | pointer | `@char` | `if: HelpCatalogue\field\quoted(writer (cast: (@char) c.sqlite3_column_text(statement 4))) = 0` |
| docs/com.mtk.map/lmx_commander/examples/catalogue.lm2 | 73 | pointer | `@char` | `if: c.sqlite3_bind_text(statement 1 (cast: (@char) key\storage) (cast: (int) length(key)) c.SQLITE_TRANSIENT) != db.sqlite\code\ok()` |
| docs/com.mtk.map/lmx_commander/examples/demo.lm2 | 77 | pointer | `@` | `port :int http.application\listen(0, @(HelpSite\handle), (cast: (@) @(MixaList\View)))` |
| docs/com.mtk.map/lmx_commander/examples/graph.lm2 | 90 | pointer | `@@` | `slot :@@ (cast: (@@) root\storage)` |
| docs/com.mtk.map/lmx_commander/examples/graph.lm2 | 99 | pointer | `@` | `slot[0] := (cast: (@) detached)` |
| docs/com.mtk.map/lmx_commander/examples/graph.lm2 | 105 | pointer | `@char` | `return: HelpGraph\export\send(req, (cast: (@char) text\storage), length(text))` |
| docs/com.mtk.map/lmx_commander/examples/graph.lm2 | 139 | pointer | `@KernelLmx` | `view :@KernelLmx (cast: (@KernelLmx) req\userData)` |
| docs/com.mtk.map/lmx_commander/examples/graph.lm2 | 152 | pointer | `@char` | `result :int HelpGraph\export\send(req, (cast: (@char) text\storage), length(text))` |
| docs/com.mtk.map/lmx_commander/examples/mcp_handler.lm2 | 36 | pointer | `@` | `result :int door.message\send(req\body, req\size, (cast: (@) req), @(HelpMcp\message\dispatch))` |
| docs/com.mtk.map/lmx_commander/examples/mcp_handler.lm2 | 119 | pointer | `@View` | `view :@View (cast: (@View) req\userData)` |
| docs/com.mtk.map/lmx_commander/examples/service.lm2 | 26 | pointer | `@char` | `bytes :@char (cast: (@char) text\storage)` |
| docs/com.mtk.map/lmx_commander/examples/catalogue/publish.lm2 | 16 | pointer | `@char` | `text :@char (cast: (@char) Memory\count_size\allocate(size + 1U 1U))` |
| docs/com.mtk.map/lmx_commander/examples/catalogue/publish.lm2 | 54 | pointer | `@char` | `value :@char (cast: (@char) field\storage)` |
| docs/com.mtk.map/lmx_commander/native/actions_ui.lm2 | 37 | pointer | `@char` | `buf :@char (cast: (@char) c.malloc(262144U))` |
| docs/com.mtk.map/lmx_commander/native/agent.lm2 | 27 | pointer | `@Turn` | `return: (cast: (@Turn) Slots\first)` |
| docs/com.mtk.map/lmx_commander/native/agent.lm2 | 29 | pointer | `@Turn` | `return: (cast: (@Turn) Slots\second)` |
| docs/com.mtk.map/lmx_commander/native/agent.lm2 | 31 | pointer | `@Turn` | `return: (cast: (@Turn) Slots\typist)` |
| docs/com.mtk.map/lmx_commander/native/agent.lm2 | 42 | pointer | `@Turn` | `current := (cast: (@Turn) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @Turn)))` |
| docs/com.mtk.map/lmx_commander/native/agent.lm2 | 42 | pointer | `@KernelLmx` | `current := (cast: (@Turn) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @Turn)))` |
| docs/com.mtk.map/lmx_commander/native/agent.lm2 | 51 | pointer | `@char` | `current\line := (cast: (@char) c.malloc(65536U))` |
| docs/com.mtk.map/lmx_commander/native/agent.lm2 | 52 | pointer | `@char` | `current\answer := (cast: (@char) c.calloc(65536U 1U))` |
| docs/com.mtk.map/lmx_commander/native/api.lm2 | 519 | pointer | `@char` | `NcApi\Wire\data := (cast: (@char) c.malloc(16385U))` |
| docs/com.mtk.map/lmx_commander/native/api.lm2 | 520 | pointer | `@char` | `NcApi\Wire\reply := (cast: (@char) c.malloc(262144U))` |
| docs/com.mtk.map/lmx_commander/native/archive.lm2 | 28 | pointer | `@@char` | `names :@@char (cast: (@@char) c.calloc((n + 1U) sizeof(@)))` |
| docs/com.mtk.map/lmx_commander/native/archive.lm2 | 39 | pointer | `@char` | `name :@char (cast: (@char) c.malloc(need))` |
| docs/com.mtk.map/lmx_commander/native/audio_cuts.lm2 | 40 | pointer | `@char` | `s :@char (cast: (@char) c.malloc(size))` |
| docs/com.mtk.map/lmx_commander/native/audio_cuts.lm2 | 61 | pointer | `@CommanderTools.Shelf` | `s :@CommanderTools.Shelf (cast: (@CommanderTools.Shelf) p\provider)` |
| docs/com.mtk.map/lmx_commander/native/audio_plan.lm2 | 24 | pointer | `@c.NcAuVersion` | `State\history := (cast: (@c.NcAuVersion) c.calloc(129U sizeof(c.NcAuVersion)))` |
| docs/com.mtk.map/lmx_commander/native/audio_plan.lm2 | 55 | pointer | `@c.NcAuTrack` | `t :@c.NcAuTrack (cast: (@c.NcAuTrack) c.calloc(1U sizeof(c.NcAuTrack)))` |
| docs/com.mtk.map/lmx_commander/native/audio_plan.lm2 | 131 | pointer | `@c.NcAuPiece` | `parts :@c.NcAuPiece (cast: (@c.NcAuPiece) c.realloc(t\parts (cast: (size_t) room) * sizeof(c.NcAuPiece)))` |
| docs/com.mtk.map/lmx_commander/native/audio_plan.lm2 | 173 | pointer | `@c.NcAuRamp` | `r :@c.NcAuRamp (cast: (@c.NcAuRamp) c.calloc(1U sizeof(c.NcAuRamp)))` |
| docs/com.mtk.map/lmx_commander/native/audio_plan.lm2 | 554 | pointer | `@float` | `buf :@float (cast: (@float) c.malloc((cast: (size_t) ((b - a) * src\channels)) * sizeof(float)))` |
| docs/com.mtk.map/lmx_commander/native/audio_plot.lm2 | 41 | pointer | `@View` | `return: (cast: (@View) State\one)` |
| docs/com.mtk.map/lmx_commander/native/audio_plot.lm2 | 42 | pointer | `@View` | `return: (cast: (@View) State\two)` |
| docs/com.mtk.map/lmx_commander/native/audio_plot.lm2 | 47 | pointer | `@KernelLmx` | `State\one := Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @View))` |
| docs/com.mtk.map/lmx_commander/native/audio_plot.lm2 | 49 | pointer | `@KernelLmx` | `State\two := Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @View))` |
| docs/com.mtk.map/lmx_commander/native/audio_plot.lm2 | 50 | pointer | `@float` | `State\block := (cast: (@float) c.calloc(8192U sizeof(float)))` |
| docs/com.mtk.map/lmx_commander/native/audio_plot.lm2 | 51 | pointer | `@double` | `State\samples := (cast: (@double) c.calloc(8192U sizeof(double)))` |
| docs/com.mtk.map/lmx_commander/native/audio_plot.lm2 | 52 | pointer | `@double` | `State\db := (cast: (@double) c.calloc(2049U sizeof(double)))` |
| docs/com.mtk.map/lmx_commander/native/audio_plot.lm2 | 175 | pointer | `@float` | `data :@float (cast: (@float) c.realloc(v\low (cast: (size_t) w) * 4U * sizeof(float)))` |
| docs/com.mtk.map/lmx_commander/native/audio_ui.lm2 | 113 | pointer | `@char` | `State\line := (cast: (@char) c.calloc(4096U 1U))` |
| docs/com.mtk.map/lmx_commander/native/console.lm2 | 37 | pointer | `@char` | `return: (cast: (@char) c.nc_menus_doc)` |
| docs/com.mtk.map/lmx_commander/native/console.lm2 | 38 | pointer | `@char` | `return: (cast: (@char) c.nc_layout_doc)` |
| docs/com.mtk.map/lmx_commander/native/console.lm2 | 53 | pointer | `@byte` | `cc :@byte (cast: (@byte) t\c_cc)` |
| docs/com.mtk.map/lmx_commander/native/console.lm2 | 58 | pointer | `@char` | `keys :@char (cast: (@char) c.calloc(8U 1U))` |
| docs/com.mtk.map/lmx_commander/native/correction.lm2 | 86 | pointer | `@NcWindow.Conversation` | `d :@NcWindow.Conversation (cast: (@NcWindow.Conversation) p\chatCurrent)` |
| docs/com.mtk.map/lmx_commander/native/database.lm2 | 56 | pointer | `@@char` | `list :@@char (cast: (@@char) c.realloc(Book\names bytes))` |
| docs/com.mtk.map/lmx_commander/native/database.lm2 | 60 | pointer | `@@char` | `list := (cast: (@@char) c.realloc(Book\addresses bytes))` |
| docs/com.mtk.map/lmx_commander/native/db_command.lm2 | 9 | pointer | `@ExecutorSettingsFields` | `settings :@ExecutorSettingsFields (cast: (@ExecutorSettingsFields) launch\storage)` |
| docs/com.mtk.map/lmx_commander/native/db_command.lm2 | 12 | pointer | `@@` | `words :@@ (cast: (@@) args\storage)` |
| docs/com.mtk.map/lmx_commander/native/db_command.lm2 | 13 | pointer | `@KernelLmx` | `flag :@KernelLmx (cast: (@KernelLmx) words[1])` |
| docs/com.mtk.map/lmx_commander/native/db_editor.lm2 | 194 | pointer | `@NcWindow.Page` | `return: NcWindow\reader\close((cast: (@NcWindow.Page) NcWindow\State\reader))` |
| docs/com.mtk.map/lmx_commander/native/directory.lm2 | 31 | pointer | `@c.dirent` | `a :@c.dirent (cast: (@c.dirent) leftItem)` |
| docs/com.mtk.map/lmx_commander/native/directory.lm2 | 32 | pointer | `@c.dirent` | `b :@c.dirent (cast: (@c.dirent) rightItem)` |
| docs/com.mtk.map/lmx_commander/native/directory.lm2 | 76 | pointer | `@Folder` | `d :@Folder (cast: (@Folder) Pool\released)` |
| docs/com.mtk.map/lmx_commander/native/directory.lm2 | 81 | pointer | `@Folder` | `return: (cast: (@Folder) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @Folder)))` |
| docs/com.mtk.map/lmx_commander/native/directory.lm2 | 81 | pointer | `@KernelLmx` | `return: (cast: (@Folder) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @Folder)))` |
| docs/com.mtk.map/lmx_commander/native/directory.lm2 | 96 | pointer | `@` | `count :int c.scandir(d\directory (cast: (@) @items) 0 0)` |
| docs/com.mtk.map/lmx_commander/native/directory.lm2 | 105 | pointer | `@c.dirent` | `item :@c.dirent (cast: (@c.dirent) items[i])` |
| docs/com.mtk.map/lmx_commander/native/directory.lm2 | 135 | pointer | `@Folder` | `d :@Folder (cast: (@Folder) handle)` |
| docs/com.mtk.map/lmx_commander/native/directory.lm2 | 138 | pointer | `@@` | `items :@@ (cast: (@@) d\items)` |
| docs/com.mtk.map/lmx_commander/native/directory.lm2 | 157 | pointer | `@Folder` | `d :@Folder (cast: (@Folder) handle)` |
| docs/com.mtk.map/lmx_commander/native/directory.lm2 | 165 | pointer | `@Folder` | `d :@Folder (cast: (@Folder) handle)` |
| docs/com.mtk.map/lmx_commander/native/directory.lm2 | 174 | pointer | `@Folder` | `d :@Folder (cast: (@Folder) handle)` |
| docs/com.mtk.map/lmx_commander/native/directory.lm2 | 177 | pointer | `@@` | `items :@@ (cast: (@@) d\items)` |
| docs/com.mtk.map/lmx_commander/native/directory.lm2 | 178 | pointer | `@c.dirent` | `return: (cast: (@c.dirent) items[index])` |
| docs/com.mtk.map/lmx_commander/native/directory.lm2 | 224 | pointer | `@Folder` | `d :@Folder (cast: (@Folder) handle)` |
| docs/com.mtk.map/lmx_commander/native/directory.lm2 | 230 | pointer | `@char` | `d\paths := (cast: (@char) c.malloc(65536U))` |
| docs/com.mtk.map/lmx_commander/native/documents.lm2 | 19 | pointer | `@c.cJSON` | `c.cJSON_Delete((cast: (@c.cJSON) State\members))` |
| docs/com.mtk.map/lmx_commander/native/documents.lm2 | 47 | pointer | `@c.cJSON` | `return: NcShared\number\get((cast: (@c.cJSON) State\members) "mask" 15) = 15` |
| docs/com.mtk.map/lmx_commander/native/documents.lm2 | 56 | pointer | `@char` | `State\line := (cast: (@char) c.calloc(8257U 1U))` |
| docs/com.mtk.map/lmx_commander/native/documents.lm2 | 145 | pointer | `@c.cJSON` | `c.cJSON_Delete((cast: (@c.cJSON) State\members))` |
| docs/com.mtk.map/lmx_commander/native/documents.lm2 | 146 | pointer | `@` | `State\members := (cast: (@) doc)` |
| docs/com.mtk.map/lmx_commander/native/documents.lm2 | 174 | pointer | `@c.cJSON` | `return: c.cJSON_GetObjectItemCaseSensitive((cast: (@c.cJSON) State\members) "people")` |
| docs/com.mtk.map/lmx_commander/native/embedded.lm2 | 55 | pointer | `@Local` | `v :@Local (cast: (@Local) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @Local)))` |
| docs/com.mtk.map/lmx_commander/native/embedded.lm2 | 55 | pointer | `@KernelLmx` | `v :@Local (cast: (@Local) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @Local)))` |
| docs/com.mtk.map/lmx_commander/native/embedded.lm2 | 58 | pointer | `@char` | `v\line := (cast: (@char) c.calloc(4096U 1U))` |
| docs/com.mtk.map/lmx_commander/native/embedded.lm2 | 71 | pointer | `@Local` | `v :@Local (cast: (@Local) handle)` |
| docs/com.mtk.map/lmx_commander/native/embedded.lm2 | 76 | pointer | `@Local` | `v :@Local (cast: (@Local) handle)` |
| docs/com.mtk.map/lmx_commander/native/embedded.lm2 | 84 | pointer | `@Local` | `v :@Local (cast: (@Local) handle)` |
| docs/com.mtk.map/lmx_commander/native/embedded.lm2 | 134 | pointer | `@Local` | `v :@Local (cast: (@Local) handle)` |
| docs/com.mtk.map/lmx_commander/native/embedded.lm2 | 177 | pointer | `@Local` | `v :@Local (cast: (@Local) handle)` |
| docs/com.mtk.map/lmx_commander/native/extra_json.lm2 | 119 | pointer | `@int` | `State\order := (cast: (@int) c.calloc((cast: (size_t) t\count) sizeof(int)))` |
| docs/com.mtk.map/lmx_commander/native/extra_json.lm2 | 120 | pointer | `@byte` | `State\folded := (cast: (@byte) c.calloc((cast: (size_t) t\count) 1U))` |
| docs/com.mtk.map/lmx_commander/native/extra_markdown.lm2 | 138 | pointer | `@int` | `rows :@int (cast: (@int) c.realloc(State\rows (cast: (size_t) cap) * sizeof(int)))` |
| docs/com.mtk.map/lmx_commander/native/extra_markdown.lm2 | 142 | pointer | `@@char` | `parts :@@char (cast: (@@char) c.realloc(State\parts (cast: (size_t) cap) * sizeof(@)))` |
| docs/com.mtk.map/lmx_commander/native/extra_photos.lm2 | 70 | pointer | `@c.NcPhotoRow` | `State\rows := (cast: (@c.NcPhotoRow) c.calloc((cast: (size_t) d\rows) sizeof(c.NcPhotoRow)))` |
| docs/com.mtk.map/lmx_commander/native/find.lm2 | 50 | pointer | `@Document` | `doc :@Document (cast: (@Document) State\first)` |
| docs/com.mtk.map/lmx_commander/native/find.lm2 | 55 | pointer | `@Document` | `doc := (cast: (@Document) doc\next)` |
| docs/com.mtk.map/lmx_commander/native/find.lm2 | 56 | pointer | `@Document` | `doc := (cast: (@Document) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @Document)))` |
| docs/com.mtk.map/lmx_commander/native/find.lm2 | 56 | pointer | `@KernelLmx` | `doc := (cast: (@Document) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @Document)))` |
| docs/com.mtk.map/lmx_commander/native/find.lm2 | 67 | pointer | `@Document` | `tail :@Document (cast: (@Document) State\last)` |
| docs/com.mtk.map/lmx_commander/native/find.lm2 | 81 | pointer | `@Hit` | `h :@Hit (cast: (@Hit) rows[State\used])` |
| docs/com.mtk.map/lmx_commander/native/find.lm2 | 92 | pointer | `@Document` | `doc :@Document (cast: (@Document) State\first)` |
| docs/com.mtk.map/lmx_commander/native/find.lm2 | 96 | pointer | `@Document` | `doc := (cast: (@Document) doc\next)` |
| docs/com.mtk.map/lmx_commander/native/find.lm2 | 128 | pointer | `@Hit` | `return: (cast: (@Hit) rows[i])` |
| docs/com.mtk.map/lmx_commander/native/find.lm2 | 144 | pointer | `@@` | `rows := (cast: (@@) c.realloc(rows ((cast: (size_t) n) * sizeof(@))))` |
| docs/com.mtk.map/lmx_commander/native/find.lm2 | 152 | pointer | `@Hit` | `h :@Hit (cast: (@Hit) rows[State\used])` |
| docs/com.mtk.map/lmx_commander/native/find.lm2 | 154 | pointer | `@Hit` | `h := (cast: (@Hit) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @Hit)))` |
| docs/com.mtk.map/lmx_commander/native/find.lm2 | 154 | pointer | `@KernelLmx` | `h := (cast: (@Hit) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @Hit)))` |
| docs/com.mtk.map/lmx_commander/native/find.lm2 | 164 | pointer | `@char` | `h\label := (cast: (@char) c.malloc((cast: (size_t) length) + 1U))` |
| docs/com.mtk.map/lmx_commander/native/find.lm2 | 262 | pointer | `@c.CmdFsStat` | `s :@c.CmdFsStat (cast: (@c.CmdFsStat) doc\identity)` |
| docs/com.mtk.map/lmx_commander/native/find.lm2 | 311 | pointer | `@Document` | `doc :@Document (cast: (@Document) State\current)` |
| docs/com.mtk.map/lmx_commander/native/find.lm2 | 326 | pointer | `@Document` | `doc := (cast: (@Document) doc\next)` |
| docs/com.mtk.map/lmx_commander/native/gps_file.lm2 | 43 | pointer | `@c.NcGpsReader` | `r :@c.NcGpsReader (cast: (@c.NcGpsReader) State\reader)` |
| docs/com.mtk.map/lmx_commander/native/gps_file.lm2 | 51 | pointer | `@c.NcGpsReader` | `r :@c.NcGpsReader (cast: (@c.NcGpsReader) State\reader)` |
| docs/com.mtk.map/lmx_commander/native/gps_file.lm2 | 56 | pointer | `@NcSheet.Book` | `d :@NcSheet.Book (cast: (@NcSheet.Book) State\csv)` |
| docs/com.mtk.map/lmx_commander/native/gps_file.lm2 | 80 | pointer | `@NcSheet.Book` | `NcSheet.document\release((cast: (@NcSheet.Book) State\csv))` |
| docs/com.mtk.map/lmx_commander/native/gps_file.lm2 | 143 | pointer | `@NcSheet.Book` | `d :@NcSheet.Book (cast: (@NcSheet.Book) State\csv)` |
| docs/com.mtk.map/lmx_commander/native/gps_file.lm2 | 151 | pointer | `@c.NcGpsReader` | `r :@c.NcGpsReader (cast: (@c.NcGpsReader) State\reader)` |
| docs/com.mtk.map/lmx_commander/native/gps_file.lm2 | 162 | pointer | `@int` | `ids := (cast: (@int) c.calloc((cast: (size_t) n) sizeof(int)))` |
| docs/com.mtk.map/lmx_commander/native/gps_file.lm2 | 173 | pointer | `@NcSheet.Book` | `d :@NcSheet.Book (cast: (@NcSheet.Book) State\csv)` |
| docs/com.mtk.map/lmx_commander/native/gps_file.lm2 | 251 | pointer | `@c.NcGpsWriter` | `w :@c.NcGpsWriter (cast: (@c.NcGpsWriter) State\writer)` |
| docs/com.mtk.map/lmx_commander/native/gps_file.lm2 | 275 | pointer | `@c.NcGpsReader` | `r :@c.NcGpsReader (cast: (@c.NcGpsReader) State\reader)` |
| docs/com.mtk.map/lmx_commander/native/gps_file.lm2 | 308 | pointer | `@NcSheet.Book` | `d :@NcSheet.Book (cast: (@NcSheet.Book) State\csv)` |
| docs/com.mtk.map/lmx_commander/native/gps_plan.lm2 | 49 | pointer | `@Book` | `return: (cast: (@Book) State\sheet)` |
| docs/com.mtk.map/lmx_commander/native/gps_plan.lm2 | 53 | pointer | `@View` | `return: (cast: (@View) State\grid)` |
| docs/com.mtk.map/lmx_commander/native/gps_plan.lm2 | 295 | pointer | `@NcTrack.Summary` | `s :@NcTrack.Summary (cast: (@NcTrack.Summary) State\totals)` |
| docs/com.mtk.map/lmx_commander/native/gps_plan.lm2 | 513 | pointer | `@char` | `copy :@char (cast: (@char) c.malloc(bytes))` |
| docs/com.mtk.map/lmx_commander/native/gps_plan.lm2 | 675 | pointer | `@char` | `State\flags := (cast: (@char) c.malloc(n))` |
| docs/com.mtk.map/lmx_commander/native/gps_plan.lm2 | 678 | pointer | `@char` | `State\text := (cast: (@char) c.malloc(192U))` |
| docs/com.mtk.map/lmx_commander/native/gps_plot.lm2 | 118 | pointer | `@double` | `xy :@double (cast: (@double) c.realloc(State\xyz (cast: (size_t) n) * 2U * sizeof(double)))` |
| docs/com.mtk.map/lmx_commander/native/gps_plot.lm2 | 292 | pointer | `@int` | `buf :@int (cast: (@int) c.realloc(State\candidates (cast: (size_t) room) * 2U * sizeof(int)))` |
| docs/com.mtk.map/lmx_commander/native/gps_plot.lm2 | 448 | pointer | `@uint` | `buffer :@uint (cast: (@uint) c.realloc(State\pixels (cast: (size_t) (pw * ph)) * sizeof(uint)))` |
| docs/com.mtk.map/lmx_commander/native/gps_ui.lm2 | 65 | pointer | `@char` | `State\line := (cast: (@char) c.calloc(4096U 1U))` |
| docs/com.mtk.map/lmx_commander/native/gps_ui.lm2 | 66 | pointer | `@char` | `State\msg := (cast: (@char) c.calloc(1024U 1U))` |
| docs/com.mtk.map/lmx_commander/native/gps_ui.lm2 | 180 | pointer | `@NcWindow.Conversation` | `dialog :@NcWindow.Conversation (cast: (@NcWindow.Conversation) other\chatCurrent)` |
| docs/com.mtk.map/lmx_commander/native/ide.lm2 | 41 | pointer | `@Tab` | `return: (cast: (@Tab) State\files)` |
| docs/com.mtk.map/lmx_commander/native/ide.lm2 | 43 | pointer | `@Tab` | `tab :@Tab (cast: (@Tab) State\spare)` |
| docs/com.mtk.map/lmx_commander/native/ide.lm2 | 49 | pointer | `@KernelLmx` | `State\empty := Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @(CmdText\State)))` |
| docs/com.mtk.map/lmx_commander/native/ide.lm2 | 52 | pointer | `@Tab` | `tab := (cast: (@Tab) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @Tab)))` |
| docs/com.mtk.map/lmx_commander/native/ide.lm2 | 52 | pointer | `@KernelLmx` | `tab := (cast: (@Tab) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @Tab)))` |
| docs/com.mtk.map/lmx_commander/native/ide.lm2 | 55 | pointer | `@KernelLmx` | `tab\buffer := Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) State\empty))` |
| docs/com.mtk.map/lmx_commander/native/ide.lm2 | 76 | pointer | `@NcWindow.Page` | `p :@NcWindow.Page (cast: (@NcWindow.Page) State\owner)` |
| docs/com.mtk.map/lmx_commander/native/ide.lm2 | 78 | pointer | `@CmdText.State` | `b :@CmdText.State (cast: (@CmdText.State) tab\buffer)` |
| docs/com.mtk.map/lmx_commander/native/ide.lm2 | 134 | pointer | `@char` | `tab\name := (cast: (@char) c.malloc(8192U))` |
| docs/com.mtk.map/lmx_commander/native/ide.lm2 | 135 | pointer | `@char` | `tab\message := (cast: (@char) c.malloc(512U))` |
| docs/com.mtk.map/lmx_commander/native/ide.lm2 | 288 | pointer | `@int` | `table :@int (cast: (@int) c.calloc((cast: (size_t) n) + 1U sizeof(int)))` |
| docs/com.mtk.map/lmx_commander/native/ide.lm2 | 333 | pointer | `@NcEmbed.Local` | `v :@NcEmbed.Local (cast: (@NcEmbed.Local) State\console)` |
| docs/com.mtk.map/lmx_commander/native/ide.lm2 | 338 | pointer | `@NcEmbed.Local` | `v :@NcEmbed.Local (cast: (@NcEmbed.Local) State\console)` |
| docs/com.mtk.map/lmx_commander/native/ide.lm2 | 346 | pointer | `@NcEmbed.Local` | `v :@NcEmbed.Local (cast: (@NcEmbed.Local) State\console)` |
| docs/com.mtk.map/lmx_commander/native/ide.lm2 | 378 | pointer | `@NcEmbed.Local` | `v :@NcEmbed.Local (cast: (@NcEmbed.Local) State\console)` |
| docs/com.mtk.map/lmx_commander/native/ide.lm2 | 380 | pointer | `@NcEmbed.Local` | `v := (cast: (@NcEmbed.Local) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @(NcEmbed\Local))))` |
| docs/com.mtk.map/lmx_commander/native/ide.lm2 | 380 | pointer | `@KernelLmx` | `v := (cast: (@NcEmbed.Local) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @(NcEmbed\Local))))` |
| docs/com.mtk.map/lmx_commander/native/ide.lm2 | 477 | pointer | `@NcEmbed.Local` | `v :@NcEmbed.Local (cast: (@NcEmbed.Local) State\console)` |
| docs/com.mtk.map/lmx_commander/native/images.lm2 | 48 | pointer | `@char` | `State\data := (cast: (@char) c.malloc((cast: (size_t) State\bytes)))` |
| docs/com.mtk.map/lmx_commander/native/images.lm2 | 112 | pointer | `@c.CmdFsStat` | `info :@c.CmdFsStat (cast: (@c.CmdFsStat) p\entry)` |
| docs/com.mtk.map/lmx_commander/native/images.lm2 | 116 | pointer | `@char` | `State\data := (cast: (@char) c.malloc((cast: (size_t) State\bytes)))` |
| docs/com.mtk.map/lmx_commander/native/images.lm2 | 174 | pointer | `@byte` | `sum :uint (cast: (uint) c.mz_crc32(0U (cast: (@byte) State\data) (cast: (size_t) State\bytes)))` |
| docs/com.mtk.map/lmx_commander/native/L2-GAPS.md | 101 | pointer | `@byte` | `cc :@byte (cast: (@byte) t\c_cc)` |
| docs/com.mtk.map/lmx_commander/native/live.lm2 | 47 | pointer | `@c.cJSON` | `c.cJSON_Delete((cast: (@c.cJSON) State\overlap))` |
| docs/com.mtk.map/lmx_commander/native/live.lm2 | 56 | pointer | `@c.cJSON` | `c.cJSON_Delete((cast: (@c.cJSON) State\data))` |
| docs/com.mtk.map/lmx_commander/native/live.lm2 | 103 | pointer | `@c.cJSON` | `remote :@char NcTreeDraft\source\read((cast: (@c.cJSON) NcTree\State\doc))` |
| docs/com.mtk.map/lmx_commander/native/live.lm2 | 165 | pointer | `@c.cJSON` | `previous :int NcShared\number\get((cast: (@c.cJSON) State\data) "caret" 32768)` |
| docs/com.mtk.map/lmx_commander/native/live.lm2 | 174 | pointer | `@c.cJSON` | `c.cJSON_Delete((cast: (@c.cJSON) NcTree\State\doc))` |
| docs/com.mtk.map/lmx_commander/native/live.lm2 | 175 | pointer | `@` | `NcTree\State\doc := (cast: (@) copyDoc)` |
| docs/com.mtk.map/lmx_commander/native/live.lm2 | 201 | pointer | `@c.cJSON` | `same :int c.cJSON_Compare(doc (cast: (@c.cJSON) State\data) 1)` |
| docs/com.mtk.map/lmx_commander/native/live.lm2 | 203 | pointer | `@` | `State\data := (cast: (@) doc)` |
| docs/com.mtk.map/lmx_commander/native/live.lm2 | 219 | pointer | `@c.cJSON` | `return: c.cJSON_GetObjectItemCaseSensitive((cast: (@c.cJSON) State\data) "people")` |
| docs/com.mtk.map/lmx_commander/native/live.lm2 | 242 | pointer | `@c.cJSON` | `last :@char NcTree\field\text((cast: (@c.cJSON) State\data) "lastAuthor")` |
| docs/com.mtk.map/lmx_commander/native/live.lm2 | 273 | pointer | `@c.cJSON` | `remote :@char NcTreeDraft\source\read((cast: (@c.cJSON) NcTree\State\doc))` |
| docs/com.mtk.map/lmx_commander/native/live.lm2 | 401 | pointer | `@` | `State\overlap := (cast: (@) doc)` |
| docs/com.mtk.map/lmx_commander/native/live.lm2 | 438 | pointer | `@c.cJSON` | `c.cJSON_DeleteItemFromObjectCaseSensitive((cast: (@c.cJSON) State\data) "proposal")` |
| docs/com.mtk.map/lmx_commander/native/live.lm2 | 470 | pointer | `@c.cJSON` | `c.cJSON_Delete((cast: (@c.cJSON) NcTree\State\doc))` |
| docs/com.mtk.map/lmx_commander/native/live.lm2 | 471 | pointer | `@` | `NcTree\State\doc := (cast: (@) doc)` |
| docs/com.mtk.map/lmx_commander/native/live.lm2 | 513 | pointer | `@c.cJSON` | `doc :@c.cJSON (cast: (@c.cJSON) State\overlap)` |
| docs/com.mtk.map/lmx_commander/native/live.lm2 | 561 | pointer | `@c.cJSON` | `return: c.cJSON_GetObjectItemCaseSensitive((cast: (@c.cJSON) State\data) "proposal")` |
| docs/com.mtk.map/lmx_commander/native/live.lm2 | 568 | pointer | `@c.cJSON` | `doc :@c.cJSON (cast: (@c.cJSON) State\data)` |
| docs/com.mtk.map/lmx_commander/native/live.lm2 | 704 | pointer | `@c.cJSON` | `list :@c.cJSON c.cJSON_GetObjectItemCaseSensitive((cast: (@c.cJSON) State\data) "myProposals")` |
| docs/com.mtk.map/lmx_commander/native/machine.lm2 | 131 | pointer | `@char` | `NcShared\State\request := (cast: (@char) c.malloc(65538U))` |
| docs/com.mtk.map/lmx_commander/native/machine.lm2 | 132 | pointer | `@char` | `NcShared\State\response := (cast: (@char) c.malloc(163841U))` |
| docs/com.mtk.map/lmx_commander/native/machine.lm2 | 161 | pointer | `@c.cJSON` | `reply :@c.cJSON (cast: (@c.cJSON) NcShared\State\incoming)` |
| docs/com.mtk.map/lmx_commander/native/machine.lm2 | 169 | pointer | `@c.NmDir` | `return: (cast: (@c.NmDir) p\machine)` |
| docs/com.mtk.map/lmx_commander/native/machine.lm2 | 183 | pointer | `@c.NmDir` | `if: c.nb_changed((cast: (@c.NmDir) p\machine) d)` |
| docs/com.mtk.map/lmx_commander/native/machine.lm2 | 185 | pointer | `@c.NmDir` | `c.nm_drop((cast: (@c.NmDir) p\machine))` |
| docs/com.mtk.map/lmx_commander/native/machine.lm2 | 186 | pointer | `@` | `p\machine := (cast: (@) d)` |
| docs/com.mtk.map/lmx_commander/native/machine.lm2 | 245 | pointer | `@c.NmDir` | `old := (cast: (@c.NmDir) p\machine)` |
| docs/com.mtk.map/lmx_commander/native/machine.lm2 | 309 | pointer | `@c.NmDir` | `d :@c.NmDir (cast: (@c.NmDir) p\machine)` |
| docs/com.mtk.map/lmx_commander/native/machine_term.lm2 | 37 | pointer | `@c.cJSON` | `c.cJSON_Delete((cast: (@c.cJSON) State\choices))` |
| docs/com.mtk.map/lmx_commander/native/machine_term.lm2 | 39 | pointer | `@` | `State\choices := (cast: (@) list)` |
| docs/com.mtk.map/lmx_commander/native/machine_term.lm2 | 56 | pointer | `@c.cJSON` | `list :@c.cJSON (cast: (@c.cJSON) State\choices)` |
| docs/com.mtk.map/lmx_commander/native/machine_term.lm2 | 68 | pointer | `@c.cJSON` | `list :@c.cJSON (cast: (@c.cJSON) State\choices)` |
| docs/com.mtk.map/lmx_commander/native/machine_term.lm2 | 99 | pointer | `@c.VTerm` | `vt :@c.VTerm MixaVTerm.size\fit((cast: (@c.VTerm) State\vt) rows cols)` |
| docs/com.mtk.map/lmx_commander/native/machine_term.lm2 | 102 | pointer | `@` | `State\vt := (cast: (@) vt)` |
| docs/com.mtk.map/lmx_commander/native/machine_term.lm2 | 148 | pointer | `@c.VTerm` | `vt :@c.VTerm (cast: (@c.VTerm) State\vt)` |
| docs/com.mtk.map/lmx_commander/native/machine_term.lm2 | 169 | pointer | `@c.VTerm` | `MixaVTerm.release\close((cast: (@c.VTerm) State\vt))` |
| docs/com.mtk.map/lmx_commander/native/machine_term.lm2 | 172 | pointer | `@c.cJSON` | `c.cJSON_Delete((cast: (@c.cJSON) State\choices))` |
| docs/com.mtk.map/lmx_commander/native/machine_term.lm2 | 227 | pointer | `@c.VTerm` | `vt :@c.VTerm (cast: (@c.VTerm) State\vt)` |
| docs/com.mtk.map/lmx_commander/native/machine_term.lm2 | 310 | pointer | `@char` | `State\pending := (cast: (@char) c.malloc(65536U))` |
| docs/com.mtk.map/lmx_commander/native/machine_term.lm2 | 326 | pointer | `@c.VTerm` | `got :size_t MixaVTerm.transfer\outgoing((cast: (@c.VTerm) State\vt) State\pending + State\used room)` |
| docs/com.mtk.map/lmx_commander/native/machine_term.lm2 | 381 | pointer | `@c.VTerm` | `MixaVTerm.keyboard\send((cast: (@c.VTerm) State\vt) code 0 flags)` |
| docs/com.mtk.map/lmx_commander/native/marks.lm2 | 37 | pointer | `@Book` | `return: (cast: (@Book) State\left)` |
| docs/com.mtk.map/lmx_commander/native/marks.lm2 | 39 | pointer | `@Book` | `return: (cast: (@Book) State\right)` |
| docs/com.mtk.map/lmx_commander/native/marks.lm2 | 41 | pointer | `@Book` | `return: (cast: (@Book) State\farLeft)` |
| docs/com.mtk.map/lmx_commander/native/marks.lm2 | 43 | pointer | `@Book` | `return: (cast: (@Book) State\farRight)` |
| docs/com.mtk.map/lmx_commander/native/marks.lm2 | 49 | pointer | `@Book` | `b := (cast: (@Book) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @Book)))` |
| docs/com.mtk.map/lmx_commander/native/marks.lm2 | 49 | pointer | `@KernelLmx` | `b := (cast: (@Book) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @Book)))` |
| docs/com.mtk.map/lmx_commander/native/marks.lm2 | 165 | pointer | `@@char` | `rows := (cast: (@@char) c.realloc(rows ((cast: (size_t) room) * sizeof(@))))` |
| docs/com.mtk.map/lmx_commander/native/marks.lm2 | 170 | pointer | `@char` | `row :@char (cast: (@char) c.malloc(c.strlen(path) + 2U))` |
| docs/com.mtk.map/lmx_commander/native/marks.lm2 | 375 | pointer | `@CmdFiles.Path` | `saved :@CmdFiles.Path (cast: (@CmdFiles.Path) table[i])` |
| docs/com.mtk.map/lmx_commander/native/marks.lm2 | 384 | pointer | `@CmdFiles.Path` | `saved :@CmdFiles.Path (cast: (@CmdFiles.Path) table[i])` |
| docs/com.mtk.map/lmx_commander/native/marks.lm2 | 412 | pointer | `@CmdFiles.Path` | `p :@CmdFiles.Path (cast: (@CmdFiles.Path) State\path)` |
| docs/com.mtk.map/lmx_commander/native/marks.lm2 | 464 | pointer | `@char` | `State\target := (cast: (@char) c.malloc(8192U))` |
| docs/com.mtk.map/lmx_commander/native/marks.lm2 | 467 | pointer | `@char` | `State\source := (cast: (@char) c.malloc(8192U))` |
| docs/com.mtk.map/lmx_commander/native/marks.lm2 | 475 | pointer | `@@` | `State\expected := (cast: (@@) c.calloc(width sizeof(@)))` |
| docs/com.mtk.map/lmx_commander/native/marks.lm2 | 661 | pointer | `@CmdFiles.Path` | `p :@CmdFiles.Path (cast: (@CmdFiles.Path) State\path)` |
| docs/com.mtk.map/lmx_commander/native/operations.lm2 | 62 | pointer | `@Path` | `up :@Path (cast: (@Path) p\up)` |
| docs/com.mtk.map/lmx_commander/native/operations.lm2 | 78 | pointer | `@Path` | `p :@Path (cast: (@Path) Pool\frames)` |
| docs/com.mtk.map/lmx_commander/native/operations.lm2 | 80 | pointer | `@Path` | `p := (cast: (@Path) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @Path)))` |
| docs/com.mtk.map/lmx_commander/native/operations.lm2 | 80 | pointer | `@KernelLmx` | `p := (cast: (@Path) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @Path)))` |
| docs/com.mtk.map/lmx_commander/native/operations.lm2 | 89 | pointer | `@char` | `p\source := (cast: (@char) c.calloc(512U 1U))` |
| docs/com.mtk.map/lmx_commander/native/operations.lm2 | 99 | pointer | `@Stream` | `f :@Stream (cast: (@Stream) Pool\streams)` |
| docs/com.mtk.map/lmx_commander/native/operations.lm2 | 101 | pointer | `@Stream` | `f := (cast: (@Stream) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @Stream)))` |
| docs/com.mtk.map/lmx_commander/native/operations.lm2 | 101 | pointer | `@KernelLmx` | `f := (cast: (@Stream) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @Stream)))` |
| docs/com.mtk.map/lmx_commander/native/operations.lm2 | 108 | pointer | `@char` | `f\work := (cast: (@char) c.calloc(64U 1U))` |
| docs/com.mtk.map/lmx_commander/native/operations.lm2 | 179 | pointer | `@c.CmdFsStat` | `old :@c.CmdFsStat (cast: (@c.CmdFsStat) p\entry)` |
| docs/com.mtk.map/lmx_commander/native/operations.lm2 | 222 | pointer | `@c.CmdFsStat` | `s :@c.CmdFsStat (cast: (@c.CmdFsStat) p\entry)` |
| docs/com.mtk.map/lmx_commander/native/operations.lm2 | 226 | pointer | `@Path` | `up :@Path (cast: (@Path) p\up)` |
| docs/com.mtk.map/lmx_commander/native/operations.lm2 | 227 | pointer | `@c.CmdFsStat` | `parent :@c.CmdFsStat (cast: (@c.CmdFsStat) up\entry)` |
| docs/com.mtk.map/lmx_commander/native/operations.lm2 | 357 | pointer | `@c.CmdFsStat` | `s :@c.CmdFsStat (cast: (@c.CmdFsStat) p\entry)` |
| docs/com.mtk.map/lmx_commander/native/operations.lm2 | 410 | pointer | `@Path` | `p :@Path (cast: (@Path) CmdFiles\State\path)` |
| docs/com.mtk.map/lmx_commander/native/operations.lm2 | 414 | pointer | `@char` | `CmdFiles\State\names := (cast: (@char) c.calloc(33U 4096U))` |
| docs/com.mtk.map/lmx_commander/native/operations.lm2 | 421 | pointer | `@Path` | `p := (cast: (@Path) p\up)` |
| docs/com.mtk.map/lmx_commander/native/operations.lm2 | 436 | pointer | `@Path` | `p := (cast: (@Path) p\up)` |
| docs/com.mtk.map/lmx_commander/native/operations.lm2 | 442 | pointer | `@Path` | `p :@Path (cast: (@Path) CmdFiles\State\path)` |
| docs/com.mtk.map/lmx_commander/native/operations.lm2 | 444 | pointer | `@Stream` | `CmdFiles\io\release(p (cast: (@Stream) CmdFiles\State\stream))` |
| docs/com.mtk.map/lmx_commander/native/operations.lm2 | 597 | pointer | `@Stream` | `stream :@Stream (cast: (@Stream) CmdFiles\State\stream)` |
| docs/com.mtk.map/lmx_commander/native/operations.lm2 | 686 | pointer | `@Stream` | `stream :@Stream (cast: (@Stream) CmdFiles\State\stream)` |
| docs/com.mtk.map/lmx_commander/native/operations.lm2 | 712 | pointer | `@Stream` | `stream :@Stream (cast: (@Stream) CmdFiles\State\stream)` |
| docs/com.mtk.map/lmx_commander/native/operations.lm2 | 737 | pointer | `@char` | `CmdFiles\State\buffer := (cast: (@char) c.malloc(65536U))` |
| docs/com.mtk.map/lmx_commander/native/operations.lm2 | 750 | pointer | `@Path` | `CmdFiles\io\release((cast: (@Path) CmdFiles\State\path) (cast: (@Stream) CmdFiles\State\stream))` |
| docs/com.mtk.map/lmx_commander/native/operations.lm2 | 750 | pointer | `@Stream` | `CmdFiles\io\release((cast: (@Path) CmdFiles\State\path) (cast: (@Stream) CmdFiles\State\stream))` |
| docs/com.mtk.map/lmx_commander/native/operations.lm2 | 761 | pointer | `@Path` | `if: CmdFiles\node\skip((cast: (@Path) CmdFiles\State\path)) = 0` |
| docs/com.mtk.map/lmx_commander/native/operations.lm2 | 792 | pointer | `@Path` | `p :@Path (cast: (@Path) CmdFiles\State\path)` |
| docs/com.mtk.map/lmx_commander/native/pdf_plan.lm2 | 109 | pointer | `@int` | `buf :@int (cast: (@int) c.realloc(State\items (cast: (size_t) size) * 2U * sizeof(int)))` |
| docs/com.mtk.map/lmx_commander/native/pdf_plan.lm2 | 119 | pointer | `@int` | `buf :@int (cast: (@int) c.malloc((cast: (size_t) (6 + count)) * sizeof(int)))` |
| docs/com.mtk.map/lmx_commander/native/pdf_plan.lm2 | 136 | pointer | `@@int` | `State\versions := (cast: (@@int) c.calloc(129U sizeof(@)))` |
| docs/com.mtk.map/lmx_commander/native/pdf_plan.lm2 | 424 | pointer | `@int` | `chosen := (cast: (@int) c.malloc((cast: (size_t) n) * sizeof(int)))` |
| docs/com.mtk.map/lmx_commander/native/pdf_plan.lm2 | 460 | pointer | `@@char` | `names :@@char (cast: (@@char) c.realloc(State\paths room * sizeof(@)))` |
| docs/com.mtk.map/lmx_commander/native/pdf_plan.lm2 | 464 | pointer | `@@` | `inputs :@@ (cast: (@@) c.realloc(State\sources room * sizeof(@)))` |
| docs/com.mtk.map/lmx_commander/native/pdf_plan.lm2 | 468 | pointer | `@int` | `refs :@int (cast: (@int) c.realloc(State\refs room * sizeof(int)))` |
| docs/com.mtk.map/lmx_commander/native/pdf_plan.lm2 | 492 | pointer | `@char` | `visited :@char (cast: (@char) c.calloc((cast: (size_t) State\files) 1U))` |
| docs/com.mtk.map/lmx_commander/native/pdf_ui.lm2 | 67 | pointer | `@NcWindow.Page` | `return: (cast: (@NcWindow.Page) State\picker)` |
| docs/com.mtk.map/lmx_commander/native/pdf_ui.lm2 | 92 | pointer | `@char` | `State\line := (cast: (@char) c.calloc(4096U 1U))` |
| docs/com.mtk.map/lmx_commander/native/pdf_ui.lm2 | 93 | pointer | `@char` | `State\msg := (cast: (@char) c.calloc(1024U 1U))` |
| docs/com.mtk.map/lmx_commander/native/pdf_view.lm2 | 95 | pointer | `@uint` | `out :@uint (cast: (@uint) c.calloc((cast: (size_t) (pw * ph)) sizeof(uint)))` |
| docs/com.mtk.map/lmx_commander/native/pdf_view.lm2 | 155 | pointer | `@int` | `State\keys := (cast: (@int) c.calloc(32U sizeof(int)))` |
| docs/com.mtk.map/lmx_commander/native/qr_editor.lm2 | 141 | pointer | `@char` | `State\payload := (cast: (@char) c.malloc(7090U))` |
| docs/com.mtk.map/lmx_commander/native/qr_editor.lm2 | 162 | pointer | `@NcQrLink.Range` | `return: (cast: (@NcQrLink.Range) State\link)` |
| docs/com.mtk.map/lmx_commander/native/qr_editor.lm2 | 177 | pointer | `@NcQrLink.Range` | `NcQrLink.control\close((cast: (@NcQrLink.Range) State\link))` |
| docs/com.mtk.map/lmx_commander/native/qr_editor.lm2 | 231 | pointer | `@char` | `copy :@char (cast: (@char) c.malloc((cast: (size_t) size) + 1U))` |
| docs/com.mtk.map/lmx_commander/native/qr_pair.lm2 | 21 | pointer | `@NcWindow.Page` | `return: (cast: (@NcWindow.Page) State\home)` |
| docs/com.mtk.map/lmx_commander/native/qr_pair.lm2 | 38 | pointer | `@NcWindow.Page` | `NcWindow.chat\close((cast: (@NcWindow.Page) State\chat))` |
| docs/com.mtk.map/lmx_commander/native/qr_pair.lm2 | 262 | pointer | `@c.FILE` | `f :@c.FILE (cast: (@c.FILE) NcTableFile.input\csv(path))` |
| docs/com.mtk.map/lmx_commander/native/qr_pair.lm2 | 269 | pointer | `@byte` | `bytes[0] := (cast: (@byte) c.malloc(need + 1U))` |
| docs/com.mtk.map/lmx_commander/native/qr_photo.lm2 | 63 | pointer | `@byte` | `raw :@byte (cast: (@byte) d\payload)` |
| docs/com.mtk.map/lmx_commander/native/qr_photo.lm2 | 103 | pointer | `@char` | `State\text := (cast: (@char) d\payload)` |
| docs/com.mtk.map/lmx_commander/native/qr_photo.lm2 | 123 | pointer | `@int` | `State\points := (cast: (@int) c.calloc((cast: (size_t) n) (18U * sizeof(int))))` |
| docs/com.mtk.map/lmx_commander/native/qr_photo.lm2 | 124 | pointer | `@c.NcQrCode` | `State\code := (cast: (@c.NcQrCode) c.malloc(sizeof(c.NcQrCode)))` |
| docs/com.mtk.map/lmx_commander/native/qr_photo.lm2 | 125 | pointer | `@c.NcQrData` | `State\data := (cast: (@c.NcQrData) c.malloc(sizeof(c.NcQrData)))` |
| docs/com.mtk.map/lmx_commander/native/qr_photo.lm2 | 262 | pointer | `@uint` | `buffer :@uint (cast: (@uint) c.realloc(State\paint (cast: (size_t) (pw * ph * 4))))` |
| docs/com.mtk.map/lmx_commander/native/qr_ui.lm2 | 66 | pointer | `@char` | `State\input := (cast: (@char) c.calloc(4096U 1U))` |
| docs/com.mtk.map/lmx_commander/native/qr_ui.lm2 | 164 | pointer | `@byte` | `data := (cast: (@byte) NcQrPhoto\State\text)` |
| docs/com.mtk.map/lmx_commander/native/recovery.lm2 | 81 | pointer | `@c.cJSON` | `other :@char NcTreeDraft\source\read((cast: (@c.cJSON) NcTree\State\doc))` |
| docs/com.mtk.map/lmx_commander/native/rename_plan.lm2 | 24 | pointer | `@NcSheet.Book` | `return: (cast: (@NcSheet.Book) State\sheet)` |
| docs/com.mtk.map/lmx_commander/native/rename_plan.lm2 | 28 | pointer | `@NcGrid.View` | `return: (cast: (@NcGrid.View) State\grid)` |
| docs/com.mtk.map/lmx_commander/native/rename_plan.lm2 | 43 | pointer | `@@char` | `list :@@char (cast: (@@char) c.realloc(State\skipped (cast: (size_t) size) * sizeof(@)))` |
| docs/com.mtk.map/lmx_commander/native/rename_plan.lm2 | 49 | pointer | `@char` | `line :@char (cast: (@char) c.malloc(room))` |
| docs/com.mtk.map/lmx_commander/native/rename_plan.lm2 | 353 | other | `c.wchar_t` | `letter := (cast: (c.wchar_t) c.towupper(letter))` |
| docs/com.mtk.map/lmx_commander/native/rename_plan.lm2 | 355 | other | `c.wchar_t` | `letter := (cast: (c.wchar_t) c.towlower(letter))` |
| docs/com.mtk.map/lmx_commander/native/rename_plan.lm2 | 490 | pointer | `@char` | `replacement :@char (cast: (@char) c.malloc(n + c.strlen(target) + 1U))` |
| docs/com.mtk.map/lmx_commander/native/rename_ui.lm2 | 49 | pointer | `@char` | `State\line := (cast: (@char) c.calloc(4096U 1U))` |
| docs/com.mtk.map/lmx_commander/native/rename_ui.lm2 | 50 | pointer | `@char` | `State\part := (cast: (@char) c.calloc(4096U 1U))` |
| docs/com.mtk.map/lmx_commander/native/revisions.lm2 | 25 | pointer | `@c.cJSON` | `c.cJSON_Delete((cast: (@c.cJSON) State\page))` |
| docs/com.mtk.map/lmx_commander/native/revisions.lm2 | 26 | pointer | `@c.cJSON` | `c.cJSON_Delete((cast: (@c.cJSON) State\version))` |
| docs/com.mtk.map/lmx_commander/native/revisions.lm2 | 39 | pointer | `@c.cJSON` | `c.cJSON_Delete((cast: (@c.cJSON) State\version))` |
| docs/com.mtk.map/lmx_commander/native/revisions.lm2 | 44 | pointer | `@c.cJSON` | `mask :int NcShared\number\get((cast: (@c.cJSON) NcLive\State\data) "mask" 15)` |
| docs/com.mtk.map/lmx_commander/native/revisions.lm2 | 75 | pointer | `@c.cJSON` | `c.cJSON_Delete((cast: (@c.cJSON) State\page))` |
| docs/com.mtk.map/lmx_commander/native/revisions.lm2 | 76 | pointer | `@` | `State\page := (cast: (@) doc)` |
| docs/com.mtk.map/lmx_commander/native/revisions.lm2 | 79 | pointer | `@c.cJSON` | `c.cJSON_Delete((cast: (@c.cJSON) State\version))` |
| docs/com.mtk.map/lmx_commander/native/revisions.lm2 | 80 | pointer | `@` | `State\version := (cast: (@) doc)` |
| docs/com.mtk.map/lmx_commander/native/revisions.lm2 | 113 | pointer | `@c.cJSON` | `return: c.cJSON_GetObjectItemCaseSensitive((cast: (@c.cJSON) State\page) "revisions")` |
| docs/com.mtk.map/lmx_commander/native/revisions.lm2 | 160 | pointer | `@c.cJSON` | `text :@char NcTree\field\text((cast: (@c.cJSON) State\version) "text")` |
| docs/com.mtk.map/lmx_commander/native/revisions.lm2 | 209 | pointer | `@c.cJSON` | `version :@c.cJSON (cast: (@c.cJSON) State\version)` |
| docs/com.mtk.map/lmx_commander/native/revisions.lm2 | 286 | pointer | `@c.cJSON` | `version :@c.cJSON (cast: (@c.cJSON) State\version)` |
| docs/com.mtk.map/lmx_commander/native/script.lm2 | 36 | pointer | `@char` | `bytes :@char (cast: (@char) Memory\bytes\allocate(count + 1U))` |
| docs/com.mtk.map/lmx_commander/native/script.lm2 | 75 | pointer | `@StaticValue` | `result :@StaticValue (cast: (@StaticValue) Arena\arena_count_alignment\allocate(arena sizeof(StaticValue) sys.alignof(StaticValue)))` |
| docs/com.mtk.map/lmx_commander/native/script.lm2 | 116 | pointer | `@KernelLmx` | `text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena bytes count))` |
| docs/com.mtk.map/lmx_commander/native/script.lm2 | 148 | pointer | `@ExecutorSettingsFields` | `settings :@ExecutorSettingsFields (cast: (@ExecutorSettingsFields) launch\storage)` |
| docs/com.mtk.map/lmx_commander/native/script.lm2 | 152 | pointer | `@@` | `words :@@ (cast: (@@) args\storage)` |
| docs/com.mtk.map/lmx_commander/native/script.lm2 | 153 | pointer | `@KernelLmx` | `arg :@KernelLmx (cast: (@KernelLmx) words[1])` |
| docs/com.mtk.map/lmx_commander/native/script.lm2 | 163 | pointer | `@KernelLmx` | `arg := (cast: (@KernelLmx) words[2])` |
| docs/com.mtk.map/lmx_commander/native/script.lm2 | 168 | pointer | `@char` | `text :@char (cast: (@char) arg\storage)` |
| docs/com.mtk.map/lmx_commander/native/script.lm2 | 171 | pointer | `@char` | `path :@char (cast: (@char) Memory\count_size\allocate(length(arg) + 1U 1U))` |
| docs/com.mtk.map/lmx_commander/native/sessions.lm2 | 75 | pointer | `@@char` | `env :@@char (cast: (@@char) c.nc_environ)` |
| docs/com.mtk.map/lmx_commander/native/sessions.lm2 | 129 | pointer | `@char` | `return: c.execl(selfExe selfExe (cast: (@char) 0))` |
| docs/com.mtk.map/lmx_commander/native/sessions.lm2 | 130 | pointer | `@char` | `return: c.execl(selfExe selfExe "--run" cmd (cast: (@char) 0))` |
| docs/com.mtk.map/lmx_commander/native/sessions.lm2 | 131 | pointer | `@char` | `return: c.execl("/bin/sh" "sh" "-c" cmd (cast: (@char) 0))` |
| docs/com.mtk.map/lmx_commander/native/sessions.lm2 | 292 | pointer | `@Job` | `return: (cast: (@Job) table[pos])` |
| docs/com.mtk.map/lmx_commander/native/sessions.lm2 | 311 | pointer | `@@` | `table := (cast: (@@) c.calloc(17U sizeof(@)))` |
| docs/com.mtk.map/lmx_commander/native/sessions.lm2 | 317 | pointer | `@Job` | `record := (cast: (@Job) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @Job)))` |
| docs/com.mtk.map/lmx_commander/native/sessions.lm2 | 317 | pointer | `@KernelLmx` | `record := (cast: (@Job) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @Job)))` |
| docs/com.mtk.map/lmx_commander/native/sessions.lm2 | 330 | pointer | `@@char` | `history := (cast: (@@char) c.calloc(512U sizeof(@)))` |
| docs/com.mtk.map/lmx_commander/native/sessions.lm2 | 337 | pointer | `@char` | `target :@char (cast: (@char) c.malloc(lengthOfLine + 1U))` |
| docs/com.mtk.map/lmx_commander/native/sessions.lm2 | 362 | pointer | `@char` | `line := (cast: (@char) c.malloc(4097U))` |
| docs/com.mtk.map/lmx_commander/native/sessions.lm2 | 529 | pointer | `@` | `record\vt := (cast: (@) MixaVTerm\size\fit(0 rows cols))` |
| docs/com.mtk.map/lmx_commander/native/sessions.lm2 | 535 | pointer | `@char` | `record\label := (cast: (@char) c.malloc(labelSize))` |
| docs/com.mtk.map/lmx_commander/native/sessions.lm2 | 536 | pointer | `@char` | `record\pending := (cast: (@char) c.malloc(65536U))` |
| docs/com.mtk.map/lmx_commander/native/sessions.lm2 | 541 | pointer | `@c.VTerm` | `record\ssh := c.nc_ssh_new(cmd + 6 (cast: (@c.VTerm) record\vt))` |
| docs/com.mtk.map/lmx_commander/native/sessions.lm2 | 559 | pointer | `@c.VTerm` | `MixaVTerm\release\close((cast: (@c.VTerm) record\vt))` |
| docs/com.mtk.map/lmx_commander/native/sessions.lm2 | 591 | pointer | `@c.VTerm` | `got :size_t MixaVTerm\transfer\outgoing((cast: (@c.VTerm) record\vt) record\pending + record\used room)` |
| docs/com.mtk.map/lmx_commander/native/sessions.lm2 | 645 | pointer | `@c.VTerm` | `MixaVTerm\keyboard\send((cast: (@c.VTerm) record\vt) key scalar flags)` |
| docs/com.mtk.map/lmx_commander/native/sessions.lm2 | 712 | pointer | `@c.VTerm` | `MixaVTerm\cursor\read((cast: (@c.VTerm) record\vt) @y @x)` |
| docs/com.mtk.map/lmx_commander/native/sessions.lm2 | 720 | pointer | `@c.VTerm` | `MixaVTerm\cursor\read((cast: (@c.VTerm) record\vt) @y @x)` |
| docs/com.mtk.map/lmx_commander/native/sessions.lm2 | 728 | pointer | `@char` | `NcSessions\Book\scratch := (cast: (@char) c.malloc(16384U))` |
| docs/com.mtk.map/lmx_commander/native/sessions.lm2 | 746 | pointer | `@c.VTerm` | `got :size_t MixaVTerm\line\read((cast: (@c.VTerm) record\vt) row record\width out 16383U)` |
| docs/com.mtk.map/lmx_commander/native/sessions.lm2 | 764 | pointer | `@c.VTerm` | `MixaVTerm\size\fit((cast: (@c.VTerm) record\vt) rows cols)` |
| docs/com.mtk.map/lmx_commander/native/sessions.lm2 | 814 | pointer | `@c.VTerm` | `MixaVTerm\transfer\received((cast: (@c.VTerm) record\vt) chunk (cast: (size_t) n))` |
| docs/com.mtk.map/lmx_commander/native/sessions.lm2 | 863 | pointer | `@c.VTerm` | `MixaVTerm\size\fit((cast: (@c.VTerm) record\vt) rows cols)` |
| docs/com.mtk.map/lmx_commander/native/shared.lm2 | 76 | pointer | `@char` | `return: c.execl(exe exe mode State\remote State\port (cast: (@char) 0))` |
| docs/com.mtk.map/lmx_commander/native/shared.lm2 | 82 | pointer | `@char` | `return: c.execl(exe exe (cast: (@char) 0))` |
| docs/com.mtk.map/lmx_commander/native/shared.lm2 | 160 | pointer | `@c.cJSON` | `c.cJSON_Delete((cast: (@c.cJSON) State\document))` |
| docs/com.mtk.map/lmx_commander/native/shared.lm2 | 161 | pointer | `@c.cJSON` | `c.cJSON_Delete((cast: (@c.cJSON) State\roster))` |
| docs/com.mtk.map/lmx_commander/native/shared.lm2 | 215 | pointer | `@char` | `State\request := (cast: (@char) c.malloc(256U))` |
| docs/com.mtk.map/lmx_commander/native/shared.lm2 | 216 | pointer | `@char` | `State\response := (cast: (@char) c.malloc(163841U))` |
| docs/com.mtk.map/lmx_commander/native/shared.lm2 | 317 | pointer | `@` | `State\roster := (cast: (@) data)` |
| docs/com.mtk.map/lmx_commander/native/shared.lm2 | 328 | pointer | `@` | `State\document := (cast: (@) data)` |
| docs/com.mtk.map/lmx_commander/native/shared.lm2 | 387 | pointer | `@` | `State\incoming := (cast: (@) data)` |
| docs/com.mtk.map/lmx_commander/native/shared.lm2 | 457 | pointer | `@c.cJSON` | `roster :@c.cJSON c.cJSON_GetObjectItemCaseSensitive((cast: (@c.cJSON) State\roster) "members")` |
| docs/com.mtk.map/lmx_commander/native/shared.lm2 | 471 | pointer | `@c.cJSON` | `doc :@c.cJSON (cast: (@c.cJSON) State\document)` |
| docs/com.mtk.map/lmx_commander/native/shared.lm2 | 552 | pointer | `@c.cJSON` | `cells :@c.cJSON c.cJSON_GetObjectItemCaseSensitive((cast: (@c.cJSON) State\document) "cells")` |
| docs/com.mtk.map/lmx_commander/native/shared_file.lm2 | 65 | pointer | `@CmdFiles.Path` | `CmdFiles\frame\close((cast: (@CmdFiles.Path) State\before))` |
| docs/com.mtk.map/lmx_commander/native/shared_file.lm2 | 78 | pointer | `@CmdFiles.Path` | `CmdFiles\io\release((cast: (@CmdFiles.Path) State\file) (cast: (@CmdFiles.Stream) State\io))` |
| docs/com.mtk.map/lmx_commander/native/shared_file.lm2 | 78 | pointer | `@CmdFiles.Stream` | `CmdFiles\io\release((cast: (@CmdFiles.Path) State\file) (cast: (@CmdFiles.Stream) State\io))` |
| docs/com.mtk.map/lmx_commander/native/shared_file.lm2 | 86 | pointer | `@char` | `State\name := (cast: (@char) c.calloc(8192U 1U))` |
| docs/com.mtk.map/lmx_commander/native/shared_file.lm2 | 122 | pointer | `@CmdFiles.Path` | `p :@CmdFiles.Path (cast: (@CmdFiles.Path) State\file)` |
| docs/com.mtk.map/lmx_commander/native/shared_file.lm2 | 125 | pointer | `@CmdFiles.Stream` | `CmdFiles\io\release(p (cast: (@CmdFiles.Stream) State\io))` |
| docs/com.mtk.map/lmx_commander/native/shared_file.lm2 | 155 | pointer | `@c.CmdFsStat` | `info :@c.CmdFsStat (cast: (@c.CmdFsStat) p\entry)` |
| docs/com.mtk.map/lmx_commander/native/shared_file.lm2 | 160 | pointer | `@char` | `State\upload := (cast: (@char) c.calloc(33U 1U))` |
| docs/com.mtk.map/lmx_commander/native/shared_file.lm2 | 177 | pointer | `@CmdFiles.Path` | `p :@CmdFiles.Path (cast: (@CmdFiles.Path) State\file)` |
| docs/com.mtk.map/lmx_commander/native/shared_file.lm2 | 184 | pointer | `@CmdFiles.Path` | `old :@CmdFiles.Path (cast: (@CmdFiles.Path) State\before)` |
| docs/com.mtk.map/lmx_commander/native/shared_file.lm2 | 185 | pointer | `@CmdFiles.Path` | `p :@CmdFiles.Path (cast: (@CmdFiles.Path) State\file)` |
| docs/com.mtk.map/lmx_commander/native/shared_file.lm2 | 188 | pointer | `@CmdFiles.Path` | `p :@CmdFiles.Path (cast: (@CmdFiles.Path) State\file)` |
| docs/com.mtk.map/lmx_commander/native/shared_file.lm2 | 189 | pointer | `@CmdFiles.Stream` | `f :@CmdFiles.Stream (cast: (@CmdFiles.Stream) State\io)` |
| docs/com.mtk.map/lmx_commander/native/shared_file.lm2 | 227 | pointer | `@CmdFiles.Stream` | `f :@CmdFiles.Stream (cast: (@CmdFiles.Stream) State\io)` |
| docs/com.mtk.map/lmx_commander/native/shared_file.lm2 | 262 | pointer | `@CmdFiles.Stream` | `f :@CmdFiles.Stream (cast: (@CmdFiles.Stream) State\io)` |
| docs/com.mtk.map/lmx_commander/native/shared_file.lm2 | 269 | pointer | `@byte` | `State\crc := (cast: (uint) c.mz_crc32(State\crc (cast: (@byte) data) (cast: (size_t) n)))` |
| docs/com.mtk.map/lmx_commander/native/shared_file.lm2 | 335 | pointer | `@byte` | `State\crc := (cast: (uint) c.mz_crc32(State\crc (cast: (@byte) @raw[0]) (cast: (size_t) n)))` |
| docs/com.mtk.map/lmx_commander/native/shared_search.lm2 | 32 | pointer | `@c.cJSON` | `c.cJSON_Delete((cast: (@c.cJSON) State\report))` |
| docs/com.mtk.map/lmx_commander/native/shared_search.lm2 | 82 | pointer | `@char` | `State\query := (cast: (@char) c.calloc(1280U 1U))` |
| docs/com.mtk.map/lmx_commander/native/shared_search.lm2 | 169 | pointer | `@c.cJSON` | `return: c.cJSON_GetObjectItemCaseSensitive((cast: (@c.cJSON) State\report) "skipped")` |
| docs/com.mtk.map/lmx_commander/native/shared_search.lm2 | 178 | pointer | `@c.cJSON` | `nodes :@c.cJSON c.cJSON_GetObjectItemCaseSensitive((cast: (@c.cJSON) State\report) "skippedAt")` |
| docs/com.mtk.map/lmx_commander/native/shared_search.lm2 | 201 | pointer | `@c.cJSON` | `c.cJSON_Delete((cast: (@c.cJSON) NcTree\State\doc))` |
| docs/com.mtk.map/lmx_commander/native/shared_search.lm2 | 202 | pointer | `@` | `NcTree\State\doc := (cast: (@) doc)` |
| docs/com.mtk.map/lmx_commander/native/shared_search.lm2 | 220 | pointer | `@` | `State\report := (cast: (@) doc)` |
| docs/com.mtk.map/lmx_commander/native/ssh.lm2 | 166 | pointer | `@c.VTerm` | `MixaVTerm\transfer\received((cast: (@c.VTerm) record\vt) chunk (cast: (size_t) rc))` |
| docs/com.mtk.map/lmx_commander/native/ssh_ui.lm2 | 153 | pointer | `@Page` | `view :@Page (cast: (@Page) State\overlay)` |
| docs/com.mtk.map/lmx_commander/native/ssh_ui.lm2 | 178 | pointer | `@Page` | `viewPage :@Page (cast: (@Page) State\overlay)` |
| docs/com.mtk.map/lmx_commander/native/switcher.lm2 | 36 | pointer | `@int` | `keys :@int (cast: (@int) c.realloc(Store\order (cast: (size_t) (room + 16)) * sizeof(int)))` |
| docs/com.mtk.map/lmx_commander/native/switcher.lm2 | 40 | pointer | `@@char` | `paths := (cast: (@@char) c.realloc(paths (cast: (size_t) room) * sizeof(@)))` |
| docs/com.mtk.map/lmx_commander/native/switcher.lm2 | 108 | pointer | `@int` | `keys := (cast: (@int) c.calloc(16U sizeof(int)))` |
| docs/com.mtk.map/lmx_commander/native/table_ui.lm2 | 110 | pointer | `@File` | `return: (cast: (@File) s\doc)` |
| docs/com.mtk.map/lmx_commander/native/table_ui.lm2 | 118 | pointer | `@Book` | `return: (cast: (@Book) f\book)` |
| docs/com.mtk.map/lmx_commander/native/table_ui.lm2 | 125 | pointer | `@View` | `return: (cast: (@View) s\grid)` |
| docs/com.mtk.map/lmx_commander/native/table_ui.lm2 | 130 | pointer | `@Panel` | `return: (cast: (@Panel) p\tables)` |
| docs/com.mtk.map/lmx_commander/native/table_ui.lm2 | 176 | pointer | `@Book` | `d :@Book (cast: (@Book) f\book)` |
| docs/com.mtk.map/lmx_commander/native/table_ui.lm2 | 181 | pointer | `@File` | `f :@File (cast: (@File) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @File)))` |
| docs/com.mtk.map/lmx_commander/native/table_ui.lm2 | 181 | pointer | `@KernelLmx` | `f :@File (cast: (@File) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @File)))` |
| docs/com.mtk.map/lmx_commander/native/table_ui.lm2 | 188 | pointer | `@File` | `f :@File (cast: (@File) Desk\first)` |
| docs/com.mtk.map/lmx_commander/native/table_ui.lm2 | 192 | pointer | `@File` | `f := (cast: (@File) Desk\second)` |
| docs/com.mtk.map/lmx_commander/native/table_ui.lm2 | 287 | pointer | `@Panel` | `s :@Panel (cast: (@Panel) p\tableCache)` |
| docs/com.mtk.map/lmx_commander/native/table_ui.lm2 | 289 | pointer | `@Panel` | `s := (cast: (@Panel) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @Panel)))` |
| docs/com.mtk.map/lmx_commander/native/table_ui.lm2 | 289 | pointer | `@KernelLmx` | `s := (cast: (@Panel) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @Panel)))` |
| docs/com.mtk.map/lmx_commander/native/table_ui.lm2 | 297 | pointer | `@char` | `s\line := (cast: (@char) c.calloc(4096U 1U))` |
| docs/com.mtk.map/lmx_commander/native/table_ui.lm2 | 298 | pointer | `@char` | `s\info := (cast: (@char) c.calloc(1024U 1U))` |
| docs/com.mtk.map/lmx_commander/native/table_ui.lm2 | 299 | pointer | `@char` | `s\stats := (cast: (@char) c.calloc(512U 1U))` |
| docs/com.mtk.map/lmx_commander/native/table_ui.lm2 | 340 | pointer | `@char` | `sum :@char (cast: (@char) @sumSpace)` |
| docs/com.mtk.map/lmx_commander/native/table_ui.lm2 | 342 | pointer | `@char` | `avg :@char (cast: (@char) @avgSpace)` |
| docs/com.mtk.map/lmx_commander/native/table_ui.lm2 | 344 | pointer | `@char` | `lo :@char (cast: (@char) @loSpace)` |
| docs/com.mtk.map/lmx_commander/native/table_ui.lm2 | 346 | pointer | `@char` | `hi :@char (cast: (@char) @hiSpace)` |
| docs/com.mtk.map/lmx_commander/native/table_ui.lm2 | 425 | pointer | `@char` | `data :@char (cast: (@char) @dataSpace)` |
| docs/com.mtk.map/lmx_commander/native/table_ui.lm2 | 548 | pointer | `@char` | `buf :@char (cast: (@char) @bufSpace)` |
| docs/com.mtk.map/lmx_commander/native/table_ui.lm2 | 610 | pointer | `@Book` | `d :@Book (cast: (@Book) Desk\pasted)` |
| docs/com.mtk.map/lmx_commander/native/table_ui.lm2 | 611 | pointer | `@View` | `v :@View (cast: (@View) Desk\block)` |
| docs/com.mtk.map/lmx_commander/native/table_ui.lm2 | 701 | pointer | `@@char` | `all :@@char (cast: (@@char) c.realloc(s\filters (cast: (size_t) (s\rules + 1)) * sizeof(@)))` |
| docs/com.mtk.map/lmx_commander/native/table_ui.lm2 | 956 | pointer | `@char` | `a :@char (cast: (@char) @aSpace)` |
| docs/com.mtk.map/lmx_commander/native/table_ui.lm2 | 957 | pointer | `@char` | `b :@char (cast: (@char) @bSpace)` |
| docs/com.mtk.map/lmx_commander/native/table_ui.lm2 | 1002 | pointer | `@char` | `typed := (cast: (@char) c.malloc(c.strlen(text) + 2U))` |
| docs/com.mtk.map/lmx_commander/native/table_ui.lm2 | 1096 | pointer | `@char` | `next :@char (cast: (@char) c.realloc(s\line (cast: (size_t) size)))` |
| docs/com.mtk.map/lmx_commander/native/table_ui.lm2 | 1148 | pointer | `@char` | `next :@char (cast: (@char) c.realloc(s\undo (cast: (size_t) size)))` |
| docs/com.mtk.map/lmx_commander/native/table_ui.lm2 | 1292 | pointer | `@char` | `s\base := (cast: (@char) c.malloc((cast: (size_t) ((d\cells + 7) / 8))))` |
| docs/com.mtk.map/lmx_commander/native/table_ui.lm2 | 1531 | pointer | `@char` | `types :@char (cast: (@char) c.realloc(f\types (cast: (size_t) d\columns)))` |
| docs/com.mtk.map/lmx_commander/native/table_ui.lm2 | 1972 | pointer | `@char` | `text :@char (cast: (@char) @space)` |
| docs/com.mtk.map/lmx_commander/native/table_ui.lm2 | 2240 | pointer | `@char` | `buf :@char (cast: (@char) @scratch)` |
| docs/com.mtk.map/lmx_commander/native/table_ui.lm2 | 2242 | pointer | `@char` | `digits :@char (cast: (@char) @amount)` |
| docs/com.mtk.map/lmx_commander/native/table_ui.lm2 | 2315 | pointer | `@char` | `text :@char (cast: (@char) @space)` |
| docs/com.mtk.map/lmx_commander/native/table_ui.lm2 | 2329 | pointer | `@char` | `code :@char (cast: (@char) @codeSpace)` |
| docs/com.mtk.map/lmx_commander/native/text.lm2 | 75 | pointer | `@int` | `larger :@int (cast: (@int) c.realloc(Changes\list (cast: (size_t) cap) * sizeof(int)))` |
| docs/com.mtk.map/lmx_commander/native/text.lm2 | 97 | pointer | `@CmdFiles.Path` | `return: (cast: (@CmdFiles.Path) State\source)` |
| docs/com.mtk.map/lmx_commander/native/text.lm2 | 100 | pointer | `@CmdFiles.Path` | `return: (cast: (@CmdFiles.Path) State\alternate)` |
| docs/com.mtk.map/lmx_commander/native/text.lm2 | 131 | pointer | `@c.CmdFsStat` | `info :@c.CmdFsStat (cast: (@c.CmdFsStat) p\entry)` |
| docs/com.mtk.map/lmx_commander/native/text.lm2 | 168 | pointer | `@CmdFiles.Stream` | `CmdFiles\io\release(files\target() (cast: (@CmdFiles.Stream) State\pending))` |
| docs/com.mtk.map/lmx_commander/native/text.lm2 | 196 | pointer | `@c.CmdFsStat` | `old :@c.CmdFsStat (cast: (@c.CmdFsStat) p\entry)` |
| docs/com.mtk.map/lmx_commander/native/text.lm2 | 210 | pointer | `@CmdFiles.Stream` | `f :@CmdFiles.Stream (cast: (@CmdFiles.Stream) State\pending)` |
| docs/com.mtk.map/lmx_commander/native/text.lm2 | 229 | pointer | `@c.CmdFsStat` | `info :@c.CmdFsStat (cast: (@c.CmdFsStat) p\entry)` |
| docs/com.mtk.map/lmx_commander/native/text.lm2 | 305 | pointer | `@longlong` | `CmdText\State\pieces := (cast: (@longlong) memory)` |
| docs/com.mtk.map/lmx_commander/native/text.lm2 | 317 | pointer | `@longlong` | `CmdText\State\starts := (cast: (@longlong) memory)` |
| docs/com.mtk.map/lmx_commander/native/text.lm2 | 405 | pointer | `@char` | `stop :@char (cast: (@char) c.memchr(buf 10 (cast: (size_t) n)))` |
| docs/com.mtk.map/lmx_commander/native/text.lm2 | 448 | pointer | `@char` | `stop :@char (cast: (@char) c.memchr(buf 10 (cast: (size_t) n)))` |
| docs/com.mtk.map/lmx_commander/native/text.lm2 | 487 | pointer | `@char` | `CmdText\State\window := (cast: (@char) c.malloc(65536U))` |
| docs/com.mtk.map/lmx_commander/native/text.lm2 | 518 | pointer | `@char` | `CmdText\State\window := (cast: (@char) c.malloc(65536U))` |
| docs/com.mtk.map/lmx_commander/native/text.lm2 | 615 | pointer | `@CmdFiles.Stream` | `sent :int CmdFiles\slice\write((cast: (@CmdFiles.Stream) State\pending) buf CmdText\State\available)` |
| docs/com.mtk.map/lmx_commander/native/text.lm2 | 640 | pointer | `@char` | `data :@char (cast: (@char) c.malloc(size + 1U))` |
| docs/com.mtk.map/lmx_commander/native/text.lm2 | 750 | pointer | `@char` | `extra :@char (cast: (@char) c.realloc(CmdText\State\edits (cast: (size_t) space)))` |
| docs/com.mtk.map/lmx_commander/native/text.lm2 | 865 | other | `c.wchar_t` | `lower :c.wchar_t (cast: (c.wchar_t) c.towlower(letter))` |
| docs/com.mtk.map/lmx_commander/native/text.lm2 | 867 | other | `c.wchar_t` | `lower := (cast: (c.wchar_t) c.towupper(letter))` |
| docs/com.mtk.map/lmx_commander/native/text.lm2 | 955 | pointer | `@char` | `found :@char (cast: (@char) c.memchr(buf needle[0] (cast: (size_t) amount)))` |
| docs/com.mtk.map/lmx_commander/native/text.lm2 | 957 | pointer | `@char` | `extra :@char (cast: (@char) c.memchr(buf CmdText\State\other (cast: (size_t) amount)))` |
| docs/com.mtk.map/lmx_commander/native/tools_ui.lm2 | 55 | pointer | `@c.decNumber` | `stack :@c.decNumber (cast: (@c.decNumber) c.calloc(257U sizeof(c.decNumber)))` |
| docs/com.mtk.map/lmx_commander/native/tools_ui.lm2 | 268 | pointer | `@char` | `data :@char (cast: (@char) c.malloc(limit + 1U))` |
| docs/com.mtk.map/lmx_commander/native/tools_ui.lm2 | 405 | pointer | `@@` | `wider :@@ (cast: (@@) c.realloc(shelf\entries ((cast: (size_t) room) * sizeof(@))))` |
| docs/com.mtk.map/lmx_commander/native/tools_ui.lm2 | 410 | pointer | `@@char` | `row :@@char (cast: (@@char) c.calloc(3U sizeof(@)))` |
| docs/com.mtk.map/lmx_commander/native/tools_ui.lm2 | 477 | pointer | `@@char` | `first :@@char (cast: (@@char) a)` |
| docs/com.mtk.map/lmx_commander/native/tools_ui.lm2 | 479 | pointer | `@@char` | `second :@@char (cast: (@@char) b)` |
| docs/com.mtk.map/lmx_commander/native/tools_ui.lm2 | 511 | pointer | `@Shelf` | `shelf :@Shelf (cast: (@Shelf) CommanderTools\Pool\free)` |
| docs/com.mtk.map/lmx_commander/native/tools_ui.lm2 | 513 | pointer | `@Shelf` | `shelf := (cast: (@Shelf) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @Shelf)))` |
| docs/com.mtk.map/lmx_commander/native/tools_ui.lm2 | 513 | pointer | `@KernelLmx` | `shelf := (cast: (@Shelf) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @Shelf)))` |
| docs/com.mtk.map/lmx_commander/native/tools_ui.lm2 | 559 | pointer | `@@char` | `row :@@char (cast: (@@char) table[i])` |
| docs/com.mtk.map/lmx_commander/native/tools_ui.lm2 | 573 | pointer | `@Shelf` | `shelf :@Shelf (cast: (@Shelf) handle)` |
| docs/com.mtk.map/lmx_commander/native/tools_ui.lm2 | 577 | pointer | `@@char` | `row :@@char (cast: (@@char) table[index])` |
| docs/com.mtk.map/lmx_commander/native/tools_ui.lm2 | 580 | pointer | `@Shelf` | `shelf :@Shelf (cast: (@Shelf) handle)` |
| docs/com.mtk.map/lmx_commander/native/tools_ui.lm2 | 584 | pointer | `@@char` | `row :@@char (cast: (@@char) table[index])` |
| docs/com.mtk.map/lmx_commander/native/tools_ui.lm2 | 587 | pointer | `@Shelf` | `shelf :@Shelf (cast: (@Shelf) handle)` |
| docs/com.mtk.map/lmx_commander/native/tools_ui.lm2 | 591 | pointer | `@@char` | `row :@@char (cast: (@@char) table[index])` |
| docs/com.mtk.map/lmx_commander/native/tools_ui.lm2 | 597 | pointer | `@Shelf` | `shelf :@Shelf (cast: (@Shelf) handle)` |
| docs/com.mtk.map/lmx_commander/native/tools_ui.lm2 | 602 | pointer | `@Shelf` | `shelf :@Shelf (cast: (@Shelf) handle)` |
| docs/com.mtk.map/lmx_commander/native/tools_ui.lm2 | 610 | pointer | `@@char` | `row :@@char (cast: (@@char) table[i])` |
| docs/com.mtk.map/lmx_commander/native/tools_ui.lm2 | 626 | pointer | `@Shelf` | `shelf :@Shelf (cast: (@Shelf) handle)` |
| docs/com.mtk.map/lmx_commander/native/tools_ui.lm2 | 631 | pointer | `@Shelf` | `shelf :@Shelf (cast: (@Shelf) handle)` |
| docs/com.mtk.map/lmx_commander/native/tools_ui.lm2 | 637 | pointer | `@Shelf` | `shelf :@Shelf (cast: (@Shelf) handle)` |
| docs/com.mtk.map/lmx_commander/native/tools_ui.lm2 | 643 | pointer | `@Shelf` | `shelf :@Shelf (cast: (@Shelf) handle)` |
| docs/com.mtk.map/lmx_commander/native/tree.lm2 | 40 | pointer | `@c.cJSON` | `c.cJSON_Delete((cast: (@c.cJSON) State\doc))` |
| docs/com.mtk.map/lmx_commander/native/tree.lm2 | 82 | pointer | `@char` | `NcShared\State\request := (cast: (@char) c.malloc(32768U))` |
| docs/com.mtk.map/lmx_commander/native/tree.lm2 | 83 | pointer | `@char` | `NcShared\State\response := (cast: (@char) c.malloc(163841U))` |
| docs/com.mtk.map/lmx_commander/native/tree.lm2 | 84 | pointer | `@char` | `State\input := (cast: (@char) c.calloc(512U 1U))` |
| docs/com.mtk.map/lmx_commander/native/tree.lm2 | 85 | pointer | `@char` | `State\path := (cast: (@char) c.calloc(8193U 1U))` |
| docs/com.mtk.map/lmx_commander/native/tree.lm2 | 86 | pointer | `@char` | `State\nextPath := (cast: (@char) c.calloc(8193U 1U))` |
| docs/com.mtk.map/lmx_commander/native/tree.lm2 | 133 | pointer | `@c.cJSON` | `return: c.cJSON_GetObjectItemCaseSensitive((cast: (@c.cJSON) State\doc) "cells")` |
| docs/com.mtk.map/lmx_commander/native/tree.lm2 | 143 | pointer | `@c.cJSON` | `owner :@char field\text((cast: (@c.cJSON) State\doc) "owner")` |
| docs/com.mtk.map/lmx_commander/native/tree.lm2 | 491 | pointer | `@` | `State\doc := (cast: (@) doc)` |
| docs/com.mtk.map/lmx_commander/native/tree.lm2 | 511 | pointer | `@c.cJSON` | `NcApi\field\text("owner" field\text((cast: (@c.cJSON) State\doc) "owner"))` |
| docs/com.mtk.map/lmx_commander/native/tree.lm2 | 561 | pointer | `@c.cJSON` | `doc :@c.cJSON (cast: (@c.cJSON) State\doc)` |
| docs/com.mtk.map/lmx_commander/native/tree.lm2 | 820 | pointer | `@char` | `out :@char (cast: (@char) c.malloc(32769U))` |
| docs/com.mtk.map/lmx_commander/native/tree.lm2 | 842 | pointer | `@c.cJSON` | `profile :@char NcTree\field\text((cast: (@c.cJSON) NcTree\State\doc) "profile")` |
| docs/com.mtk.map/lmx_commander/native/tree.lm2 | 845 | pointer | `@c.cJSON` | `text :@char source\read((cast: (@c.cJSON) NcTree\State\doc))` |
| docs/com.mtk.map/lmx_commander/native/tree.lm2 | 846 | pointer | `@c.cJSON` | `if: text = 0 \|\| NcSearch\window\load((cast: (@c.cJSON) NcTree\State\doc) text) = 0 \|\| CmdText\memory\open(text) < 0` |
| docs/com.mtk.map/lmx_commander/native/tree.lm2 | 972 | pointer | `@c.cJSON` | `if: NcSearch\State\large \|\| c.cJSON_IsTrue(c.cJSON_GetObjectItemCaseSensitive((cast: (@c.cJSON) NcTree\State\doc) "large"))` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 79 | pointer | `@KernelLmx` | `return: Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @Page))` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 178 | pointer | `@KernelArena` | `a :@KernelArena (cast: (@KernelArena) State\arena)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 223 | pointer | `@char` | `return: (cast: (@char) s\storage)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 264 | pointer | `@@char` | `keys := (cast: (@@char) c.realloc(keys (cast: (size_t) room) * sizeof(@)))` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 268 | pointer | `@int` | `positions := (cast: (@int) c.realloc(positions (cast: (size_t) room) * 2U * sizeof(int)))` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 554 | pointer | `@Page` | `return: (cast: (@Page) State\left)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 555 | pointer | `@Page` | `return: (cast: (@Page) State\right)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 557 | pointer | `@Page` | `p :@Page (cast: (@Page) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @Page)))` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 557 | pointer | `@KernelLmx` | `p :@Page (cast: (@Page) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @Page)))` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 1299 | pointer | `@char` | `data :@char (cast: (@char) c.malloc(size + 1U))` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 1318 | pointer | `@char` | `ink :@char (cast: (@char) c.calloc(size + 1U 1U))` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 1472 | pointer | `@Page` | `p :@Page (cast: (@Page) State\reader)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 1498 | pointer | `@Page` | `q :@Page (cast: (@Page) State\overlay)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 1508 | pointer | `@Page` | `q :@Page (cast: (@Page) State\overlay)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 1512 | pointer | `@NcFind.Document` | `doc :@NcFind.Document (cast: (@NcFind.Document) h\document)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 1513 | pointer | `@Page` | `p :@Page (cast: (@Page) State\reader)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 1546 | pointer | `@Page` | `q :@Page (cast: (@Page) State\overlay)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 1557 | pointer | `@NcFind.Document` | `doc :@NcFind.Document (cast: (@NcFind.Document) item\document)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 1580 | pointer | `@Page` | `q :@Page (cast: (@Page) State\overlay)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 1697 | pointer | `@c.NmDir` | `d :@c.NmDir (cast: (@c.NmDir) p\machine)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 1756 | pointer | `@Page` | `p :@Page (cast: (@Page) State\reader)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 2042 | pointer | `@Page` | `return: reader\close((cast: (@Page) State\reader))` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 2168 | pointer | `@Page` | `listing\close((cast: (@Page) Playback\panel))` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 2277 | pointer | `@Page` | `p :@Page (cast: (@Page) Playback\panel)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 2326 | pointer | `@@char` | `items := (cast: (@@char) c.calloc(512U sizeof(@)))` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 2438 | pointer | `@@char` | `grown :@@char (cast: (@@char) c.realloc(Pad\rows (cast: (size_t) room) * sizeof(@)))` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 2673 | pointer | `@Page` | `list :@Page (cast: (@Page) Names\list)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 2703 | pointer | `@KernelLmx` | `Names\list := Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @Page))` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 2727 | pointer | `@Page` | `list :@Page (cast: (@Page) Names\list)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 2731 | pointer | `@Page` | `p :@Page (cast: (@Page) h\owner)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 2744 | pointer | `@Page` | `list :@Page (cast: (@Page) Names\list)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 2759 | pointer | `@Page` | `p :@Page (cast: (@Page) Names\owner)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 2808 | pointer | `@Conversation` | `dialog :@Conversation (cast: (@Conversation) p\chatCurrent)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 2811 | pointer | `@Conversation` | `dialog :@Conversation (cast: (@Conversation) p\chatCurrent)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 2823 | pointer | `@Conversation` | `dialog :@Conversation (cast: (@Conversation) p\chatFirst)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 2828 | pointer | `@Conversation` | `dialog := (cast: (@Conversation) dialog\older)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 2837 | pointer | `@Conversation` | `dialog :@Conversation (cast: (@Conversation) p\chatFirst)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 2839 | pointer | `@Conversation` | `dialog := (cast: (@Conversation) dialog\older)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 2846 | pointer | `@char` | `draft :@char (cast: (@char) c.calloc(4096U 1U))` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 2849 | pointer | `@Conversation` | `dialog :@Conversation (cast: (@Conversation) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @Conversation)))` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 2849 | pointer | `@KernelLmx` | `dialog :@Conversation (cast: (@Conversation) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @Conversation)))` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 2876 | pointer | `@Conversation` | `current :@Conversation (cast: (@Conversation) p\chatCurrent)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 2897 | pointer | `@Conversation` | `dialog := (cast: (@Conversation) dialog\older)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 2908 | pointer | `@Conversation` | `dialog :@Conversation (cast: (@Conversation) p\chatCurrent)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 3007 | pointer | `@Page` | `origin :@Page (cast: (@Page) p\chatFrom)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 3018 | pointer | `@Conversation` | `dialog :@Conversation (cast: (@Conversation) p\chatFirst)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 3027 | pointer | `@Conversation` | `dialog := (cast: (@Conversation) dialog\older)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 3032 | pointer | `@Conversation` | `dialog :@Conversation (cast: (@Conversation) p\chatPending)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 3036 | pointer | `@char` | `small :@char (cast: (@char) c.realloc(messages[at] (c.strlen(messages[at]) + 1U)))` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 3047 | pointer | `@Conversation` | `dialog :@Conversation (cast: (@Conversation) p\chatCurrent)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 3059 | pointer | `@@char` | `messages :@@char (cast: (@@char) c.realloc(dialog\messages (cast: (size_t) (at + 2)) * sizeof(@)))` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 3065 | pointer | `@char` | `answer :@char (cast: (@char) c.malloc(65536U))` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 3094 | pointer | `@Conversation` | `dialog :@Conversation (cast: (@Conversation) p\chatCurrent)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 3097 | pointer | `@Page` | `source :@Page (cast: (@Page) p\chatFrom)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 3153 | pointer | `@Conversation` | `pending :@Conversation (cast: (@Conversation) p\chatPending)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 3211 | pointer | `@Conversation` | `dialog :@Conversation (cast: (@Conversation) p\chatCurrent)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 3298 | pointer | `@c.NmDir` | `dir :@c.NmDir (cast: (@c.NmDir) p\machine)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 3484 | pointer | `@Page` | `q :@Page (cast: (@Page) State\overlay)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 3576 | pointer | `@Page` | `q :@Page (cast: (@Page) State\overlay)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 3764 | pointer | `@Page` | `q :@Page (cast: (@Page) State\overlay)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 3796 | pointer | `@Page` | `p :@Page (cast: (@Page) State\overlay)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 4121 | pointer | `@Page` | `ownerList := (cast: (@Page) State\overlay)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 4521 | pointer | `@Page` | `NcIde\editor\close((cast: (@Page) NcIde\State\owner))` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 4536 | pointer | `@c.NmDir` | `c.nm_drop((cast: (@c.NmDir) first\machine))` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 4537 | pointer | `@c.NmDir` | `c.nm_drop((cast: (@c.NmDir) second\machine))` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 4561 | pointer | `@ExecutorSettingsFields` | `settings :@ExecutorSettingsFields (cast: (@ExecutorSettingsFields) launch\storage)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 4564 | pointer | `@@` | `words :@@ (cast: (@@) args\storage)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 4565 | pointer | `@KernelLmx` | `word :@KernelLmx (cast: (@KernelLmx) words[1])` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 4580 | pointer | `@char` | `State\example := assets\parse((cast: (@char) c.nc_example_doc))` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 4587 | pointer | `@KernelLmx` | `State\overlay := Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @Page))` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 4598 | pointer | `@Page` | `l :@Page (cast: (@Page) State\left)` |
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 4611 | pointer | `@Page` | `r :@Page (cast: (@Page) State\right)` |
| docs/com.mtk.map/lmx_commander/native/audio/enabled.lm2 | 16 | pointer | `@c.ma_engine` | `engine :@c.ma_engine (cast: (@c.ma_engine) c.calloc(1U sizeof(c.ma_engine)))` |
| docs/com.mtk.map/lmx_commander/native/audio/enabled.lm2 | 17 | pointer | `@c.ma_sound` | `sound :@c.ma_sound (cast: (@c.ma_sound) c.calloc(1U sizeof(c.NcAudio)))` |
| docs/com.mtk.map/lmx_commander/native/audio/enabled.lm2 | 68 | pointer | `@Shelf` | `shelf :@Shelf (cast: (@Shelf) handle)` |
| docs/com.mtk.map/lmx_commander/native/gui/device.lm2 | 10 | pointer | `@char` | `Screen\keys := (cast: (@char) c.calloc(8U 1U))` |
| docs/com.mtk.map/lmx_commander/native/gui/image_check.lm2 | 18 | pointer | `@uint8_t` | `input :@uint8_t (cast: (@uint8_t) data)` |
| docs/com.mtk.map/lmx_commander/native/gui/math.lm2 | 28 | pointer | `@char` | `State\input := (cast: (@char) c.calloc(32U 1U))` |
| docs/com.mtk.map/lmx_commander/native/gui/navigation.lm2 | 42 | pointer | `@NcWindow.Page` | `standalone :@NcWindow.Page (cast: (@NcWindow.Page) NcWindow\State\overlay)` |
| docs/com.mtk.map/lmx_commander/native/gui/navigation.lm2 | 383 | pointer | `@c.NmDir` | `c.nm_row((cast: (@c.NmDir) p\machine) at text)` |
| docs/com.mtk.map/lmx_commander/native/gui/navigation.lm2 | 422 | pointer | `@NcWindow.Page` | `return: scroll\list((cast: (@NcWindow.Page) NcWindow\State\overlay) action)` |
| docs/com.mtk.map/lmx_commander/native/gui/navigation.lm2 | 424 | pointer | `@NcWindow.Page` | `return: scroll\list((cast: (@NcWindow.Page) NcWindow\Names\list) action)` |
| docs/com.mtk.map/lmx_commander/native/gui/navigation.lm2 | 456 | pointer | `@NcWindow.Page` | `p :@NcWindow.Page (cast: (@NcWindow.Page) NcWindow\State\overlay)` |
| docs/com.mtk.map/lmx_commander/native/gui/navigation.lm2 | 490 | pointer | `@NcWindow.Page` | `target :@NcWindow.Page (cast: (@NcWindow.Page) State\editing)` |
| docs/com.mtk.map/lmx_commander/native/gui/nav_chat.lm2 | 59 | pointer | `@NcWindow.Conversation` | `dialog :@NcWindow.Conversation (cast: (@NcWindow.Conversation) p\chatCurrent)` |
| docs/com.mtk.map/lmx_commander/native/gui/nav_data.lm2 | 197 | pointer | `@NcEmbed.Local` | `v :@NcEmbed.Local (cast: (@NcEmbed.Local) NcIde\State\console)` |
| docs/com.mtk.map/lmx_commander/native/gui/paint.lm2 | 50 | pointer | `@char` | `State\line := (cast: (@char) c.calloc(256U 1U))` |
| docs/com.mtk.map/lmx_commander/native/gui/paint.lm2 | 62 | pointer | `@CmdFiles.Path` | `CmdFiles\frame\close((cast: (@CmdFiles.Path) State\blank))` |
| docs/com.mtk.map/lmx_commander/native/gui/paint.lm2 | 65 | pointer | `@NcWindow.Page` | `NcWindow\reader\close((cast: (@NcWindow.Page) NcWindow\State\reader))` |
| docs/com.mtk.map/lmx_commander/native/gui/paint.lm2 | 86 | pointer | `@CmdFiles.Path` | `folder :@CmdFiles.Path (cast: (@CmdFiles.Path) State\blank)` |
| docs/com.mtk.map/lmx_commander/native/gui/screen.lm2 | 10 | pointer | `@c.VTerm` | `c.nc_vt_row((cast: (@c.VTerm) record\vt) row y x width)` |
| docs/com.mtk.map/lmx_commander/native/panels/rename.lm2 | 59 | pointer | `@char` | `next :@char (cast: (@char) c.malloc(bytes))` |
| docs/com.mtk.map/lmx_commander/native/panels/spectrum.lm2 | 54 | pointer | `@c.kiss_fft_cpx` | `bins :@c.kiss_fft_cpx (cast: (@c.kiss_fft_cpx) c.calloc(2049U sizeof(c.kiss_fft_cpx)))` |
| docs/com.mtk.map/lmx_commander/native/panels/track.lm2 | 27 | pointer | `@Summary` | `s :@Summary (cast: (@Summary) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @Summary)))` |
| docs/com.mtk.map/lmx_commander/native/panels/track.lm2 | 27 | pointer | `@KernelLmx` | `s :@Summary (cast: (@Summary) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @Summary)))` |
| docs/com.mtk.map/lmx_commander/native/player/player.lm2 | 142 | pointer | `@ExecutorSettingsFields` | `settings :@ExecutorSettingsFields (cast: (@ExecutorSettingsFields) launch\storage)` |
| docs/com.mtk.map/lmx_commander/native/player/player.lm2 | 146 | pointer | `@@` | `words :@@ (cast: (@@) args\storage)` |
| docs/com.mtk.map/lmx_commander/native/player/player.lm2 | 150 | pointer | `@KernelLmx` | `flag :@KernelLmx (cast: (@KernelLmx) words[1])` |
| docs/com.mtk.map/lmx_commander/native/player/player.lm2 | 168 | pointer | `@KernelLmx` | `dir :@KernelLmx (cast: (@KernelLmx) words[index])` |
| docs/com.mtk.map/lmx_commander/native/qr/check.lm2 | 28 | pointer | `@byte` | `bytes :@byte (cast: (@byte) c.malloc(n))` |
| docs/com.mtk.map/lmx_commander/native/qr/check.lm2 | 79 | pointer | `@uint` | `canvas :@uint (cast: (@uint) c.malloc(320000U))` |
| docs/com.mtk.map/lmx_commander/native/qr/link.lm2 | 21 | pointer | `@Range` | `r :@Range (cast: (@Range) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @Range)))` |
| docs/com.mtk.map/lmx_commander/native/qr/link.lm2 | 21 | pointer | `@KernelLmx` | `r :@Range (cast: (@Range) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @Range)))` |
| docs/com.mtk.map/lmx_commander/native/qr/link.lm2 | 41 | pointer | `@byte` | `r\bits := (cast: (@byte) c.calloc(c.qrcodegen_BUFFER_LEN_MAX 1U))` |
| docs/com.mtk.map/lmx_commander/native/qr/link.lm2 | 104 | pointer | `@char` | `r\frozen := (cast: (@char) c.malloc(n))` |
| docs/com.mtk.map/lmx_commander/native/qr/photo_check.lm2 | 10 | pointer | `@uint` | `canvas :@uint (cast: (@uint) c.malloc(320000U))` |
| docs/com.mtk.map/lmx_commander/native/qr/photo_check.lm2 | 50 | pointer | `@byte` | `raw :@byte (cast: (@byte) d\payload)` |
| docs/com.mtk.map/lmx_commander/native/qr/qr.lm2 | 58 | pointer | `@uint` | `px :@uint (cast: (@uint) c.malloc(bytes))` |
| docs/com.mtk.map/lmx_commander/native/tables/changes.lm2 | 499 | pointer | `@char` | `occupied := (cast: (@char) c.calloc((cast: (size_t) ((next[rows] + 7) / 8)) 1U))` |
| docs/com.mtk.map/lmx_commander/native/tables/changes.lm2 | 1185 | pointer | `@char` | `bits := (cast: (@char) c.calloc((cast: (size_t) ((d\cells + 7) / 8)) 1U))` |
| docs/com.mtk.map/lmx_commander/native/tables/file.lm2 | 103 | pointer | `@char` | `expected :@char (cast: (@char) @expectedSpace)` |
| docs/com.mtk.map/lmx_commander/native/tables/file.lm2 | 147 | pointer | `@char` | `buf :@char (cast: (@char) @window)` |
| docs/com.mtk.map/lmx_commander/native/tables/file.lm2 | 292 | pointer | `@Book` | `sample :@Book (cast: (@Book) Cache\sample)` |
| docs/com.mtk.map/lmx_commander/native/tables/sheet.lm2 | 49 | pointer | `@Book` | `book :@Book (cast: (@Book) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @Book)))` |
| docs/com.mtk.map/lmx_commander/native/tables/sheet.lm2 | 49 | pointer | `@KernelLmx` | `book :@Book (cast: (@Book) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @Book)))` |
| docs/com.mtk.map/lmx_commander/native/tables/sheet.lm2 | 58 | pointer | `@int` | `return: (cast: (@int) c.realloc(old (cast: (size_t) size) * sizeof(int)))` |
| docs/com.mtk.map/lmx_commander/native/tables/sheet.lm2 | 74 | pointer | `@char` | `block :@char (cast: (@char) c.realloc(d\bytes (cast: (size_t) size)))` |
| docs/com.mtk.map/lmx_commander/native/tables/view.lm2 | 36 | pointer | `@View` | `v :@View (cast: (@View) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @View)))` |
| docs/com.mtk.map/lmx_commander/native/tables/view.lm2 | 36 | pointer | `@KernelLmx` | `v :@View (cast: (@View) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @View)))` |
| docs/com.mtk.map/lmx_commander/native/tables/view.lm2 | 54 | pointer | `@Book` | `return: (cast: (@Book) v\owner)` |
| docs/com.mtk.map/lmx_commander/native/tables/view.lm2 | 68 | pointer | `@char` | `v\digits := (cast: (@char) c.malloc(64U))` |
| docs/com.mtk.map/lmx_commander/native/tables/view.lm2 | 111 | pointer | `@char` | `v\marks := (cast: (@char) c.calloc((cast: (size_t) ((d\cells + 7) / 8)) 1U))` |
| docs/com.mtk.map/lmx_commander/native/tables/workbook.lm2 | 26 | pointer | `@char` | `title :@char (cast: (@char) c.xlsxioread_sheetlist_next(list))` |
| docs/com.mtk.map/lmx_commander/native/tables/workbook.lm2 | 111 | pointer | `@char` | `raw :@char (cast: (@char) @rawSpace)` |
| docs/com.mtk.map/lmx_commander/native/tables/workbook.lm2 | 113 | pointer | `@char` | `out :@char (cast: (@char) @outSpace)` |
| docs/com.mtk.map/lmx_commander/native/tests/extras.lm2 | 74 | pointer | `@char` | `data :@char (cast: (@char) c.tdefl_write_image_to_png_file_in_memory("\177\000\000\200\100\050\020\377" 2 1 4 @n))` |
| docs/com.mtk.map/lmx_commander/native/tests/find.lm2 | 78 | pointer | `@char` | `bytes :@char (cast: (@char) c.malloc(524292U))` |
| docs/com.mtk.map/lmx_commander/native/tests/panels.lm2 | 53 | pointer | `@@char` | `env :@@char (cast: (@@char) c.calloc((8U + (cast: (size_t) count)) sizeof(@)))` |
| docs/com.mtk.map/lmx_commander/native/tests/paths.lm2 | 151 | pointer | `@Node` | `prev :@Node (cast: (@Node) ten\previous)` |
| docs/com.mtk.map/lmx_commander/native/tests/paths.lm2 | 152 | pointer | `@Node` | `after :@Node (cast: (@Node) ten\next)` |
| docs/com.mtk.map/lmx_commander/native/tests/paths.lm2 | 158 | pointer | `@Node` | `tail :@Node (cast: (@Node) after\next)` |
| docs/com.mtk.map/lmx_commander/native/tests/pdf_panels.lm2 | 80 | pointer | `@char` | `data :@char (cast: (@char) c.tdefl_write_image_to_png_file_in_memory("\177\000\000\200" 1 1 4 @n))` |
| docs/com.mtk.map/lmx_commander/native/tests/source_pty.lm2 | 47 | pointer | `@char` | `big :@char (cast: (@char) c.malloc(1048585U))` |
| docs/com.mtk.map/lmx_commander/native/tests/table_panels.lm2 | 222 | pointer | `@char` | `data :@char (cast: (@char) c.malloc(400016U))` |
| docs/com.mtk.map/lmx_commander/native/tests/window.lm2 | 209 | pointer | `@c.wchar_t` | `words :@c.wchar_t (cast: (@c.wchar_t) c.calloc(32U sizeof(c.wchar_t)))` |
| docs/com.mtk.map/lmx_commander/native/tests/live/attachments.lm2 | 10 | pointer | `@char` | `bytes :@char (cast: (@char) c.calloc(1050678U 1U))` |
| docs/com.mtk.map/lmx_commander/native/tests/live/editor.lm2 | 28 | pointer | `@char` | `data :@char (cast: (@char) c.malloc(65537U))` |
| docs/com.mtk.map/lmx_commander/native/win/device.lm2 | 2 | pointer | `@char` | `Screen\keys := (cast: (@char) c.calloc(8U 1U))` |
| docs/com.mtk.map/p0/native/cursor_text.lm2 | 25 | pointer | `@char` | `bytes :@char (cast: (@char) plain\storage)` |
| docs/com.mtk.map/p0/native/cursor_text.lm2 | 34 | pointer | `@char` | `unit :@char (cast: (@char) cells[j])` |
| docs/com.mtk.map/p0/native/cursor_text.lm2 | 39 | pointer | `@Anchor` | `cursor :@Anchor (cast: (@Anchor) cursors[i])` |
| docs/com.mtk.map/p0/native/text.lm2 | 18 | pointer | `@byte` | `if: part = 0 \|\| Records\value\type_of((cast: (@byte) part)) != Types\arena_to_ref_lmx\characters(arena)` |
| docs/com.mtk.map/p0/native/text.lm2 | 20 | pointer | `@char` | `bytes :@char (cast: (@char) part\storage)` |
| docs/com.mtk.map/p0/native/text.lm2 | 43 | pointer | `@byte` | `if: arena = 0 \|\| plain = 0 \|\| Records\value\type_of((cast: (@byte) plain)) != Types\arena_to_ref_lmx\characters(arena)` |
| docs/com.mtk.map/p0/native/text.lm2 | 49 | pointer | `@char` | `source :@char (cast: (@char) plain\storage)` |
| docs/com.mtk.map/p0/native/text.lm2 | 58 | pointer | `@KernelLmx` | `piece :@KernelLmx (cast: (@KernelLmx) parts[i])` |
| docs/com.mtk.map/p0/native/text.lm2 | 67 | pointer | `@char` | `dest :@char (cast: (@char) result\storage)` |
| docs/com.mtk.map/p0/native/text.lm2 | 76 | pointer | `@KernelLmx` | `fragment :@KernelLmx (cast: (@KernelLmx) parts[i])` |
| docs/com.mtk.map/p0/native/text.lm2 | 123 | pointer | `@byte` | `if: Records\value\type_of((cast: (@byte) marked)) != Types\arena_to_ref_lmx\characters(arena)` |
| docs/com.mtk.map/p0/native/text_owner.lm2 | 20 | pointer | `@Block` | `return: (cast: (@Block) cells[location\slot])` |
| docs/com.mtk.map/p0/native/text_owner.lm2 | 53 | pointer | `@KernelLmx` | `text :@KernelLmx (cast: (@KernelLmx) page\text)` |
| docs/com.mtk.map/p0/native/text_owner.lm2 | 57 | pointer | `@char` | `old :@char (cast: (@char) text\storage)` |
| docs/com.mtk.map/p0/native/text_owner.lm2 | 63 | pointer | `@char` | `buffer :@char (cast: (@char) Memory\count_size\allocate(total 1U))` |
| docs/com.mtk.map/p0/native/text_owner.lm2 | 119 | pointer | `@Block` | `page :@Block (cast: (@Block) cells[i])` |
| docs/com.mtk.map/p0/native/text_owner.lm2 | 122 | pointer | `@KernelLmx` | `part :@KernelLmx (cast: (@KernelLmx) page\text)` |
| docs/com.mtk.map/p0/native/text_owner.lm2 | 126 | pointer | `@char` | `output :@char (cast: (@char) result\storage)` |
| docs/com.mtk.map/p0/native/text_owner.lm2 | 176 | pointer | `@Block` | `page :@Block (cast: (@Block) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @(MixTextPage\Block))))` |
| docs/com.mtk.map/p0/native/text_owner.lm2 | 176 | pointer | `@KernelLmx` | `page :@Block (cast: (@Block) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @(MixTextPage\Block))))` |
| docs/com.mtk.map/p0/native/text_owner.lm2 | 180 | pointer | `@` | `pages[i] := (cast: (@) page)` |
| docs/com.mtk.map/p0/native/text_owner.lm2 | 186 | pointer | `@Block` | `MixTextPage\block\close((cast: (@Block) pages[i]))` |
| docs/com.mtk.map/p0/native/text_page.lm2 | 20 | pointer | `@KernelArena` | `if: page = 0 \|\| Arena\arena\release((cast: (@KernelArena) page\arena)) != 0` |
| docs/com.mtk.map/p0/native/text_page.lm2 | 41 | pointer | `@KernelLmx` | `text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(fresh bytes size))` |
| docs/com.mtk.map/p0/native/text_page.lm2 | 50 | pointer | `@KernelArena` | `if: page\isolated != 0 && MixTextPlan\names\stable((cast: (@KernelArena) page\arena) (cast: (@KernelLmx) page\graph) fresh graph) = 0` |
| docs/com.mtk.map/p0/native/text_page.lm2 | 50 | pointer | `@KernelLmx` | `if: page\isolated != 0 && MixTextPlan\names\stable((cast: (@KernelArena) page\arena) (cast: (@KernelLmx) page\graph) fresh graph) = 0` |
| docs/com.mtk.map/p0/native/text_page.lm2 | 57 | pointer | `@@` | `slots := (cast: (@@) Arena\arena_count_alignment\allocate(fresh count * sizeof(@) sys.alignof(@)))` |
| docs/com.mtk.map/p0/native/text_page.lm2 | 79 | pointer | `@KernelLmx` | `old :@KernelLmx (cast: (@KernelLmx) page\text)` |
| docs/com.mtk.map/rights/access.lm2 | 62 | pointer | `@Ticket` | `row := (cast: (@Ticket) row\ancestor)` |
| docs/com.mtk.map/rights/sodium.lm2 | 19 | pointer | `@byte` | `key :@byte (cast: (@byte) c.sodium_malloc(32U))` |
| docs/com.mtk.map/rights/check/check.lm2 | 11 | pointer | `@byte` | `context :@byte (cast: (@byte) "mix1\|realm=A\|document=X\|field=42\|revision=7\|generation=1")` |
| docs/com.mtk.map/rights/check/check.lm2 | 12 | pointer | `@byte` | `other :@byte (cast: (@byte) "mix1\|realm=A\|document=X\|field=43\|revision=7\|generation=1")` |
| docs/com.mtk.map/rights/check/check.lm2 | 13 | pointer | `@char` | `n :size_t c.strlen((cast: (@char) context))` |
| docs/com.mtk.map/rights/check/check.lm2 | 14 | pointer | `@byte` | `data :@byte (cast: (@byte) "value")` |
| docs/com.mtk.map/src/bunch_metadata.lmx | 92 | pointer | `@MapNodeModel` | `page :@MapNodeModel (cast: (@MapNodeModel) current)` |
| docs/com.mtk.map/src/placement.lmx | 36 | pointer | `@MapWorldAnchorModel` | `anchor :@MapWorldAnchorModel (cast: (@MapWorldAnchorModel) scope\home)` |
| docs/com.mtk.map/src/placement.lmx | 53 | pointer | `@MapScopeModel` | `scope :@MapScopeModel (cast: (@MapScopeModel) document\scope)` |
| docs/com.mtk.map/src/placement.lmx | 54 | pointer | `@MapWorldPlaceModel` | `place :@MapWorldPlaceModel (cast: (@MapWorldPlaceModel) document\placement)` |
| docs/com.mtk.map/src/placement.lmx | 57 | pointer | `@MapWorldAnchorModel` | `anchor :@MapWorldAnchorModel (cast: (@MapWorldAnchorModel) place\anchor)` |
| docs/com.mtk.map/src/placement.lmx | 78 | pointer | `@MapDocumentModel` | `child :@MapDocumentModel (cast: (@MapDocumentModel) entry)` |
| docs/com.mtk.map/src/placement.lmx | 81 | pointer | `@MapWorldPlaceModel` | `place :@MapWorldPlaceModel (cast: (@MapWorldPlaceModel) child\placement)` |
| docs/com.mtk.map/src/storage.lmx | 342 | pointer | `@MapCursorModel` | `return: (cast: (@MapCursorModel) leaf\anchors[i])` |
| docs/com.mtk.map/src/storage.lmx | 755 | pointer | `@MapNodeModel` | `page :@MapNodeModel (cast: (@MapNodeModel) current)` |
| docs/com.mtk.map/src/native/bind_marks.lm2 | 69 | pointer | `@c.cJSON` | `index :@c.cJSON (cast: (@c.cJSON) State\index)` |
| docs/com.mtk.map/src/native/bind_marks.lm2 | 96 | pointer | `@c.FILE` | `c.fputs(value (cast: (@c.FILE) State\models))` |
| docs/com.mtk.map/src/native/bind_marks.lm2 | 99 | pointer | `@c.FILE` | `c.fputs(value (cast: (@c.FILE) State\code))` |
| docs/com.mtk.map/src/native/bind_marks.lm2 | 100 | pointer | `@c.FILE` | `c.fputc('\n' (cast: (@c.FILE) State\code))` |
| docs/com.mtk.map/src/native/bind_marks.lm2 | 132 | pointer | `@c.FILE` | `if: c.fclose((cast: (@c.FILE) State\models)) \|\| c.fclose((cast: (@c.FILE) State\code)) \|\| c.chdir(c.getenv("MAP_BIND_OUT")) != 0` |
| docs/com.mtk.map/src/native/bind_marks.lm2 | 132 | pointer | `@c.FILE` | `if: c.fclose((cast: (@c.FILE) State\models)) \|\| c.fclose((cast: (@c.FILE) State\code)) \|\| c.chdir(c.getenv("MAP_BIND_OUT")) != 0` |
| docs/com.mtk.map/src/native/marks.lm2 | 14 | pointer | `@` | `return: (cast: (@) @rows)` |
| docs/com.mtk.map/src/native/marks.lm2 | 29 | pointer | `@char` | `throw: MapFailure((cast: (@char) "row index"))` |
| docs/com.mtk.map/src/native/marks.lm2 | 30 | pointer | `@@` | `data :@@ (cast: (@@) rows\storage)` |
| docs/com.mtk.map/src/native/marks.lm2 | 40 | pointer | `@char` | `throw: MapFailure((cast: (@char) "row insertion"))` |
| docs/com.mtk.map/src/native/marks.lm2 | 42 | pointer | `@@` | `data :@@ (cast: (@@) rows\storage)` |
| docs/com.mtk.map/src/native/marks.lm2 | 61 | pointer | `@@` | `data :@@ (cast: (@@) rows\storage)` |
| docs/com.mtk.map/src/native/marks.lm2 | 75 | pointer | `@@` | `data :@@ (cast: (@@) rows\storage)` |
| docs/com.mtk.map/src/native/marks.lm2 | 138 | pointer | `@char` | `throw: MapFailure((cast: (@char) "page limit"))` |
| docs/com.mtk.map/src/native/marks.lm2 | 152 | pointer | `@char` | `throw: MapFailure((cast: (@char) "cursor allocation"))` |
| docs/com.mtk.map/src/native/marks.lm2 | 172 | pointer | `@char` | `throw: MapFailure((cast: (@char) "mark role"))` |
| docs/com.mtk.map/src/native/marks.lm2 | 201 | pointer | `@char` | `throw: MapFailure((cast: (@char) "tag range"))` |
| docs/com.mtk.map/src/native/marks.lm2 | 233 | pointer | `@char` | `throw: MapFailure((cast: (@char) "scope boundaries"))` |
| docs/com.mtk.map/src/native/marks.lm2 | 351 | pointer | `@KernelLmx` | `fresh :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena (cast: (@char) word\storage) length(word)))` |
| docs/com.mtk.map/src/native/marks.lm2 | 351 | pointer | `@char` | `fresh :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena (cast: (@char) word\storage) length(word)))` |
| docs/com.mtk.map/src/native/marks.lm2 | 396 | pointer | `@@` | `data :@@ (cast: (@@) keys\storage)` |
| docs/com.mtk.map/src/native/marks.lm2 | 397 | pointer | `@@` | `items :@@ (cast: (@@) values\storage)` |
| docs/com.mtk.map/src/native/marks.lm2 | 400 | pointer | `@MapId` | `item :@MapId (cast: (@MapId) data[i])` |
| docs/com.mtk.map/src/native/pages.lm2 | 85 | pointer | `@Page` | `page :@Page (cast: (@Page) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @(MapTypes\Page))))` |
| docs/com.mtk.map/src/native/pages.lm2 | 85 | pointer | `@KernelLmx` | `page :@Page (cast: (@Page) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @(MapTypes\Page))))` |
| docs/com.mtk.map/src/native/pages.lm2 | 90 | pointer | `@@` | `page\slots := (cast: (@@) c.calloc(32U sizeof(@)))` |
| docs/com.mtk.map/src/native/pages.lm2 | 103 | pointer | `@Doc` | `doc :@Doc (cast: (@Doc) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @(MapTypes\Doc))))` |
| docs/com.mtk.map/src/native/pages.lm2 | 103 | pointer | `@KernelLmx` | `doc :@Doc (cast: (@Doc) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @(MapTypes\Doc))))` |
| docs/com.mtk.map/src/native/pages.lm2 | 137 | pointer | `@Anchor` | `cursor := (cast: (@Anchor) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @(MapTypes\Anchor))))` |
| docs/com.mtk.map/src/native/pages.lm2 | 137 | pointer | `@KernelLmx` | `cursor := (cast: (@Anchor) Arrays\duplicate_fields_to_ref_lmx\made((cast: (@KernelLmx) @(MapTypes\Anchor))))` |
| docs/com.mtk.map/src/native/pages.lm2 | 192 | pointer | `@char` | `throw: MapFailure((cast: (@char) "anchor capacity"))` |
| docs/com.mtk.map/src/native/pages.lm2 | 202 | pointer | `@` | `leaf\anchors[at] := (cast: (@) cursor)` |
| docs/com.mtk.map/src/native/pages.lm2 | 211 | pointer | `@` | `if: leaf\anchors[i] = (cast: (@) cursor)` |
| docs/com.mtk.map/src/native/pages.lm2 | 218 | pointer | `@char` | `throw: MapFailure((cast: (@char) "unregistered anchor"))` |
| docs/com.mtk.map/src/native/pages.lm2 | 246 | pointer | `@char` | `throw: MapFailure((cast: (@char) "value vector"))` |
| docs/com.mtk.map/src/native/pages.lm2 | 250 | pointer | `@char` | `throw: MapFailure((cast: (@char) "page capacity"))` |
| docs/com.mtk.map/src/native/pages.lm2 | 259 | pointer | `@char` | `throw: MapFailure((cast: (@char) "invalid edit turn"))` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 14 | pointer | `@byte` | `kind :@KernelLmx Records\value\type_of((cast: (@byte) source))` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 16 | pointer | `@KernelLmx` | `text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena (cast: (@char) source\storage) length(source)))` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 16 | pointer | `@char` | `text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena (cast: (@char) source\storage) length(source)))` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 23 | pointer | `@KernelTypeFields` | `fields :@KernelTypeFields (cast: (@KernelTypeFields) kind\storage)` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 25 | pointer | `@char` | `throw: MapFailure((cast: (@char) "not a list of references"))` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 30 | pointer | `@@` | `slots :@@ (cast: (@@) source\storage)` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 31 | pointer | `@@` | `into :@@ (cast: (@@) result\storage)` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 36 | pointer | `@KernelLmx` | `child := (cast: (@KernelLmx) slots[i])` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 38 | pointer | `@byte` | `atom :@byte (cast: (@byte) slots[i])` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 40 | pointer | `@KernelLmx` | `child := (cast: (@KernelLmx) (cast: (@@) atom)@)` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 40 | pointer | `@@` | `child := (cast: (@KernelLmx) (cast: (@@) atom)@)` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 43 | pointer | `@` | `into[i] := (cast: (@) MapWire.encode\copy(arena result child))` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 52 | pointer | `@KernelLmx` | `root :@KernelLmx MapWire.encode\copy(arena arena\root (cast: (@KernelLmx) source))` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 63 | pointer | `@byte` | `if: Records\value\type_of((cast: (@byte) source)) != Types\arena_to_ref_lmx\structure(arena)` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 64 | pointer | `@char` | `throw: MapFailure((cast: (@char) "expected snapshot list"))` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 66 | pointer | `@@` | `slots :@@ (cast: (@@) source\storage)` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 69 | pointer | `@KernelLmx` | `entry :@KernelLmx (cast: (@KernelLmx) slots[i])` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 82 | pointer | `@byte` | `kind :@KernelLmx Records\value\type_of((cast: (@byte) node))` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 84 | pointer | `@char` | `throw: MapFailure((cast: (@char) "expected DATA value"))` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 92 | pointer | `@byte` | `if: Records\value\type_of((cast: (@byte) source)) != Types\arena_to_ref_lmx\structure(arena) \|\| length(source) != length(model)` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 93 | pointer | `@char` | `throw: MapFailure((cast: (@char) "snapshot row shape"))` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 95 | pointer | `@@` | `from :@@ (cast: (@@) source\storage)` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 96 | pointer | `@@` | `into :@@ (cast: (@@) row\storage)` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 99 | pointer | `@byte` | `field :@KernelLmx Records\value\type_of((cast: (@byte) into[i]))` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 100 | pointer | `@byte` | `kind :@KernelLmx Records\value\type_of((cast: (@byte) from[i]))` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 103 | pointer | `@char` | `throw: MapFailure((cast: (@char) "snapshot scalar"))` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 106 | pointer | `@KernelLmx` | `node :@KernelLmx (cast: (@KernelLmx) from[i])` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 107 | pointer | `@@` | `dest :@@ (cast: (@@) into[i])` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 109 | pointer | `@KernelLmx` | `if: model = (cast: (@KernelLmx) @(MapTypes\MapSavedDocument))` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 112 | pointer | `@KernelLmx` | `child := (cast: (@KernelLmx) @(MapTypes\MapSavedItem))` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 114 | pointer | `@KernelLmx` | `child := (cast: (@KernelLmx) @(MapTypes\MapSavedScope))` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 116 | pointer | `@KernelLmx` | `child := (cast: (@KernelLmx) @(MapTypes\MapSavedAnchor))` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 120 | pointer | `@@` | `if: (cast: (@@) node)@ != 0` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 121 | pointer | `@char` | `throw: MapFailure((cast: (@char) "snapshot contains a live address"))` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 123 | pointer | `@MapSavedItem` | `item :@MapSavedItem (cast: (@MapSavedItem) row)` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 124 | pointer | `@KernelLmx` | `if: model = (cast: (@KernelLmx) @(MapTypes\MapSavedItem)) && Printer\arena_name_word\equals(arena name "value") != 0 && item\valueKind = 1` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 129 | pointer | `@char` | `throw: MapFailure((cast: (@char) "expected text key"))` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 143 | pointer | `@char` | `throw: MapFailure((cast: (@char) "snapshot text"))` |
| docs/com.mtk.map/src/native/snapshot.lm2 | 144 | pointer | `@MapSavedDocument` | `return: (cast: (@MapSavedDocument) MapWire.row\read(arena root @(MapTypes\MapSavedDocument)))` |
| docs/com.mtk.map/validation/kernel_status.lm2 | 116 | pointer | `@char` | `log :@char (cast: (@char) c.calloc(errors + used + 1U 1U))` |
| docs/com.mtk.map/validation/rewrite.lm2 | 18 | pointer | `@c.regmatch_t` | `matches :@c.regmatch_t (cast: (@c.regmatch_t) c.calloc(3U sizeof(c.regmatch_t)))` |
| docs/com.mtk.map/validation/static_check.lm2 | 44 | pointer | `@c.regmatch_t` | `matches :@c.regmatch_t (cast: (@c.regmatch_t) c.calloc(2U sizeof(c.regmatch_t)))` |
| docs/com.mtk.map/validation/static_sources.lm2 | 91 | pointer | `@char` | `stack :@char (cast: (@char) c.calloc(c.strlen(code) + 1U 1U))` |
| docs/com.mtk.map/validation/static_sources.lm2 | 133 | pointer | `@c.regmatch_t` | `matches :@c.regmatch_t (cast: (@c.regmatch_t) c.calloc(3U sizeof(c.regmatch_t)))` |
| docs/com.mtk.map/validation/static_sources.lm2 | 171 | pointer | `@c.regmatch_t` | `matches :@c.regmatch_t (cast: (@c.regmatch_t) c.calloc(4U sizeof(c.regmatch_t)))` |
| docs/com.mtk.map/validation/native/check.lm2 | 19 | pointer | `@char` | `buffer :@char (cast: (@char) Memory\count_size\allocate(length(path) + 1U, 1U))` |
| docs/com.mtk.map/validation/native/check.lm2 | 117 | pointer | `@char` | `ink :@char (cast: (@char) Memory\count_size\allocate(64U 1U))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 28 | pointer | `@` | `mark\payload := (cast: (@) @label)` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 48 | pointer | `@char` | `throw: MapFailure((cast: (@char) "nested scan"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 53 | pointer | `@char` | `throw: MapFailure((cast: (@char) "scan intervals"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 55 | pointer | `@char` | `throw: MapFailure((cast: (@char) "unpaired marks"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 57 | pointer | `@char` | `throw: MapFailure((cast: (@char) "scan counts"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 94 | pointer | `@char` | `throw: MapFailure((cast: (@char) "aged scan"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 96 | pointer | `@char` | `throw: MapFailure((cast: (@char) "crossing cut"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 98 | pointer | `@char` | `throw: MapFailure((cast: (@char) "closing point"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 100 | pointer | `@char` | `throw: MapFailure((cast: (@char) "scope owner"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 113 | pointer | `@char` | `throw: MapFailure((cast: (@char) "aged graph size"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 120 | pointer | `@char` | `throw: MapFailure((cast: (@char) "edge cut"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 123 | pointer | `@char` | `throw: MapFailure((cast: (@char) "final point"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 133 | pointer | `@char` | `throw: MapFailure((cast: (@char) "cut changed revision"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 135 | pointer | `@char` | `throw: MapFailure((cast: (@char) "cut body"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 137 | pointer | `@char` | `throw: MapFailure((cast: (@char) "cut marks"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 146 | pointer | `@` | `a :@ (cast: (@) @text)` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 147 | pointer | `@` | `b :@ (cast: (@) @alt)` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 163 | pointer | `@char` | `throw: MapFailure((cast: (@char) "initial position"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 165 | pointer | `@int` | `log :@int (cast: (@int) c.calloc(100000U sizeof(int)))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 167 | pointer | `@char` | `throw: MapFailure((cast: (@char) "test ledger"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 178 | pointer | `@char` | `throw: MapFailure((cast: (@char) "edit sequence"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 185 | pointer | `@char` | `throw: MapFailure((cast: (@char) "history changed"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 200 | pointer | `@char` | `throw: MapFailure((cast: (@char) "dangling reference"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 209 | pointer | `@char` | `throw: MapFailure((cast: (@char) "no wire text"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 212 | pointer | `@char` | `throw: MapFailure((cast: (@char) "cannot open test file"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 215 | pointer | `@char` | `throw: MapFailure((cast: (@char) "short write"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 226 | pointer | `@char` | `throw: MapFailure((cast: (@char) "restored sizes"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 232 | pointer | `@char` | `throw: MapFailure((cast: (@char) "body at z"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 235 | pointer | `@char` | `throw: MapFailure((cast: (@char) "body at я"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 246 | pointer | `@char` | `throw: MapFailure((cast: (@char) "restored mark"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 250 | pointer | `@char` | `throw: MapFailure((cast: (@char) "backlinks"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 257 | pointer | `@char` | `throw: MapFailure((cast: (@char) "paired interval"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 265 | pointer | `@char` | `throw: MapFailure((cast: (@char) "wrong pair coordinates"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 267 | pointer | `@char` | `if: label = 0 \|\| c.strcmp((cast: (@char) label\storage) "полезная нагрузка") != 0 \|\| mark\partner\explicitPairId != id` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 268 | pointer | `@char` | `throw: MapFailure((cast: (@char) "payload or explicit pair"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 273 | pointer | `@char` | `throw: MapFailure((cast: (@char) "point order"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 280 | pointer | `@char` | `throw: MapFailure((cast: (@char) "child scope"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 288 | pointer | `@char` | `throw: MapFailure((cast: (@char) "ownership of boundary points"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 298 | pointer | `@char` | `throw: MapFailure((cast: (@char) "forward reference"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 302 | pointer | `@char` | `throw: MapFailure((cast: (@char) "interned link key"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 304 | pointer | `@char` | `throw: MapFailure((cast: (@char) "half-open end"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 307 | pointer | `@char` | `throw: MapFailure((cast: (@char) "lost attribute"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 319 | pointer | `@char` | `throw: MapFailure((cast: (@char) "empty body after import"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 324 | pointer | `@char` | `throw: MapFailure((cast: (@char) "point on empty body"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 349 | pointer | `@char` | `throw: MapFailure((cast: (@char) "missing test snapshot"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 350 | pointer | `@char` | `bytes :@char (cast: (@char) c.malloc(262144U))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 353 | pointer | `@char` | `throw: MapFailure((cast: (@char) "test read"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 355 | pointer | `@KernelLmx` | `wire :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena bytes n))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 359 | pointer | `@char` | `throw: MapFailure((cast: (@char) "history baseline"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 362 | pointer | `@char` | `throw: MapFailure((cast: (@char) "wire round trip"))` |
| docs/com.mtk.map/validation/native/check_snapshot.lm2 | 368 | pointer | `@char` | `throw: MapFailure((cast: (@char) "bad snapshot reached destination"))` |
| docs/com.mtk.map/validation/native/marked_text.lm2 | 9 | pointer | `@KernelLmx` | `return: (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))` |
| docs/com.mtk.map/validation/native/marked_text.lm2 | 38 | pointer | `@@` | `cells :@@ (cast: (@@) parsed\storage)` |
| docs/com.mtk.map/validation/native/marked_text.lm2 | 83 | pointer | `@@` | `cells :@@ (cast: (@@) back\storage)` |
| docs/com.mtk.map/validation/native/marked_text.lm2 | 89 | pointer | `@@` | `if: cells[1] = @(MixSample\Item) \|\| (cast: (@@) cells[2])@ != cells[1] \|\| (cast: (@@) cells[3])@ != cells[1]` |
| docs/com.mtk.map/validation/native/marked_text.lm2 | 89 | pointer | `@@` | `if: cells[1] = @(MixSample\Item) \|\| (cast: (@@) cells[2])@ != cells[1] \|\| (cast: (@@) cells[3])@ != cells[1]` |
| docs/com.mtk.map/validation/native/marked_text.lm2 | 115 | pointer | `@@` | `if: Printer\arena_place\field(arena (cast: (@@) slots[0])) != Printer\field\string_mark \|\| Printer\arena_place\field(arena (cast: (@@) slots[1])) != Printer\field\string_mark` |
| docs/com.mtk.map/validation/native/marked_text.lm2 | 115 | pointer | `@@` | `if: Printer\arena_place\field(arena (cast: (@@) slots[0])) != Printer\field\string_mark \|\| Printer\arena_place\field(arena (cast: (@@) slots[1])) != Printer\field\string_mark` |
| docs/com.mtk.map/validation/native/marked_text.lm2 | 119 | pointer | `@@` | `left :@KernelLmx Names\arena_slot\lookup(arena (cast: (@@) slots[0]))` |
| docs/com.mtk.map/validation/native/marked_text.lm2 | 120 | pointer | `@@` | `right :@KernelLmx Names\arena_slot\lookup(arena (cast: (@@) slots[1]))` |
| docs/com.mtk.map/validation/native/marked_text.lm2 | 198 | pointer | `@` | `cells[i] := (cast: (@) @source[i])` |
| docs/com.mtk.map/validation/native/marked_text.lm2 | 232 | pointer | `@@` | `places :@@ (cast: (@@) back\storage)` |
| docs/com.mtk.map/validation/native/marked_text.lm2 | 245 | pointer | `@` | `prefix[i] := (cast: (@) @longer[i])` |
| docs/com.mtk.map/validation/native/storage_codec.lm2 | 15 | pointer | `@char` | `bytes :@char (cast: (@char) text\storage)` |
| docs/com.mtk.map/validation/native/storage_codec.lm2 | 18 | pointer | `@KernelLmx` | `incoming :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(receiver bytes length(text)))` |
| docs/com.mtk.map/validation/native/storage_codec.lm2 | 35 | pointer | `@MapSavedDocument` | `header :@MapSavedDocument (cast: (@MapSavedDocument) MixStorageCodec\transfer\read(owner receiver @MapSavedDocument))` |
| docs/com.mtk.map/validation/native/storage_codec.lm2 | 42 | pointer | `@MapSavedScope` | `scope :@MapSavedScope (cast: (@MapSavedScope) MixStorageCodec\transfer\read(owner receiver @MapSavedScope))` |
| docs/com.mtk.map/validation/native/storage_codec.lm2 | 50 | pointer | `@MapSavedItem` | `tag :@MapSavedItem (cast: (@MapSavedItem) MixStorageCodec\transfer\read(owner receiver @MapSavedItem))` |
| docs/com.mtk.map/validation/native/storage_codec.lm2 | 59 | pointer | `@MapSavedAnchor` | `left :@MapSavedAnchor (cast: (@MapSavedAnchor) MixStorageCodec\transfer\read(owner receiver @MapSavedAnchor))` |
| docs/com.mtk.map/validation/native/storage_codec.lm2 | 66 | pointer | `@MapSavedAnchor` | `right :@MapSavedAnchor (cast: (@MapSavedAnchor) MixStorageCodec\transfer\read(owner receiver @MapSavedAnchor))` |
| docs/com.mtk.map/validation/native/storage_codec.lm2 | 107 | pointer | `@MapSavedItem` | `tag :@MapSavedItem (cast: (@MapSavedItem) MixStorageCodec\transfer\read(owner receiver @MapSavedItem))` |
| docs/com.mtk.map/validation/native/storage_codec.lm2 | 116 | pointer | `@MapSavedAnchor` | `a :@MapSavedAnchor (cast: (@MapSavedAnchor) MixStorageCodec\transfer\read(owner receiver @MapSavedAnchor))` |
| docs/com.mtk.map/validation/native/storage_codec.lm2 | 121 | pointer | `@MapSavedAnchor` | `b :@MapSavedAnchor (cast: (@MapSavedAnchor) MixStorageCodec\transfer\read(owner receiver @MapSavedAnchor))` |
| docs/com.mtk.map/validation/native/text_pages.lm2 | 16 | pointer | `@char` | `a :@char (cast: (@char) source[0])` |
| docs/com.mtk.map/validation/native/text_pages.lm2 | 17 | pointer | `@char` | `b :@char (cast: (@char) source[1])` |
| docs/com.mtk.map/validation/native/text_pages.lm2 | 18 | pointer | `@char` | `cText :@char (cast: (@char) source[2])` |
| docs/com.mtk.map/validation/native/text_pages.lm2 | 27 | pointer | `@KernelLmx` | `raw :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena @all[0] size))` |
| docs/com.mtk.map/validation/native/text_pages.lm2 | 40 | pointer | `@Block` | `page :@Block (cast: (@Block) pages[i])` |
| docs/com.mtk.map/validation/native/text_pages.lm2 | 41 | pointer | `@KernelArena` | `local :@KernelArena (cast: (@KernelArena) page\arena)` |
| docs/com.mtk.map/validation/native/text_pages.lm2 | 42 | pointer | `@KernelLmx` | `standard :@KernelLmx (cast: (@KernelLmx) page\text)` |
| docs/com.mtk.map/validation/native/text_pages.lm2 | 43 | pointer | `@char` | `want :@char (cast: (@char) source[i])` |
| docs/com.mtk.map/validation/native/text_pages.lm2 | 51 | pointer | `@@` | `left :@@ (cast: (@@) saved[j])` |
| docs/com.mtk.map/validation/native/text_pages.lm2 | 52 | pointer | `@@` | `right :@@ (cast: (@@) slots[k])` |
| docs/com.mtk.map/validation/native/text_pages.lm2 | 57 | pointer | `@KernelLmx` | `x :@KernelLmx sys.toLmx(local (cast: (@KernelLmx) left@))` |
| docs/com.mtk.map/validation/native/text_pages.lm2 | 58 | pointer | `@KernelLmx` | `y :@KernelLmx sys.toLmx(arena (cast: (@KernelLmx) right@))` |
| docs/com.mtk.map/validation/native/text_pages.lm2 | 76 | pointer | `@` | `lines[0] := (cast: (@) "first :[]char \"a{color:red}b{end}\"")` |
| docs/com.mtk.map/validation/native/text_pages.lm2 | 77 | pointer | `@` | `lines[1] := (cast: (@) "middle :[]char \"!{color:blue}строка{end}\"")` |
| docs/com.mtk.map/validation/native/text_pages.lm2 | 78 | pointer | `@` | `lines[2] := (cast: (@) "last :[]char \"c{note}d\"")` |
| docs/com.mtk.map/validation/native/text_pages.lm2 | 86 | pointer | `@Block` | `left :@Block (cast: (@Block) pages[0])` |
| docs/com.mtk.map/validation/native/text_pages.lm2 | 87 | pointer | `@Block` | `right :@Block (cast: (@Block) pages[2])` |
| docs/com.mtk.map/validation/native/text_pages.lm2 | 88 | pointer | `@Block` | `middle :@Block (cast: (@Block) pages[1])` |
| docs/com.mtk.map/validation/native/text_pages.lm2 | 96 | pointer | `@` | `choices[0] := (cast: (@) "middle :[]char \"!без меток\"")` |
| docs/com.mtk.map/validation/native/text_pages.lm2 | 97 | pointer | `@` | `choices[1] := (cast: (@) "middle :[]char \"!е{color:green}🙂{end}ё\"")` |
| docs/com.mtk.map/validation/native/text_pages.lm2 | 98 | pointer | `@` | `choices[2] := (cast: (@) "middle :[]char \"!{a}{b}в{end:a}{end}\"")` |
| docs/com.mtk.map/validation/native/text_pages.lm2 | 99 | pointer | `@` | `choices[3] := (cast: (@) "middle :[]char \"!{outer: {inside} text}\"")` |
| docs/com.mtk.map/validation/native/text_pages.lm2 | 100 | pointer | `@` | `choices[4] := (cast: (@) "middle :[]char \"!\"")` |
| docs/com.mtk.map/validation/native/text_pages.lm2 | 101 | pointer | `@` | `choices[5] := (cast: (@) "middle :[]char \"!{note}\"")` |
| docs/com.mtk.map/validation/native/text_pages.lm2 | 104 | pointer | `@char` | `next :@char (cast: (@char) choices[i % 6])` |
| docs/com.mtk.map/validation/native/text_pages.lm2 | 107 | pointer | `@char` | `previous :@char (cast: (@char) lines[1])` |
| docs/com.mtk.map/validation/native/text_pages.lm2 | 114 | pointer | `@` | `lines[1] := (cast: (@) next)` |
| docs/com.mtk.map/validation/native/text_pages.lm2 | 140 | pointer | `@char` | `old :@char (cast: (@char) choices[0])` |
| docs/com.mtk.map/validation/native/text_pages.lm2 | 143 | pointer | `@char` | `same :@char (cast: (@char) lines[1])` |
| docs/com.mtk.map/validation/native/text_pages.lm2 | 156 | pointer | `@` | `lines[1] := (cast: (@) empty)` |
| docs/com.mtk.map/validation/native/text_pages.lm2 | 167 | pointer | `@Block` | `if: MixTextPage\block\close((cast: (@Block) pages[i])) = 0` |
| docs/com.mtk.map/validation/native/text_pages.lm2 | 232 | pointer | `@` | `lines[k] := (cast: (@) c.strdup(@next[0]))` |
| docs/com.mtk.map/validation/native/text_pages.lm2 | 237 | pointer | `@char` | `size :int c.snprintf(@combined[0] 512U "%s\n%s\n%s" (cast: (@char) lines[0]) (cast: (@char) lines[1]) (cast: (@char) lines[2]))` |
| docs/com.mtk.map/validation/native/text_pages.lm2 | 237 | pointer | `@char` | `size :int c.snprintf(@combined[0] 512U "%s\n%s\n%s" (cast: (@char) lines[0]) (cast: (@char) lines[1]) (cast: (@char) lines[2]))` |
| docs/com.mtk.map/validation/native/text_pages.lm2 | 237 | pointer | `@char` | `size :int c.snprintf(@combined[0] 512U "%s\n%s\n%s" (cast: (@char) lines[0]) (cast: (@char) lines[1]) (cast: (@char) lines[2]))` |
| docs/com.mtk.map/validation/native/text_pages.lm2 | 253 | pointer | `@Block` | `if: MixTextPage\block\close((cast: (@Block) pages[i])) = 0` |
| docs/com.mtk.map/validation/temporary/engine.lm2 | 40 | pointer | `@char` | `a :@char (cast: (@char) c.malloc(8193U))` |
| docs/com.mtk.map/validation/temporary/engine.lm2 | 41 | pointer | `@char` | `b :@char (cast: (@char) c.malloc(8193U))` |
| docs/com.mtk.map/validation/temporary/engine.lm2 | 73 | pointer | `@char` | `ink :@char (cast: (@char) c.malloc(count + 1U))` |
| docs/com.mtk.map/validation/temporary/engine.lm2 | 149 | pointer | `@c.MixaCalcOp` | `ops :@c.MixaCalcOp (cast: (@c.MixaCalcOp) c.calloc(256U sizeof(c.MixaCalcOp)))` |
| docs/com.mtk.map/validation/temporary/engine.lm2 | 150 | pointer | `@c.decNumber` | `numbers :@c.decNumber (cast: (@c.decNumber) c.calloc(257U sizeof(c.decNumber)))` |
| docs/com.mtk.map/validation/temporary/help_catalogue.lm2 | 34 | pointer | `@char` | `result := c.strdup((cast: (@char) c.sqlite3_column_text(stmt 0)))` |
| docs/com.mtk.map/validation/temporary/help_http.lm2 | 86 | pointer | `@char` | `dst :@char (cast: (@char) c.malloc(c.strlen(a) + c.strlen(b) + 1U))` |
| docs/com.mtk.map/validation/temporary/help_messages.lm2 | 97 | pointer | `@char` | `msg := (cast: (@char) c.calloc(size + 1U 1U))` |
| docs/com.mtk.map/validation/temporary/oldkit_code.lm2 | 58 | qualified | `|c\\."` | `part :@char HostRewrite.rule\apply(c.strndup(s n) "cast: \|c\\." "")` |
| docs/com.mtk.map/world/tree.lm2 | 32 | pointer | `@KernelLmx` | `model :@KernelLmx (cast: (@KernelLmx) @Node)` |
| docs/com.mtk.map/world/tree.lm2 | 33 | pointer | `@Node` | `return: (cast: (@Node) Arrays\duplicate_fields_to_ref_lmx\made(model))` |
| docs/com.mtk.map/world/tree.lm2 | 42 | pointer | `@Node` | `child :@Node (cast: (@Node) node\first)` |
| docs/com.mtk.map/world/tree.lm2 | 46 | pointer | `@Node` | `after :@Node (cast: (@Node) node\next)` |
| docs/com.mtk.map/world/tree.lm2 | 48 | pointer | `@Node` | `after := (cast: (@Node) node\up)` |
| docs/com.mtk.map/world/tree.lm2 | 59 | pointer | `@Document` | `doc :@Document (cast: (@Document) directory\documents)` |
| docs/com.mtk.map/world/tree.lm2 | 62 | pointer | `@Document` | `older :@Document (cast: (@Document) doc\older)` |
| docs/com.mtk.map/world/tree.lm2 | 66 | pointer | `@Node` | `MixWorld\forest\discard((cast: (@Node) directory\sentinel))` |
| docs/com.mtk.map/world/tree.lm2 | 96 | pointer | `@char` | `fresh\digit := (cast: (@char) c.malloc(n + 1U))` |
| docs/com.mtk.map/world/tree.lm2 | 143 | pointer | `@Node` | `at :@Node (cast: (@Node) parent\first)` |
| docs/com.mtk.map/world/tree.lm2 | 150 | pointer | `@Node` | `at := (cast: (@Node) at\next)` |
| docs/com.mtk.map/world/tree.lm2 | 177 | pointer | `@char` | `copy :@char (cast: (@char) c.malloc(size))` |
| docs/com.mtk.map/world/tree.lm2 | 183 | pointer | `@Node` | `node := MixWorld\walk\find((cast: (@Node) directory\sentinel) copy mode)` |
| docs/com.mtk.map/world/tree.lm2 | 200 | pointer | `@Document` | `known :@Document (cast: (@Document) directory\documents)` |
| docs/com.mtk.map/world/tree.lm2 | 204 | pointer | `@Document` | `known := (cast: (@Document) known\older)` |
| docs/com.mtk.map/world/tree.lm2 | 241 | pointer | `@Node` | `at := (cast: (@Node) at\up)` |
| docs/com.mtk.map/world/value.lm2 | 39 | pointer | `@Document` | `doc :@Document (cast: (@Document) asset\doc)` |
| docs/com.mtk.map/world/value.lm2 | 52 | pointer | `@Chain` | `chain :@Chain (cast: (@Chain) asset\authority)` |
| docs/com.mtk.map/world/value.lm2 | 61 | pointer | `@Ticket` | `ancestor := (cast: (@Ticket) ancestor\ancestor)` |
| docs/com.mtk.map/world/value.lm2 | 72 | pointer | `@Document` | `doc :@Document (cast: (@Document) asset\doc)` |
| docs/com.mtk.map/world/value.lm2 | 106 | pointer | `@Document` | `doc :@Document (cast: (@Document) asset\doc)` |
| docs/com.mtk.map/world/value.lm2 | 109 | pointer | `@Image` | `image :@Image (cast: (@Image) asset\primary)` |
| docs/com.mtk.map/world/value.lm2 | 124 | pointer | `@byte` | `packet :@byte (cast: (@byte) c.malloc(capacity))` |
| docs/com.mtk.map/world/value.lm2 | 130 | pointer | `@byte` | `if: MixSodium\field\seal(key packet src n (cast: (@byte) @boundData[0]) lengthBytes (packet + 24U) (size - 24U)) = 0` |
| docs/com.mtk.map/world/value.lm2 | 155 | pointer | `@Image` | `primary :@Image (cast: (@Image) asset\primary)` |
| docs/com.mtk.map/world/value.lm2 | 165 | pointer | `@byte` | `copy :@byte (cast: (@byte) c.malloc(size))` |
| docs/com.mtk.map/world/value.lm2 | 198 | pointer | `@byte` | `packet :@byte (cast: (@byte) image\bytes)` |
| docs/com.mtk.map/world/value.lm2 | 209 | pointer | `@byte` | `if: MixSodium\field\open(key packet (packet + 24U) (image\size - 24U) (cast: (@byte) @boundData[0]) n out room) = 0` |
| docs/com.mtk.map/world/check/check.lm2 | 57 | pointer | `@Node` | `up :@Node (cast: (@Node) root\up)` |
| docs/com.mtk.map/world/check/check.lm2 | 118 | pointer | `@byte` | `data :@byte (cast: (@byte) "header")` |
| docs/com.mtk.map/world/check/check.lm2 | 129 | pointer | `@Node` | `if: MixWorldData\read\current(plain (cast: (@Node) outer\primary) header 0 12 0 @result[0] 16U @n) != 0` |
| docs/com.mtk.map/world/check/check.lm2 | 145 | pointer | `@Image` | `primary :@Image (cast: (@Image) asset\primary)` |
| docs/com.mtk.map/world/check/check.lm2 | 180 | pointer | `@byte` | `source :@byte (cast: (@byte) "document:\n    title: \"World\"\n    item:\n        caption: \"Mix\"\n    item:\n        caption: \"LMX\"\n")` |
| docs/com.mtk.map/world/check/check.lm2 | 181 | pointer | `@char` | `n :size_t c.strlen((cast: (@char) source))` |
| docs/com.mtk.map/world/check/check.lm2 | 198 | pointer | `@char` | `if: WorldConsumer\projection\check((cast: (@char) @out[0]) count) = 0` |
| docs/com.mtk.map/world/check/check.lm2 | 223 | pointer | `@byte` | `altered :@byte (cast: (@byte) sink\bytes)` |
