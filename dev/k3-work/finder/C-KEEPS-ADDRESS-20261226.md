# C functions that keep a buffer address after they return

Scope: the four folders in the request (`lmx-dev/kernel-3/kernel`, `lmx-dev/libraries`, `docs/com.mtk.map/lmx_commander`, `dev/mixa_sandbox/lmx_commander`) at origin/main `913a7d699`. Read: every `c.…` call in the `.lm2` files (705 distinct functions), and the `.c`/`.h` files for the API families listed in the request. Generated `.lm1` files are intermediate output and are not read here, except where a line is quoted.

Read only; nothing was built or run.

## 1. Places where a buffer address outlives the call that gave it

Each place was read in its context. "Lifetime" says what keeps the memory alive.

| # | Where | Function | What is kept | Lifetime | Verdict |
|---|---|---|---|---|---|
| 1 | `lmx-dev/kernel-3/kernel/platform.lm2:1177` | `c.pthread_create(… callback)` | the callback carrier record (an LMX record, not a text buffer), passed as the thread argument | the thread runs after the call returns; `callback.lm2` (thread_entry, ~219-228) and the execution-root token keep the record until the caller releases it after joining | safe by design |
| 2 | `lmx-dev/kernel-3/kernel/platform.lm2:627` | `c.CreateThread(… callback …)` | same record, Windows branch | same as 1 | safe by design |
| 3 | `lmx-dev/kernel-3/kernel/interpreter.lm2:9703-9708` | `c.setjmp(@point)` | address of the local `jmp_buf` in `(turn\landing)@` | the address is restored to `outer` at 9708, after the call returns | safe: cleared before the frame ends |
| 4 | `lmx-dev/kernel-3/kernel/thread.lm2:971-974` | `c.setjmp(@point)` | address of the local `jmp_buf` in `(fields\landing)@` | cleared to 0 at 974 | safe |
| 5 | `lmx-dev/libraries/wwm/peer.lm2:175-180` | `c.llhttp_init(@parser c.HTTP_RESPONSE @settings)` | llhttp keeps the pointer to `settings`; both are locals of method `read:` | the parser lives inside `read:` | safe within the method |
| 6 | `lmx-dev/libraries/wwm/text_blocks.lm2:352` | `c.cJSON_AddItemReferenceToArray(result block)` | references to child nodes of the input `blocks`; `result` is returned | the author's comment at line 347: "Immutable payloads are shared for the duration of this turn" | kept beyond return by design; the lifetime is the turn |
| 7 | `lmx-dev/libraries/wwm/checkpoint.lm2:193` | `c.cJSON_AddItemReferenceToObject(row "collaboration" doc\collaboration)` | reference to `doc`'s node in `row` | `row` is printed and freed in the same method | safe within the method |
| 8 | `lmx-dev/libraries/check/mcp/mcp_probe.lm2:200` | `c.cJSON_AddItemReferenceToObject(request "params" params)` | reference to `params` in `request` | `request` is printed and deleted at 203 | safe within the method |
| 9 | `lmx-dev/libraries/check/pty/compare.lm2:30, 38` | `c.strtok_r(@copy[0] …, @state)` | `state` keeps a pointer into the local `copy :[32769]char` | local to method `words:`; not used after return | safe within the method |
| 10 | `docs/com.mtk.map/lmx_commander/native/tests/find.lm2:26-27` | `c.strtok_r(at " " @state)` | the same, `at` into the caller's string | within the method | safe within the method |
| 11 | `docs/com.mtk.map/lmx_commander/native/win/port_audio.h:19-30` (C) | `ma_decoder_init(…, p, &p->decoder)` and `ma_sound_init_from_data_source(…, &p->decoder, …, sound)` | the sound keeps the decoder inside `p` (the struct is the sound's own storage), and `pUserData` is `p` | `nc_audio_close` calls `ma_sound_uninit` (30) before the struct goes | safe if closed in that order |
| 12 | `docs/com.mtk.map/lmx_commander/native/win/port_sessions.h:296` (C) | `CreateThread(…, p->console, …)` | the HPCON handle value, not a buffer address | the helper thread owns it after the session clears `p->console` | not a buffer; out of scope |
| 13 | `lmx-dev/libraries/process/process.c:855-886` (C) | `CreateThread(…, &out_rd / &err_rd / &wr, …)` | addresses of locals of the same function | `WaitForMultipleObjects` at 878 and 886 (INFINITE on the timeout path) joins every thread; no `return` between creation and join in the shown code | safe: joined before the frame ends |
| 14 | `docs/com.mtk.map/lmx_commander/native/tests/compare_frame.h:17` (C, test only) | `vterm_screen_set_callbacks(surface, &callbacks, NULL)` | address of a `static const` table | static storage | safe |

Summary of 1–14: nothing found that keeps an address of a caller's buffer after the caller returns, except by design (items 1, 2, 6, which are the callback carrier and the turn-scoped cJSON references). Items 3 and 4 are frame-scoped and are cleared before the frame ends.

## 2. Families checked with no retention found

| Family | Result |
|---|---|
| `setvbuf`, `setbuf`, `setlinebuf` | Only with a NULL buffer: `c.setvbuf(c.stdout, 0, c._IONBF, 0)` (`dev/mixa_sandbox/lmx_commander/tests/mixa_process_fixture.lm1:19`), `c.setbuf(… stdout, 0)` (in `.lm1` tests and in `mixa_share.txt`). No address of our buffer. |
| `putenv` | None. `setenv` (3 uses) copies. |
| `strtok` (not `_r`) | None. `strtok_r`: items 9 and 10, within the method. |
| `sqlite3_bind_text` | 5 uses, all with `c.SQLITE_TRANSIENT` (copy): `lmx-dev/libraries/db/db.lm2:141`, `lmx-dev/libraries/mcp/actions/catalogue.lm2:74`, `lmx-dev/libraries/mcp/agent/lookup.lm2:59`, `docs/com.mtk.map/lmx_commander/examples/catalogue/publish.lm2:57`, `docs/com.mtk.map/lmx_commander/examples/catalogue.lm2:73`. `SQLITE_STATIC` is not used anywhere in the four folders. `sqlite3_bind_blob`, `_text16`, `_pointer`, `sqlite3_result_*`: none. |
| SDL surfaces from pixels (`SDL_CreateRGBSurfaceFrom` and variants) | None. |
| `curl_easy_setopt` | None. |
| Async and overlapped I/O (`aio_*`, `lio_listio`, `io_submit`) | None. Every `ReadFile`/`WriteFile` in these folders passes overlapped = 0 or NULL (`lmx-dev/kernel-3/kernel/platform.lm2:594` and the `dev/mixa_sandbox` `*_win32.lm2` files), so each call is synchronous and copies nothing that lasts. |
| miniaudio (`ma_decoder_init_memory`, `ma_audio_buffer_init`, `ma_device_init`) | None. `ma_sound_init_from_file` (`docs/com.mtk.map/lmx_commander/native/port_apps.h:33`): the path is read while opening; I did not check miniaudio's source for this. |
| miniz (`mz_zip_reader_init_mem`, `mz_zip_writer_init_heap`) | None. `mz_zip_reader_init_cfile` keeps a `FILE *`, not a buffer. |
| `sigaltstack`, `dyad_write*` | None. |
| `vterm_input_write` | Copies its input; not retained. |
| Windows string references (`WindowsCreateStringReference`) | None. |

## 3. Functions that receive buffer addresses (copy or use during the call)

These get our buffer addresses and do not keep them. Counts are `c.…` call sites in LMX code across the four folders. The list is the most used ones with a pointer argument:

`c.strcmp` 770, `c.strlen` 408, `c.snprintf` 280, `c.printf` 184, `c.memcpy` 139, `c.strcpy` 112, `c.fprintf` 66, `c.strspn` 65, `c.strncmp` 63, `c.strstr` 71, `c.memset` 43, `c.memcmp` 39, `c.fputs` 36, `c.strchr` 43, `c.strcat` 24, `c.memmove` 22, `c.fwrite` 9, `c.fread` 8, `c.read`/`c.write` 18/10, `c.getenv` 78, `c.access` 67, `c.stat`/`c.fstat` 14/14, `c.mkdir` 32, `c.unlink` 8, `c.rename` 21, `c.decQuadFromString` 30, `c.decQuadToString` 25.

The allocators `c.malloc`, `c.calloc`, `c.realloc`, `c.free` (85, 178, 19, 776) take ownership of blocks, not borrowed buffers; they are outside this question.

## 4. Limits

- Retention was checked by family name and by reading each call that matches. A C function of our own (`nc_*`, `nm_*`, `nb_*`, `mixa_*`, `lmx_*`) that stores an argument pointer in a static or global was not audited; only the families above were searched in those sources.
- Items 6 and 11 depend on the lifetime rules written in the source comments, which I did not verify by running.
- `.lm1` files were used only for the `setbuf` and `setvbuf` lines, which show NULL buffers.
