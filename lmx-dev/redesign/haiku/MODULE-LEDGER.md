# Реестр модулей старого ядра для переписывания (задача C)

Запрос: FABLE-HAIKU-REDESIGN-20261206-01, задача C (только чтение). Исполнитель: Haiku.

**Источник.** Полная стадия последней Windows-сборки на этой машине: `build2/opus-lw/stage-win-s5-19/` (каталог не в git; это выход сборки). Просмотрены: `src/l2src/*.lm2` — **98** модулей, `tools/*.lm2` — **37** модулей. Итого **135**.

**Правила подсчёта.**
- строки — число строк файла (перевод строки в конце не считается отдельной строкой);
- `fn:` и `sub:` — число строк, которые **начинаются** с этих слов в колонке 0. Строки с отступом (в `src/l2src` их 40 с `fn:`/`sub:`, внутри тела) в колонки не входят;
- «цель» — первый комментарий модуля, т. е. первая строка, которая после пробелов начинается с `#`; текст дан дословно без `#`; больше 20 слов — первые 20 и «…». Если комментария нет — «no comment»;
- `predef:` — все заголовки, перечисленные строками `predef: "…"`, в порядке файла;
- групповое слово — **мой выбор по имени файла и первому комментарию**. Слова: parser, builder, interpreter, former-frontend, l1-backend, arena, records, names, copy-merge, gc, thread-mail, tools, unit-check, other. «other» — то, что не укладывается в остальные.

**Итоги.** Строк всего: 217 235; `fn:` в колонке 0: 6 417; `sub:` в колонке 0: 214; заголовков `predef:`: 579. Модулей без комментария: 1 (`convert.lm2`). CRLF нет ни в одном файле.

**Группы (число модулей).** tools 38; unit-check 21; records 13; other 10; arena 9; former-frontend 8; names 8; thread-mail 7; l1-backend 6; copy-merge 4; interpreter 4; parser 4; gc 2; builder 1

## Таблица

| файл | каталог | строк | `fn:` | `sub:` | цель (первый комментарий, ≤20 слов) | `predef:` | группа |
| --- | --- | ---: | ---: | ---: | --- | --- | --- |
| `convert.lm2` | src/l2src | 126 | 0 | 0 | no comment | — | records |
| `convert_impl.lm2` | src/l2src | 394 | 71 | 0 | Receivers named by the rows of convert.lm2 (author, Q33, 2026-09-26; LMX_blog/q/q33.md). | — | records |
| `l1_backend_emit.lm2` | src/l2src | 3908 | 53 | 0 | Ordinary L2 expression, declaration and header-field emitters for L1-to-C. | `l1src/p0.h.lm1`, `l1src/l1_backend_scratch.h.lm1`, `l2src/l1_backend_text.h.lm1`, `l2src/l1_backend_state_helpers.h.lm1` | l1-backend |
| `l1_backend_platform_posix.lm2` | src/l2src | 18 | 3 | 0 | Ordinary L2 default-platform bodies; native getcwd conversion stays with the target header. | — | l1-backend |
| `l1_backend_platform_win.lm2` | src/l2src | 22 | 3 | 0 | Ordinary L2 Windows backend platform bodies. Native headers own their ABI. | — | l1-backend |
| `l1_backend_state_helpers.lm2` | src/l2src | 1810 | 50 | 2 | Ordinary L2 state, type and declaration helpers of the L1-to-C translator. | `l1src/p0.h.lm1`, `l1src/l1_backend_scratch.h.lm1`, `l2src/l1_backend_text.h.lm1` | l1-backend |
| `l1_backend_text.lm2` | src/l2src | 1792 | 77 | 1 | Ordinary L2 writer, text and path helpers for the L1-to-C translator. | `l1src/p0.h.lm1`, `l1src/l1_backend_scratch.h.lm1` | l1-backend |
| `l2_consumer_uses.lm2` | src/l2src | 413 | 11 | 0 | Concrete written call observations retain the ordinary compiler source | `l2src/l2_application.h.lm1`, `l2src/l2_consumer_uses_abi.h.lm1` | other |
| `l2_copy_uses.lm2` | src/l2src | 178 | 4 | 0 | Compiler used-copy inventory, not runtime binding or permission metadata. | — | copy-merge |
| `l2_driver.lm2` | src/l2src | 3470 | 54 | 9 | Complete launch/observation driver in ordinary L2. | `l2src/lmx.h.lm1`, `l2src/lmx_primitive.h.lm1`, `l2src/l2_driver_state_decl.lm1`, `l2src/lmx_value_owned.h.lm1`, `l2src/lmx_walk.h.lm1`, `l2src/lmx_call.h.lm1`, `l2src/lmx_graph.h.lm1`, `l2src/lmx_arena.h.lm1`, `l2src/lmx_pool.h.lm1`, `l2src/lmx_implements.h.lm1`, `l2src/lmx_arena_refs.h.lm1`, `l2src/lmx_source_names.h.lm1`, `l2src/lmx_ids.h.lm1`, `l2src/lmx_array_ref_owned.h.lm1` | tools |
| `l2_frontend_alloc.lm2` | src/l2src | 518 | 23 | 0 | Ordinary L2 compiler allocation and text helpers. | `l2src/l2_application.h.lm1`, `l2src/l2_frontend_helpers.h.lm1` | former-frontend |
| `l2_frontend_context.lm2` | src/l2src | 2736 | 141 | 0 | Ordinary L2 frontend context, visibility and source identity helpers. | `l2src/l2_application.h.lm1`, `l2src/l2_frontend_helpers.h.lm1`, `l2src/l2_frontend_alloc.h.lm1`, `l2src/l2_frontend_values.h.lm1`, `l2src/l2_frontend_views.h.lm1` | names |
| `l2_frontend_coords.lm2` | src/l2src | 2201 | 116 | 0 | Ordinary L2 source-coordinate, namespace and schema helpers. | `l2src/l2_application.h.lm1`, `l2src/l2_frontend_helpers.h.lm1`, `l2src/l2_frontend_alloc.h.lm1`, `l2src/l2_frontend_values.h.lm1`, `l2src/l2_frontend_views.h.lm1`, `l2src/l2_frontend_context.h.lm1`, `l2src/l2_frontend_types.h.lm1` | names |
| `l2_frontend_core.lm2` | src/l2src | 16747 | 513 | 2 | Ordinary L2 frontend: all remaining original functions; no maintained L1 bodies. | `l1src/p0.h.lm1`, `l2src/l2_application.h.lm1`, `l2src/l2_frontend_coords.h.lm1`, `l2src/l2_frontend_resolve.h.lm1`, `l2src/l2_frontend_helpers.h.lm1`, `l2src/l2_frontend_values.h.lm1`, `l2src/l2_frontend_types.h.lm1`, `l2src/l2_frontend_views.h.lm1`, `l2src/l2_frontend_useplan.h.lm1`, `l2src/l2_frontend_lower.h.lm1`, `l2src/l2_frontend_context.h.lm1`, `l2src/l2_frontend_alloc.h.lm1`, `l2src/l2_consumer_uses.lm1`, `l2src/l2_frontend_intern.h.lm1`, `l2src/l2_machine_types.lm1`, `l2src/l2_receiving_source.lm1` | former-frontend |
| `l2_frontend_emit.lm2` | src/l2src | 21090 | 445 | 0 | Ordinary L2 frontend: all remaining original functions; no maintained L1 bodies. | `l1src/p0.h.lm1`, `l2src/l2_application.h.lm1`, `l2src/l2_frontend_coords.h.lm1`, `l2src/l2_frontend_resolve.h.lm1`, `l2src/l2_frontend_helpers.h.lm1`, `l2src/l2_frontend_values.h.lm1`, `l2src/l2_frontend_types.h.lm1`, `l2src/l2_frontend_views.h.lm1`, `l2src/l2_frontend_useplan.h.lm1`, `l2src/l2_frontend_lower.h.lm1`, `l2src/l2_frontend_context.h.lm1`, `l2src/l2_frontend_alloc.h.lm1`, `l2src/l2_consumer_uses.lm1`, `l2src/l2_frontend_intern.h.lm1`, `l2src/l2_machine_types.lm1`, `l2src/l2_receiving_source.lm1`, `l2src/l2_frontend_core.h.lm1` | former-frontend |
| `l2_frontend_graph.lm2` | src/l2src | 1580 | 42 | 4 | The machine path of the frontend over the clean Lmx graph (route 331, step 2: Codex, CODEX-OPUS-331-ROUTE-REPLY; | `l2src/lmx_arena.h.lm1`, `l2src/lmx_graph.h.lm1`, `l2src/lmx_graph_run.h.lm1`, `l2src/l2_graph_build.h.lm1`, `l2src/l2_frontend_types.h.lm1`, `l2src/l2_frontend_intern.h.lm1`, `l2src/l2_frontend_emit.h.lm1`, `l1src/libc_abi.lm1` | former-frontend |
| `l2_frontend_helpers.lm2` | src/l2src | 4111 | 295 | 3 | Ordinary L2 frontend helpers; declarations come from the existing L3 recipe. | `l2src/l2_application.h.lm1`, `l1src/p0.h.lm1` | former-frontend |
| `l2_frontend_intern.lm2` | src/l2src | 803 | 19 | 0 | Ordinary L2 frontend signature interning and source directive ledgers. | `l1src/p0.h.lm1`, `l2src/l2_frontend_helpers.h.lm1`, `l2src/l2_frontend_alloc.h.lm1`, `l2src/l2_frontend_values.h.lm1`, `l2src/l2_frontend_views.h.lm1`, `l2src/l2_frontend_types.h.lm1`, `l2src/l2_frontend_resolve.h.lm1` | names |
| `l2_frontend_lower.lm2` | src/l2src | 22295 | 622 | 0 | Ordinary L2 frontend expression, call and statement lowering. | `l1src/p0.h.lm1`, `l2src/l2_application.h.lm1`, `l2src/l2_frontend_coords.h.lm1`, `l2src/l2_frontend_helpers.h.lm1`, `l2src/l2_frontend_resolve.h.lm1`, `l2src/l2_frontend_values.h.lm1`, `l2src/l2_frontend_views.h.lm1`, `l2src/l2_frontend_alloc.h.lm1`, `l2src/l2_frontend_useplan.h.lm1`, `l2src/l2_frontend_context.h.lm1`, `l2src/l2_frontend_types.h.lm1`, `l2src/l2_copy_uses.h.lm1` | former-frontend |
| `l2_frontend_resolve.lm2` | src/l2src | 5690 | 150 | 0 | Ordinary L2 frontend name, path, declaration and value resolution. | `l1src/p0.h.lm1`, `l2src/l2_application.h.lm1`, `l2src/l2_frontend_types.h.lm1`, `l2src/l2_frontend_helpers.h.lm1`, `l2src/l2_frontend_context.h.lm1`, `l2src/l2_frontend_values.h.lm1`, `l2src/l2_frontend_coords.h.lm1`, `l2src/l2_frontend_alloc.h.lm1`, `l2src/l2_frontend_views.h.lm1`, `l2src/l2_machine_types.h.lm1` | names |
| `l2_frontend_types.lm2` | src/l2src | 2579 | 92 | 0 | Ordinary L2 frontend type, contract and predef/snapshot projections. | `l2src/l2_application.h.lm1`, `l2src/l2_frontend_helpers.h.lm1`, `l2src/l2_frontend_alloc.h.lm1`, `l2src/l2_frontend_values.h.lm1`, `l2src/l2_frontend_views.h.lm1`, `l2src/l2_frontend_context.h.lm1` | records |
| `l2_frontend_useplan.lm2` | src/l2src | 4938 | 164 | 0 | Ordinary L2 frontend ownership, finite catalogs and use-plan emission. | `l1src/p0.h.lm1`, `l2src/l2_application.h.lm1`, `l2src/l2_frontend_resolve.h.lm1`, `l2src/l2_frontend_views.h.lm1`, `l2src/l2_frontend_coords.h.lm1`, `l2src/l2_frontend_alloc.h.lm1`, `l2src/l2_frontend_helpers.h.lm1`, `l2src/l2_frontend_types.h.lm1`, `l2src/l2_frontend_context.h.lm1`, `l2src/l2_frontend_values.h.lm1`, `l2src/l2_copy_uses.h.lm1` | former-frontend |
| `l2_frontend_values.lm2` | src/l2src | 4229 | 216 | 0 | Ordinary L2 frontend value, ownership and representation helpers. | `l2src/l2_application.h.lm1`, `l2src/l2_frontend_helpers.h.lm1`, `l2src/l2_frontend_alloc.h.lm1` | records |
| `l2_frontend_views.lm2` | src/l2src | 1351 | 87 | 0 | Ordinary L2 frontend namespace, callable and source views. | `l2src/l2_application.h.lm1`, `l2src/l2_frontend_helpers.h.lm1`, `l2src/l2_frontend_alloc.h.lm1`, `l2src/l2_frontend_values.h.lm1` | names |
| `l2_graph_build.lm2` | src/l2src | 2371 | 79 | 0 | The builder of the clean graph from the P0 tree (docs/kernel-implementation.ru.md, EN beside it; §1a, §3): the one | `l1src/p0.h.lm1`, `l1src/parser.lm1`, `l2src/lmx_arena.h.lm1`, `l2src/lmx_types.h.lm1`, `l2src/lmx_array_owned.h.lm1`, `l2src/lmx_graph.h.lm1`, `l2src/lmx_graph_run.h.lm1`, `l2src/lmx_source_names.h.lm1`, `l2src/lmx_graph_copy_owned.h.lm1`, `l1src/libc_abi.lm1` | builder |
| `l2_graph_emit.lm2` | src/l2src | 3618 | 81 | 10 | Shared L1 emission for graph tools and selected live Structures. | `l2src/lmx_arena.h.lm1`, `l2src/lmx_types.h.lm1`, `l2src/lmx_graph.h.lm1`, `l2src/lmx_graph_run.h.lm1`, `l2src/l2_graph_emit.h.lm1`, `l2src/lmx_source_names.h.lm1`, `l2src/lmx_graph_copy_owned.h.lm1`, `l1src/libc_abi.lm1` | l1-backend |
| `l2_graph_retype.lm2` | src/l2src | 648 | 17 | 5 | The translation of the records of the historical notation of a reference into the current prefix notation (step 23.7 of … | `l1src/p0.h.lm1`, `l1src/parser.lm1`, `l1src/libc_abi.lm1` | other |
| `l2_graph_tool.lm2` | src/l2src | 2241 | 47 | 23 | Command line for building, inspecting, translating and running clean graphs. | `l1src/p0.h.lm1`, `l1src/parser.lm1`, `l2src/lmx_arena.h.lm1`, `l2src/lmx_types.h.lm1`, `l2src/lmx_graph.h.lm1`, `l2src/lmx_graph_run.h.lm1`, `l2src/lmx_source_names.h.lm1`, `l2src/lmx_graph_copy_owned.h.lm1`, `l2src/l2_graph_build.h.lm1`, `l2src/l2_graph_retype.h.lm1`, `l2src/l2_graph_emit.h.lm1`, `l1src/libc_abi.lm1` | tools |
| `l2_libc.lm2` | src/l2src | 11 | 2 | 0 | Ordinary L2 bodies for the two libc stream accessors. | — | other |
| `l2_machine_types.lm2` | src/l2src | 22 | 2 | 0 | Common C99 machine-expression result contracts. These functions use the | `l1src/p0.h.lm1`, `l2src/l2_machine_types_abi.h.lm1` | records |
| `l2_receiving_source.lm2` | src/l2src | 152 | 6 | 0 | Receiving declarations retain their active receiver/arguments tree. | `l2src/l2_application.h.lm1`, `l2src/l2_receiving_source_abi.h.lm1` | other |
| `lmx_arena.lm2` | src/l2src | 1166 | 39 | 9 | The manager of the arena. Lingvamyxa_spec.txt 2, 6.5; Mikhail, 2026-09-17: "У нас есть | `l2src/lmx_arena.h.lm1`, `l2src/lmx_call.h.lm1`, `l2src/lmx_pool.h.lm1`, `l2src/lmx_arena_refs.h.lm1`, `l2src/lmx_primitive.h.lm1`, `l2src/lmx_walk.h.lm1`, `l2src/lmx_value_owned.h.lm1`, `l2src/lmx_types.h.lm1`, `l2src/lmx_arena_blocks.lm1`, `l2src/lmx_range.lm1` | arena |
| `lmx_arena_blocks.lm2` | src/l2src | 139 | 6 | 0 | All list access requires exclusive ownership supplied by the caller; no allocator, global registry or | `l2src/lmx_arena_blocks.h.lm1` | arena |
| `lmx_arena_refs.lm2` | src/l2src | 343 | 16 | 0 | Arena's array of references: a Structure's child-pointer array is an array of | `l2src/lmx_arena.h.lm1`, `l2src/lmx_pool.h.lm1`, `l2src/lmx_implements.h.lm1`, `l2src/lmx_source_names.h.lm1`, `l2src/lmx_walk.h.lm1` | arena |
| `lmx_array_owned.lm2` | src/l2src | 395 | 15 | 0 | Owned scalar Array record. This includes Array<@T>: its descriptor type is | `l2src/lmx_arena.h.lm1`, `l2src/lmx_pool.h.lm1`, `l2src/lmx_chars.h.lm1`, `l2src/lmx_arena_refs.h.lm1`, `l2src/lmx_types.h.lm1` | records |
| `lmx_array_ref_owned.lm2` | src/l2src | 78 | 5 | 0 | Owned ARRAY_OF_LMX/DESC graph header using native pointer elements. An empty | `l2src/lmx_arena.h.lm1`, `l2src/lmx_pool.h.lm1` | records |
| `lmx_call.lm2` | src/l2src | 743 | 38 | 4 | Common call and publication, direct machine entries (L2 section20). | `l2src/lmx_call.h.lm1`, `l2src/lmx_arena_refs.h.lm1`, `l2src/lmx_implements.h.lm1`, `l2src/lmx_walk.h.lm1`, `l2src/lmx_value_owned.h.lm1`, `l2src/lmx_primitive.h.lm1`, `l2src/lmx_graph.h.lm1`, `l2src/lmx_source_names.h.lm1`, `l1src/libc_abi.lm1` | interpreter |
| `lmx_chars.lm2` | src/l2src | 94 | 3 | 0 | The interned character table for immutable literals and temporary values. | `l2src/lmx_arena.h.lm1`, `l2src/lmx_pool.h.lm1` | records |
| `lmx_chars_owned.lm2` | src/l2src | 44 | 2 | 0 | Fresh complete byte table in exclusively held Message storage. The caller | `l2src/lmx_arena.h.lm1`, `l2src/lmx_pool.h.lm1` | records |
| `lmx_checks.lm2` | src/l2src | 101 | 5 | 0 | The module of checks and the types of L3 (the author 2026-11-18, LMX_blog/2026-11-18.md#interpreter-runs-l2: «сделайте | `l2src/lmx_arena.h.lm1` | unit-check |
| `lmx_child.lm2` | src/l2src | 188 | 9 | 0 | Construct privately first; only the parent's successful boundary publishes. | `l2src/lmx_graph.h.lm1`, `l2src/lmx_child.h.lm1`, `l2src/lmx_service.h.lm1`, `l2src/lmx_graph_copy_owned.h.lm1`, `l2src/lmx_arena_refs.h.lm1`, `l2src/lmx_implements.h.lm1`, `l2src/lmx_pool.h.lm1` | other |
| `lmx_clock.lm2` | src/l2src | 37 | 8 | 0 | The cycle owns the clock. Records receive readings from their caller. | `l2src/lmx_clock.h.lm1`, `l2src/lmx_platform.lm1` | other |
| `lmx_gc.lm2` | src/l2src | 67 | 2 | 0 | The Thread's explicit roots use the same physical graph marker as every | `l2src/lmx_gc_graph.lm1`, `l2src/lmx_post.lm1` | gc |
| `lmx_gc_graph.lm2` | src/l2src | 673 | 22 | 1 | Physical graph mark/sweep shared by the Thread collector and graph clients. | `l2src/lmx_gc.h.lm1`, `l2src/lmx_arena_blocks.h.lm1`, `l2src/lmx_value_owned.h.lm1`, `l2src/lmx_walk.h.lm1`, `l2src/lmx_pool.lm1`, `l2src/lmx_range.lm1`, `l2src/lmx_source_names.h.lm1`, `l2src/lmx_implements.h.lm1`, `l2src/lmx_graph.h.lm1`, `l2src/lmx_types.h.lm1`, `l1src/libc_abi.lm1` | gc |
| `lmx_graph.lm2` | src/l2src | 7222 | 287 | 6 | The clean graph of the kernel implementation specification (docs/kernel-implementation.ru.md, EN beside it; the | `l2src/lmx_arena.h.lm1`, `l2src/lmx_pool.h.lm1`, `l2src/lmx_arena_refs.h.lm1`, `l2src/lmx_array_owned.h.lm1`, `l2src/lmx_types.h.lm1`, `l2src/lmx_checks.h.lm1`, `l2src/lmx_value_owned.h.lm1`, `l2src/lmx_walk.h.lm1`, `l2src/lmx_primitive.h.lm1`, `l2src/lmx_call.h.lm1`, `l2src/lmx_source_names.h.lm1`, `l2src/lmx_language_words.h.lm1`, `l2src/lmx_graph_state.lm1`, `l2src/lmx_primitive_profile.lm1`, `l1src/libc_abi.lm1` | records |
| `lmx_graph_copy_owned.lm2` | src/l2src | 4900 | 112 | 10 | One source-to-copy address map, shared by merge and Message construction (plan S8.3). | `l2src/lmx_graph_copy_owned.h.lm1`, `l2src/lmx_walk.h.lm1`, `l2src/lmx_primitive.h.lm1`, `l2src/lmx_call.h.lm1`, `l2src/lmx_arena_refs.h.lm1`, `l2src/lmx_value_owned.h.lm1`, `l2src/lmx_graph.h.lm1`, `l2src/lmx_array_owned.lm1`, `l2src/lmx_array_ref_owned.lm1`, `l2src/lmx_list_owned.lm1`, `l2src/lmx_pool.h.lm1`, `l2src/lmx_types.h.lm1`, `l2src/lmx_arena.h.lm1`, `l2src/lmx_range.lm1`, `l2src/lmx_implements.h.lm1`, `l1src/libc_abi.lm1`, `l2src/lmx_source_names.h.lm1` | copy-merge |
| `lmx_graph_run.lm2` | src/l2src | 19073 | 544 | 10 | The interpreter of the clean graph (docs/kernel-implementation.ru.md §6; slice 309, the vertical slice of §11 item 0): | `l2src/lmx_arena.h.lm1`, `l2src/lmx_graph.h.lm1`, `l2src/lmx_checks.h.lm1`, `l2src/lmx_call.h.lm1`, `l2src/lmx_graph_copy_owned.h.lm1`, `l2src/lmx_implements.h.lm1`, `l2src/lmx_implements_resolve.h.lm1`, `l2src/lmx_scratch.h.lm1`, `l2src/lmx_pool.h.lm1`, `l2src/lmx_arena_refs.h.lm1`, `l2src/lmx_source_names.h.lm1`, `l2src/lmx_value_owned.h.lm1`, `l2src/lmx_array_owned.h.lm1`, `l2src/lmx_types.h.lm1`, `l2src/lmx_message.h.lm1`, `l2src/lmx_thread.h.lm1`, `l2src/lmx_child.h.lm1`, `l2src/lmx_service.h.lm1`, `l2src/lmx_walk_values.h.lm1`, `l2src/l2_graph_emit.h.lm1`, `l1src/libc_abi.lm1` | interpreter |
| `lmx_ids.lm2` | src/l2src | 302 | 13 | 2 | The identifier codes of the process (IDENTIFIER-CODES: the author's decision of 2026-11-07, LMX_blog/2026-11-07.md; | `l2src/lmx_ids.h.lm1`, `l2src/lmx_ids_state.lm1`, `l1src/libc_abi.lm1` | names |
| `lmx_implements.lm2` | src/l2src | 7761 | 161 | 1 | Physical receiving correspondence and used-interface admission, in L2 (plan S8.3). | `l2src/lmx_implements.h.lm1`, `l2src/lmx_types.h.lm1`, `l2src/lmx_range.lm1`, `l2src/lmx_arena_refs.h.lm1`, `l2src/lmx_pool.h.lm1`, `l2src/lmx_scratch.lm1`, `l2src/lmx_implements_resolve.h.lm1`, `l2src/lmx_source_names.h.lm1`, `l2src/lmx_ids.h.lm1`, `l2src/lmx_walk.h.lm1`, `l2src/lmx_value_owned.h.lm1`, `l1src/libc_abi.lm1` | other |
| `lmx_language_words.lm2` | src/l2src | 67 | 3 | 0 | The words of the language (step 21.26 (b), revision 2): the words whose Frame P0 reads as a CALL and … | `l2src/lmx_primitive_profile.lm1`, `l1src/libc_abi.lm1` | names |
| `lmx_list_owned.lm2` | src/l2src | 293 | 11 | 0 | THE GROWABLE LIST (S8.2): an independent dynamic container, not an Array. Its public shape is VoidDynamicArray | `l2src/lmx.h.lm1`, `l2src/lmx_arena.h.lm1`, `l2src/lmx_pool.h.lm1` | records |
| `lmx_manager.lm2` | src/l2src | 134 | 9 | 0 | The manager traverses its owner's sole children Array; cursor is not membership. | `l2src/lmx_manager.h.lm1`, `l2src/lmx_implements.h.lm1`, `l2src/lmx_turn.h.lm1` | arena |
| `lmx_manager_running.lm2` | src/l2src | 243 | 9 | 0 | POSIX lane ownership follows the published l2src/lmx_manager_running_posix.lm1. | `l2src/lmx_manager.h.lm1`, `l2src/lmx_manager_running.h.lm1`, `l2src/lmx_implements.h.lm1`, `l2src/lmx_clock.h.lm1`, `l2src/lmx_turn.h.lm1`, `l2src/lmx_win32_api.h.lm1`, `l2src/lmx_posix_abi.h.lm1`, `l1src/libc_abi.lm1` | thread-mail |
| `lmx_manager_running_lane.lm2` | src/l2src | 124 | 1 | 0 | Native OS door only; the caller explicitly owns each returned handle. | `l2src/lmx_manager_running.h.lm1`, `l2src/lmx_win32_api.h.lm1`, `l2src/lmx_posix_abi.h.lm1`, `l1src/libc_abi.lm1` | thread-mail |
| `lmx_merge_owned.lm2` | src/l2src | 1793 | 37 | 1 | Merge and receiving composition in L2 (plan S8.3). | `l2src/lmx_merge_owned.h.lm1`, `l2src/lmx_value_owned.h.lm1`, `l2src/lmx_arena_refs.h.lm1`, `l2src/lmx_range.lm1`, `l2src/lmx_implements.h.lm1`, `l2src/lmx_walk.h.lm1`, `l2src/lmx_call.h.lm1`, `l1src/libc_abi.lm1` | copy-merge |
| `lmx_orphan.lm2` | src/l2src | 185 | 7 | 0 | Retention is policy over the owner's sole children Array, not a second list. | `l2src/lmx_orphan.h.lm1`, `l2src/lmx_thread.h.lm1`, `l2src/lmx_post.h.lm1`, `l2src/lmx_reparent.h.lm1` | arena |
| `lmx_platform.lm2` | src/l2src | 224 | 0 | 0 | The native OS door for the clock and the one-operation watchdog. The public | `l2src/lmx_clock.h.lm1`, `l2src/lmx_process_deadline.h.lm1`, `l1src/libc_abi.lm1`, `l2src/lmx_win32_api.h.lm1`, `l2src/lmx_posix_abi.h.lm1` | other |
| `lmx_pool.lm2` | src/l2src | 807 | 24 | 2 | Typed service arrays. Lingvamyxa_spec.txt 2, 6.5; ABI 14.8, 14.9. | `l2src/lmx_arena.h.lm1`, `l2src/lmx_range.lm1` | arena |
| `lmx_post.lm2` | src/l2src | 824 | 22 | 4 | lmx_post.lm2 - the real mailbox algorithms, with explicit owners. | `l2src/lmx_graph.h.lm1`, `l2src/lmx_post.h.lm1`, `l2src/lmx_pool.h.lm1`, `l2src/lmx_implements.h.lm1`, `l2src/lmx_message.h.lm1`, `l2src/lmx_manager_running.h.lm1` | thread-mail |
| `lmx_process_deadline.lm2` | src/l2src | 14 | 3 | 0 | One operation owns this watchdog record and both handles. The native door | `l2src/lmx_process_deadline.h.lm1`, `l2src/lmx_platform.lm1` | thread-mail |
| `lmx_range.lm2` | src/l2src | 804 | 34 | 1 | The arena's index of its arrays. Lingvamyxa_spec.txt 2, 6.5, 12.1. | `l2src/lmx_arena.h.lm1`, `l2src/lmx_call.h.lm1`, `l2src/lmx_pool.h.lm1`, `l2src/lmx_source_names.h.lm1` | arena |
| `lmx_reparent.lm2` | src/l2src | 1296 | 34 | 0 | Explicit Message ancestry, physical profile closure, disposable forest copy and | `l2src/lmx_reparent.h.lm1`, `l2src/lmx_value_owned.h.lm1`, `l2src/lmx_types.h.lm1`, `l2src/lmx_graph_copy_owned.lm1`, `l2src/lmx_primitive.h.lm1`, `l2src/lmx_list_owned.lm1` | copy-merge |
| `lmx_root.lm2` | src/l2src | 1448 | 44 | 0 | THE ROOT CARRIES ITS RUNNING BINDING (19.09).  A runtime has TWO manager bindings -- stepped | `l2src/lmx_root.h.lm1`, `l2src/lmx_process_deadline.lm1`, `l2src/lmx_arena.lm1`, `l2src/lmx_arena_refs.lm1`, `l2src/lmx_list_owned.lm1`, `l2src/lmx_child.lm1`, `l2src/lmx_clock.lm1`, `l2src/lmx_implements.h.lm1`, `l2src/lmx_manager.lm1`, `l2src/lmx_manager_running.lm1`, `l2src/lmx_orphan.lm1`, `l2src/lmx_settle.lm1`, `l2src/lmx_post.lm1`, `l2src/lmx_schedule.lm1`, `l2src/lmx_service.lm1`, `l2src/lmx_thread.lm1`, `l2src/lmx_turn.lm1`, `l2src/lmx_value_owned.lm1`, `l2src/lmx_array_owned.lm1`, `l2src/lmx_array_ref_owned.lm1`, `l2src/lmx_implements.lm1` | interpreter |
| `lmx_schedule.lm2` | src/l2src | 36 | 4 | 0 | A record remembers the cycle's readings. It does not own a clock or ask the OS. | `l2src/lmx_schedule.h.lm1` | other |
| `lmx_scratch.lm2` | src/l2src | 138 | 5 | 0 | The temporary-frame store.  The contract is in lmx_scratch.h.lm1. | `l2src/lmx_scratch.h.lm1`, `l2src/lmx_pool.lm1`, `l2src/lmx_arena.lm1` | arena |
| `lmx_service.lm2` | src/l2src | 276 | 17 | 3 | Ordered registry of physical Message-prefix/Thread addresses. Entries may move; | `l2src/lmx_service.h.lm1`, `l2src/lmx_post.h.lm1`, `l2src/lmx_implements.h.lm1` | thread-mail |
| `lmx_settle.lm2` | src/l2src | 189 | 4 | 0 | Settling is a serialized parent operation on its one ordinary children Array. | `l2src/lmx_settle.h.lm1`, `l2src/lmx_child.h.lm1`, `l2src/lmx_post.h.lm1`, `l1src/libc_abi.lm1`, `l2src/lmx_clock.h.lm1` | arena |
| `lmx_source_names.lm2` | src/l2src | 352 | 15 | 3 | The binding of graph occurrences to the codes of their spellings (IDENTIFIER-CODES: the author's decision of | `l2src/lmx_source_names.h.lm1`, `l2src/lmx_pool.h.lm1`, `l2src/lmx_graph.h.lm1`, `l1src/libc_abi.lm1` | names |
| `lmx_thread.lm2` | src/l2src | 1133 | 47 | 0 | Execution/ownership state belongs to the explicit Thread. The existing per-OS-thread | `l2src/lmx_thread.h.lm1`, `l2src/lmx_thread_state.lm1`, `l2src/lmx_implements.h.lm1`, `l2src/lmx_call.lm1`, `l2src/lmx_turn.lm1`, `l2src/lmx_clock.lm1`, `l2src/lmx_manager.lm1`, `l2src/lmx_manager_running_lane.lm1`, `l2src/lmx_settle.lm1`, `l2src/lmx_list_owned.lm1`, `l2src/lmx_arena_refs.h.lm1`, `l2src/lmx_reparent.lm1`, `l2src/lmx_walk.h.lm1`, `l2src/lmx_primitive.h.lm1` | thread-mail |
| `lmx_turn.lm2` | src/l2src | 102 | 5 | 0 | One end-turn outcome controls both staged mail and child publication. | `l2src/lmx_turn.h.lm1`, `l2src/lmx_post.lm1`, `l2src/lmx_child.lm1`, `l2src/lmx_gc.lm1`, `l2src/lmx_clock.lm1` | thread-mail |
| `lmx_types.lm2` | src/l2src | 2398 | 99 | 9 | The type context of the process (the book #arrays, #get-descriptor, #receiver-args-only; the chapter #types and | `l2src/lmx_arena.h.lm1`, `l2src/lmx_types.h.lm1`, `l2src/lmx_types_state.lm1`, `l2src/lmx_pool.h.lm1`, `l2src/lmx_range.lm1`, `l2src/lmx_arena_refs.h.lm1`, `l2src/lmx_primitive_profile.lm1`, `l1src/libc_abi.lm1` | records |
| `lmx_unit_ahs_check_arena_hot_subsequence.lm2` | src/l2src | 145 | 2 | 0 | The ordered subsequence of the hot kinds in the list of the arena's arrays (K5a, 2026-11-25; the decision of Astra: | `l2src/lmx_arena.h.lm1`, `l2src/lmx_pool.h.lm1`, `l2src/lmx_arena_refs.h.lm1`, `l2src/lmx_value_owned.h.lm1` | unit-check |
| `lmx_unit_cer_roots_check_graph_call_explicit_roots.lm2` | src/l2src | 201 | 6 | 0 | The explicit receiver call holds what its operands give, and a Structure with no parent runs (step 21.7 K2, S3). | `l2src/l2_graph_build.lm1`, `l2src/lmx_graph.h.lm1`, `l2src/lmx_graph_run.h.lm1`, `l2src/lmx_gc.h.lm1`, `l2src/lmx_call.h.lm1` | unit-check |
| `lmx_unit_cf_frames_check_graph_call_frames.lm2` | src/l2src | 226 | 6 | 0 | Parsed language calls use the public common Graph worker. This assertion | `l2src/l2_graph_build.lm1`, `l2src/lmx_graph.h.lm1`, `l2src/lmx_graph_run.h.lm1`, `l2src/lmx_call.h.lm1` | unit-check |
| `lmx_unit_fd_mapped_check_graph_fn_data_typed.lm2` | src/l2src | 787 | 25 | 0 | Real sub/fn construction and ordinary Code exercise the common copier. | `l2src/l2_graph_build.lm1`, `l2src/lmx_graph.h.lm1`, `l2src/lmx_graph_run.h.lm1`, `l2src/lmx_graph_copy_owned.h.lm1`, `l2src/lmx_walk_values.h.lm1`, `l2src/lmx_value_owned.h.lm1`, `l2src/lmx_array_owned.h.lm1`, `l2src/lmx_gc.h.lm1`, `l2src/lmx_pool.h.lm1`, `l2src/lmx_call.h.lm1` | unit-check |
| `lmx_unit_gcn_check_graph_copy_names.lm2` | src/l2src | 64 | 3 | 0 | A copy of a Structure carries the names of the addresses it copies (the book, the names of the graph: … | `l2src/l2_graph_build.lm1`, `l2src/lmx_graph.h.lm1`, `l2src/lmx_graph_run.h.lm1`, `l2src/lmx_source_names.h.lm1`, `l2src/lmx_graph_copy_owned.h.lm1` | unit-check |
| `lmx_unit_gda_check_graph_dense_array.lm2` | src/l2src | 149 | 3 | 0 | The dense Array of a described element (design/pointer-forms/ARRAY-ELEMENT-ROW.md): the head of a description fixes what a cell | `l2src/l2_graph_build.lm1`, `l2src/lmx_graph.h.lm1`, `l2src/lmx_graph_run.h.lm1`, `l2src/lmx_array_owned.h.lm1`, `l2src/lmx_types.h.lm1`, `l2src/lmx_gc.h.lm1`, `l2src/lmx_pool.h.lm1` | unit-check |
| `lmx_unit_gi_check_graph_input_pass.lm2` | src/l2src | 139 | 6 | 0 | The one pass over the inputs of a data block (step 21.7 K2, the seam; lmx_graph_input_next). The pass keeps three | `l2src/l2_graph_build.lm1`, `l2src/lmx_graph.h.lm1`, `l2src/lmx_graph_run.h.lm1`, `l2src/lmx_call.h.lm1` | unit-check |
| `lmx_unit_glr_check_graph_leaf_rows.lm2` | src/l2src | 521 | 13 | 0 | The row operations of the general leaf writer, step L1.1 (dev/leaf_writer/opus/DESIGN-LEAF-WRITER.md 4.2; Fable's | `l2src/lmx_graph.h.lm1`, `l2src/lmx_arena.h.lm1`, `l2src/lmx_types.h.lm1`, `l2src/lmx_walk.h.lm1`, `l2src/lmx_primitive_profile.h.lm1` | unit-check |
| `lmx_unit_gm_check_graph_mutation.lm2` | src/l2src | 505 | 11 | 0 | The kernel's checks of graph writes -- the checked forms, the unchecked forms native L2 takes, and the native | `l2src/lmx_arena.h.lm1`, `l2src/lmx_arena_refs.h.lm1`, `l2src/lmx_graph.h.lm1`, `l2src/lmx_graph_run.h.lm1`, `l2src/l2_graph_build.lm1`, `l2src/lmx_call.h.lm1` | unit-check |
| `lmx_unit_gmr_check_graph_merge_receivers.lm2` | src/l2src | 107 | 5 | 0 | `merge` over fields written under a receiver record (the book, merge: the compatible field of a later operand replaces the … | `l2src/l2_graph_build.lm1`, `l2src/lmx_graph.h.lm1`, `l2src/lmx_graph_run.h.lm1`, `l2src/lmx_source_names.h.lm1`, `l2src/lmx_graph_copy_owned.h.lm1` | unit-check |
| `lmx_unit_gn_lifetime_check_graph_name_lifetime.lm2` | src/l2src | 90 | 2 | 0 | Graph spelling rows are weak address metadata. Real range retirement must | `l2src/lmx_arena.h.lm1`, `l2src/lmx_call.h.lm1`, `l2src/lmx_graph.h.lm1`, `l2src/lmx_gc.h.lm1`, `l2src/lmx_pool.h.lm1` | unit-check |
| `lmx_unit_go_owner_check_graph_place_owner.lm2` | src/l2src | 120 | 3 | 1 | A computed place of the caller read transparently is computed by its owner (the book, #binding-caller-place; Р110 item 4) while | `l2src/l2_graph_build.lm1`, `l2src/lmx_graph.h.lm1`, `l2src/lmx_graph_run.h.lm1`, `l2src/lmx_walk_values.h.lm1`, `l2src/lmx_value_owned.h.lm1`, `l2src/lmx_gc.h.lm1`, `l2src/lmx_call.h.lm1`, `l2src/lmx_pool.h.lm1` | unit-check |
| `lmx_unit_gp_private_check_graph_private_binding.lm2` | src/l2src | 227 | 7 | 0 | The assertion owner uses the C door only to invoke parsed language methods | `l2src/l2_graph_build.lm1`, `l2src/lmx_graph.h.lm1`, `l2src/lmx_graph_run.h.lm1`, `l2src/lmx_source_names.h.lm1`, `l2src/lmx_graph_copy_owned.h.lm1` | unit-check |
| `lmx_unit_graph_place_spec_check_graph_place_spec.lm2` | src/l2src | 147 | 6 | 0 | graph_place_spec: K1-K3 -- the chosen variant's own static place spec decides the DATA admission. | `l2src/lmx_arena.h.lm1`, `l2src/lmx_arena_refs.h.lm1`, `l2src/lmx_graph.h.lm1`, `l2src/lmx_ids.h.lm1`, `l2src/lmx_source_names.h.lm1`, `l2src/lmx_walk.h.lm1`, `l2src/lmx_walk_values.h.lm1` | unit-check |
| `lmx_unit_gs_working_check_graph_scalar_working.lm2` | src/l2src | 609 | 12 | 0 | The assertion owner uses the C ABI. The Code bodies below are parsed and | `l2src/l2_graph_build.lm1`, `l2src/lmx_graph.h.lm1`, `l2src/lmx_graph_run.h.lm1`, `l2src/lmx_walk_values.h.lm1`, `l2src/lmx_value_owned.h.lm1`, `l2src/lmx_gc.h.lm1`, `l2src/lmx_call.h.lm1`, `l2src/lmx_pool.h.lm1` | unit-check |
| `lmx_unit_gsr_check_graph_structure_result.lm2` | src/l2src | 287 | 7 | 0 | The block a structural launch describes its Structure result with is the one selected as the launch is prepared (the | `l2src/l2_graph_build.lm1`, `l2src/lmx_graph.h.lm1`, `l2src/lmx_graph_run.h.lm1`, `l2src/lmx_walk_values.h.lm1`, `l2src/lmx_value_owned.h.lm1`, `l2src/lmx_gc.h.lm1`, `l2src/lmx_call.h.lm1`, `l2src/lmx_pool.h.lm1` | unit-check |
| `lmx_unit_gt_check_graph_typed_terminal.lm2` | src/l2src | 86 | 4 | 0 | A declaration `T: name literal` of a catalog row other than int is a leaf of that row, named at … | `l2src/l2_graph_build.lm1`, `l2src/lmx_graph.h.lm1`, `l2src/lmx_graph_run.h.lm1`, `l2src/lmx_walk_values.h.lm1`, `l2src/lmx_value_owned.h.lm1`, `l2src/lmx_gc.h.lm1`, `l2src/lmx_call.h.lm1`, `l2src/lmx_pool.h.lm1`, `l2src/lmx_types.h.lm1`, `l2src/lmx_primitive_profile.h.lm1` | unit-check |
| `lmx_unit_gv_values_check_graph_call_values.lm2` | src/l2src | 582 | 18 | 1 | The C assertion owner supplies already received full Values to the public | `l2src/l2_graph_build.lm1`, `l2src/lmx_graph.h.lm1`, `l2src/lmx_graph_run.h.lm1`, `l2src/lmx_walk_values.h.lm1`, `l2src/lmx_value_owned.h.lm1`, `l2src/lmx_gc.h.lm1`, `l2src/lmx_call.h.lm1`, `l2src/lmx_pool.h.lm1` | unit-check |
| `lmx_unit_gw_call_word_check_graph_call_word.lm2` | src/l2src | 714 | 3 | 0 | Step 21.26 (b): the kernel's list of the words of the language and the one predicate that P0 and the … | `l2src/lmx_graph.h.lm1`, `l2src/lmx_language_words.h.lm1` | unit-check |
| `lmx_unit_wc_graph_context_check_graph_context_ownership.lm2` | src/l2src | 179 | 4 | 0 | Arena metadata preserves names across attachment and isolates simultaneous traversals. | `l2src/lmx_graph.h.lm1`, `l2src/lmx_graph_run.h.lm1`, `l2src/lmx_gc.h.lm1`, `l2src/lmx_post.h.lm1`, `l2src/lmx_child.h.lm1`, `l2src/lmx_message.h.lm1`, `l2src/lmx_ids.h.lm1` | unit-check |
| `lmx_value_owned.lm2` | src/l2src | 715 | 66 | 1 | Fresh, unexposed entries in one exclusively held Message's storage, and the reads and writes of a cell's value. Each | `l2src/lmx_arena.h.lm1`, `l2src/lmx_value.h.lm1`, `l2src/lmx_implements.h.lm1`, `l2src/lmx_arena_refs.h.lm1`, `l2src/lmx_chars.lm1`, `l1src/libc_abi.lm1` | records |
| `lmx_walk_values.lm2` | src/l2src | 11604 | 313 | 9 | The walker's existing stateless value operations, shared by both engines. | `l2src/lmx_walk.h.lm1`, `l2src/lmx_walk_state_decl.lm1`, `l2src/lmx_call.h.lm1`, `l2src/lmx_graph.h.lm1`, `l2src/lmx_implements.h.lm1`, `l2src/lmx_primitive.h.lm1`, `l2src/lmx_source_names.h.lm1`, `l2src/lmx_ids.h.lm1`, `l2src/lmx_range.lm1`, `l2src/lmx_arena_refs.lm1`, `l2src/lmx_value_owned.lm1`, `l2src/lmx_array_owned.h.lm1`, `l2src/lmx_chars.lm1`, `l1src/libc_abi.lm1` | interpreter |
| `p0_own.lm2` | src/l2src | 321 | 16 | 9 | Source-only P0 ownership port; not yet an ordinary bootstrap input. | `l1src/p0.h.lm1`, `l1src/p0_own_state.lm1` | parser |
| `p0_parser.lm2` | src/l2src | 8913 | 254 | 64 | Maintained P0 parser, originally ported from frozen224. | `l1src/p0.h.lm1`, `l2src/p0_own.h.lm1`, `l2src/p0_text.h.lm1`, `l2src/p0_scan.h.lm1`, `l2src/lmx_language_words.h.lm1` | parser |
| `p0_scan.lm2` | src/l2src | 306 | 16 | 0 | P0 compact-token scanners through the existing machine C ABI. | `l1src/p0.h.lm1`, `l2src/p0_text.h.lm1` | parser |
| `p0_text.lm2` | src/l2src | 109 | 14 | 1 | Source-only P0 text port; not yet an ordinary bootstrap input. | `l1src/p0.h.lm1`, `l2src/p0_own.h.lm1` | parser |
| `primitive.lm2` | src/l2src | 52 | 0 | 0 | The primitive table of the translator (§GATE "all settings in tables", slice 2; Q36, Q41; | — | other |
| `build.lm2` | tools | 7991 | 117 | 1 | Programs built and run by lmxtool (a program part; the program includes <stdio.h>, <stdlib.h>, | — | tools |
| `docs_body.lm2` | tools | 277 | 8 | 0 | Unselected ordinary L2 port of build_semantics.py excerpt/body_text. | — | tools |
| `docs_check.lm2` | tools | 74 | 2 | 0 | Unselected ordinary L2 controller for the existing check_docs main route. | — | tools |
| `docs_check_eol.lm2` | tools | 355 | 10 | 0 | Unselected L2 port of tools/check_docs.py check_eol/check_ctrl. Both checks | — | tools |
| `docs_check_fences.lm2` | tools | 120 | 3 | 0 | Unselected ordinary L2 scanner for check_docs.py's authored-link fences. | — | tools |
| `docs_check_grammar.lm2` | tools | 435 | 11 | 0 | Unselected ordinary L2 check_docs.py grammar assertions. | — | tools |
| `docs_check_links.lm2` | tools | 279 | 5 | 0 | Unselected ordinary L2 authored-document link check from check_docs.py. | — | tools |
| `docs_check_opening.lm2` | tools | 89 | 4 | 0 | Unselected ordinary L2 port of check_docs.py exact opening assertions. | — | tools |
| `docs_check_parser.lm2` | tools | 377 | 9 | 0 | Unselected L2 port of check_docs.py's parser inventory assertions. | — | tools |
| `docs_control.lm2` | tools | 248 | 4 | 0 | Unselected ordinary L2 controller for tools/build_semantics.py. | — | tools |
| `docs_equal.lm2` | tools | 249 | 7 | 0 | Unselected ordinary L2 equality for the semantic provenance inventory. | — | tools |
| `docs_grammar.lm2` | tools | 254 | 7 | 0 | Unselected ordinary L2 migration of tools/build_docs.py. | — | tools |
| `docs_inventory.lm2` | tools | 214 | 7 | 0 | Unselected ordinary L2 port of build_semantics.py provenance output. | — | tools |
| `docs_json.lm2` | tools | 492 | 10 | 0 | Unselected ordinary L2 tool part for the documentation-tool migration. | — | tools |
| `docs_matcher.lm2` | tools | 385 | 6 | 0 | Unselected ordinary L2 documentation-tool part; not yet compiled or run. | — | tools |
| `docs_pairs.lm2` | tools | 260 | 8 | 0 | Unselected source port of the fixed paired-body regex checks in | — | tools |
| `docs_render.lm2` | tools | 240 | 6 | 0 | Unselected ordinary L2 semantic-body preparation and paired-doc writer. | — | tools |
| `docs_semantics.lm2` | tools | 251 | 5 | 0 | Unselected ordinary L2 source port of tools/build_semantics.py. | — | tools |
| `docs_text.lm2` | tools | 220 | 7 | 0 | Unselected ordinary L2 documentation-tool part, not yet compiled or run. | — | tools |
| `docs_unicode.lm2` | tools | 239 | 2 | 0 | Unselected ordinary L2 helpers for the existing documentation decimal regex. | — | tools |
| `graph_trans.lm2` | tools | 38 | 0 | 0 | The graph tool of the kernel implementation specification (slice 309, docs/kernel-implementation.*.md §11 item 0): the | `l2src/l2_graph_build.lm1`, `l2src/l2_graph_retype.lm1`, `l2src/l2_graph_tool.lm1` | tools |
| `l2trans.lm2` | tools | 42 | 0 | 0 | The frontend hosted by the runtime (route 331; Codex 2026-11-09): the ordinary language root of a program calls the | `l2src/l2_frontend_host.lm1` | former-frontend |
| `lmxchild.lm2` | tools | 185 | 1 | 0 | lmxchild: the child the L2 runner's self-test starts (tools/l2/lmxtool.lm2 `selftest DIR CHILD`), a small | — | tools |
| `lmxtool.lm2` | tools | 32 | 0 | 0 | The unchanged ordinary message root calls the generated native methods unit. | `l2src/lmxtool_methods.lm1` | tools |
| `lmxtool_methods.lm2` | tools | 1874 | 23 | 0 | Native methods unit: the original maintained tool methods, with only check -> tool_check alpha. | — | tools |
| `migrate.lm2` | tools | 452 | 6 | 1 | Plan M7 (next_core_tasks_v3.md#m7), steps 1 and 3 -- a program part: methods only (the program includes | — | tools |
| `os_file_open.lm2` | tools | 74 | 0 | 0 | Unselected shared binary file opener/remover of the ordinary L2 tools. | — | tools |
| `os_filesystem.lm2` | tools | 302 | 2 | 0 | Unselected ordinary L2 filesystem enumeration part of the existing tool OS | — | tools |
| `os_native_path.lm2` | tools | 25 | 0 | 0 | Unselected shared native pathname conversion of the existing L2 tools. | — | tools |
| `os_paths.lm2` | tools | 393 | 3 | 0 | Unselected L2 POSIX non-strict path resolver for the documentation tools. | — | tools |
| `os_windows_paths.lm2` | tools | 893 | 0 | 0 | Unselected Windows native pathname primitives for the existing tool adapter. | — | tools |
| `replay.lm2` | tools | 784 | 24 | 0 | The replay of the L2 corpus by lmxtool: the fixture table's rows (still the rows of tools/l2_harness.ps1, | — | tools |
| `sha256.lm2` | tools | 253 | 10 | 0 | SHA-256 (FIPS 180-4) of bytes in memory or read from a file in chunks, in the L2 machine profile (L2 … | — | tools |
| `suite.lm2` | tools | 2151 | 52 | 1 | A fixture suite run by lmxtool (a program part): one row per line of a tab-separated list, its sources | — | tools |
| `text.lm2` | tools | 187 | 15 | 0 | Text and file helpers of the L2 tools, in the machine profile: NUL-terminated byte strings on the C heap | — | tools |
| `unicode_lower.lm2` | tools | 247 | 8 | 0 | Unselected Unicode16 default str.lower equality for Windows drive spelling. | — | tools |
| `winargs.lm2` | tools | 81 | 4 | 0 | The Windows command line of an argument vector (the rules CommandLineToArgvW and the C runtime parse | — | tools |

## Итог по группам

| группа | модулей | строк | `fn:` | `sub:` |
| --- | ---: | ---: | ---: | ---: |
| former-frontend | 8 | 71321 | 2104 | 9 |
| interpreter | 4 | 32868 | 939 | 23 |
| tools | 38 | 26731 | 487 | 35 |
| records | 13 | 18589 | 869 | 16 |
| names | 8 | 13502 | 544 | 5 |
| l1-backend | 6 | 11168 | 267 | 13 |
| parser | 4 | 9649 | 300 | 74 |
| other | 10 | 9522 | 218 | 6 |
| copy-merge | 4 | 8167 | 187 | 11 |
| unit-check | 21 | 5986 | 151 | 2 |
| arena | 9 | 3905 | 144 | 12 |
| thread-mail | 7 | 2716 | 104 | 7 |
| builder | 1 | 2371 | 79 | 0 |
| gc | 2 | 740 | 24 | 1 |

<!-- stage-0 section 2 begin -->
---

## Раздел 2 плана этапа 0: механизмы модулей

Источник: десять пакетов описи (`stage-0/mechanisms/batches/`, исполнитель — Sonnet по брифу `stage-0/mechanisms/BRIEF.md`). Структурная проверка пакетов — скрипт валидации в рабочей папке исполнителя; 0 ошибок; генератор повторно проверяет покрытие элементов, основания запретов и вопросы. Охват: 115 модулей замороженного этапа, 1458 групп, 7101 элементов; элементы сопоставлены с диапазонами строк (`stage-0/mechanisms/item-lines.tsv`). Модулей `lmx_unit_*` вне этапа: 20.

Правила:

- **Строки** — от первой строки первого элемента группы до последней строки последнего; элементы — `M…` описи.
- **Исход**: *перенесено* — группа целиком в модуле черновика; *частично* — часть; *в очереди* — механизм нужен, переноса ещё нет (состояние в `PORTING.md`); *отброшено* — по пункту §0.2 или по запрету `BANNED.txt`; *открыто* — вопрос, список внизу модуля.
- **Компонент** — из таблицы §0.4 [CORE](../../../docs/spec/CORE.md#components); «—» — компонента нет.
- **Основание**: `CORE §0.2, пункт n` — пункт запрета; `BANNED.txt:N` — строка списка запретов; `PORTING.md: …` — состояние переноса; `вопрос Qn` — открытый вопрос.
- **Решения этапа 0** (Sonnet, `lmx-dev/redesign/sonnet/stage-0/DISPOSITIONS.tsv`): исход, компонент, модуль черновика и основание перенесены из файла; нормы (колонка `norm`) и пояснения (`note`) остаются в нём и в опись не копируются.

### Итог

| Исход | Групп |
| --- | ---: |
| перенесено | 100 |
| частично | 55 |
| в очереди | 675 |
| отброшено | 586 |
| вне ядра | 42 |
| открыто | 0 |
| всего | 1458 |

### Сводка по модулям

| Модуль | Групп | Элементов | Перенесено | Частично | В очереди | Отброшено | Вне ядра | Открыто |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `src/l2src/convert.lm2` | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| `src/l2src/convert_impl.lm2` | 7 | 72 | 0 | 0 | 7 | 0 | 0 | 0 |
| `src/l2src/l1_backend_emit.lm2` | 15 | 58 | 0 | 0 | 10 | 5 | 0 | 0 |
| `src/l2src/l1_backend_platform_posix.lm2` | 2 | 4 | 0 | 0 | 2 | 0 | 0 | 0 |
| `src/l2src/l1_backend_platform_win.lm2` | 2 | 4 | 0 | 0 | 2 | 0 | 0 | 0 |
| `src/l2src/l1_backend_state_helpers.lm2` | 10 | 56 | 0 | 0 | 9 | 1 | 0 | 0 |
| `src/l2src/l1_backend_text.lm2` | 15 | 81 | 0 | 0 | 14 | 1 | 0 | 0 |
| `src/l2src/l2_consumer_uses.lm2` | 3 | 16 | 0 | 0 | 1 | 2 | 0 | 0 |
| `src/l2src/l2_copy_uses.lm2` | 2 | 5 | 0 | 0 | 1 | 1 | 0 | 0 |
| `src/l2src/l2_driver.lm2` | 22 | 86 | 0 | 0 | 1 | 21 | 0 | 0 |
| `src/l2src/l2_frontend_alloc.lm2` | 8 | 26 | 0 | 0 | 6 | 2 | 0 | 0 |
| `src/l2src/l2_frontend_context.lm2` | 24 | 147 | 0 | 0 | 6 | 18 | 0 | 0 |
| `src/l2src/l2_frontend_coords.lm2` | 14 | 124 | 0 | 0 | 1 | 13 | 0 | 0 |
| `src/l2src/l2_frontend_core.lm2` | 71 | 532 | 0 | 0 | 26 | 45 | 0 | 0 |
| `src/l2src/l2_frontend_emit.lm2` | 66 | 463 | 0 | 0 | 23 | 43 | 0 | 0 |
| `src/l2src/l2_frontend_graph.lm2` | 14 | 57 | 0 | 0 | 13 | 1 | 0 | 0 |
| `src/l2src/l2_frontend_helpers.lm2` | 99 | 302 | 0 | 0 | 43 | 56 | 0 | 0 |
| `src/l2src/l2_frontend_intern.lm2` | 11 | 27 | 0 | 0 | 4 | 7 | 0 | 0 |
| `src/l2src/l2_frontend_lower.lm2` | 89 | 635 | 0 | 0 | 73 | 16 | 0 | 0 |
| `src/l2src/l2_frontend_resolve.lm2` | 44 | 161 | 0 | 0 | 33 | 11 | 0 | 0 |
| `src/l2src/l2_frontend_types.lm2` | 24 | 99 | 0 | 0 | 10 | 14 | 0 | 0 |
| `src/l2src/l2_frontend_useplan.lm2` | 23 | 176 | 0 | 0 | 9 | 14 | 0 | 0 |
| `src/l2src/l2_frontend_values.lm2` | 57 | 220 | 0 | 0 | 22 | 35 | 0 | 0 |
| `src/l2src/l2_frontend_views.lm2` | 26 | 92 | 0 | 0 | 3 | 23 | 0 | 0 |
| `src/l2src/l2_graph_build.lm2` | 18 | 93 | 0 | 0 | 17 | 1 | 0 | 0 |
| `src/l2src/l2_graph_emit.lm2` | 24 | 103 | 0 | 0 | 21 | 3 | 0 | 0 |
| `src/l2src/l2_graph_retype.lm2` | 7 | 28 | 0 | 0 | 0 | 7 | 0 | 0 |
| `src/l2src/l2_graph_tool.lm2` | 12 | 85 | 0 | 0 | 11 | 1 | 0 | 0 |
| `src/l2src/l2_libc.lm2` | 2 | 3 | 0 | 0 | 2 | 0 | 0 | 0 |
| `src/l2src/l2_machine_types.lm2` | 3 | 5 | 0 | 0 | 2 | 1 | 0 | 0 |
| `src/l2src/l2_receiving_source.lm2` | 2 | 8 | 0 | 0 | 0 | 2 | 0 | 0 |
| `src/l2src/lmx_arena.lm2` | 12 | 61 | 3 | 2 | 2 | 5 | 0 | 0 |
| `src/l2src/lmx_arena_blocks.lm2` | 3 | 8 | 0 | 1 | 1 | 1 | 0 | 0 |
| `src/l2src/lmx_arena_refs.lm2` | 8 | 22 | 1 | 2 | 1 | 4 | 0 | 0 |
| `src/l2src/lmx_array_owned.lm2` | 5 | 21 | 0 | 2 | 1 | 2 | 0 | 0 |
| `src/l2src/lmx_array_ref_owned.lm2` | 3 | 8 | 0 | 0 | 2 | 1 | 0 | 0 |
| `src/l2src/lmx_call.lm2` | 10 | 53 | 0 | 4 | 3 | 3 | 0 | 0 |
| `src/l2src/lmx_chars.lm2` | 2 | 5 | 0 | 0 | 0 | 2 | 0 | 0 |
| `src/l2src/lmx_chars_owned.lm2` | 3 | 5 | 0 | 0 | 2 | 1 | 0 | 0 |
| `src/l2src/lmx_checks.lm2` | 3 | 6 | 0 | 0 | 1 | 2 | 0 | 0 |
| `src/l2src/lmx_child.lm2` | 7 | 16 | 6 | 0 | 0 | 1 | 0 | 0 |
| `src/l2src/lmx_clock.lm2` | 2 | 10 | 1 | 0 | 0 | 1 | 0 | 0 |
| `src/l2src/lmx_gc.lm2` | 4 | 5 | 2 | 0 | 1 | 1 | 0 | 0 |
| `src/l2src/lmx_gc_graph.lm2` | 15 | 35 | 5 | 0 | 2 | 8 | 0 | 0 |
| `src/l2src/lmx_graph.lm2` | 46 | 313 | 1 | 9 | 24 | 12 | 0 | 0 |
| `src/l2src/lmx_graph_copy_owned.lm2` | 53 | 140 | 19 | 2 | 12 | 20 | 0 | 0 |
| `src/l2src/lmx_graph_run.lm2` | 70 | 583 | 0 | 0 | 56 | 14 | 0 | 0 |
| `src/l2src/lmx_ids.lm2` | 5 | 20 | 0 | 0 | 1 | 4 | 0 | 0 |
| `src/l2src/lmx_implements.lm2` | 15 | 175 | 0 | 0 | 10 | 5 | 0 | 0 |
| `src/l2src/lmx_language_words.lm2` | 3 | 6 | 0 | 0 | 2 | 1 | 0 | 0 |
| `src/l2src/lmx_list_owned.lm2` | 5 | 20 | 0 | 1 | 2 | 2 | 0 | 0 |
| `src/l2src/lmx_manager.lm2` | 2 | 12 | 1 | 0 | 0 | 1 | 0 | 0 |
| `src/l2src/lmx_manager_running.lm2` | 3 | 15 | 2 | 0 | 0 | 1 | 0 | 0 |
| `src/l2src/lmx_manager_running_lane.lm2` | 3 | 3 | 2 | 0 | 0 | 1 | 0 | 0 |
| `src/l2src/lmx_merge_owned.lm2` | 11 | 47 | 0 | 0 | 9 | 2 | 0 | 0 |
| `src/l2src/lmx_orphan.lm2` | 7 | 11 | 2 | 4 | 0 | 1 | 0 | 0 |
| `src/l2src/lmx_platform.lm2` | 2 | 4 | 1 | 0 | 0 | 1 | 0 | 0 |
| `src/l2src/lmx_pool.lm2` | 9 | 29 | 0 | 1 | 3 | 5 | 0 | 0 |
| `src/l2src/lmx_post.lm2` | 14 | 33 | 10 | 0 | 1 | 3 | 0 | 0 |
| `src/l2src/lmx_process_deadline.lm2` | 2 | 5 | 1 | 0 | 0 | 1 | 0 | 0 |
| `src/l2src/lmx_range.lm2` | 7 | 40 | 0 | 1 | 1 | 5 | 0 | 0 |
| `src/l2src/lmx_reparent.lm2` | 26 | 41 | 13 | 1 | 1 | 11 | 0 | 0 |
| `src/l2src/lmx_root.lm2` | 16 | 67 | 0 | 13 | 2 | 1 | 0 | 0 |
| `src/l2src/lmx_schedule.lm2` | 2 | 5 | 1 | 0 | 0 | 1 | 0 | 0 |
| `src/l2src/lmx_scratch.lm2` | 4 | 8 | 0 | 0 | 0 | 4 | 0 | 0 |
| `src/l2src/lmx_service.lm2` | 12 | 24 | 10 | 0 | 1 | 1 | 0 | 0 |
| `src/l2src/lmx_settle.lm2` | 5 | 9 | 1 | 3 | 0 | 1 | 0 | 0 |
| `src/l2src/lmx_source_names.lm2` | 7 | 23 | 0 | 1 | 1 | 5 | 0 | 0 |
| `src/l2src/lmx_thread.lm2` | 21 | 61 | 16 | 2 | 0 | 3 | 0 | 0 |
| `src/l2src/lmx_turn.lm2` | 4 | 10 | 2 | 0 | 0 | 2 | 0 | 0 |
| `src/l2src/lmx_types.lm2` | 27 | 120 | 0 | 6 | 13 | 8 | 0 | 0 |
| `src/l2src/lmx_value_owned.lm2` | 16 | 74 | 0 | 0 | 5 | 11 | 0 | 0 |
| `src/l2src/lmx_walk_values.lm2` | 75 | 337 | 0 | 0 | 49 | 26 | 0 | 0 |
| `src/l2src/p0_own.lm2` | 6 | 28 | 0 | 0 | 4 | 2 | 0 | 0 |
| `src/l2src/p0_parser.lm2` | 49 | 324 | 0 | 0 | 33 | 16 | 0 | 0 |
| `src/l2src/p0_scan.lm2` | 7 | 19 | 0 | 0 | 6 | 1 | 0 | 0 |
| `src/l2src/p0_text.lm2` | 4 | 18 | 0 | 0 | 3 | 1 | 0 | 0 |
| `src/l2src/primitive.lm2` | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| `tools/build.lm2` | 37 | 118 | 0 | 0 | 24 | 13 | 0 | 0 |
| `tools/docs_body.lm2` | 2 | 8 | 0 | 0 | 0 | 0 | 2 | 0 |
| `tools/docs_check.lm2` | 1 | 2 | 0 | 0 | 0 | 0 | 1 | 0 |
| `tools/docs_check_eol.lm2` | 1 | 11 | 0 | 0 | 0 | 0 | 1 | 0 |
| `tools/docs_check_fences.lm2` | 1 | 3 | 0 | 0 | 0 | 0 | 1 | 0 |
| `tools/docs_check_grammar.lm2` | 3 | 11 | 0 | 0 | 0 | 0 | 3 | 0 |
| `tools/docs_check_links.lm2` | 3 | 6 | 0 | 0 | 0 | 0 | 3 | 0 |
| `tools/docs_check_opening.lm2` | 1 | 4 | 0 | 0 | 0 | 0 | 1 | 0 |
| `tools/docs_check_parser.lm2` | 5 | 10 | 0 | 0 | 0 | 0 | 5 | 0 |
| `tools/docs_control.lm2` | 1 | 4 | 0 | 0 | 0 | 0 | 1 | 0 |
| `tools/docs_equal.lm2` | 2 | 7 | 0 | 0 | 0 | 0 | 2 | 0 |
| `tools/docs_grammar.lm2` | 2 | 7 | 0 | 0 | 0 | 0 | 2 | 0 |
| `tools/docs_inventory.lm2` | 2 | 7 | 0 | 0 | 0 | 0 | 2 | 0 |
| `tools/docs_json.lm2` | 3 | 10 | 0 | 0 | 0 | 0 | 3 | 0 |
| `tools/docs_matcher.lm2` | 1 | 6 | 0 | 0 | 0 | 0 | 1 | 0 |
| `tools/docs_pairs.lm2` | 1 | 8 | 0 | 0 | 0 | 0 | 1 | 0 |
| `tools/docs_render.lm2` | 3 | 6 | 0 | 0 | 0 | 0 | 3 | 0 |
| `tools/docs_semantics.lm2` | 2 | 5 | 0 | 0 | 0 | 0 | 2 | 0 |
| `tools/docs_text.lm2` | 1 | 7 | 0 | 0 | 0 | 0 | 1 | 0 |
| `tools/docs_unicode.lm2` | 1 | 2 | 0 | 0 | 0 | 0 | 1 | 0 |
| `tools/graph_trans.lm2` | 3 | 13 | 0 | 0 | 2 | 1 | 0 | 0 |
| `tools/l2trans.lm2` | 3 | 11 | 0 | 0 | 2 | 1 | 0 | 0 |
| `tools/lmxchild.lm2` | 2 | 14 | 0 | 0 | 0 | 2 | 0 | 0 |
| `tools/lmxtool.lm2` | 3 | 11 | 0 | 0 | 2 | 1 | 0 | 0 |
| `tools/lmxtool_methods.lm2` | 9 | 27 | 0 | 0 | 4 | 5 | 0 | 0 |
| `tools/migrate.lm2` | 1 | 7 | 0 | 0 | 0 | 1 | 0 | 0 |
| `tools/os_file_open.lm2` | 2 | 2 | 0 | 0 | 2 | 0 | 0 | 0 |
| `tools/os_filesystem.lm2` | 3 | 4 | 0 | 0 | 0 | 0 | 3 | 0 |
| `tools/os_native_path.lm2` | 2 | 2 | 0 | 0 | 2 | 0 | 0 | 0 |
| `tools/os_paths.lm2` | 2 | 4 | 0 | 0 | 0 | 0 | 2 | 0 |
| `tools/os_windows_paths.lm2` | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 |
| `tools/replay.lm2` | 5 | 24 | 0 | 0 | 0 | 5 | 0 | 0 |
| `tools/sha256.lm2` | 4 | 10 | 0 | 0 | 4 | 0 | 0 | 0 |
| `tools/suite.lm2` | 8 | 53 | 0 | 0 | 0 | 8 | 0 | 0 |
| `tools/text.lm2` | 2 | 15 | 0 | 0 | 2 | 0 | 0 | 0 |
| `tools/unicode_lower.lm2` | 1 | 8 | 0 | 0 | 1 | 0 | 0 | 0 |
| `tools/winargs.lm2` | 1 | 4 | 0 | 0 | 1 | 0 | 0 | 0 |

### Модули вне замороженного этапа (20)

| Модуль | Строк (прежняя опись) | Причина |
| --- | ---: | --- |
| `src/l2src/lmx_unit_ahs_check_arena_hot_subsequence.lm2` | 145 | Не входит в замороженный этап: в `FREEZE-FILES.tsv` нет ни одной строки `lmx_unit_*` (проверено); решение Opus, `design/stage-0/PLAN.md` раздел 1, пункт 4 |
| `src/l2src/lmx_unit_cer_roots_check_graph_call_explicit_roots.lm2` | 201 | Не входит в замороженный этап: в `FREEZE-FILES.tsv` нет ни одной строки `lmx_unit_*` (проверено); решение Opus, `design/stage-0/PLAN.md` раздел 1, пункт 4 |
| `src/l2src/lmx_unit_cf_frames_check_graph_call_frames.lm2` | 226 | Не входит в замороженный этап: в `FREEZE-FILES.tsv` нет ни одной строки `lmx_unit_*` (проверено); решение Opus, `design/stage-0/PLAN.md` раздел 1, пункт 4 |
| `src/l2src/lmx_unit_fd_mapped_check_graph_fn_data_typed.lm2` | 787 | Не входит в замороженный этап: в `FREEZE-FILES.tsv` нет ни одной строки `lmx_unit_*` (проверено); решение Opus, `design/stage-0/PLAN.md` раздел 1, пункт 4 |
| `src/l2src/lmx_unit_gcn_check_graph_copy_names.lm2` | 64 | Не входит в замороженный этап: в `FREEZE-FILES.tsv` нет ни одной строки `lmx_unit_*` (проверено); решение Opus, `design/stage-0/PLAN.md` раздел 1, пункт 4 |
| `src/l2src/lmx_unit_gda_check_graph_dense_array.lm2` | 149 | Не входит в замороженный этап: в `FREEZE-FILES.tsv` нет ни одной строки `lmx_unit_*` (проверено); решение Opus, `design/stage-0/PLAN.md` раздел 1, пункт 4 |
| `src/l2src/lmx_unit_gi_check_graph_input_pass.lm2` | 139 | Не входит в замороженный этап: в `FREEZE-FILES.tsv` нет ни одной строки `lmx_unit_*` (проверено); решение Opus, `design/stage-0/PLAN.md` раздел 1, пункт 4 |
| `src/l2src/lmx_unit_glr_check_graph_leaf_rows.lm2` | 521 | Не входит в замороженный этап: в `FREEZE-FILES.tsv` нет ни одной строки `lmx_unit_*` (проверено); решение Opus, `design/stage-0/PLAN.md` раздел 1, пункт 4 |
| `src/l2src/lmx_unit_gm_check_graph_mutation.lm2` | 505 | Не входит в замороженный этап: в `FREEZE-FILES.tsv` нет ни одной строки `lmx_unit_*` (проверено); решение Opus, `design/stage-0/PLAN.md` раздел 1, пункт 4 |
| `src/l2src/lmx_unit_gmr_check_graph_merge_receivers.lm2` | 107 | Не входит в замороженный этап: в `FREEZE-FILES.tsv` нет ни одной строки `lmx_unit_*` (проверено); решение Opus, `design/stage-0/PLAN.md` раздел 1, пункт 4 |
| `src/l2src/lmx_unit_gn_lifetime_check_graph_name_lifetime.lm2` | 90 | Не входит в замороженный этап: в `FREEZE-FILES.tsv` нет ни одной строки `lmx_unit_*` (проверено); решение Opus, `design/stage-0/PLAN.md` раздел 1, пункт 4 |
| `src/l2src/lmx_unit_go_owner_check_graph_place_owner.lm2` | 120 | Не входит в замороженный этап: в `FREEZE-FILES.tsv` нет ни одной строки `lmx_unit_*` (проверено); решение Opus, `design/stage-0/PLAN.md` раздел 1, пункт 4 |
| `src/l2src/lmx_unit_gp_private_check_graph_private_binding.lm2` | 227 | Не входит в замороженный этап: в `FREEZE-FILES.tsv` нет ни одной строки `lmx_unit_*` (проверено); решение Opus, `design/stage-0/PLAN.md` раздел 1, пункт 4 |
| `src/l2src/lmx_unit_graph_place_spec_check_graph_place_spec.lm2` | 147 | Не входит в замороженный этап: в `FREEZE-FILES.tsv` нет ни одной строки `lmx_unit_*` (проверено); решение Opus, `design/stage-0/PLAN.md` раздел 1, пункт 4 |
| `src/l2src/lmx_unit_gs_working_check_graph_scalar_working.lm2` | 609 | Не входит в замороженный этап: в `FREEZE-FILES.tsv` нет ни одной строки `lmx_unit_*` (проверено); решение Opus, `design/stage-0/PLAN.md` раздел 1, пункт 4 |
| `src/l2src/lmx_unit_gsr_check_graph_structure_result.lm2` | 287 | Не входит в замороженный этап: в `FREEZE-FILES.tsv` нет ни одной строки `lmx_unit_*` (проверено); решение Opus, `design/stage-0/PLAN.md` раздел 1, пункт 4 |
| `src/l2src/lmx_unit_gt_check_graph_typed_terminal.lm2` | 86 | Не входит в замороженный этап: в `FREEZE-FILES.tsv` нет ни одной строки `lmx_unit_*` (проверено); решение Opus, `design/stage-0/PLAN.md` раздел 1, пункт 4 |
| `src/l2src/lmx_unit_gv_values_check_graph_call_values.lm2` | 582 | Не входит в замороженный этап: в `FREEZE-FILES.tsv` нет ни одной строки `lmx_unit_*` (проверено); решение Opus, `design/stage-0/PLAN.md` раздел 1, пункт 4 |
| `src/l2src/lmx_unit_gw_call_word_check_graph_call_word.lm2` | 714 | Не входит в замороженный этап: в `FREEZE-FILES.tsv` нет ни одной строки `lmx_unit_*` (проверено); решение Opus, `design/stage-0/PLAN.md` раздел 1, пункт 4 |
| `src/l2src/lmx_unit_wc_graph_context_check_graph_context_ownership.lm2` | 179 | Не входит в замороженный этап: в `FREEZE-FILES.tsv` нет ни одной строки `lmx_unit_*` (проверено); решение Opus, `design/stage-0/PLAN.md` раздел 1, пункт 4 |

### Расхождения и исправления

Автоматический список: группы в очереди без основания и группы «перенесено» при состоянии `OPEN/NEEDS_MAP`.

Нет.

Исправления, сделанные при сверке:

- Пакет 02: ошибка проверки в самом валидаторе (вопросы индексировались по модулю, а не по идентификатору); исправлено, данные не менялись.
- Пакет 03: основание `BANNED LMX_WALK_OP_` приведено к записи списка `LMX_WALK_OP_*` (два ряда, `l2_frontend_core.lm2` G64 и G66); путь черновика для `lmx_platform.lm2` G2 перенесён в назначение, потому что группа открыта.

### Суждения исполнителей, которые надо проверить

Сообщения пакетов; структурно проверены, по существу не перечитывались. Вопросы, на которые они ссылаются, закрыты решениями DISPOSITIONS (этап 0, Sonnet, `1e14fb698`); групп без основания не осталось.

- Пакет 01: `predef:` отброшен по воротам; собственная таблица мест и её подготовка отнесены к #13; `l2_frontend_lower.lm2` (89 групп) назначен по семействам имён функций, тела по одному не читались.
- Пакет 02: старая машинерия приёмников `fn`/`sub` и приёмник `fncall` отброшены; доказательство скаляров через пул — #3; носители внутри тел перенесённых механизмов не отбрасывались.
- Пакет 03: `l2_frontend_core.lm2` классифицирован как собственная модель программы фронтенда (#13); семантические проверки и выдача C отнесены в очередь (суждение).
- Пакет 04: семейство `rw_*` отброшено по #2; собственные таблицы фронтенда и доступы к P0 — #12/#13; слияние оставлено открытым, а не отброшено по #10; компоненты часов и менеджера — вопросы Q10–Q12.
- Пакет 05: `lmx_walk_values` сгруппирован по областям без явного соответствия в черновике; компоненты назначены по имени; таблица целочисленных кодов `lmx_types` отнесена к #1 (суждение); носители `LmxOp`, `VoidArray`, `lmx_ids` в `l2_driver` отброшены.
- Пакет 06: всё тело `l2_frontend_coords.lm2`, кроме строк `predef:` и `include:`, отнесено к #13 (суждение); 32 открытые группы (13 вопросов).
- Пакет 07: группы `lmx_graph_copy_owned` (M57–M58, M66–M70, M75, M77–M81, M83–M84) и `LmxWalkValue` (M126–M127) отброшены сверкой, но в списке запретов их нет: основание не указано (вопросы Q8, Q13).
- Пакет 08: P0-дерево старого фронтенда — #12; его таблицы имён и мест — #13; `tools/sha256.lm2` поставлен в очередь как инструмент сборки (CORE §0.3, суждение); `lmx_schedule` и `lmx_service` перенесены полностью, `lmx_root` — частично.
- Пакет 09: генерация `fncall` (M53 в `l2_graph_emit`) отброшена как `BANNED fncall`; `l2_graph_emit` M19–M26 в очереди, хотя использует `VoidArray` (замена — запись Array).
- Пакет 10: `lmx_implements` хранит карты через `VoidArray` (Q1); семейство use-plan стоит на старых ячейках фронтенда (Q2); `l1_validate_fn_close` и `l1_validate_end_trailer` требуют трейлеры `end:` (Q5).

### Модули

#### `src/l2src/convert.lm2`

Групп: 1; элементов: 1; перенесено 0, частично 0, в очереди 1, отброшено 0, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 1–126 | M1 | таблица primitive.convert: пары типов, вид преобразования, приёмник и реализация | `types` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |

#### `src/l2src/convert_impl.lm2`

Групп: 7; элементов: 72; перенесено 0, частично 0, в очереди 7, отброшено 0, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 10 | M1 | Заголовки C <float.h>, <limits.h>, <stdint.h> для границ диапазонов | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G2 | 12–61 | M2-M17 | Расширяющие знаковые преобразования целых и short/char (одна проверка диапазона) | `types` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G3 | 63–100 | M18-M28 | Расширяющие беззнаковые преобразования, u32/u64 и size_t, с отказом range | `types` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G4 | 102–196 | M29-M44 | Сужающие знаковые и беззнаковые преобразования с отказом range при выходе из диапазона | `types` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G5 | 198–264 | M45-M55 | Преобразования между знаковыми и беззнаковыми, int и size_t с отказом range | `types` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G6 | 266–365 | M56-M66 | Преобразования целых в float/double и обратно с проверкой точности и диапазона | `types` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G7 | 367–394 | M67-M72 | Преобразования Boolean и bool в целые и из целых | `types` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |

#### `src/l2src/l1_backend_emit.lm2`

Групп: 15; элементов: 58; перенесено 0, частично 0, в очереди 10, отброшено 5, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 3–6 | M1-M4 | predef-строки заголовков, адресующие ячейки компилятора | `l1` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 7 | M5 | включения C-заголовков | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G3 | 10–807 | M6-M13 | вывод C для вызовов, присваиваний, выражений, приведений и списков аргументов L1 | `l1` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G4 | 810–1156 | M14-M16 | вывод инициализаторов: общие, массивы в C-форме и в квадратных скобках | `l1` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G5 | 1159–1604 | M17-M23 | вывод объявлений данных: for-инициализация, immutable, thread-local, повторяемые значения | `l1` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G6 | 1607–1785 | M24-M25 | вывод define и extern-объявлений единицы L1 | `l1` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G7 | 1788–2034 | M26-M29 | вывод заголовка: поля и struct, регистрация единиц и путей заголовков | `cdoor` | — | отброшено | Opus Q2; CORE 0.4 cdoor; CORE 0.5 |
| G8 | 2037–2811 | M30-M39 | вывод операторов L1: switch, finally, throw, catch, блоки и тело fn | `l1` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G9 | 2814–3011 | M40-M45 | рабочий каталог, ветки os и ifdef, встроенные тела l1 | `l1` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G10 | 3014–3025 | M46 | имя генерируемого заголовка для включения | `cdoor` | — | отброшено | Opus Q2; CORE 0.4 cdoor; CORE 0.5 |
| G11 | 3028–3256 | M47-M49 | вывод импортов и элементов единицы L1 | `l1` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G12 | 3259–3751 | M50,M52-M55 | идентификатор единицы по пути, временный файл, перевод заголовка в C | `cdoor` | — | отброшено | Opus Q2; CORE 0.4 cdoor; CORE 0.5 |
| G12 | 3382–3392 | M51 | идентификатор единицы по пути, временный файл, перевод заголовка в C | `l1` | — | в очереди | CORE 0.4 l1 |
| G13 | 3754–3865 | M56-M57 | перевод единицы L1 в C и общая точка входа translate | `l1` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G14 | 3868–3908 | M58 | командная строка транслятора L1: внешний main | `translator` | — | отброшено | Opus Q3; CORE 0.4 translator |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B06-Q1.** M26-M29, M46, M50-M55 translate predef headers (.h.lm1) to C: struct and field printing, header unit registration, include names, unit ids from paths. CORE 0.5 says C declarations are printed by cdoor receivers from records and nobody writes them in L1. Are these carried by l1 (header translation stays) or replaced by cdoor? Settled by design/l1-to-l2/DESIGN-L1-TO-L2.md or an author ruling on whether L1 headers survive.
- **B06-Q2.** l1_cli_main is the command-line main of the L1-to-C translator (argv, unit root, calls l1_translate). The component l1 holds the translation, CORE 0.3 puts the build tool in tool/. Does the entry of the translator belong to l1 or to tool (the build recipe)? Settled by the build design of stage 0 (what the recipe calls).

#### `src/l2src/l1_backend_platform_posix.lm2`

Групп: 2; элементов: 4; перенесено 0, частично 0, в очереди 2, отброшено 0, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 2 | M1 | включение C-заголовков платформенных тел бэкенда L1 | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G2 | 4–18 | M2-M4 | файловые и путевые помощники бэкенда L1: замена файла, текущий каталог, абсолютный путь | `l1` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |

#### `src/l2src/l1_backend_platform_win.lm2`

Групп: 2; элементов: 4; перенесено 0, частично 0, в очереди 2, отброшено 0, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 2 | M1 | Подключение системных заголовков Windows для тел платформы бэкенда L1 | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G2 | 4–22 | M2-M4 | Файловые и путевые помощники бэкенда L1: замена файла, текущий каталог, абсолютный путь | `l1` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |

#### `src/l2src/l1_backend_state_helpers.lm2`

Групп: 10; элементов: 56; перенесено 0, частично 0, в очереди 9, отброшено 1, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 3–5 | M1-M3 | predef-строки адресных псевдонимов ячеек прежнего состояния бэкенда | `l1` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 6 | M4 | включение C-заголовков | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G3 | 9–94 | M5-M6 | распознавание имени типа и головы неизвестного типа в L1 | `l1` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G4 | 97–484 | M7-M20 | реестр функций и перехватов: throw, арность, рамки, поиск, push/pop catch | `l1` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G5 | 487–527 | M21-M23 | признаки блочной и сырой строки, вывод узла-атома | `l1` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G6 | 530–785 | M24-M27 | вывод типа, параметра и списка параметров в C | `l1` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G7 | 788–900 | M28-M32 | канал throw, глубина finally, регистрация catch, запись throw, код catch | `l1` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G8 | 903–1146 | M33-M38 | проверки L1: повторяемая рамка, элемент единицы, внешнее тело, switch, неявная Structure | `l1` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G9 | 1149–1250 | M39-M41 | стек неявных Structure: вталкивание, снятие, сброс | `l1` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G10 | 1253–1810 | M42-M56 | таблица типов заголовка: готовность зависимостей, указатели на функции, диагностика циклов | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |

#### `src/l2src/l1_backend_text.lm2`

Групп: 15; элементов: 81; перенесено 0, частично 0, в очереди 14, отброшено 1, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 3–4 | M1-M2 | predef-строки заголовков P0 и автоматических сырых буферов | `l1` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 5 | M3 | включение C-заголовков | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G3 | 8–168 | M4-M12 | текстовые помощники L1: равенство, начало, зарезервированные слова, ключевые слова | `l1` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G4 | 171–266 | M13-M19 | запись текста, имён и ошибок бэкенда, игнорируемые узлы | `l1` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G5 | 269–397 | M20-M30 | активные поля, склейка узлов, глубина указателя, вывод звёздочек и путей с префиксом | `l1` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G6 | 400–627 | M31-M35 | C-идентификатор из атома, вложенный приёмник, байты C99 | `l1` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G7 | 629–810 | M36-M41 | вывод блочных строк: тройные кавычки, ограждение и длина серии | `l1` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G8 | 813–917 | M42-M48 | закрытие индекса присваивания, активные поля, классы атомов | `l1` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G9 | 920–1058 | M49-M52 | вывод include, протяжённости скобок, goto и параметров catch | `l1` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G10 | 1061–1193 | M53-M58 | копирование цитат, разрешение путей импорта и текст пути | `l1` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G11 | 1196–1239 | M59-M60 | условие ifdef и сравнение идентификаторов | `l1` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G12 | 1242–1289 | M61-M62 | проверка закрытия fn и трейлера end при закрытии по отступам | `l1` | — | в очереди | CORE 0.4 parser |
| G13 | 1292–1343 | M63 | вывод define как замены Structure | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G14 | 1346–1419 | M64-M67 | суффиксы путей .lm1 и .lm2, приёмник, поиск импорта | `l1` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G15 | 1422–1792 | M68-M81 | вывод C-заголовка: виды, списки имён, ограждения, struct, enum, указатели на функции, typedef | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B10-Q5.** l1_validate_fn_close and l1_validate_end_trailer check that every fn:/sub: is closed by a matching end: trailer. The closure rule (AGENTS.md, 6 Dec) makes explicit closing markers optional and gives end no trailer role. Does generated L1 still carry end: trailers that L1 must validate, or are these checks dropped? Settled by the author statement on the form of generated L1.

#### `src/l2src/l2_consumer_uses.lm2`

Групп: 3; элементов: 16; перенесено 0, частично 0, в очереди 1, отброшено 2, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 3–4 | M1-M2 | predef-строки заголовков l2_application и consumer_uses_abi | `translator` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 5–7 | M3-M5 | C-заголовки string.h, stdio.h, limits.h | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G3 | 9–413 | M6-M16 | учёт вызовов-потребителей: площадки, ячейки, снимок и эмиссия результатов во фронтенде | `binding` | — | отброшено | CORE 0.2 #13; CORE §4.2 |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B02-Q1.** Группа M6-M16 записывает вызовы-потребители (L2SourceSite, L2PathFact) в собственный учёт фронтенда и потом эмитирует их. Это второе описание программы в трансляторе (CORE 0.2 #13) или нужная новому translator запись от binding? Решит ответ: чем потребитель вызовов пользуется в новом переводе, если граф один.

#### `src/l2src/l2_copy_uses.lm2`

Групп: 2; элементов: 5; перенесено 0, частично 0, в очереди 1, отброшено 1, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 4 | M1 | C-заголовки stdlib.h, string.h, limits.h, stdint.h | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G2 | 6–178 | M2-M5 | инвентарь использованных имён и путей компилятора с ролями чтения и контракта | `interpreter` | — | отброшено | CORE 0.2 #13; CORE §6 |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B02-Q2.** Группа M2-M5 ведёт инвентарь использованных имён и путей с ролями 1 и 2 (чтение и контракт) и дедупликацией, без привязки имён. В новом ядре у translator есть такой инвентарь (какой компонент) или он заменён самим графом и binding (CORE 0.2 #5, #13)? Решит ответ: кто потребляет инвентарь.

#### `src/l2src/l2_driver.lm2`

Групп: 22; элементов: 86; перенесено 0, частично 0, в очереди 1, отброшено 21, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 4–17 | M1-M14 | predef-строки объявлений, импортируемых носителем | `tool` (инструменты) | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 18 | M15 | включения C-заголовков (stdio, stdlib, string, limits, stdint) | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G3 | 20–27 | M16-M23 | define: псевдонимы C-имён входов драйвера (driver_program и другие) | — | — | отброшено | CORE 0.4 thread |
| G4 | 29–61 | M24-M26 | слова командной строки в код типа, проверка числа в ячейке, ширина merge-факта | — | — | отброшено | CORE 0.4 thread |
| G5 | 63–161 | M27 | слова формы -> коды операций LMX_WALK_OP_* | `tool` (инструменты) | — | отброшено | BANNED.txt:27 (LMX_WALK_OP_*) |
| G6 | 163–216 | M28-M29 | разбор целого и сравнение написания слова в наблюдателе формы | — | — | отброшено | CORE 0.4 thread |
| G7 | 218–229 | M30-M31 | профиль корня по диапазону и признак запечатанного пула | `tool` (инструменты) | — | отброшено | CORE §0.2, пункт 3 |
| G8 | 231–255 | M32-M33 | операция узла и роль источника по голове LmxOp | `tool` (инструменты) | — | отброшено | BANNED.txt:25 (LmxOp) |
| G9 | 258–273 | M34 | печать имени источника по таблице код->имя | `tool` (инструменты) | — | отброшено | BANNED.txt:15 (lmx_ids) |
| G10 | 275–344 | M35 | печать владельческого узла через VoidArray | `tool` (инструменты) | — | отброшено | BANNED.txt:29 (VoidArray) |
| G11 | 346–365 | M36 | вывод событий графа в файл из переменной среды | — | — | отброшено | CORE 0.4 thread |
| G12 | 367–624 | M37-M47 | наблюдатель формы: поиск операции, тела, значений, владельцев на VoidArray | `tool` (инструменты) | — | отброшено | BANNED.txt:29 (VoidArray) |
| G13 | 626–639 | M48 | ячейки арены по пулам для наблюдения | `tool` (инструменты) | — | отброшено | CORE §0.2, пункт 3 |
| G14 | 643–684 | M49-M50 | обёртка проверки формы и счётчик проверок с печатью FAIL | — | — | отброшено | CORE 0.4 thread |
| G15 | 692–839 | M51-M52 | проверки таблицы идентификаторных кодов и цепочки активаций | `tool` (инструменты) | — | отброшено | BANNED.txt:15 (lmx_ids) |
| G16 | 841–991 | M53-M55 | зонды и установка подмены диспетча на LmxOp, VoidArray, пулах | `tool` (инструменты) | — | отброшено | BANNED.txt:25 (LmxOp) |
| G17 | 993–999 | M56 | целый аргумент командной строки по номеру | — | — | отброшено | CORE 0.4 thread |
| G18 | 1001–1274 | M57-M59 | осмотр диапазонов профилей, merge и графа на VoidArray | `tool` (инструменты) | — | отброшено | BANNED.txt:29 (VoidArray) |
| G19 | 1276–2509 | M60-M64 | пути, мутации и проверки формы графа по кодам операций | `tool` (инструменты) | — | отброшено | BANNED.txt:25 (LmxOp) |
| G20 | 2511–2668 | M65-M71 | зонды остановки хода (stop_*) для проверки исполнителя | — | — | отброшено | CORE 0.4 thread |
| G21 | 2670–2799 | M72-M74 | слияние гнёзд и копия native-вызова на VoidArray и таблице имён | `tool` (инструменты) | — | отброшено | BANNED.txt:29 (VoidArray) |
| G22 | 2801–3470 | M75-M86 | драйвер запуска и наблюдения: программа, ход, почта, запуск корня, main | — | — | отброшено | CORE 0.4 thread |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B05-Q1.** M16-M23 are define: lines that alias the driver entries (driver_program, driver_before_turn, driver_root_launch ...) to the C names l2_driver_*. No CORE 0.4 component holds C-name aliases of generated entries; cdoor prints declarations from records. Which component receives them, or are they dropped with the driver? Settled by the author's choice of what replaces the old launch driver.
- **B05-Q2.** The launch/observation driver of the former runtime (argv helpers, check counters, stop probes, driver_program, post_log, main, graph event dump) is a test and launch harness. CORE 0.3 names no test tree and CORE 0.4 no component for it. Is it tool (CORE 0.3), a separate test tree, thread (launch of R0), or dropped? Settled by the plan for the stage-0 tests.

#### `src/l2src/l2_frontend_alloc.lm2`

Групп: 8; элементов: 26; перенесено 0, частично 0, в очереди 6, отброшено 2, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 3–4 | M1-M2 | predef-строки заголовков l2_application и l2_frontend_helpers | `translator` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 5 | M3 | C-заголовки stddef, stdint, stdio, stdlib, string, limits | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G3 | 7–55 | M4-M6 | куча компилятора: malloc/free с подсчётом и внедрением отказов | `arena` | — | в очереди | CORE 0.4 arena; Opus Q5 |
| G4 | 57–191 | M7-M9 | разбор тела тройных кавычек P0Text и счётные копии текстов P0 | `parser` | — | в очереди | CORE 0.4 parser |
| G5 | 193–243 | M10-M11 | клон текста, ограниченное выделение и трассировка выделений кучи | `arena` | — | в очереди | CORE 0.4 arena; PORT.md 2 |
| G5 | 245–256 | M12 | клон текста, ограниченное выделение и трассировка выделений кучи | — | — | отброшено | Opus Q5 |
| G6 | 258–462 | M13-M23 | текстовые буферы эмиссии: комната, склейка, обёртка, уровни префикса, рост вектора | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G7 | 468–518 | M24-M26 | эмиссия объявления типизированного указателя на член записи в L1 | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B02-Q3.** Группы M4-M6 и M10-M12: куча компилятора через malloc/free со счётчиками, внедрением отказов, трассировкой. Новый translator выделяет в арене Message (тогда носитель не переносится) или хранит свои кучные помощники для tool? Решит указание, откуда транслятор берёт память.
- **B02-Q4.** Группа M7-M9: разбор тела тройных кавычек LmP0Text и счётные копии текстов P0 во фронтенде. P0-текст остаётся входом translator (CORE 0.2 #12 запрещает второй вход дерева P0) или это чтение литерала, принадлежащее parser? Решит указание, где парсер отдаёт тело текстового литерала.

#### `src/l2src/l2_frontend_context.lm2`

Групп: 24; элементов: 147; перенесено 0, частично 0, в очереди 6, отброшено 18, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 3–7 | M1-M5 | Подключение прежних заголовков фронтенда (адресные псевдонимы ячеек компилятора) | `translator` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 8 | M6 | Подключение C-заголовков | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G3 | 10–40 | M7-M8 | Узел P0 в файл и часть программы: поиск по документам частей | `translator` | — | отброшено | CORE §0.2, пункт 12 |
| G4 | 42–102 | M9-M12 | Видимость по месту в источнике: проверка, метод, оператор | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G5 | 104–146 | M13-M14 | Просмотр единицы и счёт вхождений по таблице собственных мест own | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G6 | 148–219 | M15 | Резерв таблиц скрытых динамических входов метода | `binding` | — | отброшено | CORE 0.2 #13; CORE §3.3 |
| G7 | 221–393 | M16-M25 | Области, дубликаты и имена методов единицы в таблицах методов и пространств имён | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G8 | 395–650 | M26-M39 | Поиск собственных мест в таблице own: после привязки, видимое, локальное, хост, выход | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G9 | 652–780 | M40-M49 | Таблицы привязанных фактических, часть и источник метода, хост пространства, приём телом | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G10 | 785–886 | M50-M58 | Формальные и входные имена: умолчание data, строка формального, присваивание входу, ячейка имени | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G11 | 888–929 | M59 | Добавление скрытого динамического входа в таблицы метода | `binding` | — | отброшено | CORE 0.2 #13; CORE §3.3 |
| G12 | 931–989 | M60-M61 | Сохранение и восстановление состояния текущего источника фронтенда | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G13 | 991–1122 | M62-M68 | Лексическая область: стек областей, вталкивание, снятие, проверка, хост | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G14 | 1124–1200 | M69-M73 | Единица и пространство имён источника, перебор for, ранг по глубине | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G15 | 1202–1369 | M74-M77 | Индекс контрактов типа к узлам объявлений источника | `translator` | — | отброшено | CORE §0.2, пункт 5 |
| G16 | 1371–1499 | M78-M84 | Таблица типов пространств имён nsty, вызываемые источники, потребитель, тип графа | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G17 | 1501–1530 | M85 | Поиск catch по имени типа и коду в телах метода | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G18 | 1532–1571 | M86-M88 | Распознавание имени и значения письма в теле метода | `binding` | — | отброшено | CORE 0.2 #13; CORE 0.4 binding |
| G19 | 1573–1757 | M89-M101 | Позиция here и тела: корень, имя, сегмент, слово головы, собственные места, разбиение места | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G20 | 1759–1893 | M102-M111 | Уровень единицы, машинный метод, привязки rw, глубина использования, модель входа | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G21 | 1895–1976 | M112-M113 | Видимость метода в месте и выбор метода по имени и глубине | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G22 | 1978–2242 | M114-M126 | Вложенные определения: упоминания, захваты, частичное применение, хост слияния | `binding` | — | отброшено | CORE 0.2 #13; semantics 17.2; semantics 14.3.3; semantics 15.1.3, partial |
| G23 | 2244–2641 | M127-M144 | Кэши и хэш-индексы таблиц: память по узлу, карты контрактов, индексы own и методов | `translator` | — | отброшено | CORE §0.2, пункт 5 |
| G24 | 2645–2736 | M145-M147 | Проверка вложенных тел: держит ли встроенное тело собственное место источника | `translator` | — | отброшено | CORE §0.2, пункт 13 |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B08-Q1.** lm_compiler_hidden_reserve и lm_compiler_dyn_add (M15, M59) растят таблицы m_dn, m_dt, m_dyn, m_hcap: скрытые динамические входы метода, то есть имена, прочитанные телом и переданные как невидимые параметры. Неясно, это отдельный параметр данных и функциональный объект (CORE 0.2 #8), копирование кадров обратно (#7), расширение приёмников DATA (#11) или нужный механизм binding (кадр DATA). Решит сверка с LMX_semantics о том, как вызываемое получает прочитанные имена, или указание автора.
- **B08-Q2.** lm_compiler_is_letter_name, letter_value_own, is_letter_value (M86-M88) распознают имя и значение письма в теле метода по таблице own. Неясно, какой компонент ведёт различение письма при переводе: thread (почта, CORE §7), binding (допуск по satisfies) или translator. Решит чтение CORE §7 о письме и sys\send и указание, нужно ли переводчику знать, что имя держит письмо.
- **B08-Q3.** Семейство mad_*, mcap_*, cap_*, pap_*, source_count_owner, has_own_ty (M114-M126) работает с вложенными определениями метода: упоминания имени, захват, частичное применение, хост слияния. Неясно, существует ли в новой семантике вложенное определение с захватом (иначе это функциональные объекты, CORE 0.2 #8) и какому компоненту принадлежит проверка. Решит указание, есть ли в новой линии вложенные определения и частичное применение, и ссылка на их правило в L2-спецификации.

#### `src/l2src/l2_frontend_coords.lm2`

Групп: 14; элементов: 124; перенесено 0, частично 0, в очереди 1, отброшено 13, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 3–9 | M1-M7 | predef-строки заголовков фронтенда, адресующие ячейки компилятора | `translator` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 10 | M8 | включения C-заголовков | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G3 | 12–166 | M9-M18 | ранг, число и поиск строк таблиц ns, own, rb, ab, urm прежней модели | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G4 | 168–210 | M19-M20 | единица-источник метода и ветка os метода в таблицах модели | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G5 | 212–422 | M21-M31 | копирование и захват раскладки own, использование и привязка собственных мест | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G6 | 426–586 | M32-M42 | кэш own, временные конструкции, места выражений, поля контейнеров источника | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G7 | 588–725 | M43-M47 | остановка графа, владелец поля источника, поля и тело графа модели | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G8 | 727–865 | M48-M56 | голова метода, ширина и слоты ns, единица источника, ранги хвостов | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G9 | 871–1044 | M57-M65 | строка DATA разбиения, own_ctr, счётчики for, поиск полезной нагрузки ns | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G10 | 1046–1400 | M66-M82 | контекст модели ссылки, строки и слоты ns, nsf, mrs: поиск имён и pointee | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G11 | 1402–1607 | M83-M94 | выбранная привязка пути, проекция поля, eternal, шаги пути, якоря таблиц | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G12 | 1611–1716 | M95-M98 | лексический родитель и глубина по таблицам фронтенда | `binding` | — | отброшено | CORE §0.2, пункт 13 |
| G13 | 1718–1855 | M99-M107 | cf_get, машинный метод и модуль, точка возврата mad, хосты t7 в таблицах | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G14 | 1857–2201 | M108-M124 | ширина и поля схемы, поля метода, схема входа, корни и операнд mrs | `translator` | — | отброшено | CORE §0.2, пункт 13 |

#### `src/l2src/l2_frontend_core.lm2`

Групп: 71; элементов: 532; перенесено 0, частично 0, в очереди 26, отброшено 45, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 3–18 | M1-M16 | Алиасы адресов ячеек состояния компилятора через predef: | `cdoor` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 19 | M17 | Заголовки C, нужные коду фронтенда | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G3 | 22–236 | M18-M56 | Аксессоры полей дерева P0 и собственных планов фронтенда (L2SourceSite, L2StructCallPlan и др.) | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G4 | 239–1495 | M57-M67 | Собственное состояние фронтенда: числовые затравки, диагностика, таблицы методов, нумерованные символы, освобождение | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G5 | 1498–1566 | M68-M69 | Проверка литерала return и порождение возврата метода в L1 | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G6 | 1569–1773 | M70-M77 | Собственные таблицы частей и единиц фронтенда, записи правил и лексического родителя | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G7 | 1776–1875 | M78-M79 | Проверки провайдеров и библиотечного режима (части, модули, хэши) | `translator` | — | отброшено | CORE 0.2 #13; L2 §20 |
| G8 | 1878–2148 | M80-M86 | Собственные списки машинных методов, внешних формальных, мест применения фронтенда | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G9 | 2151–2200 | M87-M88 | Блок os: проверка веток win/default и выбор ветки для цели | `translator` | — | в очереди | L2 §20 |
| G10 | 2203–2260 | M89 | Формальные параметры приёмника table: и их таблица | `types` | — | отброшено | CORE 0.2 #13; semantics 0.1; CORE 0.4 types |
| G11 | 2263–2510 | M90-M97 | Привязка фактических аргументов вызова к формальным при обходе узлов | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G12 | 2513–2748 | M98-M105 | Собственные таблицы связанных формальных фронтенда: рост, ранг, добавление, освобождение | `binding` | — | отброшено | CORE §0.2, пункт 13 |
| G13 | 2751–3012 | M106-M108 | Привязка вызова: поиск вызываемого и сопоставление его формальных | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G14 | 3015–3457 | M109-M119 | Приёмник table: (source, name, columns, rows): таблицы строк, повтор имён, разбор частей | `types` | — | отброшено | CORE 0.2 #13; semantics 0.1; CORE 0.4 types |
| G15 | 3460–3618 | M120-M127 | Проверки преобразования значений: ребро convert, виды числовых префиксов, виды результата | `types` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G16 | 3621–3698 | M128-M131 | Проверки приёма ссылок и охраны указателя источника метода | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G17 | 3701–3743 | M132-M135 | Проверки скрытой записи и хвоста тела: атом, выражение | `expression` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G18 | 3746–3893 | M136-M139 | Локальные записи пространства имён фронтенда: привязка и вход статьи блока | `names` | — | отброшено | CORE §0.2, пункт 5 |
| G19 | 3896–4028 | M140-M143 | Имена sender и payload и пространство имён письма (letter) | `binding` | — | отброшено | CORE 0.2 #13; CORE 0.4 binding |
| G20 | 4031–4187 | M144-M145 | Тип динамического входа и объявление локальных рабочих переменных CODE в L1 | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G21 | 4189–4245 | M146 | Предложение привязки локальной переменной к свободным именам через активацию | `binding` | — | отброшено | BANNED.txt:23 (LmxActivationBinding) |
| G22 | 4248–4250 | M147 | Запись значения рабочей переменной тела | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G23 | 4253–4465 | M148-M152 | Записанные формы: хвост, структура по пути, повтор головы, разделение, проверка приёмника | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G24 | 4467–4818 | M153-M157 | Сбор объявлений и присваиваний тела в собственные таблицы own/ab фронтенда | `binding` | — | отброшено | CORE §0.2, пункт 13 |
| G25 | 4821–4978 | M158-M159 | Динамические локальные имена и свободные имена в точке | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G26 | 4985–5121 | M160-M166 | Закрытие потока вызываемых формальных и ожидания скрытых входов до якорей | `binding` | — | отброшено | CORE 0.2 #13; CORE §4.2 |
| G27 | 5124–5228 | M167-M173 | Код и длина массивов, литералы массивов, проверка одного значения в таблицах own | `records` | — | отброшено | CORE §0.2, пункт 13 |
| G28 | 5231–5261 | M174-M175 | Освобождение отступов и состояния публикации результата | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G29 | 5264–5316 | M176 | Подготовка публикации выходного файла: временный и резервный файлы | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G30 | 5319–5737 | M177-M186 | Таблицы for, места графа и контейнеры источника, фиксация и снятие владения слотами | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G31 | 5740–6295 | M187-M200 | Построение собственных мест источника и планов (source_plan_*, снимок, сброс) | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G32 | 6298–6556 | M201-M209 | Собственная запись выражений: заметки о сайтах, привязка, дамп, заполнения источника | `expression` | — | отброшено | CORE §0.2, пункт 13 |
| G33 | 6559–7280 | M210-M226 | Генерация загрузчика: затравки мест графа, имён, литералов и ссылок до запуска | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G34 | 7283–7529 | M227-M232 | Собственные таблицы for, own mslot, ps, fill и допуска источников | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G35 | 7532–7899 | M233-M245 | Операторы затравки источника: атом, поле, путь, элемент массива, merge, set_arg, deref | `interpreter` | — | отброшено | CORE 0.2 #13; CORE 0.4 interpreter; CORE 0.4 translator |
| G36 | 7902–7980 | M246 | Резерв таблицы ebr (собственная таблица фронтенда) | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G37 | 7983–8071 | M247-M250 | Проверка implements, арность структуры, допуск использований потребителя | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G38 | 8074–8257 | M251-M254 | Таблицы пространства имён ns/nsf: добавление, уровни, допуск сайта | `names` | — | отброшено | CORE §0.2, пункт 5 |
| G39 | 8260–8347 | M255-M257 | Проверка списков throws и обработки брошенных имён | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G40 | 8350–8386 | M258 | Числовой ключ throw по имени, таблица кодов tk | `names` | — | отброшено | CORE §0.2, пункт 1 |
| G41 | 8389–9435 | M259-M277 | Разбор тела именованной структуры в строки таблицы ns: поля, ссылки, массивы, примитивы | `names` | — | отброшено | CORE §0.2, пункт 5 |
| G42 | 9438–9736 | M278-M286 | Строки merge и слоты исполнения ns: mrs, msrc, mexec, выбор и слияние источника | `interpreter` | — | отброшено | CORE §0.2, пункт 13 |
| G43 | 9739–9820 | M287-M291 | Конструкторы источника ns и сегменты собственного пути | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G44 | 9823–9962 | M292-M298 | Использование пути и разрешение имён по таблицам ns фронтенда | `binding` | — | отброшено | CORE §0.2, пункт 5 |
| G45 | 9965–10178 | M299-M305 | Разбор named и independent, сравнение типов параметров, дубликаты методов в таблицах фронтенда | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G46 | 10181–10450 | M306-M311 | Допуск значения: implements, модель значения, возврат, виды значений | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G47 | 10453–10566 | M312-M317 | Проверки структурного вызова: вызываемый атом, операнд-место, данные вызова | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G48 | 10569–10618 | M318-M320 | Разделение процедуры (split) и формальные контексты | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G49 | 10621–10690 | M321-M323 | Отказ от записи именованного селектора и режима селекторного тела | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G50 | 10696–10878 | M324-M328 | Собственное понижение записи в место и литерала приёмника в форму записи | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G51 | 10881–11018 | M329-M339 | Эмиссия операндов и длины массивов, адреса и sizeof в L1 | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G52 | 11021–11925 | M340-M355 | Поток вызываемых формальных и якоря: cf, cfl, cfr, anc, замыкание достижимости | `binding` | — | отброшено | CORE 0.2 #13; CORE §4.2 |
| G53 | 11932–12438 | M356-M372 | Эмиссия ссылок трамплина, формальных, сигнатур и результата out для методов | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G54 | 12441–12629 | M373-M379 | Эмиссия машинного модуля: преамбула, проверка, провайдер, экспорт | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G55 | 12632–12959 | M380-M386 | Эмиссия хвостов динамических вызовов, входов и приёмов трамплина | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G56 | 12962–13799 | M387-M417 | Собственный проход rw_*: контракты, источник, диапазоны, типы операндов, записи пути | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G57 | 13802–14164 | M418-M431 | Заметки использований, контракты приёма ссылок и каталог кадров (план потребителей) | `binding` | — | отброшено | CORE 0.2 #13; CORE §4.2 |
| G58 | 14167–14316 | M432-M438 | Строки cfa якорей: комната, заметка, источник, применение | `binding` | — | отброшено | CORE 0.2 #13; CORE §4.2 |
| G59 | 14319–14408 | M439-M441 | Хэшированные имена, имена библиотечных помощников, эмиссия карт исполнения | `translator` | — | отброшено | CORE 0.2 #13; CORE 0.2 #5 |
| G60 | 14415–14729 | M442-M453 | План использований места: области, множества уровней, объявление и эмиссия | `binding` | — | отброшено | CORE 0.2 #13; CORE §4.2 |
| G61 | 14732–14788 | M454-M455 | Таблицы мест, где место названо числовым кодом написания | `names` | — | отброшено | CORE §0.2, пункт 1 |
| G62 | 14791–14866 | M456-M461 | Числа и источники приёма: формальные структуры, счёт приёма, требование приёма | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G63 | 14869–14905 | M462-M463 | Строки ссылки корня в таблицах ns | `names` | — | отброшено | CORE §0.2, пункт 5 |
| G64 | 14908–15241 | M464-M481 | Собственный проход rw_*: квалификатор merge, массивы, кэш, ключи, префиксы, привязка операции walk | `translator` | — | отброшено | BANNED.txt:27 (LMX_WALK_OP_*) |
| G65 | 15244–15449 | M482-M486 | Эмиссия имён ns и атомов источника при сеянии | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G66 | 15452–15627 | M487-M495 | Собственный проход rw_*: внешняя голова, машинные операторы, throws, правила may | `translator` | — | отброшено | BANNED.txt:27 (LMX_WALK_OP_*) |
| G67 | 15630–15967 | M496-M507 | Хосты слияния вызываемых (mad), удержанный результат, конвертеры, конструкторы | `interpreter` | — | отброшено | CORE 0.2 #13; CORE §6 |
| G68 | 15970–16490 | M508-M523 | Сайты t7: слоты, сигнатуры, контракты, эмиссия make и копирование лексики | `binding` | — | отброшено | CORE 0.2 #13; CORE §4.2 |
| G69 | 16493–16539 | M524 | Эмиссия контекста пространства имён единицы (массив l2_nsp) | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G70 | 16542–16735 | M525-M531 | Запись pap, пути текста сборки, кадры и копирование потока диагностик | `graph` | — | отброшено | CORE 0.2 #13; CORE 0.2 #13 |
| G71 | 16742–16747 | M532 | Уничтожение документа с увеличением поколения l2_doc_gen | `translator` | — | отброшено | CORE §0.2, пункт 13 |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B03-Q1.** Проверки провайдеров, library_checks, хэшированные имена и имена библиотечных помощников, карты исполнения (M78-M79, M439-M441): нужен ли в новой линии раздельный библиотечный режим с провайдерами и хэшами модулей? Решит раздел CORE §8-§9 о явной компиляции и единицах, либо решение автора.
- **B03-Q2.** Блок os: (M87-M88): какой компонент выбирает ветку win/default для цели перевода: парсер, транслятор или Platform? В черновике ветви os живут в platform.lm2 как группы. Решит контракт цели перевода (os) в CORE §8 или §9.
- **B03-Q3.** Приёмник table: с частями source, name, columns, rows (M89, M109-M119): где в новой линии читаются и хранятся строки таблиц (таблица преобразований types, разобранная переводчиком, или данные на LMX)? Решит запись в CORE о таблице преобразований и порядке сборки таблиц.
- **B03-Q4.** Имена sender и payload и пространство имён письма (letter_ns_for, M140-M143): какая форма языка это сегодня и какой компонент: thread (почта), binding или translator? Решит чтение CORE §7 о письмах и sys\send.
- **B03-Q5.** Поток вызываемых формальных, якоря и ожидания скрытых входов (cf, cfl, cfr, anchor, cfa, wait; M160-M166, M340-M355, M432-M438): это собственный анализ фронтенда (второй модели, CORE 0.2 #13) или нужная binding проверка допуска вызываемых? Решит указание, какие факты допуска binding вычисляет по графу.
- **B03-Q6.** Операторы src_* и атомные операторы затравки (M233-M245): это предварительная материализация записей источника в загрузчике (допустима по CORE 0.2 #13) или собственный маршрут исполнения фронтенда (запрещён)? Решит правило границы между загрузчиком и интерпретатором в CORE §8-§9.
- **B03-Q7.** План использований места и потребителей (use_*, place_uses_*, rw_reference_contracts, rw_receiving_record; M418-M431, M442-M453): сохраняется ли такой план в binding (допуск по satisfies, required, dynamic) или это собственное описание программы? Решит PORTING для l2_consumer_uses и l2_frontend_useplan после их описи.
- **B03-Q8.** Хосты слияния вызываемых (mad_*, held_result, emit_mad_*, M496-M507) и сайты t7 (t7_*, M508-M523): какой механизм новой линии заменяет слияние вызываемых и где он лежит: interpreter (композиция), binding или translator? Решит CORE §6 о merge вызываемых и PORTING для lmx_merge_owned.
- **B03-Q9.** pap_store, pap_header, build_paths, copy_stream, build_text_begin/end, frames_note (M525-M531): назначение текстов сборки и кадров (отладочные следы или часть вывода перевода) и сохранять ли их. Решит автор или список выходов sys\translate в CORE §8.

#### `src/l2src/l2_frontend_emit.lm2`

Групп: 66; элементов: 463; перенесено 0, частично 0, в очереди 23, отброшено 43, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 3–19 | M1-M17 | Подключение прежних заголовков строками predef: | `translator` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 20 | M18 | Подключение заголовков C строкой include: | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G3 | 23–249 | M19-M60 | Аксессоры полей узлов P0 и собственных записей модели фронтенда: место, путь, адрес | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G4 | 252–543 | M61-M66 | Таблицы методов и пространств имён фронтенда, директивы источника | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G5 | 546–821 | M67 | Проход перевода одной единицы: сбор, проверка, выдача | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G6 | 824–1841 | M68-M85 | Проекция профилей скаляров и примитивов C в связки, конверсии и данные графа | `types` | — | отброшено | CORE 0.2 #13; CORE 0.4 types; CORE 0.4 cdoor |
| G7 | 1847–2115 | M86-M87 | Вход перевода: режим только проверки или полный перевод программы | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G8 | 2118–2130 | M88 | Сбор методов выбранной ветви os: и чтение частей источника | `translator` | — | в очереди | L2 §20 |
| G8 | 2133–2179 | M89 | Сбор методов выбранной ветви os: и чтение частей источника | `tool` (инструменты) | — | отброшено | Opus Q4; CORE 0.3 |
| G9 | 2182–2580 | M90-M97 | Проверки приёма значения: конверсия полей и промежутков, возврат, инициализация, ссылка | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G10 | 2583–3038 | M98-M103 | Сбор объявлений, определений источника и локальных процедур в таблицы фронтенда | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G11 | 3041–3811 | M104-M118 | План источника: выдача таблиц ячеек, ссылок, оболочек и полей как данных C | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G12 | 3814–4526 | M119-M124 | Раскладка источника метода: границы, контейнеры, владение | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G13 | 4529–4678 | M125-M127 | Проверка и сбор catch и throw | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G14 | 4681–4963 | M128-M131 | Выдача построителя полей метода в сгенерированный код | `graph` | — | отброшено | CORE 0.2 #13; CORE 0.2 #13 |
| G15 | 4966–5034 | M132 | Перестройка таблиц источника результата слияния | `interpreter` | — | отброшено | CORE 0.2 #13; CORE §6 |
| G16 | 5037–5108 | M133-M134 | Привязка значения и входа модели при выдаче кадров обходчика | `translator` | — | отброшено | CORE §0.2, пункт 2 |
| G17 | 5111–5426 | M135-M136 | Сбор метода и тела метода в таблицы фронтенда | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G18 | 5429–6152 | M137-M147 | Проверка выражений, вызовов, аргументов, промежутков значений и индексной записи | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G19 | 6155–7119 | M148-M154 | Проверка записи по пути, отбрасывания, слов-операторов, присваивания и тела | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G20 | 7125–7177 | M155-M156 | Выражения аргументов и структуры аргументов: единая последовательность фактических | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G21 | 7179–7325 | M157 | Разбор единицы в дерево P0 и заполнение таблиц фронтенда | `parser` | — | отброшено | CORE §0.2, пункт 12 |
| G22 | 7328–7479 | M158-M162 | Проверка шагов места, индексов и места Array, числового приёма, целого индекса | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G23 | 7482–7525 | M163-M165 | Выдача кадров обходчика для места Array | `translator` | — | отброшено | CORE §0.2, пункт 2 |
| G24 | 7528–7572 | M166-M168 | Проверка индексов адреса, взятия адреса и sizeof | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G25 | 7575–7645 | M169-M170 | Выдача кадра вызываемого значения и построителя вхождения | `translator` | — | отброшено | CORE §0.2, пункт 2 |
| G26 | 7648–7747 | M171 | Выдача модуля машинных методов L2 с прямыми входами C | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G27 | 7762–8339 | M172-M194 | Единица реестра: приёмники sys\c печатают объявления C из таблиц define, alias, fn, layout | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G28 | 8343–8957 | M195-M215 | Выдача кадров исходника, свидетелей, контрактов, путей графа, переноса и литералов | `translator` | — | отброшено | CORE §0.2, пункт 2 |
| G29 | 8960–9021 | M216-M217 | Проверка первичного значения и фактических аргументов машинной функции | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G30 | 9024–10331 | M218-M250 | Выдача кадров значений, путей, моделей, ссылок и допуска (rw_*) | `translator` | — | отброшено | CORE §0.2, пункт 2 |
| G31 | 10334–10689 | M251-M255 | Выдача слияния: rw_merge, примитивы, типизированный и args-операнды | `interpreter` | — | отброшено | CORE 0.2 #13; CORE §6 |
| G32 | 10692–11135 | M256-M270 | Выдача кадров возврата, ячеек, записи, площадок, catch и пустых аргументов | `translator` | — | отброшено | CORE §0.2, пункт 2 |
| G33 | 11138–11665 | M271-M282 | Выдача кадров ссылок на путь, вызова, значений вызова и вызываемых операндов | `translator` | — | отброшено | CORE §0.2, пункт 2 |
| G34 | 11673–11770 | M283-M285 | Выдача кадров динамического аргумента: выбор и запись | `translator` | — | отброшено | CORE §0.2, пункт 2 |
| G35 | 11773–12906 | M286-M314 | Выдача кадров операндов, разыменования, префиксов, выражений и счёта | `translator` | — | отброшено | CORE §0.2, пункт 2 |
| G36 | 12909–13214 | M315-M320 | Выдача кадров send, return, шага for, инертных частей и тела | `translator` | — | отброшено | CORE §0.2, пункт 2 |
| G37 | 13217–13722 | M321-M337 | Выдача кадров источника и машинных форм: смещение, побитовые, путь, объявление, throw | `translator` | — | отброшено | CORE §0.2, пункт 2 |
| G38 | 13725–14809 | M338-M343 | Выдача выражений метода, ввода, имени, оператора и содержимого оператора | `translator` | — | отброшено | CORE §0.2, пункт 2 |
| G39 | 14814–15162 | M344-M352 | Выдача головы корня, операторов, частей fn, трейлера и приёмов | `translator` | — | отброшено | CORE §0.2, пункт 2 |
| G40 | 15165–16123 | M353-M369 | Слияние при возврате и объявлении (T7, mad, held call): сборка, взятие вложенных, кадры | `interpreter` | — | отброшено | CORE 0.2 #13; CORE §6 |
| G41 | 16126–16280 | M370-M372 | Частичное применение вызываемого: рассмотрение, подготовка, шаги | `interpreter` | — | отброшено | CORE 0.2 #13; semantics 14.3.3; semantics 15.1.3, partial |
| G42 | 16283–16880 | M373-M383 | Выдача кадров вызова пространства, структуры, методов и построения кадров методов | `translator` | — | отброшено | CORE §0.2, пункт 2 |
| G43 | 16883–16933 | M384 | Выдача построителей тела слияния | `interpreter` | — | отброшено | CORE 0.2 #13; CORE §6 |
| G44 | 16936–16994 | M385 | Выдача якоря оболочки источника | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G45 | 16997–17158 | M386-M390 | Проверки массива указателей, адреса, упаковки C-вызова, повтора построения, уточнения | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G46 | 17161–17332 | M391-M398 | Проверка слияний: операнды, типизация, цепочка, возврат слияния, вложенное слияние | `interpreter` | — | отброшено | CORE 0.2 #13; CORE §6 |
| G47 | 17335–17863 | M399-M415 | Анализ выбрасывания по пути, выражению и телу: статус-канал вызова | `translator` | — | отброшено | CORE 0.2 #13; REVIEW-FIXES П6.6 |
| G48 | 17866–18284 | M416-M419 | Источник результата слияния: кандидат владения ссылкой, вход тела, сборка, обход | `interpreter` | — | отброшено | CORE 0.2 #13; CORE §6 |
| G49 | 18287–18438 | M420-M423 | Выдача создания типизированных ячеек и частей модуля | `records` | — | отброшено | CORE 0.2 #13; CORE 0.4 records |
| G50 | 18441–18469 | M424-M425 | Готовность и слово нативного входа метода | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G51 | 18472–18565 | M426-M428 | Выдача контрактов и определений ячеек указателей и массивов указателей | `records` | — | отброшено | CORE 0.2 #13; CORE 0.4 records |
| G52 | 18568–18645 | M429-M431 | Снимок документов predef: разбор, сверка, освобождение | `parser` | — | отброшено | CORE §0.2, пункт 12 |
| G53 | 18648–18685 | M432 | Публикация выходного файла: проверка и замена | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G54 | 18688–19960 | M433 | Выдача единицы целиком: L1-модуль, таблицы, методы, построители | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G55 | 19963–19977 | M434-M435 | Перевод программы: вход режима программы | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G56 | 19980–20182 | M436 | Командная строка фронтенда: разбор аргументов и запуск перевода | `translator` | — | в очереди | CORE 0.4 translator |
| G57 | 20190–20225 | M437-M439 | Анализ выбрасывания при разыменовании | `translator` | — | отброшено | CORE 0.2 #13; REVIEW-FIXES П6.6 |
| G58 | 20230–20246 | M440-M441 | Счётчики поколений документов: уничтожение документа и снимка | `parser` | — | отброшено | CORE §0.2, пункт 6 |
| G59 | 20259–20310 | M442-M443 | Выдача кадров индексного места и уровня индекса | `translator` | — | отброшено | CORE §0.2, пункт 2 |
| G60 | 20315–20366 | M444-M445 | Проверка плана числового приёма и приёма индекса L3 | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G61 | 20373–20543 | M446-M450 | Выдача слотов переменных тела, умолчаний формальных, контрактов вызова, именованных литералов | `translator` | — | отброшено | CORE §0.2, пункт 2 |
| G62 | 20547–20622 | M451-M452 | Проверка повторного объявления места: одно поле и тип | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G63 | 20627–20799 | M453-M456 | Выдача кадров повторного присваивания, проверки и маршрутов целого/именованного | `translator` | — | отброшено | CORE §0.2, пункт 2 |
| G64 | 20816–21044 | M457-M461 | Подъём слияния из выражения: поиск, обход, методы | `interpreter` | — | отброшено | CORE 0.2 #13; CORE §6 |
| G65 | 21049–21090 | M462-M463 | Символ и установка нативного входа метода в сгенерированном построителе | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B04-Q1.** M68-M85 печатают из таблицы профилей скаляров C связки, конверсии и данные для графа. CORE §0.4 даёт types (профили, таблица конверсий) и cdoor (записи интерфейса C); какой компонент владеет выдачей по профилю? Решит ответ, печатается ли это из фактов types или приёмниками cdoor.
- **B04-Q2.** M88-M89 собирают методы выбранной ветви os: и читают части источника (parts). В черновике ветви os живут в platform.lm2, а смысл parts в новой линии не описан. Что заменяет сбор по ветви os и чтение частей: параметр цели в sys\translate или ничего?
- **B04-Q3.** M128-M131 печатают в сгенерированный C построитель полей метода (l2_pst). CORE §0.4 graph говорит о конструкторах, общих с сгенерированным загрузчиком. Печатает ли транслятор такие построители, или загрузчик строит граф из данных? Решит указание компонента загрузчика.
- **B04-Q4.** Семейство слияния фронтенда (T7, mad, held call, mrs, merge_lift, rw_merge, проверки слияния): CORE 0.2 #10 запрещает слияние из одного источника и автоматический внешний контейнер результата. Относится ли вся техника слияния фронтенда к #10, или проверки операндов слияния остаются в translator? Решит перечень того, что слияние проверяет при переводе.
- **B04-Q5.** M370-M372 (pap_*) обрабатывают частичное применение вызываемого. Есть ли оно в новой семантике и какой компонент его проверяет (binding, translator)? Решит ссылка на правило частичного применения в CORE или L2-спецификации.
- **B04-Q6.** M399-M415 и M437-M439 считают, поднимает ли путь, выражение или тело выбрасывание, чтобы вызов получил статус-канал. Нужен ли такой анализ при общей модели вызова catch/throw в interpreter (CORE §0.4), или он отпадает? Решит указание, кто в новой линии знает статус вызова.
- **B04-Q7.** M420-M423 и M426-M428 печатают создание типизированных ячеек и контракты ячеек указателей и массивов указателей. Это типизированные пулы (#3), печать объявлений C (cdoor) или часть translator? Решит указание, какой компонент хранит ячейки указателей.
- **B04-Q8.** M436 lm_compiler_cli_main разбирает командную строку l2trans. Командная строка транслятора относится к translator (sys\translate, sys\compile) или к tool (CORE §0.3)? Решит указание входного устройства новой линии.

#### `src/l2src/l2_frontend_graph.lm2`

Групп: 14; элементов: 57; перенесено 0, частично 0, в очереди 13, отброшено 1, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 36–43 | M1-M8 | Подключение прежних заголовков строками predef: | `translator` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 44–46 | M9-M11 | Подключение заголовков C строкой include: | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G3 | 51–72 | M12-M15 | Отказы единицы, корня, оператора функции и слова с сообщением | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G4 | 77–106 | M16-M19 | Имена C формалов и мест, написание типа, отступ вывода | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G5 | 110–160 | M20-M24 | Классификация слов: скаляр, слово двери C, идентификатор, число, оператор | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G6 | 168–235 | M25-M27 | Тип формала, формал и подпись функции модуля | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G7 | 240–435 | M28-M34 | Собственные места функции: поиск по имени, объявление, подсчёт, сбор | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G8 | 452–570 | M35-M37 | Сбор голов двери C и импорт прототипов из predef-заголовков | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G9 | 589–664 | M38-M41 | Анализ порядка вычисления: вызовы, чтения, подсчёт узлов значения | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G10 | 670–925 | M42-M49 | Тип места, хранение, имена, ссылки, вызываемый и число/типизированный вывод | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G11 | 934–1238 | M50-M52 | Вывод выражения и блока функции | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G12 | 1244–1273 | M53 | Печать прототипов двери C по головам | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G13 | 1277–1529 | M54-M56 | Перевод функции, модуля и записи результата из чистого графа | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G14 | 1535–1580 | M57 | Командная строка графового фронтенда с откатом на путь P0 | `translator` | — | в очереди | CORE 0.4 translator; CORE 0.2 #12 |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B04-Q9.** M57 lm_compiler_graph_main - вход графового фронтенда с откатом на путь P0. Вход командной строки относится к translator или к tool (CORE §0.3)? Решит то же указание, что для l2_frontend_emit M436.

#### `src/l2src/l2_frontend_helpers.lm2`

Групп: 99; элементов: 302; перенесено 0, частично 0, в очереди 43, отброшено 56, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 3–4 | M1-M2 | Подключение прежних заголовков фронтенда (адресные псевдонимы ячеек компилятора) | `translator` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 5 | M3 | Подключение C-заголовков | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G3 | 7–25 | M4-M5 | Сравнение текстов P0 и пропуск отключённых узлов | `translator` | — | отброшено | CORE §0.2, пункт 12 |
| G4 | 27–50 | M6-M8 | Копия, освобождение и вывод текста сообщения об ошибке | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G5 | 52–89 | M9-M11 | Принадлежность узла P0 структуре и индексация записей Tx | `translator` | — | отброшено | CORE §0.2, пункт 12 |
| G6 | 91–107 | M12-M13 | Проверка переполнения при умножении размеров | `types` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G7 | 109–125 | M14 | Проверка, что путь файла оканчивается на .lm2 | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G8 | 127–165 | M15-M18 | Обход активных полей P0, их счёт, тело описания | `translator` | — | отброшено | CORE §0.2, пункт 12 |
| G9 | 167–295 | M19-M24 | Чтение числовых литералов: цифры, значение, восьмеричные, знак | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G10 | 297–464 | M25-M35 | Допустимость литерала в виде числа: int, char, size_t, unsigned, ulong | `types` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G11 | 466–522 | M36-M39 | Чтение трейлеров until, end и return кадра P0 | `translator` | — | отброшено | CORE §0.2, пункт 12 |
| G12 | 524–534 | M40-M41 | Голова кадра и пустая Structure в дереве P0 | `translator` | — | отброшено | CORE §0.2, пункт 12 |
| G13 | 539–583 | M42-M44 | Чтение сырого кавычечного атома: число знаков, кавычка, граница | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G14 | 585–664 | M45-M46 | Вывод строки L1 с экранированием и запись текста в поток | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G15 | 666–674 | M47-M48 | Голова fn и sub корневого метода и имя объявления функции | `translator` | — | отброшено | CORE §0.2, пункт 8 |
| G16 | 676–747 | M49-M53 | Родительское тело, встроенный член, слово приёмника, оставленное тело, корень ветви в дереве P0 | `translator` | — | отброшено | CORE §0.2, пункт 12 |
| G17 | 749–755 | M54 | Слова типов поля пространства имён: size_t, int, unsigned, ulong, char | `types` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G18 | 757–799 | M55-M57 | Допустимое слово идентификатора, идентификатор, равенство текстов | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G19 | 801–821 | M58-M59 | Слово типа по коду и сообщение об отказе преобразования | `types` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G20 | 823–830 | M60 | Запись имени C с снятием префикса двери c. | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G21 | 832–850 | M61-M63 | Голова и фактические кадра P0, слово директивы единицы | `translator` | — | отброшено | CORE §0.2, пункт 12 |
| G22 | 852–865 | M64-M65 | Точный идентификатор в обратных кавычках и написание привязки | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G23 | 867–884 | M66 | Узел привязки внутри кадра P0 по тексту имени | `translator` | — | отброшено | CORE §0.2, пункт 12 |
| G24 | 892–1110 | M67-M73 | Свёртка константного выражения счёта и размера при трансляции | `types` | — | отброшено | CORE 0.2 #13; TYPE_DECLARATION_FORMS |
| G25 | 1117–1364 | M74-M78 | Чтение записанных форм типа: размеры оси, счётный указатель, глубина адреса | `types` | — | отброшено | CORE 0.2 #13; CORE 0.4 types |
| G26 | 1368–1384 | M79-M82 | Имя головы объявления и слово типа кадра в дереве P0 | `translator` | — | отброшено | CORE §0.2, пункт 12 |
| G27 | 1389–1424 | M83-M85 | Префиксный контракт типа объявления и проверка слова типа | `types` | — | отброшено | CORE 0.2 #13; CORE 0.4 types |
| G28 | 1426–1496 | M86-M98 | Доступ к частям объявления и сигнатуры в дереве P0: глубина, массив, ссылка, поля, результат | `translator` | — | отброшено | CORE §0.2, пункт 12 |
| G29 | 1498–1560 | M99-M101 | Метки адреса, тип указателя по слову и глубине | `types` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G30 | 1562–1589 | M102-M104 | Применение, слот места применения, слово описателя в старой модели | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G31 | 1591–1658 | M105-M109 | Уровни и цепочки контракта типа, перенос объявления, лист контракта | `types` | — | отброшено | CORE 0.2 #13; CORE 0.4 types |
| G32 | 1660–1853 | M110-M118,M120-M122 | Выбор ветви os: единицы, директивы, курсор, части источника, наличие os в программе | `translator` | — | в очереди | L2 §20 |
| G32 | 1788–1801 | M119 | Выбор ветви os: единицы, директивы, курсор, части источника, наличие os в программе | `tool` (инструменты) | — | отброшено | Opus Q4; CORE 0.3 |
| G33 | 1858–1873 | M123-M124 | Модель Structure значения по таблице имён и код графа | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G34 | 1875–1893 | M125-M126 | Имя примитива по коду и заголовок приёмника table | `types` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G35 | 1895–1995 | M127-M131 | Фактические значения: равенство, протяжённость, ссылка, записанность, поля | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G36 | 1997–2015 | M132-M133 | Имена столбцов таблицы преобразований | `types` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G37 | 2017–2049 | M134-M136 | Префиксный знак, кадр и остаток префиксного выражения | `expression` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G38 | 2051–2097 | M137-M140 | Нулевой литерал и ссылка nil: native_zero, поля, атом, литерал | `expression` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G39 | 2099–2145 | M141-M144 | Ключ d105, вид поля литерала, вычисляемое объявление, хвост ссылки | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G40 | 2147–2177 | M145 | Форма приёма сообщения receive: имя и модель | `thread` | — | отброшено | CORE 0.2 #13; CORE 0.4 thread |
| G41 | 2179–2266 | M146-M160 | Числовые коды собственных типов: ссылка сообщения, ячейка указателя, oc_*, динамический тип, тип C | `types` | — | отброшено | CORE §0.2, пункт 1 |
| G42 | 2268–2352 | M161-M164 | Порядок имён, исходный текст, группа индекса, вхождение в дереве P0 | `translator` | — | отброшено | CORE §0.2, пункт 12 |
| G43 | 2354–2382 | M165-M167 | Чтение положительного десятичного числа и значения литерала | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G44 | 2384–2417 | M168 | Сообщение о нереализованной числовой операции | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G45 | 2419–2427 | M169-M170 | Предикаты собственного типа: массив и указатель по числовому коду | `types` | — | отброшено | CORE §0.2, пункт 1 |
| G46 | 2429–2443 | M171 | Снятие обратных слэшей и уровней разыменования из текста имени | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G47 | 2445–2451 | M172 | Тип хранения по числовому коду собственного типа | `types` | — | отброшено | CORE §0.2, пункт 1 |
| G48 | 2453–2460 | M173 | Печать пути места графа | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G49 | 2462–2494 | M174-M178 | Распознавание слов операторов: арифметика, сравнение, логика, скобки, слэш | `expression` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G50 | 2496–2500 | M179 | Распознавание оператора двери c. в операторе | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G51 | 2502–2518 | M180-M182 | Бинарный оператор, атомы ИЛИ и И | `expression` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G52 | 2520–2550 | M183-M185 | Сдвиг по полям и промежутки ИЛИ и И в дереве P0 | `translator` | — | отброшено | CORE §0.2, пункт 12 |
| G53 | 2552–2575 | M186-M187 | Сравнение полезной нагрузки и аргумент implements в дереве P0 | `translator` | — | отброшено | CORE §0.2, пункт 12 |
| G54 | 2577–2583 | M188 | Символьный литерал | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G55 | 2585–2601 | M189 | Имена неявных групп по числовому коду | `translator` | — | отброшено | CORE §0.2, пункт 1 |
| G56 | 2603–2706 | M190-M196 | Блок области, имя, параметры и тело catch, поиск catch в блоке в дереве P0 | `translator` | — | отброшено | CORE §0.2, пункт 12 |
| G57 | 2708–2723 | M197 | Нулевой литерал значения | `expression` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G58 | 2725–2849 | M198-M205 | Разбор пути по сегментам: длина атомов, правая часть, сегмент, вхождение, корень пути | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G59 | 2851–2858 | M206 | Привязка корня пути L2Path | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G60 | 2860–2872 | M207 | Вид числа по коду типа | `types` | — | отброшено | CORE §0.2, пункт 1 |
| G61 | 2874–3015 | M208-M219 | Шаги и поля пути L2Path прежней модели: шаг, сброс, грамматика, корень, отказ, лист | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G62 | 3017–3035 | M220-M221 | Тип ячейки по виду и наличие значения у поля пути | `types` | — | отброшено | CORE §0.2, пункт 1 |
| G63 | 3037–3054 | M222 | Десятичный литерал | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G64 | 3056–3120 | M223-M224 | Текст end и сравнение узлов типа в дереве P0 | `translator` | — | отброшено | CORE §0.2, пункт 12 |
| G65 | 3123–3197 | M225-M229 | Части функции fn: индекс результата, источники части, переменных и тела | `translator` | — | отброшено | CORE §0.2, пункт 8 |
| G66 | 3199–3217 | M230-M231 | Признак числа по коду типа и тип по виду пути | `types` | — | отброшено | CORE §0.2, пункт 1 |
| G67 | 3219–3223 | M232 | Имя прямого вызова Structure по операнду | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G68 | 3225–3253 | M233-M236 | Текстовый буфер Tx: открытие, длина, очистка, локальный | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G69 | 3255–3297 | M237-M239 | Переосновка спанов головы и склейка после закрытия в дереве P0 | `translator` | — | отброшено | CORE §0.2, пункт 12 |
| G70 | 3299–3321 | M240 | Именованный селектор в тексте пути | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G71 | 3323–3341 | M241 | Шаг места массива L2ArrayPlace прежней модели | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G72 | 3343–3357 | M242 | Промежуток операнда адреса | `expression` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G73 | 3359–3361 | M243 | Слова типов C: unsigned, signed, long, short | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G74 | 3363–3367 | M244 | Сравнение текста P0 с байтами | `translator` | — | отброшено | CORE §0.2, пункт 12 |
| G75 | 3369–3379 | M245 | Следующая ёмкость таблицы при росте | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G76 | 3381–3398 | M246-M247 | Якоря и получатель скрытого входа вызова | `binding` | — | отброшено | CORE 0.2 #13; CORE §3.3 |
| G77 | 3400–3410 | M248 | Имя файла по пути | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G78 | 3412–3420 | M249 | Имя вспомогательной функции хранения по классу | `records` | — | отброшено | CORE 0.2 #13; CORE 0.4 records |
| G79 | 3422–3428 | M250 | Имя единицы rw прежней модели | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G80 | 3430–3544 | M251-M256 | Числовые литералы и унификация числовых типов | `types` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G81 | 3546–3602 | M257-M261 | Промежутки значений: узел, ссылка, первичные значения, срез, выражение | `expression` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G82 | 3604–3667 | M262-M264 | План использований мест и проверка протяжённости каталога D105 | `binding` | — | отброшено | CORE 0.2 #13; CORE §4.2; CORE 0.2 #5 |
| G83 | 3669–3748 | M265-M270 | Приоритеты бинарных операторов, взятие индекса, остаток адреса | `expression` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G84 | 3750–3754 | M271 | Допустимость числового типа по коду | `types` | — | отброшено | CORE §0.2, пункт 1 |
| G85 | 3756–3778 | M272-M273 | Имена вспомогательных функций создания и значения по типу | `records` | — | отброшено | CORE 0.2 #13; CORE 0.4 records |
| G86 | 3780–3804 | M274-M275 | Кадр приёмника и тело вызова в дереве P0 | `translator` | — | отброшено | CORE §0.2, пункт 12 |
| G87 | 3806–3810 | M276 | Тип владельца по коду возврата | `types` | — | отброшено | CORE §0.2, пункт 1 |
| G88 | 3812–3860 | M277-M280 | Принятие удерживаемого вызываемого и частичное применение: привязка и признак | `binding` | — | отброшено | CORE 0.2 #13; CORE §4.2; semantics 14.3.3; semantics 15.1.3, partial |
| G89 | 3862–3883 | M281-M282 | Имена вспомогательных функций обработчика кадров и хранения | `records` | — | отброшено | CORE 0.2 #13; CORE 0.4 records |
| G90 | 3885–3930 | M283-M285 | Хвост адреса, пропуск промежутка, слово квалификатора в дереве P0 | `translator` | — | отброшено | CORE §0.2, пункт 12 |
| G91 | 3932–3966 | M286-M289 | Хост слияния, вид и индекс схемы, слияние схемы | `interpreter` | — | отброшено | CORE 0.2 #13; CORE §6 |
| G92 | 3968–3980 | M290 | Вид поля пространства имён по коду собственного типа | `types` | — | отброшено | CORE §0.2, пункт 1 |
| G93 | 3982–4036 | M291-M293 | Анализ: могут ли поля тела жить в бинарном целом | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G94 | 4038–4042 | M294 | Типизированный null в теле слияния | `interpreter` | — | отброшено | CORE 0.2 #13; CORE §6 |
| G95 | 4044–4053 | M295 | Вывод охранника цели os в выходной текст | `translator` | — | в очереди | L2 §20 |
| G96 | 4055–4067 | M296 | Допустимость построенного имени C: не начинается с l2_ или lmx_ | `names` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G97 | 4073–4087 | M297-M300 | Свободный собственный и динамический тип по коду 45 и 46 | `types` | — | отброшено | CORE §0.2, пункт 1 |
| G98 | 4089–4111 | M301-M302 | Цель трансляции os: win или default, переменная окружения | `translator` | — | в очереди | L2 §20 |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B08-Q4.** M67-M73 (type_atom, type_level_of, type_apply, type_operand, type_binary, type_constant_body, type_constant) вычисляют при трансляции константное выражение счёта или размера (числа, операции, приоритеты) и отказывают в TYPE для выражения, читающего состояние исполнения. Неясно, остаётся ли в новой линии такая свёртка и в каком компоненте (expression как общий группировщик, types или interpreter). Решит CORE §6 о счёте и размере в объявлении типа или указание автора.
- **B08-Q5.** Чтение записанных форм типа из дерева P0 (type_sizes, counted_pointer_read, counted_pointer_status, counted_reason, address_depth, decl_prefix_contract, decl_type_is, decl_type_word, contract_levels, contract_bare_chain, declaration_carry, chain_levels, contract_leaf; M74-M78, M83-M85, M105-M109): размеры оси, счётный указатель, префиксный контракт. Неясно, кто в новой линии читает записанную форму типа: parser, строитель graph (проверяет только грамматику) или types (нормализация TYPE); прежний L2TypeContract выглядит второй моделью программы (#13). Решит CORE §0.4 о границе graph и types для записанных форм типа.
- **B08-Q6.** Выбор ветви os: (os_item_ok, os_fn_name, os_branch_method, os_branch_for, os_root_branches, unit_directive, os_selected_branch, курсор единицы, part_source_body, program_has_os, emit_os_target_guard, os_target, os_target_own; M110-M122, M295, M301-M302): единицы, директивы include, define, predef, цель win или default из L2_OS_TARGET. В черновике ветви os живут в platform.lm2. Неясно, какой компонент выбирает ветвь для цели перевода (parser, translator или Platform) и существуют ли части программы. Решит контракт цели перевода в CORE §8 или §9.
- **B08-Q7.** lm_compiler_receive_msg_shape (M145) распознаёт форму приёма сообщения receive (имя и модель) в операторе P0. Неясно, это механизм Thread/Message (CORE §7, sys-приёмник) или проверка translator над графом. Решит чтение CORE §7 о sys\receive и списка приёмников translator.
- **B08-Q8.** anchor_add и call_receiver (M246-M247) ведут якоря и получателя скрытых входов вызова. Неясно, это отдельный параметр данных (CORE 0.2 #8), копирование кадров (#7) или механизм binding для вызываемых с захватом; смысл якорей в модуле не назван. Решит чтение определения якорей в l2_frontend_core.lm2 и указание, нужны ли скрытые входы вообще.
- **B08-Q9.** tramp_store, mcap_new_helper, mcap_value_helper, frames_handle, own_store_helper (M249, M272-M273, M281-M282) выбирают имена C-функций прежнего рантайма (lmx_size_store_known, lmx_char_new_owned, l2_rw и др.) по классу типа. Неясно, какие вызовы выводит новый translator для записи и создания значений и существуют ли такие вспомогательные функции; возможно это таблица операций вторым слоем (CORE 0.2 #2). Решит перечень прямых C-входов translator в CORE §0.4 и описание interpreter.
- **B08-Q10.** use_place_below, catalog_extent_valid, reference_extent_valid (M262-M264) работают с планом использований мест и каталогом D105 (строки, протяжённость ссылок). Неясно, это носитель плана использований (code_uses, BANNED) и постоянные карты (CORE 0.2 #5) или нужная проверка binding (satisfies, required, dynamic). Решит сверка с audit в kernel-implementation.en.md и описание каталога D105.
- **B08-Q11.** held_result_receive, held_result_span, pap_bind, pap_is_bind (M277-M280) принимают удерживаемый вызываемый результат и частичное применение. Неясно, есть ли они в новой семантике и какой компонент их проверяет (binding или translator); либо это функциональные объекты (CORE 0.2 #8). Решит ссылка на правило частичного применения и удерживаемых вызываемых в L2-спецификации.
- **B08-Q12.** merge_host, schema_kind, schema_index, schema_merge, merge_body_typed_null (M286-M289, M294) относятся к слиянию: хост слияния, схема, типизированный null в теле слияния. Неясно, содержат ли они слияние из одного источника и автоматический внешний контейнер результата (CORE 0.2 #10) или общее слияние языка и в каком компоненте оно проверяется (interpreter, binding, translator). Решит чтение правил слияния в LMX_semantics и CORE §6.

#### `src/l2src/l2_frontend_intern.lm2`

Групп: 11; элементов: 27; перенесено 0, частично 0, в очереди 4, отброшено 7, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 3–9 | M1-M7 | Подключение прежних заголовков фронтенда (адресные псевдонимы ячеек компилятора) | `translator` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 10 | M8 | Подключение C-заголовков stddef, string, stdlib | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G3 | 13–485 | M9-M15 | Интернер сигнатур методов по индексу модели метода (арность, динамические входы, результат) | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G4 | 488–503 | M16 | Освобождение таблицы predef-строк | `translator` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G5 | 506–531 | M17-M18 | Освобождение таблиц define и include, собранных из дерева P0 | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G6 | 534–575 | M19 | Добавление строки в таблицу predef | `translator` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G7 | 578–657 | M20-M21 | Добавление элементов в таблицы define и include | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G8 | 660–670 | M22 | Разбор головы predef: и занесение в таблицу | `translator` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G9 | 673–683 | M23 | Разбор головы profile: (выбор профиля runtime) | — | — | отброшено | Opus Q1; CORE §7 |
| G10 | 686–744 | M24-M26 | Разбор define и include, запись define в выходной C-текст | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G11 | 747–803 | M27 | Доказательство интернера сигнатур: повторная и обменная проверка | `translator` | — | отброшено | CORE §0.2, пункт 13 |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B01-Q1.** Голова profile: с единственным словом runtime выбирает профиль, который потом читает вывод опроса границы хода (emit_poll). Нужно решить, остаётся ли профиль у нового translator (и в какой компоненте) или это только свойство старого фронтенда; решит указание автора или строка CORE/PLAN о профилях сборки.

#### `src/l2src/l2_frontend_lower.lm2`

Групп: 89; элементов: 635; перенесено 0, частично 0, в очереди 73, отброшено 16, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 3–14 | M1-M12 | Подключение прежних заголовков фронтенда (адресные псевдонимы ячеек компилятора) | `translator` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 15 | M13 | Подключение C-заголовков stddef, string, stdlib, stdio | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G3 | 18–152 | M14-M38 | Доступ к полям C-структур прежней модели программы (L2Path, L2Address, узлы P0) | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G4 | 155–168 | M39-M40 | Однократное сообщение об отказе проверки или преобразования | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G5 | 171–377 | M41 | Рост таблицы собственных мест (own) прежней модели | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G6 | 380–395 | M42 | Проверка, что литерал представим в заданном виде числа | `types` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G7 | 398–564 | M43-M47 | Регистрация собственных мест и выходов приёмников в таблице own | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G8 | 567–581 | M48 | Поиск имени-головы массива в таблице имён модуля | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G9 | 584–602 | M49-M50 | Допуск имени как привязки, отказ для зарезервированных слов | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G10 | 605–643 | M51-M53 | Слово-голова оператора и привязка места применения | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G11 | 646–706 | M54-M57 | Выбор метода-кандидата для указателя и приёмника | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G12 | 709–746 | M58-M60 | Тип локального объявления: массив, указатель, const | `types` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G13 | 749–795 | M61 | Распознавание присваивания в операторе | `expression` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G14 | 798–847 | M62-M63 | Является ли имя моделью; связано ли оно до данного оператора | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G15 | 850–1083 | M64-M69 | Привязка фактических значений к формальным вызываемого, проверка умолчаний | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G16 | 1086–1295 | M70-M78 | Загрузка и поиск в таблице преобразований примитивов и строк | `types` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G17 | 1298–1417 | M79-M84 | Преобразование значения при записи, запись по пути, тип составного native | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G18 | 1420–1587 | M85-M94 | Вывод кода преобразования значения: общего, поля, возврата, инициализации | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G19 | 1590–1650 | M95 | Совместимость типов в объявлении с двоеточием | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G20 | 1653–1863 | M96-M101 | Происхождение и значение ссылки: вызов, копия, путь, источник | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G21 | 1866–1935 | M102-M105 | Распознавание форм пустого вызова, пустого объявления и инертного вызова Structure | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G22 | 1938–2163 | M106-M111 | Чтение головы до точки, локальное пространство имён вызова, хвост ссылки | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G23 | 2166–2847 | M112-M129 | Чтение, запись и адрес собственных ячеек и рабочего хранилища, защита записи | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G24 | 2850–3762 | M130-M145 | Предпроход по телу: поиск имён и регистрация собственных мест в таблице own | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G25 | 3765–4111 | M146-M155 | Разыменование, сырой индекс и его место, вывод чтения и записи | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G26 | 4114–4155 | M156-M158 | Чтение полей таблицы own: число элементов, имя и тип объявления | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G27 | 4158–4669 | M159-M169 | Косвенный доступ: диапазон, адрес, значение, запись, тип указателя | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G28 | 4672–4773 | M170-M172 | Вывод живого литерала и пути графа | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G29 | 4776–4933 | M173-M180 | Форма for в стиле C, тип слота, признак вызова, временные, условие | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G30 | 4936–4947 | M181 | Поиск имени в таблице ebr (назначение таблицы не названо) | `binding` | — | отброшено | CORE 0.2 #13; CONTRACTS-B Б4.4 |
| G31 | 4950–5293 | M182-M189 | Тип примитива, implements, выбор модели и корня модели | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G32 | 5296–5395 | M190-M193 | Стек циклов и площадок: рост и вталкивание | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G33 | 5398–5707 | M194-M203 | Выход из цикла, границы catch, обработчик, площадка, тело и пустое тело | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G34 | 5710–5959 | M204-M211 | throw, распространение, значение письма, допуск аргументов | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G35 | 5962–5991 | M212-M213 | Слова и имена ошибок для сообщений | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G36 | 5994–6085 | M214-M218 | Классификация головы: вызов, метод, путь, правая часть пути | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G37 | 6088–6197 | M219-M221 | Вывод значения привязки | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G38 | 6200–6292 | M222-M228 | Вывод сырого пути: члены, шаги, голова, сегмент узла | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G39 | 6295–6353 | M229-M230 | Заметки об использовании пути и корня для плана использований | `binding` | — | отброшено | CORE 0.2 #13; CORE §4.2; CORE 0.2 #5 |
| G40 | 6356–6377 | M231-M232 | Разбор пути целиком: шаги и разрешение | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G41 | 6380–6449 | M233-M239 | Вывод пути: чтение, отказ, приём, разрешённый путь | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G42 | 6454–7228 | M240-M251 | Выбор места и курсора пути, индекс, чтение ячейки и указателя | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G43 | 7231–7586 | M252-M259 | Контекст чтения записи по пути, место и запись по фактическому пути и Structure | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G44 | 7589–7649 | M260-M261 | Типизированный формальный и модель объявления | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G45 | 7652–7890 | M262-M268 | Пустой граф, пустой и путевой фактический, возврат, вызов без значения | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G46 | 7893–8061 | M269-M274 | Выполнение пространства имён, операнды и план вызова Structure, сброс прогона | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G47 | 8064–8124 | M275-M278 | Временные и имена входов и слотов, загрузка ячейки | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G48 | 8127–8392 | M279-M285 | Скрытые аргументы вызова и лексический держатель контекста | `binding` | — | отброшено | CORE 0.2 #13; CORE §3.3 |
| G49 | 8397–9102 | M286-M303 | Вход native-метода: умолчание, чтение, место, запись, адрес, контексты формальных | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G50 | 9105–9263 | M304-M307 | Разрешение головы пути, место индекса и массива | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G51 | 9267–9466 | M308-M312 | Динамический унарный, приём C-указателя и динамического места | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G52 | 9470–9647 | M313-M316 | Типы параметров из C-прототипов и объявлений двери | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G53 | 9657–9940 | M317-M322 | Динамические операнды, значения, промежуток и поля с приёмом | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G54 | 9943–10867 | M323-M347 | Условие, числовой приём, приём промежутка, ячейка массива, адресный контекст, sizeof типа | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G55 | 10870–11168 | M348-M357 | Классификация и вывод фактических аргументов вызова, допуск вхождения | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G56 | 11171–11364 | M358-M366 | Классы формальных с динамическими входами и скрытые ссылки | `binding` | — | отброшено | CORE 0.2 #13; CORE §3.3 |
| G57 | 11367–11721 | M367-M370 | Приём ссылки и подготовка контекста значения | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G58 | 11724–12752 | M371-M388 | Вывод вызова: значение, выбор, допуск формальных, аргументы | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G59 | 12755–12845 | M389-M393 | Выражения вхождения метода и держателя, описание массива | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G60 | 12848–13281 | M394-M402 | Числовые операции: представление, приведение, унарные и целые бинарные | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G61 | 13284–13742 | M403-M415 | Вывод native-промежутка, значений и полей с контекстом | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G62 | 13745–13897 | M416-M418 | Прямой вызов машинного метода: значение, статус, аргументы | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G63 | 13900–13976 | M419-M421 | Динамический вызов: хвост и происхождение | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G64 | 13979–14530 | M422-M438 | Типы выражений, sizeof, length, приведение, первичное значение | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G65 | 14533–14799 | M439-M444 | Слоты использований: пространство, вхождение, ячейки, разрешение | `binding` | — | отброшено | CORE 0.2 #13; CORE §4.2; CORE 0.2 #5 |
| G66 | 14802–14883 | M445-M454 | Допуск значения источником и моделью: вывод проверок | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G67 | 14886–14921 | M455-M456 | Формальная Structure и объявление собственной ссылки | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G68 | 14924–15290 | M457-M461 | Регистрация мест отправки сообщения msend и вывод отправки | `thread` | — | отброшено | CORE 0.2 #13; CORE 0.4 thread |
| G69 | 15293–16120 | M462-M489 | Достижимость вложенных определений, захваты, копирование хоста, типы удерживаемых | `binding` | — | отброшено | CORE 0.2 #13; semantics 17.2; semantics 14.3.3; semantics 15.1.3, partial |
| G70 | 16123–16230 | M490-M492 | Захват и применение преобразования при выводе | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G71 | 16234–16332 | M493-M498 | Допуск принятого значения и входа: свободный и по записи | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G72 | 16335–16660 | M499-M506 | Удерживаемый вызов, захваты в выводе, частичное применение, запись узла T7 | `binding` | — | отброшено | CORE 0.2 #13; semantics 17.2; semantics 14.3.3; semantics 15.1.3, partial |
| G73 | 16663–16680 | M507 | Вывод опроса границы хода Thread | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G74 | 16683–16717 | M508 | Вывод загрузки по пути | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G75 | 16720–17019 | M509-M517 | Вызов C-функции: вывод, последний вызов, объявление вызываемого, значение | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G76 | 17022–17360 | M518-M526 | Вывод невычисляемых операторов, вызовов, привязок, промежутков и адресов | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G77 | 17363–17411 | M527-M529 | Допуск принимающей стороны с контекстом | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G78 | 17414–17692 | M530-M538 | Вывод значения ссылки: null, приём промежутка, объявление ссылки | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G79 | 17695–17878 | M539 | Вывод локального оператора объявления | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G80 | 17881–18212 | M540-M558 | Слияние: квалификаторы, объявление, операнды, квалифицированная копия, возврат слияния | `interpreter` | — | отброшено | CORE 0.2 #13; CORE §6 |
| G81 | 18215–18701 | M559-M573 | Таблицы использований слияния: операнды, дома, контракты, сбор, keep | `interpreter` | — | отброшено | CORE 0.2 #13; CORE §6 |
| G82 | 18704–19192 | M574-M586 | Разделение DATA и CODE Structure, выполнение пространства имён, пустой вызов, выброс | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G83 | 19195–20742 | M587-M588 | Главный вывод операторов тела с позицией | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G84 | 20747–20937 | M589-M596 | Запись в принятое место, ячейку, указатель, отказ, индекс L3 | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G85 | 20945–21107 | M597-M600 | Вид умолчания формального, хозяин активации, именованный литерал-фактический | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G86 | 21112–21183 | M601-M604 | Повторная типизированная запись: приёмники, план, вывод приёма | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G87 | 21190–21487 | M605-M616 | Маршруты преобразования к числовым типам: недоступность, источник, вывод маршрутов | `types` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G88 | 21495–22159 | M617-M630 | Вызов с цельной записью: форма, схема, решение, имена, маршруты, применимость | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G89 | 22162–22295 | M631-M635 | Место индекса указателя, ссылка на собственное значение, адрес, кэш, выбор слияния | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B01-Q2.** lm_compiler_ebr_find ищет имя в таблице ebr (ebr_name, ebr_at, видимость); назначение таблицы в модуле не названо, её читают colon_model и привязка имени. Неясно, это таблица разрешения имён (CORE 0.2 #5) или законный носитель для binding; решит чтение определения l2_ebr_* в l2_frontend_core.lm2 или указание, что ebr означает.
- **B01-Q3.** Семейство использований (path_use_note, root_use_note, use_ns_slots, use_occ_slots, use_cell_slots, use_held, use_resolve, а также mu_* слияния) строит план использований имён тела. Неясно, это носитель code_uses/BANNED или постоянные карты разрешения имён (CORE 0.2 #5), либо нужный механизм binding (видимость, DATA-кадр); решит сверка с audit в kernel-implementation.en.md и со списком carrier.
- **B01-Q4.** Скрытые аргументы вызова (hidden_*, hid_*, cfl_* классы по динамическим входам m_dyn) передают вызываемому имена, прочитанные телом, как невидимые параметры, и копируют запись контекста. Неясно, это отдельный параметр данных и функциональный объект (CORE 0.2 #8), копирование кадров обратно (#7) или расширение приёмников DATA (#11), либо нужный механизм binding (DATA-кадр); решит сверка с html/LMX_semantics.en.md#retained-data-frame.
- **B01-Q5.** msend_register и emit_msend регистрируют каждое место отправки сообщения в таблицах (at, owner, inputs, has_ref) и выводят отправку. Неясно, это регистрация операндов (CORE 0.2 #9) или механизм Thread/Message (§7), и какой компоненте принадлежит отправка; решит чтение CORE §7 о sys-приёмниках отправки и список приёмников translator.
- **B01-Q6.** Семейство mad_*, mcap_*, cap_*, reach_*, pap_*, t7_* работает с вложенными определениями метода: достижимость, захват имён, копирование хоста, удерживаемые вызовы, частичное применение. Неясно, это функциональные объекты и свой механизм вызова (CORE 0.2 #8), либо нужный механизм translator для вызываемых Structure с захватом; решит указание, существует ли в новом языке вложенное определение со снятием имён (html/LMX_semantics.en.md#structural-call).
- **B01-Q7.** Семейство merge_* выводит слияние: операнды, квалифицированную копию, возврат слияния. Неясно, содержит ли оно слияние из одного источника и автоматический внешний контейнер результата (CORE 0.2 #10) или общее слияние языка; решит чтение merge_declaration, return_merge и qualify_result против правил слияния в LMX_semantics.

#### `src/l2src/l2_frontend_resolve.lm2`

Групп: 44; элементов: 161; перенесено 0, частично 0, в очереди 33, отброшено 11, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 3–12 | M1-M10 | Подключение прежних заголовков фронтенда (адресные псевдонимы ячеек компилятора) | `translator` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 13 | M11 | Подключение C-заголовков | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G3 | 16–34 | M12-M13 | Сообщение об отказе без тишины и об исчерпании памяти | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G4 | 37–81 | M14-M15 | Голова отсутствует как известное имя; приёмник значения merge | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G5 | 84–191 | M16 | Тип из потреблённого значения: цепочка типа, число, кандидат | `types` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G6 | 194–329 | M17-M20 | Содержимое объявления, привязка по ссылке, значение единицы выше места | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G7 | 332–376 | M21-M22 | Карта urm: узел единицы к ссылке-привязке, добавление и привязка | `binding` | — | отброшено | CORE §0.2, пункт 5 |
| G8 | 379–468 | M23-M24 | Роль элемента единицы (fn, os, include) и что единица объявляет | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G9 | 471–606 | M25-M26 | Разрешение головы выражения в роль; слово void | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G10 | 609–699 | M27-M29 | Таблица мест применения: поиск, рост и выдача записи применения | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G11 | 702–756 | M30-M32 | Первый операнд применения, тип результата, согласие объявления с вызовом | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G12 | 759–791 | M33-M34 | Кадр привязки и предыдущий ссылочный контракт имени | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G13 | 796–1185 | M35-M36 | Объявление узла: роль, тип, содержимое, известный хвост ссылки | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G14 | 1188–1205 | M37 | Требование метода к собственному месту из таблицы own | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G15 | 1208–1371 | M38-M40 | Тип справа от двоеточия: поле, простой тип, значение | `types` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G16 | 1374–1386 | M41 | Выбор k-го фактического поля списка | `expression` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G17 | 1389–1668 | M42-M46 | Тип значения выражения и native-пути, группы, составной native | `types` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G18 | 1671–1686 | M47 | Чтение таблицы own: является ли собственное место ссылочным слотом | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G19 | 1689–1804 | M48-M49 | Сырая голова и путь сырого индекса места | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G20 | 1809–1873 | M50-M53 | Границы операнда: разделитель, размах выражения, число фактических, одно значение | `expression` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G21 | 1876–2042 | M54-M58 | Косвенный доступ: подготовка, путь операнда, разрешение, размах, слово разыменования | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G22 | 2045–2182 | M59-M65 | Корень пути и голова вызова: вход модели, место пространства имён, метод, формальный | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G23 | 2185–2382 | M66-M68 | Корень пути: разрешение, выбор и закрытие | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G24 | 2385–2700 | M69-M74 | Сегменты пути: собственные части метода, поле источника, сегмент узла | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G25 | 2703–2718 | M75 | Контракт листа пути | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G26 | 2721–2832 | M76-M77 | Заметки о факте разрешённого пути для плана использований (path_fact_note) | `binding` | — | отброшено | CORE 0.2 #13; CORE §4.2; CORE 0.2 #5 |
| G27 | 2835–3071 | M78-M81 | Шаги пути как операнд, контракт объявления и шага | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G28 | 3077–3312 | M82-M87 | Выбор головы: корневая голова, схема из двух голов, слияние, пространство имён, узел | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G29 | 3315–3946 | M88-M99 | Обход пути по шагам: выбранный, связанный, значение, тип, вид, контракт | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G30 | 3949–4014 | M100-M103 | Единица определяет Structure; результат и источник заголовка; признак дескриптора входа | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G31 | 4017–4369 | M104-M112 | Адресные места: цель, диапазон, запись, корень, узел, выражение головы, операнд | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G32 | 4372–4426 | M113-M114 | Текст головы из атомов; значение записи по пути | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G33 | 4429–4515 | M115-M119 | Прогон пути чтения и записи, вхождение операнда, подготовка выражения | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G34 | 4518–4667 | M120-M125 | Подготовка первичного операнда: роль узла, приведение, тип значения | `expression` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G35 | 4670–5023 | M126-M134 | Подготовка и тип спанов значений: поля, тело, дети | `expression` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G36 | 5026–5037 | M135 | Таблица d105: пара метод и номер как признак подвызова | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G37 | 5040–5062 | M136 | Является ли голова внешней (дверь C) | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G38 | 5065–5139 | M137-M140 | Удерживаемые определения fn в месте хранения: подпись, голова вызова, заголовок, тип значения (mad) | `binding` | — | отброшено | CORE 0.2 #13; CORE §4.2 |
| G39 | 5142–5218 | M141-M144 | Рамка merge: квалифицированное применение, фактические конструкции, типизированное объявление | `interpreter` | — | отброшено | CORE 0.2 #13; CORE §6 |
| G40 | 5227–5594 | M145-M157 | Постоянные карты dmap, dord, cmap: объявления, порядок, цепочки контрактов; рост, вставка, поиск | `binding` | — | отброшено | CORE §0.2, пункт 5 |
| G41 | 5598–5612 | M158 | Числовой приёмник первичного операнда | `expression` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G42 | 5626–5642 | M159 | Индексный путь по типизированному указателю без члена (index_l3_path) | `translator` | — | отброшено | CORE 0.2 #13; L2 §18 |
| G43 | 5651–5660 | M160 | Голова называет Structure | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G44 | 5664–5690 | M161 | Целочисленность типа для арифметики указателей | `types` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B09-Q1.** Заметки path_fact_note копят факт разрешённого пути (источник, шаги, ревизия) для плана использований. Неясно, это носитель code_uses или постоянная карта разрешения (CORE 0.2 #5, BANNED code_uses) либо нужное допуску binding знание; решит сверка с audit в kernel-implementation.en.md и CORE §0.4 binding.
- **B09-Q2.** Семейство mad_sig, call_head_held, mad_held_header, mad_held_value_ty работает с определением fn, хранимым в месте как значение. Неясно, существует ли такое хранение в новом языке и чей это механизм (функциональные объекты по CORE 0.2 #8 или translator/binding); решит html/LMX_semantics.en.md#structural-call.
- **B09-Q3.** Семейство merge_frame_in, merge_typed_decl, qual_value_app, construction_actuals читает рамку merge. Неясно, это слияние из одного источника с автоматическим внешним контейнером (CORE 0.2 #10) или общее слияние языка и в каком компоненте оно лежит (interpreter, binding); решит чтение правил merge в LMX_semantics.
- **B09-Q4.** index_l3_path распознаёт индексный путь по типизированному указателю и оставляет остальные прежнему маршруту (комментарий OPEN). Неясно, нужен ли новому translator отдельный маршрут для таких путей (CORE 0.2 #13) или это общий случай индекса; решит указание о маршрутах индекса в CORE §0.4 translator.

#### `src/l2src/l2_frontend_types.lm2`

Групп: 24; элементов: 99; перенесено 0, частично 0, в очереди 10, отброшено 14, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 3–8 | M1-M6 | predef-строки заголовков фронтенда, адресующие ячейки компилятора | `translator` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 9 | M7 | включения C-заголовков | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G3 | 11–57 | M8 | диагностика отказа трансляции с позицией узла и первая ошибка памяти | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G4 | 83–134 | M9 | перепись записей структурной формы как записи и отказ формы, пишущей известное место | `binding` | — | отброшено | CORE 0.2 #13; CORE §4.1 |
| G5 | 136–214 | M10-M13 | смещение слота, хвост ссылки, строка ns и тип значения ml таблиц модели | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G6 | 216–547 | M14-M24 | поиск типов, функций, define и приёмника в predef-заголовках | `translator` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G7 | 549–682 | M25-M29 | слово типа результата и чтение результата, равенство контрактов | `types` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G8 | 684–781 | M30-M31 | тип результата прототипа в predef-заголовках | `translator` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G9 | 785–848 | M32-M41 | признаки записанных узлов и текст источника строк own и ns | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G10 | 852–1212 | M42-M52 | модель типа по слову объявления, указателя и контракта; тип привязки с двоеточием | `types` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G11 | 1214–1236 | M53 | раскладка собственного места по таблицам own и nsf | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G12 | 1238–1277 | M54 | поиск узла по тексту среди фактических вызова | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G13 | 1279–1337 | M55-M57 | тип чужой записи, типа адреса и косвенного типа | `types` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G14 | 1339–1350 | M58 | поиск слота по имени в таблице слотов метода | `translator` | — | отброшено | CORE §0.2, пункт 5 |
| G15 | 1352–1377 | M59 | известно ли имя: c-дверь или функция predef | `translator` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G16 | 1379–1388 | M60 | слово примитивного типа объявления и sizeof | `types` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G17 | 1390–1442 | M61-M62 | узел источника имени и поиск строки ns по имени | `translator` | — | отброшено | CORE §0.2, пункт 5 |
| G18 | 1444–1543 | M63-M69 | модель контракта, метод требования, модель по пути, глубина, тип элемента | `types` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G19 | 1547–1614 | M70-M72 | приведение по контракту: разрешение типа cast | `types` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G20 | 1617–1705 | M73-M75 | конец полей, тип операнда значения и sizeof по типу | `expression` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G21 | 1707–1830 | M76-M78 | кэш снимков текстов, разбор текста в дерево P0 и документ снимка | `translator` | — | отброшено | CORE §0.2, пункт 12 |
| G22 | 1842–2218 | M79-M87 | индекс объявлений predef: хэш, поиск, добавление, обход, готовность | `translator` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G23 | 2223–2228 | M88 | уничтожение документа P0 с увеличением поколения кэшей | `translator` | — | отброшено | CORE §0.2, пункт 12 |
| G24 | 2238–2579 | M89-M99 | индекс префиксов predef-документа: вставка, комната, цепочки, результат | `translator` | — | отброшено | ворота: `predef:` (план, раздел 3) |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B06-Q3.** lm_compiler_colon_write has two parts: an environment-driven census file (L2_COLON_WRITES, a tool aid of plan step M7) and the refusal of a structural form that writes a known place (message names :=). The refusal is a language rule that belongs to binding or expression, the census is instrumentation with no CORE component. Is the refusal carried (which component) and the census dropped? Settled by the grammar rule of 'forms declare or call' and a ruling on census tooling.

#### `src/l2src/l2_frontend_useplan.lm2`

Групп: 23; элементов: 176; перенесено 0, частично 0, в очереди 9, отброшено 14, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 3–13 | M1-M11 | predef-строки заголовков прежнего фронтенда | `translator` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 14 | M12 | включение C-заголовков | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G3 | 17–30 | M13 | смещение ребра в матрице таблиц использования | `binding` | — | отброшено | CORE 0.2 #13; CORE 0.2 #5; CORE §4.2 |
| G4 | 33–54 | M14 | дескриптор ссылки | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G5 | 57–91 | M15-M17 | ключи плана использований: поле, пространство имён | `binding` | — | отброшено | CORE 0.2 #13; CORE 0.2 #5; CORE §4.2 |
| G6 | 94–420 | M18-M23 | источник ссылки: ядро, связанный путь и корень, запись, проекция пути | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G7 | 423–674 | M24-M35 | собственные ячейки: значение из выражения, типизированный null, статус, охраны записи | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G8 | 677–824 | M36-M39 | вывод: резерв отступа, живое место кода, значение поля графа, сдвиг отступа | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G9 | 827–1224 | M40-M52 | implements дескриптора и план использований: выбор, привязка, проекция, допуск | `binding` | — | отброшено | CORE 0.2 #13; CORE 0.2 #5; CORE §4.2 |
| G10 | 1227–1410 | M53-M58 | экземпляр типа и модели при выводе: дочерняя модель, значение типа | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G11 | 1413–1503 | M59-M61 | площадка блока, вывод доставки письма, неявный throw | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G12 | 1506–1577 | M62-M63 | поиск факта запроса и приёмник использования | `binding` | — | отброшено | CORE 0.2 #13; CORE 0.2 #5; CORE §4.2 |
| G13 | 1580–1687 | M64-M69 | C-имена собственных ячеек, имя адреса, добавление выражений вхождения | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G14 | 1690–1798 | M70-M75 | заметки использований: узел, дочерняя единица, модель, ячейка, типы при записи | `binding` | — | отброшено | CORE 0.2 #13; CORE 0.2 #5; CORE §4.2 |
| G15 | 1801–2348 | M76-M90 | таблицы плана допуска d105: рост, ячейки, разрешение поля, каталог требований | `binding` | — | отброшено | CORE 0.2 #13; CORE 0.2 #5; CORE §4.2 |
| G16 | 2351–2475 | M91-M94 | вывод в C ячеек каталога, ссылок, областей и покрытия | `binding` | — | отброшено | CORE 0.2 #13; CORE 0.2 #5; CORE §4.2 |
| G17 | 2478–2719 | M95-M107 | режим приёма, таблицы d105, рёбра, пары, заметки, подготовка пары | `binding` | — | отброшено | CORE 0.2 #13; CORE 0.2 #5; CORE §4.2 |
| G18 | 2722–3477 | M108-M131 | план использований и областей приёма: уровни, путь, построение, ячейки | `binding` | — | отброшено | CORE 0.2 #13; CORE 0.2 #5; CORE §4.2 |
| G19 | 3480–4054 | M132-M148 | поток приёма d105: вместимость, возможность, отказ, захват источников, закрытие | `binding` | — | отброшено | CORE 0.2 #13; CORE 0.2 #5; CORE §4.2 |
| G20 | 4057–4584 | M149-M166 | таблицы мест d105a/d105x, замыкания, якоря, вычисление и резерв тождеств | `binding` | — | отброшено | CORE 0.2 #13; CORE 0.2 #5; CORE §4.2 |
| G21 | 4587–4813 | M167-M172 | вывод записей допуска источника, затравки и слотов, таблиц d105 в C | `binding` | — | отброшено | CORE 0.2 #13; CORE 0.2 #5; CORE §4.2 |
| G22 | 4816–4928 | M173-M175 | достижимость вложенных методов и слияние аргументов вызываемого | `interpreter` | — | отброшено | CORE 0.2 #13; semantics 17.2; CORE §6 |
| G23 | 4931–4938 | M176 | значение собственной ячейки модели при выводе | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B10-Q2.** The use-plan family (d105 plan/catalog/tables, ruse_*, use_plan_*, use_note_*, identity lists, anchors, receiving flow, descriptor_implements) builds per-edge and per-consumer admission and name-use tables on the old frontend cells (l2_*). CORE 0.2 #5 (persistent concrete maps of field admission and name resolution) and #13 (own description of the program in the translator) may ban it; binding (CORE 0.4) may need its facts. Is it dropped, or rebuilt in binding on the graph? Settled by the stage-4 design of satisfies and the one actual sequence.
- **B10-Q3.** M91-M94 and M167-M172 print the d105 admission tables (catalog cells, reference cells, scope cells, source-requirement records, seed records, slot records) into the generated C. Are these generated tables a persistent map of field admission (CORE 0.2 #5), or may the translator still print per-call admission data? Settled by whether the new translator emits admission data at all or the interpreter and binding read the graph.
- **B10-Q4.** lm_compiler_mad_reach/mad_reached (reachability of nested method definitions) and lm_compiler_merge_args_callee (merge operand of the callee) depend on method definitions and merge forms. The new line has no function or procedure definitions (CORE 0.2 #8) and CORE 0.2 #10 bans one-source merge. Does anything of them survive in translator/interpreter? Settled by the merge design in the plan and by the fate of nested method reach.

#### `src/l2src/l2_frontend_values.lm2`

Групп: 57; элементов: 220; перенесено 0, частично 0, в очереди 22, отброшено 35, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 3–5 | M1-M3 | Подключение прежних заголовков фронтенда (адресные псевдонимы ячеек) | `translator` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 6 | M4 | Подключение C-заголовков | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G3 | 8–44 | M5-M8 | Чтение и запись полей таблицы методов модели (fn, ft) | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G4 | 46–52 | M9 | Вывод пустого возврата метода | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G5 | 54–108 | M10-M12 | Поиск метода в таблице модели по узлу, корню и имени | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G6 | 110–143 | M13 | Голова с номером вхождения в написанном имени | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G7 | 145–196 | M14 | Импорт predef: заголовка по пути | `translator` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G8 | 198–272 | M15-M18 | Таблица foreign: числовые коды внешних типов, урезание, освобождение, интернирование | `types` | — | отброшено | CORE §0.2, пункт 1 |
| G9 | 275–696 | M19-M33 | Проекция профилей скаляров в C: написание, псевдонимы, контракт, захват, сравнение столбцов | `types` | — | отброшено | CORE 0.2 #13; CORE 0.4 types; CORE 0.4 cdoor |
| G10 | 698–800 | M34-M35 | Интернирование частей foreign-типа и признак по значению: числовые коды | `types` | — | отброшено | CORE §0.2, пункт 1 |
| G11 | 802–901 | M36-M40 | Вывод foreign-типов в L1: пустой native, имя, временная, возврат | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G12 | 903–931 | M41-M42 | Кэш слова lmx и запись контракта типа L2TypeContract | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G13 | 949–1235 | M43-M48 | Чтение написанного типа: база, цепочка префиксов, форма вызова, голова, отказ | `types` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G14 | 1239–1286 | M49-M51 | Узел привязки, закрытая привязка и её вывод | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G15 | 1290–1417 | M52-M57 | Глубина указателя, ссылка на void, контракт типа, подача, голая цепочка | `types` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G16 | 1420–1430 | M58 | Поиск формального в таблице модели | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G17 | 1432–1511 | M59-M65 | Числовой код типа lmx (graph_ft, graph_own, graph_dt) и типы результата по коду | `types` | — | отброшено | CORE §0.2, пункт 1 |
| G18 | 1513–1583 | M66-M68 | Фактические значения применения: освобождение, позиционные, привязка целиком | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G19 | 1585–1681 | M69-M74 | Тип значения с префиксом, указатель со смещением, совместимость, факт ссылки | `types` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G20 | 1683–1701 | M75 | Синтетическое имя метода приёма письма (letter_synth_name) | `thread` | — | отброшено | CORE 0.2 #13; CORE 0.4 thread |
| G21 | 1703–1762 | M76-M78 | Чтение таблицы own по параметру и место для строк кадра источника | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G22 | 1764–1813 | M79-M82 | Сырые C-члены типа, глубина указателя, формальный по числовому коду foreign | `types` | — | отброшено | CORE §0.2, пункт 1 |
| G23 | 1815–1943 | M83-M85 | Разбор написанного типа на части и текст объявления указателя и значения | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G24 | 1945–1977 | M86-M89 | Вывод отказа посева ns, держателя и места графа, булева присваивания | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G25 | 1979–2066 | M90-M97 | Кадр метода и таблицы throws: объявленные, имя, позиция, неявный статус | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G26 | 2068–2123 | M98-M101 | Вывод инварианта, C-строки и ухода по пути | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G27 | 2125–2271 | M102-M108 | Запись пути L2Path: сегменты, ёмкость, освобождение, инициализация, отказ | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G28 | 2273–2388 | M109-M112 | Хранение фактов пути и поиск факта использования (path_fact_store, use_fact) | `binding` | — | отброшено | CORE 0.2 #13; CORE 0.2 #5; CORE §4.2 |
| G29 | 2390–2469 | M113-M116 | Копия пути и его виды: подготовленный, запись, копия записи | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G30 | 2471–2637 | M117-M123 | Шаги пути из текста: все шаги, именованный хвост, селектор, типизированный префикс, лист | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G31 | 2639–2705 | M124-M127 | Объявление формального и имя анонимного callable в таблице модели; собранная строка | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G32 | 2707–2712 | M128 | Числовой код типа LmxArray через таблицу foreign | `types` | — | отброшено | CORE §0.2, пункт 1 |
| G33 | 2714–2754 | M129-M131 | Освобождение описаний адреса, головы и места массива | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G34 | 2758–2789 | M132-M133 | Имя типа значения входа и его вывод | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G35 | 2791–2858 | M134-M138 | Статус вызова, вывод результата вызова, возврат подписи, локальное объявление формального | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G36 | 2860–2908 | M139-M142 | Класс батута, строка типа скаляра, ft значения foreign по числовым кодам | `types` | — | отброшено | CORE §0.2, пункт 1 |
| G37 | 2910–3100 | M143-M153 | Клоны и освобождение списков, первичных тел и спанов; ёмкости таблиц rw и d105 | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G38 | 3102–3105 | M154 | Вывод принимающих ячеек в арену программы | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G39 | 3107–3190 | M155-M160 | План использований: рост, звенья, рёбра и уровни области (use_plan) | `binding` | — | отброшено | CORE 0.2 #13; CORE 0.2 #5; CORE §4.2 |
| G40 | 3192–3197 | M161 | Вывод копии контекста результата | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G41 | 3199–3209 | M162 | Счёт непрозрачных foreign-типов по числовой таблице | `types` | — | отброшено | CORE §0.2, пункт 1 |
| G42 | 3211–3252 | M163 | Вывод отправки сообщения по зарегистрированному месту (emit_send) | `thread` | — | отброшено | CORE 0.2 #13; CORE 0.4 thread |
| G43 | 3254–3284 | M164-M166 | Вывод имени источника и части метода через код из таблицы единицы | `names` | — | отброшено | CORE §0.2, пункт 1 |
| G44 | 3289–3294 | M167 | Признак частей fn и sub у метода в таблице модели | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G45 | 3296–3414 | M168-M177 | Метод-хозяин mad: возврат, трейлер, получатель, хранилище, арность, захват, подпись t7 | `binding` | — | отброшено | CORE 0.2 #13; semantics 17.2; CORE §4.2 |
| G46 | 3416–3507 | M178 | Вывод публичной подписи метода | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G47 | 3511–3544 | M179-M182 | Merge: типизированное собственное место, профиль merge, имя синтетического тела | `interpreter` | — | отброшено | CORE 0.2 #13; CORE §6 |
| G48 | 3546–3575 | M183 | Тип ячейки результата по классу батута и числовому коду foreign | `types` | — | отброшено | CORE §0.2, пункт 1 |
| G49 | 3577–3606 | M184-M185 | Чтение снимка файла в память | `tool` (инструменты) | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G50 | 3615–3721 | M186-M190 | Постоянный индекс имён методов vmix: хэш, вставка, синхронизация, обход | `binding` | — | отброшено | CORE §0.2, пункт 5 |
| G51 | 3726–3731 | M191 | Освобождение документа P0 и счётчик поколений значений | `translator` | — | отброшено | CORE §0.2, пункт 6 |
| G52 | 3738–3875 | M192-M196 | Постоянный индекс фактов пути pfi: хэш, вставка, синхронизация, обход цепочки | `binding` | — | отброшено | CORE §0.2, пункт 5 |
| G53 | 3881–3892 | M197 | Слот части метода в таблице модели | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G54 | 3901–4063 | M198-M205 | Таблица кодов спеллингов единицы l2_ids и селекторы пути по коду | `names` | — | отброшено | CORE §0.2, пункт 1 |
| G55 | 4067–4163 | M206-M214 | Корни исполнения в выводе: включение, имя, метка, восстановление, значения, держимые | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G56 | 4167–4213 | M215-M218 | Метка и выход стека привязок активации в выводе, восстановление при выходе из цикла | `translator` | — | отброшено | BANNED.txt:23 (LmxActivationBinding) |
| G57 | 4217–4229 | M219-M220 | Корни текущего значения и места в выводе | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B09-Q5.** M19-M33 печатают из таблицы профилей скаляров C написания, псевдонимы, контракт и захват. CORE §0.4 даёт types (профили) и cdoor (печать C-объявлений); какой компонент владеет выдачей по профилю? Решит ответ, печатается ли это из фактов types или приёмниками cdoor.
- **B09-Q6.** letter_synth_name строит синтетическое имя метода приёма письма по модели. Неясно, остаётся ли такой метод в новой почте (thread, CORE §7) или это принадлежность старого фронтенда; решит чтение CORE §7 о sys\send и приёме.
- **B09-Q7.** path_fact_store и use_fact_find хранят и ищут факты пути по тождеству использования (use_identity). Неясно, это носитель плана использований (code_uses, постоянные карты, CORE 0.2 #5) или нужный binding механизм допуска; решит сверка с audit и PORTING для l2_consumer_uses.
- **B09-Q8.** ruse_grow, use_plan_link, use_plan_edge и use_scope_* строят граф уровней использований области. Неясно, это носитель code_uses и постоянных карт (CORE 0.2 #5) или нужная binding видимость и допуск; решит PORTING для l2_frontend_useplan после его описи.
- **B09-Q9.** emit_send выводит отправку по таблицам зарегистрированных мест (число полей, смещения, виды, has_ref). Неясно, это регистрация операндов (CORE 0.2 #9) или механизм Thread/Message (CORE §7) и какой компонент выводит отправку; решит чтение CORE §7 и списка приёмников translator.
- **B09-Q10.** Семейство mad_* (is_return, trailer_return, hdr_arity, cap_emit_walk), receiver_call, store_host и t7_host_sig работает с хранимыми определениями методов и их захватом. Неясно, это функциональные объекты и свой механизм вызова (CORE 0.2 #8) или нужный механизм translator; решит указание, существует ли такое определение в новом языке (LMX_semantics.en.md#structural-call).
- **B09-Q11.** merge_typed_own, emit_merge_profile (lmx_merge_retain_profile) и merge_body_synth_name выводят merge с сохранением профиля. Неясно, это слияние из одного источника и автоматический внешний контейнер (CORE 0.2 #10) или общее слияние языка, и в каком компоненте оно лежит; решит чтение правил merge и PORTING для lmx_merge_owned.

#### `src/l2src/l2_frontend_views.lm2`

Групп: 26; элементов: 92; перенесено 0, частично 0, в очереди 3, отброшено 23, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 3–6 | M1-M4 | predef-строки заголовков компилятора | `translator` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 7 | M5 | включения C-заголовков stddef, stdio, stdlib, string, limits | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G3 | 9–37 | M6 | узел источника выражения головы по документам head-выражений | `expression` | — | отброшено | CORE 0.2 #13; CORE §1; CORE 0.2 #12 |
| G4 | 39–98 | M7-M12 | таблицы описаний методов dn/dt, суффикс возврата, метод определения источника | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G5 | 100–253 | M13-M21 | строки таблицы ns: определяющий узел, тело, кадр, тело цикла, часть, вершина | `binding` | — | отброшено | CORE §0.2, пункт 5 |
| G6 | 255–430 | M22-M35 | поиск в таблицах own, динамических входов и формальных; ключи d105; пустой актуальный | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G7 | 432–522 | M36-M40 | контейнеры источника: материализация, корень, место и поле части, владение | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G8 | 524–548 | M41 | ключ допуска: требование, источник, режим, собственное место, план допуска | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G9 | 550–650 | M42-M50 | таблицы ns, mres, own, nsty: определение, слияние тела, результат, поиск по объявлению | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G10 | 652–664 | M51 | индекс входа метода по символу в таблицах метода | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G11 | 666–673 | M52 | токен раскладки: номер ячейки схемы в числовой таблице | `translator` | — | отброшено | CORE §0.2, пункт 1 |
| G12 | 675–687 | M53 | сегмент формального хоста вложенного определения метода | `binding` | — | отброшено | CORE 0.2 #13; semantics 17.2 |
| G13 | 689–750 | M54 | порт приёмника использования: метод и ключ по факту пути и входу | `binding` | — | отброшено | CORE 0.2 #13; CORE 0.2 #5; CORE §4.2 |
| G14 | 752–817 | M55 | печать фактов пути собственной таблицы фронтенда в файл | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G15 | 819–837 | M56-M57 | текущий путь метода и работа использований собственного пути | `binding` | — | отброшено | CORE 0.2 #13; CORE 0.2 #5; CORE §4.2 |
| G16 | 839–907 | M58-M59 | распознавание вложенного определения fn и sub в теле и поиск по имени | `translator` | — | отброшено | CORE §0.2, пункт 8 |
| G17 | 909–925 | M60-M62 | пустой актуальный формал, признак разделённой процедуры, корень кода метода | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G18 | 927–1019 | M63-M68 | поток вызываемых формальных: has, origin, any_built, count, at, якорь раскладки | `binding` | — | отброшено | CORE 0.2 #13; CORE §4.2 |
| G19 | 1021–1049 | M69-M70 | совместимость сигнатур метода: арность, результат, типы формальных, throws | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G20 | 1051–1113 | M71-M76 | доступ ко входам метода: тип, имя, буква, формал собственной таблицы | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G21 | 1115–1153 | M77-M81 | слияние вызываемых mad: включено, глубина, хост, оператор записи, объявляющий | `interpreter` | — | отброшено | CORE 0.2 #13; CORE §6; semantics 17.2 |
| G22 | 1155–1167 | M82 | строка части контейнера источника | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G23 | 1169–1190 | M83-M84 | арность узла и модель удерживаемого значения слияния вызываемых | `interpreter` | — | отброшено | CORE 0.2 #13; CORE §6; semantics 17.2 |
| G24 | 1192–1232 | M85-M86 | номер ячейки схемы и числовой ключ схемы метода | `translator` | — | отброшено | CORE §0.2, пункт 1 |
| G25 | 1234–1252 | M87-M88 | таблица результатов слияния mres: по месту и по объявлению | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G26 | 1256–1350 | M89-M92 | память ответов head-выражений: ячейка, чтение, рост удвоением, запись | `expression` | — | отброшено | CORE 0.2 #13; CORE §1; CORE 0.2 #12 |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B07-Q1.** lm_compiler_head_source_node (M6) and the memo lm_compiler_hmemo_* (M89-M92) map a node to the source of a head-expression document (c.l2_head_expressions, P0 documents the frontend keeps). CORE 0.2 #12 refuses the P0 tree as a second input of the translator, but a head expression may be a legitimate written form. Does the new line keep head-expression documents (then which component), or is this part of #12 and discarded? Settled by a ruling on head expressions in the translator.
- **B07-Q2.** lm_compiler_use_receiver_port (M54), lm_compiler_path_current and lm_compiler_own_path_uses_work (M56-M57) read the frontend plan of path facts and use receivers (L2PathFact, L2UseReceiver). Is this the second program model of CORE 0.2 #13 or the admission check that binding keeps (satisfies, required, dynamic)? Settled by the ruling on whether any use plan survives (same question as the use-plan families of l2_frontend_core).
- **B07-Q3.** lm_compiler_cfr_has, cfr_origin_of, cfr_any_built, cfl_count, cfl_at, anchor_own_layout (M63-M68) are the flow of callable formals and anchors (cf, cfl, cfr, anc tables). Own analysis of the frontend (CORE 0.2 #13) or a needed binding check of callable admission? Settled by the ruling on which admission facts binding computes from the graph (same as l2_frontend_core Q5).
- **B07-Q4.** mad_* (M53, M77-M81, M83-M84) concern nested method definitions: host, depth, store statement, declaring, node arity, held model of a merged callable. Function objects with their own call mechanism (CORE 0.2 #8), a one-source merge (#10) or a mechanism the translator needs for callable Structures with capture? Settled by the ruling on nested callable definitions and merge of callables (same as l2_frontend_core Q8).

#### `src/l2src/l2_graph_build.lm2`

Групп: 18; элементов: 93; перенесено 0, частично 0, в очереди 17, отброшено 1, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 19–28 | M1-M10 | Подключение заголовков через predef: | `graph` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 29–32 | M11-M14 | Подключение C-заголовков limits и stdio | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G3 | 39–77 | M15-M24 | Чтение полей дерева P0 строителем: значение, следующее, голова, тело, данные | `graph` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G4 | 80–108 | M25-M27 | Активное поле Structure и счёт активных полей | `graph` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G5 | 111–136 | M28 | Десятичный целый литерал атома | `graph` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G6 | 144–209 | M29-M32 | Запись в чистый граф: добавление, элемент, разделение, отделение построенного | `graph` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G7 | 212–295 | M33-M38 | Атом заданного байта, знак литерала, поля литерала и скалярные поля | `graph` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G8 | 299–370 | M39 | Построение вхождения: индекс и имя поля в структуре из одного поля | `graph` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G9 | 376–659 | M40-M45 | Группировка выражения: обновление, выбор, условное и само выражение с приоритетом | `expression` | — | в очереди | CORE 0.4 expression; PORT.md 5 |
| G10 | 663–734 | M46-M52 | Хвосты until и return, цикл с постусловием, терминальный return и тело по return | `interpreter` | — | в очереди | PORT.md 4; PORT.md 5 |
| G11 | 742–865 | M53 | Построение последовательности: голова, ведущий, хвост, описанное | `graph` | — | в очереди | PORT.md 3 |
| G12 | 870–1079 | M54-M61 | Применение, индекс, селектор, путь, присваивание, указатель, место | `graph` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G13 | 1085–1123 | M62-M63 | Канонические байты имени и точный идентификатор в обратных кавычках | `names` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G14 | 1126–1213 | M64-M66 | Первый атом кадра, допуск кадра, ссылка возврата | `graph` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G15 | 1216–1239 | M67-M68 | Тип Массива и построение экземпляра Массива по объявлению | `records` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G16 | 1244–1348 | M69-M72 | Слово nil, построение отсутствия значения и листа объявления | `graph` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G17 | 1350–1907 | M73-M83 | Построение форм типа: литеральные размеры, цепочка, квадрат, вычисляемый тип, типизированная композиция | `graph` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G18 | 1911–2371 | M84-M93 | Построение узла, полей, корня и файла: объявляющий кадр, блок, приём, поле, корень | `graph` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B08-Q13.** build_update, build_choice, build_conditional, build_expression, build_sequence (M40-M45, M53) группируют выражение по приоритету в самом строителе чистого графа. CORE §0.4 говорит, что строитель graph проверяет только грамматику, а группировка выражения и приоритеты принадлежат expression. Неясно, остаётся ли группировка в строителе или переходит в expression. Решит CORE §0.4 о границе graph и expression и указание, строит ли граф уже сгруппированное выражение.
- **B08-Q14.** until_tail, build_post, return_tail, build_return, put_return, last_structure, build_return_body (M46-M52) читают until и return как трейлер Frame и Structure и строят тело по терминальному return. По указанию автора от 6 декабря у return, end и until нет роли трейлера в parser: return остаётся на записанном месте, until ведёт себя как end. Неясно, какие из этих построений остаются и в каком виде. Решит указание, как граф записывает return и until, написанные на своём месте, и что делает цикл с постусловием.

#### `src/l2src/l2_graph_emit.lm2`

Групп: 24; элементов: 103; перенесено 0, частично 0, в очереди 21, отброшено 3, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 2–9 | M1-M8 | Подключение прежних заголовков строками predef: | `translator` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 10–12 | M9-M11 | Подключение C-заголовков | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G3 | 20–106 | M12-M18 | Вывод цитированных байтов, строки имён, объявленных значений и плотных чисел загрузчика | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G4 | 110–574 | M19-M26 | Вывод узла, указателя, типа, родителей и адреса загрузчика (VoidArray заменить записью Array) | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G5 | 580–663 | M27-M28 | Текст выхода и вывод выбранного вызова | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G6 | 669–790 | M29-M31 | Вывод записи и индексов со вторым уровнем координат | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G7 | 793–1152 | M32-M38 | Вывод операндов и числа: прочитанный, принятый, объявляющий, выражение времени выполнения | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G8 | 1155–1197 | M39-M41 | Вывод nil: лист, место, правая часть | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G9 | 1201–1362 | M42-M46 | Вывод дерева выражения: ленивый шаг, цепочка, целое литерал-дерево | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G10 | 1366–1412 | M47-M50 | Запуск actual, операнд запуска и диагностика вызова и записи | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G11 | 1416–1488 | M51-M52 | Литеральная цель вызова и явный вызов | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G12 | 1497–1595 | M53 | Вывод получателя fncall: запуск кода с результатом | `translator` | — | отброшено | BANNED.txt:39 (fncall) |
| G13 | 1599–1680 | M54-M55 | Ожидающая ошибка и вывод finally | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G14 | 1686–1753 | M56-M58 | Вывод места поля, вид модели и проверенного назначения | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G15 | 1760–2139 | M59-M73 | Статический анализ контекста вызываемого при переводе: уровень l2, барьер, захват, путь, индекс, проход | `binding` | — | в очереди | CORE 0.4 binding |
| G16 | 2146–2182 | M74-M76 | Native-методы, присваиваемая правая часть, атомная правая часть | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G17 | 2188–2813 | M77-M81 | Вывод присваивания и его значения, области, объявления и блока | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G18 | 2817–2885 | M82-M85 | Результат кода, цитированное слово, тело метода, сбор методов | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G19 | 2889–3162 | M86-M93 | Установка native, подпись и её входы, скомпилированные методы, литеральные тела, вход и уровни входа | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G20 | 3164–3172 | M94 | Пролог выведенного кода: строки predef: и include | `translator` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G21 | 3174–3373 | M95 | Вывод программы целиком | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G22 | 3377–3432 | M96-M98 | Временный файл перевода по ветвям os, чтение его и дамп графа в текст | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G23 | 3436–3471 | M99 | Тело перевода метода по общему входу запуска | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G24 | 3475–3618 | M100-M103 | Вывод выбранного вызова, голова доказанного fn, вычисляемого и применения Structure | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B09-Q12.** Семейство lm_graph_context_* и path_context решает при переводе, известен ли контекст вызываемого (барьер, захват, шаг, псевдоним, значение). Неясно, это повторное использование хода binding по тому же графу или собственная модель программы translator (CORE 0.2 #13); решит указание, какие факты контекста binding отдаёт translator.

#### `src/l2src/l2_graph_retype.lm2`

Групп: 7; элементов: 28; перенесено 0, частично 0, в очереди 0, отброшено 7, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 30–32 | M1-M3 | Подключение заголовков через predef: | `graph` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 33–35 | M4-M6 | Подключение C-заголовков переходной команды retype | — | — | отброшено | CORE §0.3 (инструмент сборки) |
| G3 | 46–123 | M7-M10 | Имена мест, форм, кодов хранения и причин записей старой записи ссылки | — | — | отброшено | CORE §0.3 (инструмент сборки) |
| G4 | 126–204 | M11-M15 | Чтение атомов и полей структуры P0: слово, n-е поле, вид головы, место потомка | — | — | отброшено | CORE §0.3 (инструмент сборки) |
| G5 | 209–282 | M16-M21 | Построение выходного текста: добавление байтов, начало, отметки @, пробелы, конец атома, отчёт | — | — | отброшено | CORE §0.3 (инструмент сборки) |
| G6 | 287–486 | M22-M25 | Распознавание записи старой формы и обход дерева P0 по местам | — | — | отброшено | CORE §0.3 (инструмент сборки) |
| G7 | 491–648 | M26-M28 | Чтение файла, перевод файла и команда graph_trans retype | — | — | отброшено | CORE §0.3 (инструмент сборки) |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B08-Q15.** Модуль lm_rt_* (M4-M28) переходная команда graph_trans retype: перевод исторической записи ссылки в префиксную по ведомости R152, одноразовая миграция исходников. Новое ядро пишется с нуля сразу в текущей семантике. Неясно, нужна ли команда в новой линии (как tool, CORE §0.3) или она не переносится. Решит указание автора о судьбе переходных команд миграции.

#### `src/l2src/l2_graph_tool.lm2`

Групп: 12; элементов: 85; перенесено 0, частично 0, в очереди 11, отброшено 1, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 2–13 | M1-M12 | Подключение прежних заголовков строками predef: | `tool` (инструменты) | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 14–16 | M13-M15 | Подключение заголовков C строкой include: | `cdoor` | — | в очереди | CORE §0.3 (инструмент сборки) |
| G3 | 21–282 | M16-M20 | Команды построения графа из источников, вызова входа, запуска и выдачи L1 | `tool` (инструменты) | — | в очереди | CORE §0.3 (инструмент сборки) |
| G4 | 289–559 | M21-M33 | Печать дерева P0: узлы, флаги, отступы, дамп, диагностика | `tool` (инструменты) | — | в очереди | CORE §0.3 (инструмент сборки) |
| G5 | 567–992 | M34-M49 | Проверка границ P0: виды, трейлеры, трививи, глубина, ведомость границ | `tool` (инструменты) | — | в очереди | CORE §0.3 (инструмент сборки) |
| G6 | 995–1131 | M50-M55 | Сравнение двух деревьев и ведомостей наблюдения P0 | `tool` (инструменты) | — | в очереди | CORE §0.3 (инструмент сборки) |
| G7 | 1152–1255 | M56-M57 | Слова и разрезы режима parts для проверки кусочного чтения | `tool` (инструменты) | — | в очереди | CORE §0.3 (инструмент сборки) |
| G8 | 1266–1383 | M58-M63 | Отпечаток документа P0: числа, текст, трейлеры, узлы | `tool` (инструменты) | — | в очереди | CORE §0.3 (инструмент сборки) |
| G9 | 1387–1932 | M64-M74 | Проверки parts: глубина, повтор, чтение, файл, команда, сборка | `tool` (инструменты) | — | в очереди | CORE §0.3 (инструмент сборки) |
| G10 | 1937–2084 | M75-M81 | Счёт и список групп P0 по списку отслеживаемых файлов | `tool` (инструменты) | — | в очереди | CORE §0.3 (инструмент сборки) |
| G11 | 2087–2174 | M82-M84 | Свидетель интернирования имён: отчёт, написание, проверка | `tool` (инструменты) | — | в очереди | CORE §0.3 (инструмент сборки) |
| G12 | 2178–2241 | M85 | Главная команда инструмента: разбор команды и код выхода | `tool` (инструменты) | — | в очереди | CORE §0.3 (инструмент сборки) |

#### `src/l2src/l2_libc.lm2`

Групп: 2; элементов: 3; перенесено 0, частично 0, в очереди 2, отброшено 0, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 3 | M1 | Заголовок <stdio.h> | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G2 | 5–11 | M2-M3 | Доступ к потокам stdout и stderr из C | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |

#### `src/l2src/l2_machine_types.lm2`

Групп: 3; элементов: 5; перенесено 0, частично 0, в очереди 2, отброшено 1, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 4–5 | M1-M2 | Подключение заголовков через predef: | `types` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 6 | M3 | Подключение C-заголовка stddef | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G3 | 8–22 | M4-M5 | Тип разности указателей ptrdiff_t и результат вычитания машинных указателей | `types` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |

#### `src/l2src/l2_receiving_source.lm2`

Групп: 2; элементов: 8; перенесено 0, частично 0, в очереди 0, отброшено 2, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 7–8 | M1-M2 | Подключение прежних заголовков строками predef: | `binding` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 10–152 | M3-M8 | Копирование приёмников объявления как инертного источника в кадры | `binding` | — | отброшено | CORE §0.2, пункт 11 |

#### `src/l2src/lmx_arena.lm2`

Групп: 12; элементов: 61; перенесено 3, частично 2, в очереди 2, отброшено 5, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 23–32 | M1-M10 | predef-строки интерфейса менеджера арены | `arena` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 33–35 | M11-M13 | включения C-заголовков | `cdoor` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G3 | 38–95 | M14-M19 | доступ к индексу арены как к встроенному динамическому массиву в заголовке | `arena` | — | отброшено | CORE §0.2, пункт 4 |
| G4 | 97–144 | M20-M22 | открыть арену (полную, вид источника, простую); набросок создаёт полную арену | `arena` | `arena.lm2:Arena\chunk_size\create` | частично | PORTING.md: PARTIAL/MAPPED |
| G5 | 150–270 | M23-M29 | поиск и списки массивов по виду и профилю в типизированных пулах | `arena` | — | отброшено | CORE §0.2, пункт 3 |
| G6 | 274–363 | M30-M31 | интервал блока входит в индекс и выходит из него; набросок индексирует chunk целиком | `arena` | `arena.lm2:Arena\arena_to_ref_KernelPages\index`; `arena.lm2:Arena\chunk\release` | частично | PORTING.md: PARTIAL/MAPPED |
| G7 | 367–393 | M32-M33 | точка отката арены и откат хвоста | `arena` | `checkpoint.lm2:Checkpoint\scratch_arena\mark`; `checkpoint.lm2:Checkpoint\arena_point\revert`; `arena.lm2:Arena\arena\mark`; `arena.lm2:Arena\arena\rewind` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G8 | 401–830 | M34-M53 | выдача ячеек и записей из типизированных пулов по профилю, чтение указательных ячеек | `arena` | — | отброшено | CORE §0.2, пункт 3 |
| G9 | 840–1001 | M54 | присоединение арены-донора к арене: цепочки, имена, резервы переходят без копирования | `arena` | `ownership.lm2:Ownership\destination_source_to_int\preflight`; `ownership.lm2:Ownership\destination_source_to_int\splice`; `ownership.lm2:Ownership\destination_source_to_int\attach` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G10 | 1009–1043 | M55 | освобождение всего, чем владеет арена | `arena` | `arena.lm2:Arena\arena\release`; `ownership.lm2:Ownership\arena\release` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G11 | 1049–1060 | M56 | следующее поколение метки прохода сборки | `arena` | — | отброшено | CORE §0.2, пункт 6 |
| G12 | 1064–1166 | M57-M61 | таблица соответствий implements: место, усечение, подрезка, счёт владельцев контракта | `binding` | — | в очереди | PORTING.md: PARTIAL/MAPPED |

#### `src/l2src/lmx_arena_blocks.lm2`

Групп: 3; элементов: 8; перенесено 0, частично 1, в очереди 1, отброшено 1, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 15 | M1 | predef-строка заголовка списка блоков | `arena` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 16 | M2 | включение stdlib | `cdoor` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G3 | 18–139 | M3-M8 | список блоков арены: хвост, вставка, снятие, перенос, освобождение; набросок держит цепочку chunk | `arena` | `arena.lm2:Arena\arena_chunk\add`; `arena.lm2:Arena\chunk\release`; `ownership.lm2:Ownership\destination_source_to_int\splice` | частично | PORTING.md: PARTIAL/MAPPED |

#### `src/l2src/lmx_arena_refs.lm2`

Групп: 8; элементов: 22; перенесено 1, частично 2, в очереди 1, отброшено 4, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 18–22 | M1-M5 | predef-строки заголовков арены, пулов и обходчика | `records` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 23 | M6 | включение stdlib | `cdoor` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G3 | 27–123 | M7-M9 | заголовок узла и ячейка backing по типизированному пулу и диапазону | `records` | — | отброшено | CORE §0.2, пункт 3 |
| G4 | 127–183 | M10 | привязка адресов полей через пул FIELD_ADDRESSES и непрерывный backing | `records` | — | отброшено | CORE §0.2, пункт 3 |
| G5 | 186–239 | M11-M15 | ссылочная ячейка, структура, запись и значение элемента через пул | `records` | `records.lm2:Records\owner_index_to_ref_ref\address`; `records.lm2:Records\owner_index_to_ref\read`; `graph.lm2:Graph\arena_owner_index_value\put` | частично | PORTING.md: PARTIAL/MAPPED |
| G6 | 254–289 | M16-M17 | создание массива ссылок-детей пустого родителя; профиль refs_profile не перенесён | `graph` | `graph.lm2:Graph\arena_parent_count\create` | частично | PORTING.md: PARTIAL/MAPPED |
| G7 | 295–332 | M18-M21 | адрес слота ребёнка, чтение, запись и взятие ребёнка как Structure | `records` | `records.lm2:Records\owner_index_to_ref_ref\address`; `records.lm2:Records\owner_index_to_ref\read`; `graph.lm2:Graph\arena_owner_index_value\put` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G8 | 335–343 | M22 | является ли значение вызываемым: Structure пула роли FN | `binding` | — | отброшено | BANNED.txt:33 (lmx_code_*) |

#### `src/l2src/lmx_array_owned.lm2`

Групп: 5; элементов: 21; перенесено 0, частично 2, в очереди 1, отброшено 2, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 16–20 | M1-M5 | Подключение прежних заголовков строками predef: | `records` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 21 | M6 | Подключение заголовка C stdlib строкой include: | `cdoor` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G3 | 28–188 | M7-M16 | Конструкторы Array по коду типа и пулу: профили, ссылки, адрес ячейки по шагу пула | `records` | — | отброшено | CORE §0.2, пункт 3 |
| G4 | 201–299 | M17-M19 | Array по описанию элемента и TypeRef: создание перенесено, виды элементов 2 и 3 нет | `records` | `arrays.lm2:Arrays\arena_description\dense`; `arrays.lm2:Arrays\arena_description_parent_count_source\create` | частично | PORTING.md: PARTIAL/MAPPED |
| G5 | 304–395 | M20-M21 | Длина и экземпляр Array из объявленного типа: фиксированный или динамический; оси неизвестны | `records` | `arrays.lm2:Arrays\arena_description_product_unknown\read`; `arrays.lm2:Arrays\arena_description_count\admits`; `arrays.lm2:Arrays\arena_description_parent_count_source\create` | частично | PORTING.md: PARTIAL/MAPPED |

#### `src/l2src/lmx_array_ref_owned.lm2`

Групп: 3; элементов: 8; перенесено 0, частично 0, в очереди 2, отброшено 1, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 19–20 | M1-M2 | predef-строки заголовков арены и пулов | `records` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 21 | M3 | включение stdlib | `cdoor` | — | в очереди | PORTING.md: OPEN/MAPPED |
| G3 | 23–78 | M4-M8 | конструкторы Array ссылок: дескриптор и backing из ячеек-указателей | `records` | — | в очереди | CORE 0.4 records; CORE 0.2 #3 |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B06-Q4.** M4-M8 build an Array whose elements are references: a descriptor cell plus a backing of pointer cells, typed by ARRAY_OF_LMX/DESC codes and pool kinds (carriers of CORE 0.2 #3). The porting ledger marks the representation of structural elements OPEN (records/arrays). The draft Arrays group has dense element Arrays and Records has pointer slots, but no reference Array constructor. Which draft group takes it (Arrays, Records or Graph) and is the pool-kind part dropped? Settled by the ruling on the representation of structural Array elements.

#### `src/l2src/lmx_call.lm2`

Групп: 10; элементов: 53; перенесено 0, частично 4, в очереди 3, отброшено 3, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 3–11 | M1-M9 | Подключение прежних заголовков строками predef: | `translator` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 12–13 | M10-M11 | Подключение C-заголовков | `cdoor` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G3 | 18–151 | M12-M20 | Таблица native: хэш, место, вставка, резерв, удаление, запись, освобождение; в наброске только поиск и установка | `translator` | `tables.lm2:Tables\arena_key\native`; `tables.lm2:Tables\arena_key\native_row`; `tables.lm2:Tables\arena_key_value\native` | частично | PORTING.md: PARTIAL/MAPPED |
| G4 | 154–191 | M21-M24 | Вариант native: вход и сигнатура физического варианта, первый вариант, выбор; в наброске чтение тела | `translator` | `tables.lm2:Tables\arena_key_body\read`; `tables.lm2:Tables\row_body\read` | частично | PORTING.md: PARTIAL/MAPPED |
| G5 | 193–334 | M25-M29 | Привязка и публикация native с подготовкой; в наброске установка одной записи, без присоединения и сброса | `translator` | `calls.lm2:Calls\arena_graph_body\install`; `calls.lm2:Calls\arena_graph_body\put` | частично | PORTING.md: PARTIAL/MAPPED |
| G6 | 337–416 | M30-M34 | Граница ходока: разбор статуса броска, индекс, ячейка, готовность вызова, узел | `interpreter` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G7 | 428–535 | M35-M39 | Стек активаций с привязками имён: запись, привязка, происхождения | `interpreter` | — | отброшено | BANNED.txt:23 (LmxActivationBinding) |
| G8 | 539–593 | M40-M43 | Корни исполнения: метка, помещение, восстановление, удаление в постоянное время | `thread` | `execution_roots.lm2:ExecutionRoots\arena_value\retain`; `execution_roots.lm2:ExecutionRoots\arena_token\release\else` | частично | PORTING.md: PARTIAL/MAPPED |
| G9 | 597–723 | M44-M51 | Вызов выбранного кода по общему ABI: режим, значения, происхождения, вариант, допуск унарного | `interpreter` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G10 | 730–743 | M52-M53 | Стояние активации и следующая активация по цепочке записей | `interpreter` | — | отброшено | BANNED.txt:23 (LmxActivationBinding) |

#### `src/l2src/lmx_chars.lm2`

Групп: 2; элементов: 5; перенесено 0, частично 0, в очереди 0, отброшено 2, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 26–27 | M1-M2 | Подключение заголовков арены и пула через predef: | `records` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 43–94 | M3-M5 | Интернированная таблица символов в типизированном пуле арены, поиск по (KIND,TYPE) | `records` | — | отброшено | CORE §0.2, пункт 3 |

#### `src/l2src/lmx_chars_owned.lm2`

Групп: 3; элементов: 5; перенесено 0, частично 0, в очереди 2, отброшено 1, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 11–12 | M1-M2 | predef-строки оговорки о функциях арены | `records` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 13 | M3 | C-заголовок string.h или подобный | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G3 | 24–44 | M4-M5 | новый символьный массив в арене и проверка живой базы ячейки | `records` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |

#### `src/l2src/lmx_checks.lm2`

Групп: 3; элементов: 6; перенесено 0, частично 0, в очереди 1, отброшено 2, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 15 | M1 | predef-строка заголовка арены | `types` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 23–62 | M2 | тип L3 адреса по виду и роли пула: коды 0-10 | `types` | — | отброшено | CORE §0.2, пункт 3 |
| G3 | 67–100 | M3-M6 | проверки индекса, ссылки, обнуления указателя и записи в const-место с кодами 4 и 7 | `interpreter` | — | в очереди | L2 §18; CORE 0.4 interpreter; CORE 0.2 #1 |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B06-Q5.** M3-M6 are run-time admission checks (index against Structure length, pointer takes only a matching referent, pointer is nulled by zero, const place is not written) that answer with numeric kinds 1/4/5/6 and codes 4/7. The numeric codes are a carrier (CORE 0.2 #1) but the checks themselves are language rules. Do they belong to interpreter (the three writes, pointers, Arrays) or to binding (admission), and are the rules already covered by satisfies/const handling? Settled by CORE section 4 admission text and the stage-3 plan.

#### `src/l2src/lmx_child.lm2`

Групп: 7; элементов: 16; перенесено 6, частично 0, в очереди 0, отброшено 1, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 1–7 | M1-M7 | predef-строки заголовков арены, потока и сервиса | `thread` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 10–46 | M8-M9 | создание ребёнка: частное построение до публикации в границе родителя | `thread` | `child.lm2:Child\source_arena_child_arena_graph_eternal_roots_limit\create` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G3 | 48–113 | M10-M12 | резервирование ребёнка и связывание его Thread с записью резервации | `thread` | `child.lm2:Child\parent_source_arena_child_arena_result_graph_eternal_roots_limit\reserve` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G4 | 115–118 | M13 | реестр сервисов Thread: чтение service | `thread` | `thread.lm2:Thread\item_to_ref_lmx\service` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G5 | 120–161 | M14 | публикация подготовленных детей в границе успешного хода | `thread` | `child.lm2:Child\parent_arena\publishable`; `child.lm2:Child\parent_arena\provide`; `child.lm2:Child\parent_arena\commit`; `child.lm2:Child\parent_arena\publish` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G6 | 163–175 | M15 | отбрасывание подготовленных детей без публикации | `thread` | `child.lm2:Child\parent\droppable`; `child.lm2:Child\parent\discard`; `child.lm2:Child\parent\drop_prepared` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G7 | 177–188 | M16 | передача арены ребёнка в Message получателя | `thread` | `child.lm2:Child\parent_arena_child_arena_message\attachable`; `child.lm2:Child\parent_arena_child_arena_message\hand`; `child.lm2:Child\parent_arena_child_arena_message\attach` | перенесено | PORTING.md: PARTIAL/MAPPED |

#### `src/l2src/lmx_clock.lm2`

Групп: 2; элементов: 10; перенесено 1, частично 0, в очереди 0, отброшено 1, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 1–2 | M1-M2 | Подключение прежних заголовков строками predef: | — (открыто) | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 6–37 | M3-M10 | Часы цикла: чтение, такты, прошедшее, срок и ожидание; в черновике перенесены как Clock | `thread` | `clock.lm2:Clock` | перенесено | CORE 0.4 thread |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B04-Q10.** Среди 13 компонентов CORE §0.4 нет часов; ledger называет компонент clock (не thread), черновик держит Clock в clock.lm2 (Clock\ulong\now, Clock\size_t\half, Clock\deadline_now_to_int\passed и др.) и переносит все 8 функций. В какой компонент записать часы? Решит добавление clock в §0.4 или отнесение к thread либо arena.

#### `src/l2src/lmx_gc.lm2`

Групп: 4; элементов: 5; перенесено 2, частично 0, в очереди 1, отброшено 1, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 1–2 | M1-M2 | predef-строки заголовков коллектора | `thread` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 3 | M3 | включение stdlib | `cdoor` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G3 | 7–54 | M4 | разметка корней Thread: Message, граф, почта, токены исполнения | `thread` | `collection.lm2:Collection\arena_thread\state_thread\mark` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G4 | 56–67 | M5 | сборка: разметка и sweep, отказ разметки запрещает sweep | `thread` | `collection.lm2:Collection\arena_thread\collect` | перенесено | PORTING.md: PARTIAL/MAPPED |

#### `src/l2src/lmx_gc_graph.lm2`

Групп: 15; элементов: 35; перенесено 5, частично 0, в очереди 2, отброшено 8, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 15–25 | M1-M11 | predef-строки заголовков арены, пулов, обходчика и коллектора | `thread` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 26 | M12 | включения C-заголовков | `cdoor` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G3 | 29–33 | M13 | накопитель худшего статуса прохода маркировки | `thread` | — | отброшено | ruling R2 |
| G4 | 37–90 | M14-M18 | что хранит ячейка или чанк по виду пула и коду типа; слово как адрес-кандидат | `thread` | — | отброшено | CORE §0.2, пункт 3 |
| G5 | 94–108 | M19 | разметка сложного Value обходчика (LmxWalkValue) и его зависимостей | `thread` | — | отброшено | CORE §0.2, пункт 9 |
| G6 | 111–264 | M20-M21 | обход записи по семейству TypeRef и очередь разметки значения | `thread` | `collection.lm2:Collection\state_value_ref_byte_to_int\scan`; `collection.lm2:Collection\state_value_ref_byte_to_int\state_item_family\scan`; `collection.lm2:Collection\state_value_ref_to_int\push` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G7 | 268–286 | M22 | разметка узлов почтового ящика | `thread` | `collection.lm2:Collection\arena_thread\state_thread\state_box\mark` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G8 | 291–348 | M23-M25 | живость блока и значения; sweep чанков вместо списка блоков | `thread` | `collection.lm2:Collection\arena_thread\state\finish`; `collection.lm2:Collection\state_address\live`; `collection.lm2:Collection\state_address\swept` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G9 | 354–457 | M26-M28 | метаданные: вызываемые места, native-описатели, слабые таблицы до неподвижной точки | `thread` | `collection.lm2:Collection\arena_thread\state\state_head_to_int\declarations`; `collection.lm2:Collection\arena_thread\state\state_head_to_int\associations`; `collection.lm2:Collection\arena_thread\state\state_head_to_int\reserves`; `collection.lm2:Collection\arena_thread\state\finish` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G10 | 461–479 | M29-M30 | массивы LmxWalkValue и корневые ссылки аргументов кадра | `thread` | — | отброшено | CORE §0.2, пункт 9 |
| G11 | 481–517 | M31 | обход кадров вызова: загруженные и грязные строки кадра | `thread` | — | отброшено | CORE §0.2, пункт 7 |
| G12 | 519–543 | M32 | обход кадров графа LmxGraphWork как второго описания программы | `thread` | — | отброшено | CORE §0.2, пункт 13 |
| G13 | 547–624 | M33 | корни исполнения: цепочка активации, координаты вызова, временные операции | `interpreter` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G14 | 628–640 | M34 | разметка моделей типов, чей код держит строка; освобождение блока модели | `types` | — | отброшено | CONTRACTS-B Б1.2 (reconciliation:137) |
| G15 | 642–673 | M35 | sweep арены: освобождение непомеченных чанков | `thread` | `collection.lm2:Collection\arena_thread\state\finish` | перенесено | PORTING.md: PARTIAL/MAPPED |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B06-Q6.** lmx_gc_note (worst-status accumulator of a pass) is not carried: ruling R2 makes every failure the value 1, so the accumulator has no use. No CORE 0.2 bullet or BANNED identifier names it, so disposition discarded has no basis to cite. Confirm the drop and name the basis (R2 of RECONCILIATION-RULINGS.md), or say it becomes a named status again when a caller tells kinds apart.
- **B06-Q7.** lmx_gc_mark_types keeps alive the type-model blocks whose code a row holds. The reconciliation drops it (B1 point 2: type rows live only in the canonical root) but HANDOFF.md line 74 leaves the lifetime of a local model open, and no ban entry names it. Is it dropped for good, or does the collector need a type-model mark when local models appear? Settled by the stage-0 ruling on local type models.

#### `src/l2src/lmx_graph.lm2`

Групп: 46; элементов: 313; перенесено 1, частично 9, в очереди 24, отброшено 12, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 32–46 | M1-M15 | predef-строки заголовков пулов, арены, ходока и состояния графа | `graph` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 47–51 | M16-M20 | включения C-заголовков | `cdoor` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G3 | 56–137 | M21-M25 | канонические написания: поиск, длина, место, вставка; набросок хранит их в арене | `names` | `names.lm2:Names\arena_bytes_count\intern`; `names.lm2:Names\arena_bytes_count\arena_to_ref_lmx\intern` | частично | PORTING.md: PARTIAL/MAPPED |
| G4 | 147–341 | M26-M29 | списки слов языка, приёмники языка и состояние графа процесса | `names` | — | в очереди | CORE 0.4 names; author 2026-12-06 |
| G5 | 345–363 | M30-M31 | вход интернирования написаний и проверка владения адресом | `names` | `names.lm2:Names\arena_bytes_count\intern` | частично | PORTING.md: PARTIAL/MAPPED |
| G6 | 367–399 | M32-M33 | открытие и закрытие графа арены через graph_metadata | `graph` | — | отброшено | CORE §0.2, пункт 4 |
| G7 | 405–428 | M34-M35 | ячейка слова и каноническое написание слова из типизированного пула | `names` | — | отброшено | CORE §0.2, пункт 3 |
| G8 | 431–485 | M36-M39 | ячейка int, вид цели, значение, ссылка на int | `records` | `records.lm2:Records\owner_index_to_ref\read`; `runtime_records.lm2:RuntimeRecords\arena_value_to_ref_int\make` | частично | PORTING.md: PARTIAL/MAPPED |
| G9 | 490–606 | M40-M43 | адрес места, цель разыменования, значение как int по таблице преобразований | `interpreter` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G10 | 609–692 | M44-M50 | создание Lmx со слотами под родителем, счёт, чтение и запись слота | `records` | `records.lm2:Records\arena_description_parent_count\create\else`; `records.lm2:Records\owner_index_to_ref\read`; `graph.lm2:Graph\arena_owner_index_value\put` | частично | PORTING.md: PARTIAL/MAPPED |
| G11 | 695–703 | M51-M52 | признак разделителя после поля через порт имени источника | `parser/graph` | — | в очереди | Opus, review; author 2026-12-03; author 2026-12-07; grammar §11 |
| G12 | 706–710 | M53 | заливка слота конструктором без повторного допуска | `records` | `graph.lm2:Graph\arena_owner_index_value\put` | частично | PORTING.md: PARTIAL/MAPPED |
| G13 | 715–836 | M54-M59 | текст и поля native-дескриптора, установка варианта, таблица мест варианта | `translator` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G14 | 843–846 | M60 | вид значения по адресу через тип пула | `types` | — | отброшено | CORE §0.2, пункт 3 |
| G15 | 854–940 | M61-M64 | индекс таблицы имён: хеш, строка, вставка, ёмкость | `names` | `names.lm2:Names\arena_slot\lookup`; `names.lm2:Names\arena_slot_bytes_count\bind` | частично | PORTING.md: PARTIAL/MAPPED |
| G16 | 945–1050 | M65-M66 | снятие и присоединение строк имён при переносе: проверка дублей и резерв | `names` | `ownership.lm2:Ownership\destination_source_to_int\preflight`; `ownership.lm2:Ownership\destination_source_to_int\attach` | частично | PORTING.md: PARTIAL/MAPPED |
| G17 | 1055–1142 | M67-M72 | имя адреса: запись, чтение, имя слота и именованного значения | `names` | `names.lm2:Names\arena_slot_bytes_count\bind`; `names.lm2:Names\arena_slot\lookup` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G18 | 1153–1204 | M73-M79 | создание fn или sub, части вызываемого, метод с данными и кодом, результат | `interpreter` | — | отброшено | CORE §0.2, пункт 8 |
| G19 | 1208–1379 | M80-M85 | приёмники примитивных профилей, тип скаляра, коробка, привязка и строка профиля | `types` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G20 | 1383–1799 | M86-M96 | чтение числовых и символьных литералов с C99-видом и выбором строки профиля | `parser` | — | в очереди | CORE 0.4 parser |
| G21 | 1803–2023 | M97-M105 | вид листа, ссылка, приём, запись и создание листа с значением, адрес литерала | `records` | `records.lm2:Records\arena_description_source\write`; `records.lm2:Records\arena_description_bytes_alignment_source\write` | частично | PORTING.md: PARTIAL/MAPPED |
| G22 | 2030–2241 | M106-M116 | допуск, чтение, запись и перенос адреса в указательном листе, nil, класс | `interpreter` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G23 | 2248–2282 | M117-M118 | запись листа по пулу адреса | `records` | — | отброшено | CORE §0.2, пункт 3 |
| G24 | 2286–2507 | M119-M125 | плотный Array: шаг, форма, одинаковый элемент, значение элемента, сборка и присваивание | `records` | `arrays.lm2:Arrays\arena_description\dense`; `arrays.lm2:Arrays\arena_description_count\admits`; `arrays.lm2:Arrays\arena_destination_source\assign` | частично | PORTING.md: PARTIAL/MAPPED |
| G25 | 2509–2561 | M126-M127 | чтение листа и загрузка значения ходока LmxWalkValue | — | — | отброшено | CORE 0.1 row 2; CORE 0.2 #2 |
| G26 | 2566–2594 | M128-M129 | строка профиля по числовому коду типа | `types` | — | отброшено | CORE §0.2, пункт 1 |
| G27 | 2602–2962 | M130-M144 | запись значения в лист: описание, преобразование адреса, допуск, атом, литерал, пустой кадр, int | `interpreter` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G28 | 2968–3159 | M145-M152 | типизированное число и текст литерала, исходное слово, ячейка строки, тип места | `parser` | — | в очереди | CORE 0.4 parser; CORE 0.4 types |
| G29 | 3162–3753 | M153-M170 | текстовая печать графа: путь, индексы, элементы, указатель, лист, текст скаляра | `graph` | — | в очереди | CORE 0.4 graph |
| G30 | 3757–4003 | M171-M182 | источник и запись профиля скаляра из порождённого текста, ABI и целая категория | `types` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G31 | 4007–4374 | M183-M195 | приёмник объявления, вид приёма, typeof, части объявления, формалы и их модель | `binding` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G32 | 4377–4562 | M196-M204 | значение int, поле, чтение и разыменование, присваивание указателя и ссылка | `interpreter` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G33 | 4565–4690 | M205-M212 | множество обхода, запись элемента и слота, принимающее место | `interpreter` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G34 | 4702–4772 | M213-M217 | обход объявлений под модификаторами, счёт, запись меток | `binding` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G35 | 4777–4930 | M218-M220 | части составного типа: литерал счёта, сборка TypeRef по частям, основа | `types` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G36 | 4937–5008 | M221-M222 | публикация объявления с типом и вычисленного значения в слот блока | `interpreter` | — | отброшено | semantics 15.3.3 |
| G37 | 5016–5132 | M223-M230 | живая таблица пространства имён обхода: вход, выход, поиск, счёт, запись | `binding` | — | в очереди | kernel-impl 5.2; CORE 0.4 binding |
| G38 | 5136–6112 | M231-M258 | печать графа: отступы, пути, селекторы, токены, объявления, блоки, кадры, пометки | `graph` | — | в очереди | CORE 0.4 graph |
| G39 | 6121–6126 | M259 | признак вызываемого без кода и данных | `interpreter` | — | отброшено | CORE §0.2, пункт 8 |
| G40 | 6130–6141 | M260 | слово по байтам из типизированной ячейки слова | `names` | — | отброшено | CORE §0.2, пункт 3 |
| G41 | 6146–6178 | M261-M262 | ссылка на Lmx со своим адресом и имя цели через указатель слота | `interpreter` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G42 | 6184–6198 | M263 | проверка слова языка как слова приёмника | `binding` | — | в очереди | CORE §1 |
| G43 | 6205–6214 | M264 | код файла: обёртка L2 с единственным полем | `binding` | — | в очереди | semantics §1; CORE 0.4 binding |
| G44 | 6219–6547 | M265-M284 | адрес, ссылка, разыменование, индексы, координаты, чтение и запись элемента, длина | `interpreter` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G45 | 6560–6980 | M285-M306 | таблица операторов, приоритеты, дерево выражения, подъём приоритетов, int и истина | `expression` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G46 | 6984–7222 | M307-M313 | применение числовых и побитовых операций по кодам операций ходока | `interpreter` | — | отброшено | BANNED.txt:27 (LMX_WALK_OP_*) |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B07-Q5.** M26-M29 and M263: words of the language interned once (declaring words, receiver words, primitive profile names) in a process-wide graph state compared by canonical address, and the test that a word is a language receiver. The draft keeps no such table. Which component holds the language words (parser keywords, names, binding), and is a process-wide state allowed at all given that spellings are interned in the arena? Settled by the ruling on where the table of language words lives (same as lmx_language_words Q14).
- **B07-Q6.** M51-M52 read and set a separator mark per field occurrence (lmx_source_name port LMX_SOURCE_SEPARATOR_PORT). CORE 0.2 #1 refuses port codes as identity, but the written separator may still be kept by the clean graph. Does the graph keep separators as written (and in which component), or is the mark dropped? Settled by CORE 0.4 graph and parser: whether the builder records a written separator.
- **B07-Q7.** M86-M96 and M145-M152 read the text of number and char literals into a typed value by C99 rules (number_scan, number_read, char_read, literal_read, typed text, scalar_source_word). CORE 0.4 gives parser the literals and types the conversion table. Which component reads the value of a literal for a given type? Settled by the ruling on the owner of literal admission.
- **B07-Q8.** M126-M127 read a leaf into LmxWalkValue (walk value of the former evaluator). The reconciliation drops the walk value as ONE-GRAPH (outside the {type value} stream), but neither CORE 0.2 nor the ban list names LmxWalkValue, so discarded has no basis. Confirm the drop and the basis to cite.
- **B07-Q9.** M153-M170 and M231-M258 print the graph as text (paths, indices, selectors, tokens, declarations of fn and sub, blocks, GRAPH-mark lines). CORE 0.4 names no component for a textual print; graph has sys\toLmx and sys\fromLmx only. Is the print a sys receiver of interpreter, part of graph, or a tool? Settled by the ruling on the textual view of the graph used by the checks.
- **B07-Q10.** M221-M222 publish a typed declaration and a computed declaration as a place in the slot of a block (TypeRef composed from pieces, registry of the block read by the walker). Is this graph construction, an interpreter write, or binding of declarations? Settled by the ruling on who creates the place of a declaration reached at execution.
- **B07-Q11.** M223-M230 keep a live table of names of the current traversal (space_push, pop, find, count, nth, put) that resolves a name in the lexical scope. CORE 0.2 #5 refuses persistent concrete maps of name resolution; this table is traversal-local and not persistent, but CORE 0.4 binding has a namespace walker. Is the table discarded under #5 or does the walker keep a transient one? Settled by the ruling on the state of the walker.
- **B07-Q12.** M264 lmx_graph_file_code: a file whose only field is the record L2 runs as the content of that record; any other Structure is its own code. Which component decides the code of a file: parser (wrapper as written), translator, or interpreter? Settled by the contract of the L2 receiver of a file in CORE 0.4.

#### `src/l2src/lmx_graph_copy_owned.lm2`

Групп: 53; элементов: 140; перенесено 19, частично 2, в очереди 12, отброшено 20, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 4–20 | M1-M17 | predef-строки заголовков арены, пулов, ходока и копирования | `graph` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 21 | M18 | включение C-заголовка | `cdoor` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G3 | 26–354 | M19-M39 | таблицы карты копирования и стека обхода: поля, хеш, рост, добавление, чтение | `graph` | `graph_transfer.lm2:GraphTransfer\scratch_source_destination_eternal_roots\create`; `graph_transfer.lm2:GraphTransfer\context_source\find`; `graph_transfer.lm2:GraphTransfer\context_value\context_source_value_description_bytes\append` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G4 | 363–453 | M40-M43 | проверка и поиск удерживаемых профилей запечатанных пулов | `graph` | — | отброшено | CORE §0.2, пункт 3 |
| G5 | 457–459 | M44 | признак терминального значения в удерживаемой ветви | `graph` | `graph_transfer.lm2:GraphTransfer\sets_value\eternal`; `retention.lm2:Retention\records_value\contains` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G6 | 466–474 | M45 | непрозрачный числовой тип квалификации | `graph` | — | отброшено | CORE §0.2, пункт 1 |
| G7 | 480–576 | M46-M48 | живой отрезок значения и ряд отрезков для квалификации | `graph` | `retention.lm2:Retention\arena_address_count\inside`; `retention.lm2:Retention\scratch_records_value_description_count\append` | частично | PORTING.md: PARTIAL/MAPPED |
| G8 | 578–722 | M49-M51 | сравнение, сортировка и полнота списка отрезков типизированных пулов | `graph` | — | отброшено | CORE §0.2, пункт 3 |
| G9 | 727–729 | M52 | адрес внутри интервала арены | `graph` | `retention.lm2:Retention\arena_address_count\inside` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G10 | 734–802 | M53 | проверка носителя по тождеству пула | `graph` | — | отброшено | CORE §0.2, пункт 3 |
| G11 | 804–896 | M54-M56 | заголовок графа, ребро квалификации и ребро указателя | `graph` | `retention.lm2:Retention\scratch_owner_records_value\record`; `retention.lm2:Retention\scratch_owner_branch\collect\else`; `retention.lm2:Retention\scratch_owner_branch\scratch_owner_records_pointers_target\admit` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G12 | 900–930 | M57-M58 | контексты скаляра и значения ходока для копирования и квалификации | — | — | отброшено | CORE 0.1 row 2 |
| G13 | 935–1066 | M59-M62 | роль кадра, операнд кода, дочерняя сигнатура, роль fn при квалификации | `graph` | — | отброшено | CORE §0.2, пункт 8 |
| G14 | 1072–1115 | M63 | путь родителей при квалификации | `graph` | `retention.lm2:Retention\scratch_owner_branch\collect\else` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G15 | 1121–1139 | M64 | сохранённый дочерний fn при квалификации | `graph` | — | отброшено | CORE §0.2, пункт 8 |
| G16 | 1141–1383 | M65 | предпроверка дерева перед копированием: замыкание удерживаемой ветви | `graph` | `retention.lm2:Retention\scratch_owner_branch\collect\else`; `retention.lm2:Retention\scratch_owner_records_value\record` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G17 | 1390–1619 | M66-M70 | проверка покрытия профилей: очередь, контекст, код, полная предпроверка | — | — | отброшено | CONTRACTS-B Б4.9; CORE 0.1 row 2 |
| G18 | 1627–1658 | M71-M72 | профиль цели ячейки и тип цели копии | `graph` | — | отброшено | CORE §0.2, пункт 3 |
| G19 | 1664–2039 | M73-M74 | хранилище Structure при копировании и обеспечение строк графа | `graph` | `graph_transfer.lm2:GraphTransfer\context_value\copy\else`; `graph_transfer.lm2:GraphTransfer\context_value\context_target\copy` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G20 | 2047–2068 | M75 | поиск владельца копии по цепочке родителей | — | — | отброшено | CORE §0.2, пункт 3 |
| G21 | 2070–2126 | M76 | владелец слота при копировании и связывание имён | `graph` | `graph_transfer.lm2:GraphTransfer\context\context_source_destination\repair\else` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G22 | 2131–2273 | M77-M81 | владелец ячейки последовательности, контекст значения и снимок ссылки | — | — | отброшено | CORE 0.1 row 2 |
| G23 | 2277–2286 | M82 | завершение сохранённой ссылки при копировании | `graph` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G24 | 2290–2334 | M83-M84 | заполнение ссылки и завершение скаляра с компаньоном | — | — | отброшено | CORE 0.1 row 2 |
| G25 | 2337–2366 | M85-M86 | описание и значение листа копии | `graph` | `retention.lm2:Retention\owner_value\read_local`; `graph_transfer.lm2:GraphTransfer\context_value\copy\else` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G26 | 2372–2478 | M87-M89 | копия указательного листа и плотного массива; соответствие элемента описанию | `graph` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G27 | 2484–2925 | M90-M91 | новый типизированный массив и копия значения любого вида по семейству TypeRef | `graph` | `graph_transfer.lm2:GraphTransfer\context_value\copy\else`; `graph_transfer.lm2:GraphTransfer\context_value\context_target\copy` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G28 | 2935–2945 | M92 | операнд держателя по кодам AT, PUT_REF, OF, ELEM | `graph` | — | отброшено | CORE §0.2, пункт 2 |
| G29 | 2958–2983 | M93 | связь сигнатуры при копировании | `graph` | — | отброшено | CORE §0.2, пункт 8 |
| G30 | 2985–3281 | M94-M96 | копия только использованного, часть и процесс копирования значения | `graph` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G31 | 3285–3359 | M97-M99 | очередь копирования, отображённое значение, связывание имён сразу | `graph` | `graph_transfer.lm2:GraphTransfer\context_value\copy\else`; `graph_transfer.lm2:GraphTransfer\context_value\context_copied_body\carry` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G32 | 3365–3506 | M100-M104 | подготовка и копирование имён мест; коды написаний не переносятся | `graph` | `graph_transfer.lm2:GraphTransfer\context_value\copy\else` | частично | PORTING.md: PARTIAL/MAPPED |
| G33 | 3516–3521 | M105 | проекция адреса результата слияния | `graph` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G34 | 3527–3583 | M106 | проверка описи карты копирования | `graph` | `graph_transfer.lm2:GraphTransfer\scratch_source_destination_eternal_roots\create` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G35 | 3585–3899 | M107-M113 | проекция результата слияния, поглощение и родительская связь частичной копии | `graph` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G36 | 3903–3955 | M114 | хранение ссылки при копировании: запись типа, затем цель | `graph` | `graph_transfer.lm2:GraphTransfer\context_value\copy\else` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G37 | 3959–4135 | M115-M117 | использование ссылки, замыкание используемых полей, поглощённые корни | `graph` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G38 | 4140–4357 | M118-M119 | приём целей и записей DATA по satisfies при копировании | `binding` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G39 | 4361–4487 | M120-M121 | заголовки копии и запись native-входа при копировании | `graph` | `graph_transfer.lm2:GraphTransfer\context\pointers`; `graph_transfer.lm2:GraphTransfer\context_value\context_copied_body\carry` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G40 | 4491–4525 | M122 | native-тело копии, выбранное слиянием | `graph` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G41 | 4527–4721 | M123 | запуск копирования: корни, вечные корни, итог | `graph` | `graph_transfer.lm2:GraphTransfer\source_destination_graph_eternal_roots\copy` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G42 | 4723–4769 | M124-M126 | копирование лесов с профилями и картой профилей | `graph` | — | отброшено | CORE §0.2, пункт 3 |
| G43 | 4771–4775 | M127 | освобождение карты копирования | `graph` | `graph_transfer.lm2:GraphTransfer\scratch_source_destination_eternal_roots\create` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G44 | 4781–4792 | M128-M129 | копия использованной части одного и нескольких источников | `graph` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G45 | 4800–4802 | M130 | копия использованного с профилями | `graph` | — | отброшено | CORE §0.2, пункт 3 |
| G46 | 4807–4812 | M131 | копия использованного с картой переноса | `graph` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G47 | 4817–4822 | M132 | копия использованного с запрошенным семейством типов | `graph` | — | отброшено | CORE §0.2, пункт 3 |
| G48 | 4830–4863 | M133-M135 | копия квалифицированных листьев на месте и в арене | `graph` | `graph_transfer.lm2:GraphTransfer\sets_value\eternal`; `graph_transfer.lm2:GraphTransfer\context_value\copy\else` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G49 | 4865–4872 | M136 | копия нескольких источников с профилями | `graph` | — | отброшено | CORE §0.2, пункт 3 |
| G50 | 4874–4876 | M137 | копия нескольких источников слиянием | `graph` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G51 | 4878–4890 | M138 | копия с удерживаемыми профилями: членство в вечной ветви | `graph` | `graph_transfer.lm2:GraphTransfer\sets_value\eternal`; `retention.lm2:Retention\records_value\contains` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G52 | 4892–4896 | M139 | копия с профилем цели | `graph` | — | отброшено | CORE §0.2, пункт 3 |
| G53 | 4898–4900 | M140 | копия графа в арену: корни и итог | `graph` | `graph_transfer.lm2:GraphTransfer\source_destination_graph_eternal_roots\copy` | перенесено | PORTING.md: PARTIAL/MAPPED |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B07-Q13.** Groups M57-M58, M66-M70, M75, M77-M81, M83-M84 are dropped by the reconciliation (walk value ONE-GRAPH, coverage of profiles B4.9, owner search by ancestry, snapshot and fill of references, scalar companion), but neither CORE 0.2 nor the ban list names them, so discarded has no basis. Confirm the drop for each and the basis to cite, or give the mechanism that replaces them.

#### `src/l2src/lmx_graph_run.lm2`

Групп: 70; элементов: 583; перенесено 0, частично 0, в очереди 56, отброшено 14, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 21–41 | M1-M21 | predef-строки l2src/*.h.lm1 и иных заголовков walker | `interpreter` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 42–44 | M22-M24 | C-заголовки модуля walker | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G3 | 47–133 | M25-M28 | доказательство скаляра через пул диапазона и его контракт строки | `types` | — | отброшено | CORE §0.2, пункт 3 |
| G4 | 137–191 | M29-M30 | выбор строки активации в области кадра | `binding` | — | отброшено | CORE 0.2 #7; CORE §4.4 |
| G5 | 195–238 | M31-M35 | пометка private у поля и привязки: признаки объявления | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G6 | 245–980 | M36-M52 | рабочая строка кадра: снимок значения, загрузка, открытие объявления, чтение по операторам | `binding` | — | отброшено | CORE 0.2 #7; CORE §4.4 |
| G7 | 985–1026 | M53-M55 | слоты и ячейки DATA, проверка повторного имени в DATA | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G8 | 1030–1067 | M56-M57 | лексические держатели CODE: родитель и вложенность | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G9 | 1071–1287 | M58-M68 | видимость объявлений: ожидающие, локальные, поиск в DATA и CODE-области | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G10 | 1289–1642 | M69-M75 | захват контекста, входные строки, привязка слота и площадка DATA в рабочих строках | `binding` | — | отброшено | CORE 0.2 #7; CORE §4.4 |
| G11 | 1648–1729 | M76-M82 | выбор ролей полей CODE: аргумент, заголовок for, условие, тело, завершение | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G12 | 1736–1828 | M83-M88 | принятые поля вызова: полученные DATA, держатель, освобождение | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G13 | 1831–2090 | M89-M96 | имена уровней объявлений при вызове, проверка уровней, приём DATA | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G14 | 2095–2318 | M97-M108 | формалы DATA: ширина, место, имя, порядок, required, указательный тип | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G15 | 2322–2771 | M109-M117 | сохраняемый кадр DATA: перенос скаляров и указателей, открытие строки | `binding` | — | отброшено | CORE 0.2 #7; CORE §4.4 |
| G16 | 2776–2786 | M118 | объявление под модификатором как формал | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G17 | 2792–2805 | M119 | запись fn/sub внутри объекта FN: прежнее чтение до трансляции | `binding` | — | отброшено | CORE §0.2, пункт 8 |
| G18 | 2811–2955 | M120-M125 | обход родителей DATA, данные вызываемого, входные места, чтение скомпилированной строки | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G19 | 2961–3105 | M126-M131 | открытие активации: выбор DATA, части, скомпилированный адаптер | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G20 | 3109–3256 | M132-M137 | чтение числовых операндов, группы, имена и локальные int | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G21 | 3260–3898 | M138-M156 | запись в место: проверка, int и ссылки, скалярные хранилища, путь к полю | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G22 | 3903–4103 | M157-M162 | присваивание указателю, композиция записей, материализация слота | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G23 | 4106–4339 | M163-M171 | чтение и запись по пути: группы, атомы-держатели, запись скаляров и ссылок | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G24 | 4342–4599 | M172-M181 | запись по индексу и разыменованию, обновление места | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G25 | 4602–5199 | M182-M198 | подготовленные фактические места, составные и унарные обновления, присваивание | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G26 | 5216–5538 | M199-M210 | поиск привязки по имени: методы, DATA-поиск, шаг по индексу, чтение привязки | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G27 | 5547–5729 | M211-M218 | цель атома-ссылки, чтение пути, шаг в Structure и по месту | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G28 | 5746–6261 | M219-M232 | пространство узла, выбор лексической привязки, разрешение значения, готовый путь | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G29 | 6266–6694 | M233-M243 | единая последовательность актуалов: потоки, ссылки возврата, сегменты, потребление | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G30 | 6698–6850 | M244-M250 | области операторов, смешанные группы, чтение группы выражения | `expression` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G31 | 6852–6949 | M251-M255 | контракты формалов и допустимость присваивания в актуалах | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G32 | 6963–7248 | M256-M262 | привязка формалов и входов, поля и вызов по режимам | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G33 | 7252–8155 | M263-M286 | предпроверка вызовов без выполнения и обход достижимых методов для компиляции | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G34 | 8159–8853 | M287-M302 | построение графа заранее: проверка источника, конструирование значений F | `graph` | — | в очереди | CORE 0.4 graph; PORT.md 5; CORE 0.2 #8 |
| G35 | 8856–8865 | M303 | явная предпроверка корневого вызова | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G36 | 8871–9383 | M304-M318 | допуск значения формалом: пути, поля, примитивы, чтение формального значения | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G37 | 9391–9636 | M319-M329 | приём результата: int, ссылка, структура, описание результата | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G38 | 9640–9774 | M330-M332 | действие return: значение возврата и хвостовое место | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G39 | 9776–10387 | M333-M338 | блоки, объявления в блоке, пометки и тело блока | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G40 | 10390–10494 | M339-M342 | отправка письма: текст, поле, заполнение и send | `thread` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G41 | 10499–11197 | M343-M363 | запуск выбранного вызова: invoke, результат, ячейка, объявление, запись | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G42 | 11199–12001 | M364-M378 | литералы и места Array: нормализация типа, плоский размер, указательная модель | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G43 | 12003–12650 | M379-M390 | вычисление выражения: значения, выбор, nil, дерево, цепочка, число | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G44 | 12655–12722 | M391-M392 | запуск корня и входной вызов графа | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G45 | 12733–12780 | M393-M395 | формалы и операнды запуска по контракту получателей call и fncall | `interpreter` | — | в очереди | CORE 0.4 interpreter; CORE 0.2 #8 |
| G46 | 12784–13298 | M396-M410 | выбор вызываемого по актуалам: головы, кандидаты, пары, структурный результат | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G47 | 13302–13452 | M411-M419 | сигнатура и аргументы для скомпилированного вызова: native-описание | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G48 | 13456–13693 | M420-M425 | единица и диапазон актуалов: ссылка, слив, поле, последовательность | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G49 | 13697–13919 | M426-M433 | шаблон оператора, приоритеты, роль оператора по готовому ключу | `expression` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G50 | 13921–14043 | M434 | приём актуалов получающей стороной | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G51 | 14047–14862 | M435-M457 | вычисление запуска: структурное, явный вызов, чтение получателя, подготовленный запуск | `interpreter` | — | в очереди | CORE 0.4 interpreter; CORE 0.2 #8 |
| G52 | 14870–14943 | M458-M459 | получатель fncall: запуск кода с результатом | `interpreter` | — | отброшено | BANNED.txt:39 (fncall) |
| G53 | 14952–14964 | M460 | слово языка: слова состояния, не называющие место | `names` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G54 | 14970–15120 | M461-M464 | литерал-описание для merge: поле, описание, открытие | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G55 | 15132–15302 | M465-M468 | запись листа в переменную кадра: int, значение, атом | `interpreter` | — | отброшено | CORE 0.2 #7; CORE 0.4 interpreter |
| G56 | 15304–16405 | M469-M492 | merge: проверка, раскладка, засев, повтор, метаданные, значения операндов | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G57 | 16409–16863 | M493-M502 | copy и составное значение: общие слоты, источник, копирование группы, метаданные | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G58 | 16869–17144 | M503-M506 | создание Structure получателем fn или sub: данные, проверка, формы | `interpreter` | — | отброшено | CORE §0.2, пункт 8 |
| G59 | 17154–17210 | M507-M511 | системный уровень: ключ, метод, привязка и адрес sys | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G60 | 17213–17421 | M512-M523 | sys check и sys translate: цель, диагностика, открытие трансляции, входы | `translator` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G61 | 17435–17505 | M524 | таблица форм получателей fn, sub, call, fncall на обход | `interpreter` | — | отброшено | BANNED.txt:39 (fncall) |
| G62 | 17510–17521 | M525 | применяется ли записанное значение: вычисляется ли как вызов | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G63 | 17524–17901 | M526-M531 | чтение строкового литерала: форма, байты, значение Array символов | `parser` | — | в очереди | CORE 0.4 parser |
| G64 | 17908–17917 | M532 | описание значения: развёртка группы из одного поля | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G65 | 17923–18516 | M533-M548 | получатели fn и sub: приём, форма, объявление, применение, имя, части | `binding` | — | отброшено | CORE §0.2, пункт 8 |
| G66 | 18521–18586 | M549-M552 | пространство имён обхода: достижение, видимый слот, открытие и закрытие | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G67 | 18590–18694 | M553-M557 | цель рабочей строки, владелец строки, место вызывающего, автозаполнение | `binding` | — | отброшено | CORE 0.2 #7; CORE §4.4 |
| G68 | 18698–19016 | M558-M572 | required, эффект актуала, описанные пары и допуск по описанию | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G69 | 19021–19157 | M573-M580 | перенос выбранного варианта вызова от описательного прохода к выполнению | `binding` | — | отброшено | CORE §4.4 |
| G70 | 19162–19221 | M581-M583 | сгруппированное имя, форма объявления среди аргументов, запись-форма | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B02-Q5.** Рабочие строки кадра (LmxGraphWork, LmxGraphFrame: снимок значения, загрузка, открытие строки, сохраняемый кадр, захват контекста, запись листа в переменную кадра, цель и владелец строки, автозаполнение) несут ли загруженные и изменённые строки, сброс и копирование обратно при возврате (CORE 0.2 #7) или это обычные кадры DATA компонента binding? Решит чтение M39, M52, M117 против контракта кадров DATA (CORE §0.4 binding, interpreter).
- **B02-Q6.** Группа M287-M302 (lmx_graph_construct*) заранее строит значения F из записанных объявлений и проверяет источник. fn и sub отозваны (#8), но проверка составных групп, source_fact и интерфейса источника может служить и Structure без fn. Что из этого остаётся: вся группа discarded по #8 или часть идёт в binding или graph? Решит перечень потребителей lmx_graph_construct вне fn/sub.
- **B02-Q7.** Группы M393-M395 и M435-M457 смешивают запуск получателей call и fncall (отозванные по #8 и BANNED fncall) с запуском обычной Structure по имени, который остаётся в новой модели вызова. Какие функции этого семейства обслуживают только call/fncall (discarded) и какие общий вызов (interpreter или binding)? Решит разбор M435-M457 по полям head и формам.
- **B02-Q8.** Группа M526-M531: распознавание формы строкового литерала (raw, блочный, обычный с escape C99) и значение Array символов во время выполнения. Это чтение литерала при разборе (parser, CORE §0.4 literals) или вычисление значения в interpreter? Решит указание, где в новой линии декодируются escape-последовательности.
- **B02-Q9.** Группа M573-M580 (carry): блок переносит выбранный описательным проходом вариант вызова до выполнения (LmxGraphCarriedCall). Это постоянная карта разрешения имён (CORE 0.2 #5) или временное состояние binding на время одного вызова? Решит указание, живёт ли выбор дольше одного вызова и хранится ли вне графа.

#### `src/l2src/lmx_ids.lm2`

Групп: 5; элементов: 20; перенесено 0, частично 0, в очереди 1, отброшено 4, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 21–23 | M1-M3 | predef-строки заголовка и состояния таблицы идентификаторов | `names` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 24–25 | M4-M5 | включения string и stdlib | `cdoor` | — | в очереди | PORTING.md: OPEN/MAPPED |
| G3 | 29–42 | M6-M7 | затвор таблиц кодов: взять и отдать | `names` | — | отброшено | BANNED.txt:15 (lmx_ids) |
| G4 | 46–73 | M8-M9 | порядок сравнения написаний и признак головы ссылки из одних @ | — | — | отброшено | CORE §0.2, пункт 1 |
| G5 | 77–302 | M10-M20 | числовые коды идентификаторов: рост, выдача, засев, код<->имя, публикация таблицы единицы | `names` | — | отброшено | BANNED.txt:15 (lmx_ids) |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B05-Q3.** lmx_ids_order (compare two spellings) and lmx_ids_all_at (a spelling is only @ characters) work on spellings alone, not on codes. Does names or parser need them (reference head test, canonical string order) or are they dropped with the code table? Settled by whether names/parser keep a spelling order or an @-head test.

#### `src/l2src/lmx_implements.lm2`

Групп: 15; элементов: 175; перенесено 0, частично 0, в очереди 10, отброшено 5, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 4–15 | M1-M12 | predef-строки заголовков прежнего слоя implements | `binding` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 16 | M13 | включение C-заголовков | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G3 | 32–98 | M14-M19 | тип и вид значения по адресу, регистрация области, implements по диапазону арены | `types` | — | отброшено | CORE §0.2, пункт 3 |
| G4 | 129–590 | M20-M27 | вид соответствия, проверка ожидающей строки, подготовка вида, маски | `binding` | — | в очереди | CORE 0.4 binding; kernel-impl 5.2; CORE 0.2 #5 |
| G5 | 596–628 | M28-M31 | имя места как код его написания | `names` | — | отброшено | CORE §0.2, пункт 1 |
| G6 | 637–1942 | M32-M52 | именованный вид, заполнение дыр, разрешённый вид, контракт ссылок, кеш контрактов | `binding` | — | в очереди | CORE 0.4 binding; kernel-impl 5.2; CORE 0.2 #5 |
| G7 | 1972–3001 | M53-M73 | разбор вызываемого: фактические, позиции, именованные формальные, привязка записанных | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G8 | 3003–4674 | M74-M99 | проекция и составление видов соответствия, запись по (value, req), источник | `binding` | — | в очереди | CORE 0.4 binding; kernel-impl 5.2; CORE 0.2 #5 |
| G9 | 4688–5093 | M100-M113 | головы и места вызываемого, именованные места, открытие мест вызова, приём в поле | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G10 | 5095–6068 | M114-M131 | карты и виды: совпадение, обоснование, join, публикация доказанных | `binding` | — | в очереди | CORE 0.4 binding; kernel-impl 5.2; CORE 0.2 #5 |
| G11 | 6074–6789 | M132-M148 | допуск операции и приёма: шаблоны, заголовки, контекст, требования, интерфейс | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G12 | 6796–7179 | M149-M159 | дренаж, регистрация и клон карт, сохранение исполнения, координаты и слот | `binding` | — | отброшено | CORE 0.2 #5; kernel-impl 5.2 |
| G13 | 7185–7240 | M160-M161 | связанные операнды вызываемого | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G14 | 7247–7701 | M162-M172 | слот и индекс кода, цепочка, допуск ребра, достижимость, составление копии | `binding` | — | отброшено | CORE 0.2 #5; kernel-impl 5.2 |
| G15 | 7708–7761 | M173-M175 | часть вызываемого, сравнение throws, место вызываемого | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B10-Q1.** The admission of lmx_implements.lm2 (views, masks, owned_map, correspondence maps, proof/contract tables, composed and joined views, pending rows, all cast through VoidArray) is stored concrete maps of field admission, which CORE 0.2 #5 bans, and VoidArray is BANNED. PORTING-RECONCILIATION rows 72, 127 and 140 queue it for stage 4 (satisfies/implements). Which of these mechanisms survive in binding as admission by satisfies/required/dynamic, and which are dropped with #5? Settled by the stage-4 design of satisfies.

#### `src/l2src/lmx_language_words.lm2`

Групп: 3; элементов: 6; перенесено 0, частично 0, в очереди 2, отброшено 1, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 5–6 | M1-M2 | predef-строки заголовка слов языка | `parser` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 7 | M3 | включение C-заголовка | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G3 | 10–67 | M4-M6 | слова объявления и приёмники языка, различение вызова и объявления по голове | `names` | — | в очереди | CORE 0.4 names; CORE §1 |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B07-Q14.** M4-M6: the words that declare, the other words of the language (control words, receivers, type words) and the head test call or declaration (lmx_language_call_word). In the new line return and end are ordinary names and P0 keeps every Frame as written. Does any table of language words and a call/declaration head test remain, and in which component (parser, binding, expression), or is it dropped? Settled by the ruling on how a head is classified.

#### `src/l2src/lmx_list_owned.lm2`

Групп: 5; элементов: 20; перенесено 0, частично 1, в очереди 2, отброшено 2, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 8–10 | M1-M3 | Подключение заголовков списка, арены и пула через predef: | `records` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 11–16 | M4-M9 | Коды состояния списка и минимальная ёмкость | `records` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G3 | 20–25 | M10 | Тип элемента списка по полному физическому семейству заголовка | `records` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G4 | 27–55 | M11-M13 | Длина, ёмкость и данные списка через заголовок VoidDynamicArray и VoidArray | `records` | — | отброшено | BANNED.txt:29 (VoidArray) |
| G5 | 60–293 | M14-M20 | Рост на половину, создание, добавление, удаление и чтение; в черновике изменение размера и запись ёмкости | `records` | `arrays.lm2:Arrays\arena_item_count\resize`; `arrays.lm2:Arrays\arena_item_capacity_count\put` | частично | PORTING.md: PARTIAL/MAPPED |

#### `src/l2src/lmx_manager.lm2`

Групп: 2; элементов: 12; перенесено 1, частично 0, в очереди 0, отброшено 1, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 1–3 | M1-M3 | Подключение прежних заголовков строками predef: | — (открыто) | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 7–134 | M4-M12 | Менеджер обхода дочерних Thread: init, привязка, добавление, взятие, шаг, круг; в черновике Manager | `thread` | `manager.lm2:Manager` | перенесено | CORE 0.4 thread |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B04-Q11.** Ledger называет компонент manager, которого нет среди 13 компонентов CORE §0.4; черновик держит Manager в manager.lm2 (Manager\item_to_int\init, Manager\item_now\step, Manager\item_ticks_now\run и др.). Это часть thread (обход дочерних Thread) или отдельный компонент? Решит запись в §0.4.

#### `src/l2src/lmx_manager_running.lm2`

Групп: 3; элементов: 15; перенесено 2, частично 0, в очереди 0, отброшено 1, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 1–5 | M1-M5 | Подключение прежних заголовков строками predef: | `thread` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 10–147 | M6-M7 | Дорожка ОС-потока по ветвям os: старт, пауза, объединение, тело; в наброске running_lane.lm2 и platform.lm2 | `thread` | `running_lane.lm2:RunningLane`; `platform.lm2:Platform` | перенесено | CORE 0.4 thread |
| G3 | 149–243 | M8-M15 | Менеджер дорожек: init, add, take, remove, count, step, round, close; в наброске manager_running.lm2 | `thread` | `manager_running.lm2:RunningManager` | перенесено | CORE 0.4 thread |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B09-Q13.** Ledger называет компоненты manager_running и running_lane, которых нет среди 13 компонентов CORE §0.4; черновик держит RunningManager в manager_running.lm2 (init, add, take, remove, count, step, run, close). Это часть thread или отдельный компонент? Решит запись в §0.4 (как Q11 для lmx_manager).
- **B09-Q14.** Ветви os: запуска и объединения ОС-потока (lane_start, lane_join, lane_reap, pause) и тело дорожки в черновике лежат в running_lane.lm2, running_work.lm2 и platform.lm2. Какому компоненту CORE §0.4 принадлежит запуск ОС-потока: thread, cdoor или новому компоненту? Решит запись в §0.4.

#### `src/l2src/lmx_manager_running_lane.lm2`

Групп: 3; элементов: 3; перенесено 2, частично 0, в очереди 0, отброшено 1, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 1 | M1 | Подключение прежних заголовков строками predef: | — (открыто) | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 6–115 | M2 | Дорожка запуска ОС-потока: старт, ожидание, объединение, пауза, идентификатор по ветвям os | `thread` | `running_lane.lm2:RunningLane`; `running_work.lm2:RunningWork`; `platform.lm2:Platform` | перенесено | CORE 0.4 thread |
| G3 | 118–124 | M3 | Рабочий вход потока: типизированный обратный вызов с общим договором входа | `thread` | `running_lane.lm2:RunningLane`; `running_work.lm2:RunningWork`; `platform.lm2:Platform` | перенесено | CORE 0.4 thread |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B04-Q12.** Ledger называет компоненты running_lane, running_work и platform, которых нет среди 13 компонентов CORE §0.4; черновик держит ОС-поток в running_lane.lm2, running_work.lm2 и platform.lm2 (RunningLane\schedule\join, RunningWork\payload\begin, Platform\os\win\carrier\join). Куда отнести запуск ОС-потока: thread, cdoor или новый компонент? Решит запись в §0.4.

#### `src/l2src/lmx_merge_owned.lm2`

Групп: 11; элементов: 47; перенесено 0, частично 0, в очереди 9, отброшено 2, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 4–11 | M1-M8 | Подключение заголовков через predef: | `interpreter` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 12 | M9 | Заголовки C для слияния | `cdoor` | — | в очереди | PORTING.md: OPEN/MAPPED |
| G3 | 23–47 | M10-M11 | Число прямых потомков структуры и сложение ширин без переполнения | `interpreter` | — | в очереди | PORTING.md: OPEN/MAPPED |
| G4 | 53–161 | M12-M16 | Классификация потомков-кода и оставляемая ширина, безопасность замены слота с нативной реализацией | `interpreter` | — | отброшено | CORE §6; CORE 0.2 #3; CORE 0.2 #2 |
| G5 | 168–283 | M17-M21 | Применение пары значений, лексический родитель корня, перенос карты исполнения, приём слота | `interpreter` | — | в очереди | CORE §6; CORE 0.2 #5 |
| G6 | 285–940 | M22 | Построение слияния операндов с картами копирования, профилями и перекрытиями | `interpreter` | — | в очереди | PORTING.md: OPEN/MAPPED |
| G7 | 942–991 | M23-M30 | Варианты входа слияния: used, selected, profiles, qualified, profiled | `interpreter` | — | в очереди | PORTING.md: OPEN/MAPPED |
| G8 | 1003–1124 | M31-M32 | Слияние в готовую цель с профилями и перекрытиями | `interpreter` | — | в очереди | PORTING.md: OPEN/MAPPED |
| G9 | 1133–1349 | M33-M39 | Слияние обходом графа: модель, пары, раскладка результата, карта полей | `interpreter` | — | в очереди | PORTING.md: OPEN/MAPPED |
| G10 | 1355–1464 | M40-M44 | Слияние обходом с выбранным и квалифицированным исходом | `interpreter` | — | в очереди | PORTING.md: OPEN/MAPPED |
| G11 | 1467–1793 | M45-M47 | Построение и запуск слияния обходом, карта слияния в цель | `interpreter` | — | в очереди | PORTING.md: OPEN/MAPPED |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B03-Q10.** Классификация кодовых потомков и безопасность замены нативного слота (lmx_merge_code_child, has_code, keep_child, native_pair_safe; M12-M16): нужна ли новой линии проверка повторного использования нативного кода при merge, если нативный код меняется только явной компиляцией (CORE §8)? Решит ответ автора о границе merge и native.
- **B03-Q11.** Перенос карты исполнения (exec map, implements_register_map; M19, M21) и приём слота при merge: хранится ли в новой линии такая проекция исполнения (PORTING lmx_implements: OPEN) или merge её не несёт? Решит перенос lmx_implements.lm2.

#### `src/l2src/lmx_orphan.lm2`

Групп: 7; элементов: 11; перенесено 2, частично 4, в очереди 0, отброшено 1, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 1–4 | M1-M4 | Подключение заголовков через predef: | `thread` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 7–12 | M5 | Создание реестра осиротевших дочерних Thread владельца | `thread` | `orphan.lm2:Orphan\arena_owner\create` | частично | PORTING.md: PARTIAL/MAPPED |
| G3 | 14–34 | M6-M7 | Счётчики удерживаемых и освобождённых осиротевших | `thread` | `orphan.lm2:Orphan\ledger_to_size_t\count`; `orphan.lm2:Orphan\ledger_to_size_t\reclaimed` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G4 | 36–97 | M8 | Принятие осиротевшего Thread в реестр владельца с резервом места | `thread` | `orphan.lm2:Orphan\ledger_child_now_limit\adopt` | частично | PORTING.md: PARTIAL/MAPPED |
| G5 | 100–125 | M9 | Возврат осиротевшего: закрытие почты, снятие с учёта, освобождение | `thread` | `orphan.lm2:Orphan\owner_now\owner_child\reclaim` | частично | PORTING.md: PARTIAL/MAPPED |
| G6 | 127–167 | M10 | Обслуживание реестра: освобождение завершённых по времени | `thread` | `orphan.lm2:Orphan\owner_now\maintain\else`; `orphan.lm2:Orphan\ledger_now\maintain` | частично | PORTING.md: PARTIAL/MAPPED |
| G7 | 169–185 | M11 | Освобождение реестра при закрытии владельца | `thread` | `orphan.lm2:Orphan\owner\release` | перенесено | PORTING.md: PARTIAL/MAPPED |

#### `src/l2src/lmx_platform.lm2`

Групп: 2; элементов: 4; перенесено 1, частично 0, в очереди 0, отброшено 1, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 1–3 | M1-M3 | Подключение заголовков через predef: | `cdoor` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 10–224 | M4 | Ветви os: win и default для часов, ожидания и дедлайна процесса; в черновике ветви Platform (черновик: platform.lm2, Platform\os\win и Platform\os\default) | `thread` | `platform.lm2:Platform`; `process_deadline.lm2:ProcessDeadline` | перенесено | CORE 0.4 thread |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B03-Q12.** Какой компонент CORE §0.4 держит платформенный слой (часы, ожидание, старт carrier, дедлайн процесса; в черновике platform.lm2)? Ни один из 13 компонентов не назван; ближайшие thread и cdoor. Решит запись в CORE §0.4 или решение автора.

#### `src/l2src/lmx_pool.lm2`

Групп: 9; элементов: 29; перенесено 0, частично 1, в очереди 3, отброшено 5, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 45–46 | M1-M2 | predef-строки заголовков пула и индекса | `arena` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 47 | M3 | включение C-заголовков | `cdoor` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G3 | 57–110 | M4-M8 | пересчёт байтов чанка в клетки по шагу типизированного пула | `arena` | — | отброшено | CORE §0.2, пункт 3 |
| G4 | 116–239 | M9 | добавление чанка в арену и запись его интервала | `arena` | `arena.lm2:Arena\arena_chunk\add` | частично | PORTING.md: PARTIAL/MAPPED |
| G5 | 243–409 | M10-M14 | типизированный пул: открытие, освобождение, выдача клетки и n клеток | `arena` | — | отброшено | CORE §0.2, пункт 3 |
| G6 | 413–677 | M15-M22 | полезная нагрузка записи, создание хранилища, записи Array и Structure, лист, пул над интервалом | `records` | — | в очереди | CORE 0.4 records; CORE 0.2 #3 |
| G7 | 681–709 | M23-M25 | запечатывание пула профиля и счётчик выданных клеток | `arena` | — | отброшено | CORE §0.2, пункт 3 |
| G8 | 718–732 | M26 | описание Array со встроенным VoidArray в заголовке | `records` | — | отброшено | CORE §0.2, пункт 4 |
| G9 | 740–807 | M27-M29 | цепочка чанков массива: голова, чанк по адресу, исключение чанка | `arena` | — | в очереди | PORTING.md: PARTIAL/MAPPED |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B10-Q6.** M15-M22 (record payload start, make_storage, take_array_record, take_struct_record, make_leaf, pool_over) build records and Array storage out of typed pools; the pool as carrier is banned by CORE 0.2 #3, but the duties (record writer, Array backing storage, interval registration) belong to records/arena. Which draft methods take over each duty (Records\..., Arrays\..., Arena\...)? Settled by the PORTING row for lmx_pool (PARTIAL/MAPPED lists only the chunk part and TypeRef writing).

#### `src/l2src/lmx_post.lm2`

Групп: 14; элементов: 33; перенесено 10, частично 0, в очереди 1, отброшено 3, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 1–6 | M1-M6 | predef-строки заголовков почтового ящика | `thread` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 7 | M7 | включение C-заголовка | `cdoor` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G3 | 57–74 | M8-M9 | чтение данных и ёмкости кольца входящих из нативного заголовка | `thread` | — | отброшено | CORE §0.2, пункт 4 |
| G4 | 77–86 | M10 | запись указателя данных кольца входящих | `thread` | `post.lm2:Post\arena_box_to_int\open`; `post.lm2:Post\box_to_int\grow`; `post.lm2:Post\arena_box_to_int\close` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G5 | 89–108 | M11-M12 | запись длины и ёмкости кольца в нативный заголовок | `thread` | — | отброшено | CORE §0.2, пункт 4 |
| G6 | 112–203 | M13-M15 | вход и выход монитора ящика, рост кольца входящих | `thread` | `post.lm2:Post\box_to_int\enter`; `post.lm2:Post\box_to_int\leave`; `post.lm2:Post\box_to_int\grow` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G7 | 209–249 | M16 | снимок входящих в массив LMX у вызывающего | `thread` | `post.lm2:Post\arena_box_parent\inbox` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G8 | 252–260 | M17 | допуск адреса письма по типу получателя | `thread` | `post.lm2:Post\arena_target_to_int\check` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G9 | 266–342 | M18-M20 | узел очереди, создание ящика, таблица API | `thread` | `post.lm2:Post\arena_box_to_ref_lmx\take_nodes`; `post.lm2:Post\arena\create`; `post.lm2:Post\API` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G10 | 351–461 | M21-M22 | приём письма в очередь с донором арены | `thread` | `post.lm2:Post\arena_box_target_donor\accept\else`; `post.lm2:Post\arena_box_target_queue\call` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G11 | 471–579 | M23-M26 | взятие письма из входящих с присоединением донора, счёт | `thread` | `post.lm2:Post\arena_box_to_ref_lmx\take_receive`; `post.lm2:Post\box_queue_to_ref_lmx\call`; `post.lm2:Post\box_queue_to_size_t\call`; `post.lm2:Post\box_to_size_t\inbox` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G12 | 586–627 | M27-M28 | публикация и отмена исходящих писем на границе хода | `thread` | `post.lm2:Post\box_to_int\publish\else`; `post.lm2:Post\box_to_int\discard` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G13 | 632–686 | M29 | закрытие ящика с освобождением кольца | `thread` | `post.lm2:Post\arena_box_to_int\close` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G14 | 693–824 | M30-M33 | курсор по входящим: открытие, следующее, взятие с донором, закрытие | `thread` | `post.lm2:Post\arena_box_to_ref_lmx\open`; `post.lm2:Post\cursor_to_ref_lmx\next`; `post.lm2:Post\arena_cursor\take\else`; `post.lm2:Post\cursor_to_int\close` | перенесено | PORTING.md: PARTIAL/MAPPED |

#### `src/l2src/lmx_process_deadline.lm2`

Групп: 2; элементов: 5; перенесено 1, частично 0, в очереди 0, отброшено 1, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 1–2 | M1-M2 | predef-строки заголовков срока процесса | `thread` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 7–14 | M3-M5 | взвод и снятие срока, тело наблюдения срока процесса | `thread` | `process_deadline.lm2:ProcessDeadline\arena_deadline\arm`; `process_deadline.lm2:ProcessDeadline\item\disarm`; `process_deadline.lm2:ProcessDeadline\payload\watch` | перенесено | PORTING.md: PARTIAL/MAPPED |

#### `src/l2src/lmx_range.lm2`

Групп: 7; элементов: 40; перенесено 0, частично 1, в очереди 1, отброшено 5, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 33–36 | M1-M4 | Подключение прежних заголовков строками predef: | `arena` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 37 | M5 | Подключение заголовков C строкой include: | `cdoor` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G3 | 46–110 | M6-M11 | Запросы по числовому коду типа: основа, ссылочная ячейка, неизменяемость, элемент | `types` | — | отброшено | CORE §0.2, пункт 1 |
| G4 | 115–123 | M12 | Барьер точной записи по типу, найденному через диапазон адресов | `arena` | — | отброшено | CORE §0.2, пункт 3 |
| G5 | 125–316 | M13-M18 | Индекс интервалов арены: резерв, добавление, снятие; новый ход оставляет только принадлежность | `arena` | `arena.lm2:Arena\arena\unindex`; `arena.lm2:Arena\arena\reindex`; `arena.lm2:Arena\arena_address\owns_address` | частично | PORTING.md: PARTIAL/MAPPED |
| G6 | 326–676 | M19-M35 | Тип, пул, шаг и профиль по адресу через диапазон: классификация записей индекса | `arena` | — | отброшено | CORE §0.2, пункт 3 |
| G7 | 683–804 | M36-M40 | Импорт запечатанных диапазонов чужой арены: выбор, профиль, вид источника, снятие | — | — | отброшено | CORE 0.2 #3; author 2026-12-06 |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B04-Q13.** M36-M40 импортируют запечатанные диапазоны чужой арены в таблицу диапазонов (профили, вид источника). В новой линии нет адресного индекса типов, а ledger оставляет import открытым. Чем заменяется видимость запечатанных массивов другой арены: attach донора (arena) или импорт в interpreter? Решит правило импорта в CORE.

#### `src/l2src/lmx_reparent.lm2`

Групп: 26; элементов: 41; перенесено 13, частично 1, в очереди 1, отброшено 11, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 4–9 | M1-M6 | predef-строки заголовков reparent и смежных модулей | `graph` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 10 | M7 | включения string и stdlib | `cdoor` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G3 | 14–51 | M8 | поиск корней запечатанных профилей по диапазону | `graph` | — | отброшено | CORE §0.2, пункт 3 |
| G4 | 56–62 | M9 | проверка, что удерживаемая ветвь не ссылается на старый адрес | `graph` | `retention.lm2:Retention\arena_branch\check` | частично | PORTING.md: PARTIAL/MAPPED |
| G5 | 64–76 | M10 | видимость владельца из предложенной цепочки родителей | `graph` | `reparent.lm2:Reparent\home_moved_view_proposed_external_prepare\context\context_subject\context_subject_todo_value_place\context_item_value\find` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G6 | 78–94 | M11-M12 | очередь рёбер правки и их освобождение; рёбра лежат в scratch-арене наброска | `graph` | `reparent.lm2:Reparent\arena_items_value\append`; `reparent.lm2:Reparent\home_moved_view_proposed_external_prepare\scratch_moved_proposed_home_view_external\create` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G7 | 98–152 | M13-M18 | чтение и запись companion-ячеек и носителей слота по типу пула | `graph` | — | отброшено | CORE §0.2, пункт 3 |
| G8 | 157–190 | M19 | носитель слота и проверка принадлежности домашнему интервалу | `graph` | `retention.lm2:Retention\arena_address_count\inside`; `reparent.lm2:Reparent\home_moved_view_proposed_external_prepare\context\context_subject\scan` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G9 | 192–240 | M20-M21 | запись ребра правки (место, до, после, владелец) без дубликатов | `graph` | `reparent.lm2:Reparent\home_moved_view_proposed_external_prepare\context\context_subject\context_subject_todo_value_place\context_owner_place_before\append` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G10 | 244–433 | M22 | предпроверка графа перед переносом: чужая ветвь выбирается по владельцу | `graph` | `reparent.lm2:Reparent\home_moved_view_proposed_external_prepare\context\context_subject\scan`; `reparent.lm2:Reparent\home_moved_view_proposed_external_prepare\context\context_subject\context_subject_todo_value_place\follow` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G11 | 435–516 | M23 | обход переносимого поддерева и отказы цикла, корня исполнения | `graph` | `reparent.lm2:Reparent\home_moved_view_proposed_external_prepare\context\context_subject\scan` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G12 | 518–563 | M24-M25 | потерянные профили и расширение носителей до неподвижной точки профилей | `graph` | — | отброшено | CORE §0.2, пункт 3 |
| G13 | 565–609 | M26 | расширение набора копирования: значение с владельцем вне цепочки копируется | `graph` | `reparent.lm2:Reparent\home_moved_view_proposed_external_prepare\context\context_subject\context_subject_todo_value_place\follow` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G14 | 611–650 | M27 | выбор корней копирования из набора | `thread` | — | отброшено | ruling R5 |
| G15 | 652–689 | M28 | импорт профилей в вид источника | `graph` | — | отброшено | CORE §0.2, пункт 3 |
| G16 | 691–751 | M29 | вид источника как аргумент с проверкой канонического контекста | `graph` | `reparent.lm2:Reparent\home_moved_view_proposed_external_prepare\run` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G17 | 756–790 | M30 | маршрут недостающего профиля | `graph` | — | отброшено | CORE §0.2, пункт 3 |
| G18 | 794–890 | M31-M32 | копия набора в scratch и её освобождение вместе с ареной | `graph` | `reparent.lm2:Reparent\home_moved_view_proposed_external_prepare\context\context_arena_transfer\build`; `reparent.lm2:Reparent\home_moved_view_proposed_external_prepare\scratch_moved_proposed_home_view_external\create` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G19 | 896–966 | M33 | квалификация копии: порядок и запечатывание профилей | `graph` | — | отброшено | CORE §0.2, пункт 3 |
| G20 | 971–1068 | M34-M35 | правки слотов копии и освобождение записей правок | `graph` | `reparent.lm2:Reparent\home_moved_view_proposed_external_prepare\context\context_subject\context_subject_todo_value_place\context_owner_place_before\append`; `reparent.lm2:Reparent\home_moved_view_proposed_external_prepare\context\context_arena_transfer\build` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G21 | 1073–1092 | M36 | снятие временных импортов профилей | `graph` | — | отброшено | CORE §0.2, пункт 3 |
| G22 | 1094–1200 | M37 | публикация копии: присоединение арены и запись слотов | `graph` | `reparent.lm2:Reparent\home_moved_view_proposed_external_prepare\context\context_arena_transfer\publish`; `ownership.lm2:Ownership\destination_source_to_int\attach` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G23 | 1204–1211 | M38 | пробный проход набора копирования для повтора с профилями | `graph` | — | отброшено | CORE §0.2, пункт 3 |
| G24 | 1216–1267 | M39 | подготовка переноса: все-или-ничего, эффекты только при публикации | `graph` | `reparent.lm2:Reparent\home_moved_view_proposed_external_prepare\context\perform`; `reparent.lm2:Reparent\child_proposed\prepare`; `reparent.lm2:Reparent\home_moved_view_proposed_external_prepare\run` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G25 | 1269–1289 | M40 | закрытие набора копирования циклом недостающих профилей | `graph` | — | отброшено | CORE §0.2, пункт 3 |
| G26 | 1291–1296 | M41 | предпроверка переноса дочернего Thread | `graph` | `reparent.lm2:Reparent\child_proposed\preflight`; `reparent.lm2:Reparent\home_moved_view_proposed_external_prepare\context\subjects` | перенесено | PORTING.md: PARTIAL/MAPPED |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B05-Q4.** lmx_reparent_selected_roots: ruling R5 (RECONCILIATION-RULINGS.md#r5) drops it (no caller in the draft), but no CORE 0.2 bullet or BANNED identifier names it, so disposition discarded has no basis. Confirm drop and the basis to cite.

#### `src/l2src/lmx_root.lm2`

Групп: 16; элементов: 67; перенесено 0, частично 13, в очереди 2, отброшено 1, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 1–32 | M1-M21 | Подключение заголовков через predef: | `thread` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 33 | M22 | Подключение C-заголовков stdlib, string, stdint | `cdoor` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G3 | 43–239 | M23-M25 | Открытие корня R0: откат при отказе, открытие и открытие под граф | `thread` | `executor.lm2:Executor\chunk_size_turn_limit_close_limit\open` | частично | PORTING.md: PARTIAL/MAPPED |
| G4 | 246–338 | M26-M28 | Ход корня и цикл с одним чтением часов | `thread` | `executor.lm2:Executor\item_entry_ticks_now\step` | частично | PORTING.md: PARTIAL/MAPPED |
| G5 | 343–360 | M29-M30 | Создание корня с профилем и без | `thread` | `executor.lm2:Executor\chunk_size_turn_limit_close_limit\open` | частично | PORTING.md: PARTIAL/MAPPED |
| G6 | 378–436 | M31-M33 | Надзор за миром, поддержание корня, проверка зависания по расписанию | `thread` | `executor.lm2` | частично | CORE 0.4 thread |
| G7 | 440–485 | M34-M37 | Приём осиротевших, пределы закрытия и удержания, обслуживание сирот | `thread` | `orphan.lm2:Orphan\ledger_child_now_limit\adopt`; `orphan.lm2:Orphan\ledger_now\maintain`; `orphan.lm2:Orphan\owner_now\maintain` | частично | PORTING.md: PARTIAL/MAPPED |
| G8 | 493–597 | M38-M39 | Закрытие корня и отчёт о закрытии с присоединёнными арен | `thread` | `executor.lm2:Executor\item_to_int\close` | частично | PORTING.md: PARTIAL/MAPPED |
| G9 | 600–647 | M40-M47 | Доступ к сообщению, Thread, арене, службе, менеджеру, сиротам, часам и состоянию корня | `thread` | `executor.lm2:Executor\item_to_ref_ExecutorFields\fields` | частично | PORTING.md: PARTIAL/MAPPED |
| G10 | 666–844 | M48-M54 | Отчёт о ячейках арены: список пулов, содержание, смещение, ссылки, ячейки | `thread` | — | в очереди | CORE 0.4 thread; CORE 0.2 #3 |
| G11 | 847–906 | M55-M57 | Выход, решённый хостом: запись кода и текстов, отказ запуска | `thread` | `executor_mail.lm2:ExecutorMail\item_out_err_code\payload_out_err\write`; `executor_mail.lm2:ExecutorMail\item_code_output_output_count_error_error_count\send` | частично | PORTING.md: PARTIAL/MAPPED |
| G12 | 919–1073 | M58-M60 | Хост запуска: построение письма запуска, приём ответа, вход хоста | `thread` | `executor_mail.lm2:ExecutorMail\item_argc_argv\post`; `executor_mail.lm2:ExecutorMail\item_out_err_code\take` | частично | PORTING.md: PARTIAL/MAPPED |
| G13 | 1077–1248 | M61-M63 | Запуск программы: результат с перехватом хода и обёртки | `thread` | `executor.lm2:Executor\item_entry\run` | частично | PORTING.md: PARTIAL/MAPPED |
| G14 | 1252–1361 | M64-M65 | Модель выхода и допуск письма-выхода по отправителю и коду | `thread` | `executor_mail.lm2:ExecutorMail\item_out_err_code\arena_graph_sender\exit`; `executor_mail.lm2:ExecutorMail\item_out_err_code\arena_graph_sender\arena_item\valid` | частично | PORTING.md: PARTIAL/MAPPED |
| G15 | 1368–1395 | M66 | Платформенные текущий каталог и создание каталога по os | `thread` | `platform.lm2:Platform` | частично | CORE 0.4 thread |
| G16 | 1397–1448 | M67 | Настройки запуска: текущий каталог, профиль, байты пути | `thread` | `executor_mail.lm2:ExecutorMail\item_argc_argv\arena_sender_argc_argv_environment\create` | частично | PORTING.md: PARTIAL/MAPPED |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B08-Q16.** supervise_world, keepalive, hung (M31-M33) следят за миром по записи его ячейки и сторожевому расписанию корня. В черновике есть ProcessDeadline (arm, disarm, watch), но тот же ли это механизм, из текста не видно. Неясно, соответствуют ли они ProcessDeadline или нужны отдельно, и какому компоненту принадлежат. Решит сверка с process_deadline.lm2 и CORE §7 о сторожевом таймере хода.
- **B08-Q17.** lmx_root_report_* и lmx_root_report (M48-M54) печатают отчёт о ячейках арены (пулы, смещения, ссылки) при закрытии корня. Неясно, входит ли такой отчёт в новое ядро (в каком компоненте) или это отладочная проверка вне ядра. Решит указание автора или список выходов закрытия корня в CORE §7.
- **B08-Q18.** lmx_root_os_cwd и lmx_root_os_mkdir (M66) дают текущий каталог и создание каталога в ветвях os win и default. Ни один из 13 компонентов CORE §0.4 не держит платформенный слой; в черновике Platform не содержит ни cwd, ни mkdir. Решит указание, какой компонент владеет ОС-службами (thread, cdoor или отдельный слой Platform), или ссылка на его строку в CORE.

#### `src/l2src/lmx_schedule.lm2`

Групп: 2; элементов: 5; перенесено 1, частично 0, в очереди 0, отброшено 1, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 1 | M1 | Подключение заголовка через predef: | `thread` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 4–36 | M2-M5 | Запись расписания: создание, ожидание, тик с пределом, чтение состояния | `thread` | `schedule.lm2:Schedule\arena_owner_limit\create`; `schedule.lm2:Schedule\item_now\wait`; `schedule.lm2:Schedule\item_now\tick`; `schedule.lm2:Schedule\item_to_int\read`; `schedule.lm2:Schedule\state` | перенесено | PORTING.md: PARTIAL/MAPPED |

#### `src/l2src/lmx_scratch.lm2`

Групп: 4; элементов: 8; перенесено 0, частично 0, в очереди 0, отброшено 4, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 12–14 | M1-M3 | predef-строки заголовков хранилища временных кадров | `arena` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 16–95 | M4-M5 | открытие хранилища и выдача байт из типизированного пула scratch | `arena` | — | отброшено | CORE §0.2, пункт 3 |
| G3 | 97–123 | M6-M7 | метка хранилища и откат хвоста до метки | `arena` | — | отброшено | CORE §0.2, пункт 3 |
| G4 | 125–138 | M8 | закрытие хранилища и возврат цепочки пула | `arena` | — | отброшено | CORE §0.2, пункт 3 |

#### `src/l2src/lmx_service.lm2`

Групп: 12; элементов: 24; перенесено 10, частично 0, в очереди 1, отброшено 1, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 1–3 | M1-M3 | Подключение заголовков через predef: | `thread` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 4 | M4 | Подключение C-заголовков stdlib, string, stdint | `cdoor` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G3 | 8–59 | M5-M10 | Доступ к полям реестра: данные, длина и ёмкость строк, чтение и запись | `thread` | `layout.lm2:layout\ServiceFields`; `layout.lm2:layout\ServiceEntryFields`; `service.lm2:Service\service_to_ref_ServiceFields\fields` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G4 | 62–70 | M11-M12 | Порядок адресов реестра и сравнение | `thread` | `service.lm2:Service\service_address_to_size_t\left_right\order` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G5 | 72–90 | M13 | Резерв места строк реестра | `thread` | `service.lm2:Service\arena_service_need\reserve` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G6 | 92–109 | M14-M16 | Открытие реестра, число строк, строка по индексу | `thread` | `service.lm2:Service\service_to_int\open`; `service.lm2:Service\service_to_size_t\count`; `service.lm2:Service\service_index\at` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G7 | 111–127 | M17 | Бинарный поиск места адреса в упорядоченном реестре | `thread` | `service.lm2:Service\service_address_to_size_t\lower` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G8 | 129–183 | M18-M20 | Открытие места, закрытие щели и регистрация цели | `thread` | `service.lm2:Service\arena_service_target_target_arena\place`; `service.lm2:Service\arena_service_target_target_arena\register`; `service.lm2:Service\arena_service_target_target_arena\registrable` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G9 | 185–196 | M21 | Поиск цели по адресу в реестре | `thread` | `service.lm2:Service\service_address_to_ref_lmx\find` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G10 | 198–237 | M22 | Отправка письма цели по адресу службы | `thread` | `service.lm2:Service\service_address_letter_letter_arena\post` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G11 | 239–263 | M23 | Снятие цели с регистрации | `thread` | `service.lm2:Service\service_target\unregister` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G12 | 265–276 | M24 | Освобождение реестра службы | `thread` | `service.lm2:Service\service_to_int\release` | перенесено | PORTING.md: PARTIAL/MAPPED |

#### `src/l2src/lmx_settle.lm2`

Групп: 5; элементов: 9; перенесено 1, частично 3, в очереди 0, отброшено 1, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 1–5 | M1-M5 | Подключение заголовков через predef: | `thread` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 9–14 | M6 | Готовность Thread к закрытию: флаги и закрытие почты раньше членства | `thread` | `settle.lm2:Settle\item\ready` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G3 | 16–78 | M7 | Закрытие одного уровня: почта, дедлайн, передача арены владельцу | `thread` | `settle.lm2:Settle\item_arena_deadline\one_level` | частично | PORTING.md: PARTIAL/MAPPED |
| G4 | 80–152 | M8 | Урегулирование одного ребёнка: присоединение арены, присоединение lane и службы | `thread` | `settle.lm2:Settle\parent_parent_arena_child_now\one` | частично | PORTING.md: PARTIAL/MAPPED |
| G5 | 154–189 | M9 | Обход детей с возобновлением по ребёнку | `thread` | `settle.lm2:Settle\item_arena_now\children` | частично | PORTING.md: PARTIAL/MAPPED |

#### `src/l2src/lmx_source_names.lm2`

Групп: 7; элементов: 23; перенесено 0, частично 1, в очереди 1, отброшено 5, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 14–17 | M1-M4 | Подключение прежних заголовков строками predef: | `names` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 18 | M5 | Подключение C-заголовков | `cdoor` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G3 | 22–83 | M6-M9 | Строки LmxSourceName: поиск локальной строки по месту и порту, код имени | `names` | — | отброшено | BANNED.txt:21 (LmxSourceName) |
| G4 | 87–157 | M10-M14 | Постоянные таблицы свойств места: модель, использования, места, закрытость | `binding` | — | отброшено | CORE §0.2, пункт 5 |
| G5 | 160–226 | M15-M20 | Имя места как строка слота: подготовка до публикации, публикация, отмена, запись | `names` | `names.lm2:Names\arena_slot_bytes_count\bind`; `names.lm2:Names\arena_slot\lookup` | частично | PORTING.md: PARTIAL/MAPPED |
| G6 | 230–333 | M21-M22 | Сброс строк имён диапазона и разметка слабых ключей при сборке | `names` | — | отброшено | BANNED.txt:21 (LmxSourceName) |
| G7 | 339–352 | M23 | Таблица вызываемого, объявленного в месте | `binding` | — | отброшено | CORE §0.2, пункт 5 |

#### `src/l2src/lmx_thread.lm2`

Групп: 21; элементов: 61; перенесено 16, частично 2, в очереди 0, отброшено 3, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 4–20 | M1-M14 | predef-строки заголовков Thread, ящика, часов и срока | `thread` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 47–49 | M15 | текущий Thread как ячейка потока | `thread` | `thread.lm2:Thread\ref_lmx\current`; `thread_tls.lm2:tls` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G3 | 51–143 | M16-M17 | создание записи Thread и таблица API | `thread` | `thread.lm2:Thread\arena_graph_limit\create`; `thread.lm2:Thread\API` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G4 | 145–149 | M18 | таблица API почты Thread | `thread` | `thread_mail.lm2:ThreadMail\API` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G5 | 151–169 | M19-M21 | арена, родитель и служба Thread | `thread` | `thread.lm2:Thread\item_to_ref_KernelArena\arena`; `thread.lm2:Thread\item_to_ref_lmx\parent`; `thread.lm2:Thread\item_to_ref_lmx\service` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G6 | 175–263 | M22-M28 | список дочерних Thread: привязка, открытие, число, элемент, менеджер | `thread` | `thread.lm2:Thread\arena_graph_limit_view\arena_item\children_open`; `thread.lm2:Thread\item_to_ref_lmx\children`; `thread.lm2:Thread\item_to_size_t\count`; `thread.lm2:Thread\item_index\at`; `thread.lm2:Thread\item_to_ref_lmx\manager` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G7 | 270–295 | M29-M30 | открытие очереди шага дочерних и признак живой ячейки | `thread` | `thread.lm2:Thread\arena_graph_limit_view\arena_item\scheduler_open`; `thread.lm2:Thread\item_to_ref_lmx\schedule` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G8 | 297–374 | M31-M33 | проверка, добавление и снятие дочернего Thread | `thread` | `thread.lm2:Thread\parent_child\contains`; `thread.lm2:Thread\arena_parent_child\add`; `thread.lm2:Thread\parent_child\remove` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G9 | 380–471 | M34-M37 | перенос дочернего к новому родителю; входы sys adopt и independent ходока | `thread` | `thread.lm2:Thread\child_parent\move` | частично | PORTING.md: PARTIAL/MAPPED |
| G10 | 473–493 | M38-M39 | первый и следующий дочерний Thread | `thread` | `thread.lm2:Thread\item_to_ref_lmx\first`; `thread.lm2:Thread\item_to_ref_lmx\next` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G11 | 498–533 | M40-M43 | почта Thread: приём с донором, взятие, число, закрытие | `thread` | `thread_mail.lm2:ThreadMail\arena_item_target_donor_queue\accept`; `thread_mail.lm2:ThreadMail\item_queue_to_ref_lmx\take`; `thread_mail.lm2:ThreadMail\item_queue_to_size_t\count`; `thread_mail.lm2:ThreadMail\arena_item\close` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G12 | 535–621 | M44-M46 | признак работы, вход и выход Thread в ход | `thread` | `thread.lm2:Thread\item_to_int\running`; `thread.lm2:Thread\item_to_int\enter`; `thread.lm2:Thread\item_to_int\leave` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G13 | 634–771 | M47-M48 | вход native-метода под границей хода и ход Thread | `thread` | `thread.lm2:Thread\item_entry\dispatch`; `thread.lm2:Thread\item_entry_now\turn` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G14 | 783–785 | M49 | чтение признака цикла; ноль не сигнал остановки | `thread` | — | отброшено | ruling R5 |
| G15 | 787–851 | M50 | ответ дочерним на опросе границы хода | `thread` | `thread.lm2:Thread\item_now\poll_children\else` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G16 | 870–912 | M51-M53 | запрос остановки и срок закрытия с публикацией | `thread` | `thread.lm2:Thread\item_now_deadline\request`; `thread.lm2:Thread\item_now_deadline\item_deadline\publish` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G17 | 928–969 | M54 | закрытие Thread по сроку | `thread` | `thread.lm2:Thread\item_now\close` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G18 | 979–1003 | M55-M56 | конец дорожки и остановка дочерних | `thread` | `thread.lm2:Thread\item_to_int\lane_ended`; `thread.lm2:Thread\item_now_deadline\children` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G19 | 1009–1013 | M57 | пустой завершающий хук драйвера | `thread` | — | отброшено | ruling R5 |
| G20 | 1015–1039 | M58-M59 | выход и отказ на опросе сообщения | `thread` | `thread.lm2:Thread\int\escape`; `thread.lm2:Thread\int\abort` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G21 | 1045–1133 | M60-M61 | взятие письма и приём по implements в ходоке | `thread` | `thread_mail.lm2:ThreadMail\item\take`; `thread_mail.lm2:ThreadMail\arena_item_model_admit_result\select` | частично | PORTING.md: PARTIAL/MAPPED |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B07-Q15.** lmx_thread_cycle_reading (M49, reading of a cycle mark; zero is not a kill signal) and lmx_thread_finish (M57, an intended no-op terminal hook of the driver) have no draft path and no CORE 0.2 bullet or BANNED identifier as a basis. Confirm that both are dropped (no caller in the draft, as for the wrappers of lmx_turn) and the basis to cite.

#### `src/l2src/lmx_turn.lm2`

Групп: 4; элементов: 10; перенесено 2, частично 0, в очереди 0, отброшено 2, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 1–5 | M1-M5 | predef-строки заголовков хода, почты, потомков, сборки, часов | `thread` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 8–15 | M6 | исход конца хода: успех, провал, недействителен | `thread` | `turn.lm2:Turn\item_now_body_status\item_to_int\successful` | перенесено | PORTING.md: PARTIAL/MAPPED |
| G3 | 17–24 | M7-M9 | тонкие обёртки хода: чтение цикла, конец хода, отказ границы | `thread` | — | отброшено | ruling R5 |
| G4 | 26–102 | M10 | конец хода: публикация или сброс подготовленного до смены почтового ящика | `thread` | `turn.lm2:Turn\item_now_body_status\finish` | перенесено | PORTING.md: PARTIAL/MAPPED |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B05-Q5.** lmx_turn_cycle_reading, lmx_turn_end, lmx_turn_boundary_fail: wrappers dropped by ruling R5 (no caller in the draft), with no CORE 0.2 bullet or BANNED identifier as basis. Confirm drop and the basis to cite.

#### `src/l2src/lmx_types.lm2`

Групп: 27; элементов: 120; перенесено 0, частично 6, в очереди 13, отброшено 8, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 35–42 | M1-M8 | predef-строки заголовков типов, арены, графа | `types` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 43–46 | M9-M12 | включения C-заголовков | `cdoor` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G3 | 49–62 | M13-M14 | затвор таблицы типов: взять и отдать | `types` | — | отброшено | author 2026-12-06 |
| G4 | 67–483 | M15-M38 | таблица типов по целым кодам: хеши, строки, поиск, выдача кода, откат | `types` | — | отброшено | CORE §0.2, пункт 1 |
| G5 | 488–550 | M39-M41 | общая голова описания: размер, выравнивание, вид полезной нагрузки, описания фиксированных типов | `types` | `types.lm2:Types\arena_to_int\arena_meta_size_pointer_structure_character_integer_unsigned_integer_long_integer_real_characters_absent_size_message_thread_type\build`; `types.lm2:Types\item\bytes`; `types.lm2:Types\item\alignment` | частично | PORTING.md: PARTIAL/MAPPED |
| G6 | 555–622 | M42-M48 | строки примитивного профиля: имя, размер, выравнивание, равные поля, ширина | `types` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G7 | 625–723 | M49-M52 | текстовое, системное и отсутствующее описание, строки начальной загрузки семейства | `types` | `types.lm2:Types\arena_to_int\arena_meta_size_pointer_structure_character_integer_unsigned_integer_long_integer_real_characters_absent_size_message_thread_type\build`; `types.lm2:Types\arena_item\absent` | частично | PORTING.md: PARTIAL/MAPPED |
| G8 | 729–862 | M53-M58 | описания C-двери (c.X): имя, каноническое описание, строки, ссылки начальной загрузки | `cdoor` | — | в очереди | CORE 0.4 cdoor |
| G9 | 865–882 | M59-M60 | готовность семейства при первом запросе и каноническая строка описания | `types` | `types.lm2:Types\arena_to_int\start`; `types.lm2:Types\arena_canonical\start` | частично | PORTING.md: PARTIAL/MAPPED |
| G10 | 886–951 | M61-M62 | таблица преобразований направленных пар TYPE и поиск пары | `types` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G11 | 953–1047 | M63-M67 | описание по целому коду типа, видимость строки, поле по строке, c-описание | `types` | — | отброшено | CORE §0.2, пункт 1 |
| G12 | 1051–1059 | M68 | описание отсутствия (uninit) строки как одного TypeRef | `records` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G13 | 1064–1074 | M69 | номер строки по описанию | `types` | — | отброшено | CORE §0.2, пункт 1 |
| G14 | 1081–1145 | M70-M73 | чтение интернированных описаний: элемент, строка ссылки, плоская база, видимость | `types` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G15 | 1154–1328 | M74-M75 | описание и интернирование полного требования: конструктор, глубина, оси, элемент | `types` | `types.lm2:Types\arena_family_bytes_alignment_target_shape_requirements\intern`; `types.lm2:Types\arena_family_bytes_alignment_target_shape_requirements\canonical\intern`; `types.lm2:Types\arena_element_axes\intern` | частично | PORTING.md: PARTIAL/MAPPED |
| G16 | 1333–1460 | M76-M79 | описания указателя и массива над элементом | `types` | `types.lm2:Types\arena_element_axes\intern`; `types.lm2:Types\arena_item\pointer` | частично | PORTING.md: PARTIAL/MAPPED |
| G17 | 1465–1498 | M80 | описание модели-Структуры как полного требования | `types` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G18 | 1504–1575 | M81-M82 | разбор описания на конструктор, счёт, оси и элемент | `types` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G19 | 1579–1736 | M83-M92 | чтение головы описания: размер, выравнивание, вид, элемент массива, отсутствие | `types` | `types.lm2:Types\item\bytes`; `types.lm2:Types\item\alignment`; `types.lm2:Types\arena_item\absent`; `types.lm2:Types\arena_item\pointer` | частично | PORTING.md: PARTIAL/MAPPED |
| G20 | 1739–1797 | M93-M97 | описания видов записи, ссылки-связи, вычисляемого TYPE, квадратного массива, массива адресов | `types` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G21 | 1805–1878 | M98 | допуск описания требованием по рангу и осям | `binding` | — | в очереди | CORE 0.4 binding |
| G22 | 1881–1915 | M99-M100 | описание объявления над головой и разыменование описания указателя | `types` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G23 | 1918–1993 | M101-M103 | строки над снятой моделью в проходе и обход моделей арены | `types` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G24 | 1997–2115 | M104-M107 | плоские части описания через базовый код и тип по диапазону | `types` | — | отброшено | CORE §0.2, пункт 3 |
| G25 | 2119–2129 | M108 | объявленное место указателя или модели без значения как запись TypeRef | `records` | — | в очереди | PORTING.md: PARTIAL/MAPPED |
| G26 | 2132–2146 | M109 | чтение TypeRef-префикса точной записи типизированного пула | `types` | — | отброшено | CORE §0.2, пункт 3 |
| G27 | 2150–2398 | M110-M120 | целые коды типов: интернирование, свойства строки, контрольная точка, откат, забывание, присоединение, обход | `types` | — | отброшено | CORE §0.2, пункт 1 |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B05-Q6.** lmx_types_enter/leave take the one gate of the type table. PORTING lists Gate\place\enter and Gate\place\leave for lmx_types but the draft has no Gate group, and the author's rule says no locks in arenas. Does the new type table need a gate at all, and where does it live? Settled by the draft or ruling on shared tables.
- **B05-Q7.** lmx_types M53-M58 (c_name, canonical_of, bootstrap_door(s), free_rows, bootstrap_references) build the descriptions of the C door (c.X rows). Is this types (system descriptions) or cdoor (records of the C interface)? CORE 0.4 splits them without naming this table.
- **B05-Q8.** lmx_types_admits decides whether a description is admitted by a requirement (rank, axes, element). Is description admission part of types or of binding (admission by satisfies)? CORE 0.4 lists both. Settled by where the admission rule for a description pair is placed.

#### `src/l2src/lmx_value_owned.lm2`

Групп: 16; элементов: 74; перенесено 0, частично 0, в очереди 5, отброшено 11, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 13–18 | M1-M6 | Подключение прежних заголовков строками predef: | `records` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 19 | M7 | Подключение C-заголовков | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G3 | 23–48 | M8-M9 | Копия и загрузка контекста значения ходока LmxWalkValue (модель, ссылки, референт) | `binding` | — | отброшено | CORE 0.1 row 2 |
| G4 | 56–76 | M10-M13 | Выдача памяти по размеру, виду и типу; новые узлы из типизированного пула | `records` | — | отброшено | CORE §0.2, пункт 3 |
| G5 | 78–88 | M14 | Новый узел с ролью: заголовок массива VoidArray обнуляется на месте | `records` | — | отброшено | BANNED.txt:29 (VoidArray) |
| G6 | 90–111 | M15-M18 | Новые Structure из типизированного пула по профилю и роли | `records` | — | отброшено | CORE §0.2, пункт 3 |
| G7 | 113–128 | M19 | Новое место поля: Structure с массивом VoidArray над ячейкой ссылки | `records` | — | отброшено | BANNED.txt:29 (VoidArray) |
| G8 | 130–146 | M20-M22 | Новые операционные ячейки LmxOp по коду | `records` | — | отброшено | BANNED.txt:25 (LmxOp) |
| G9 | 148–231 | M23-M27 | Новые int, физический скаляр по профилю и char из типизированного пула | `records` | — | отброшено | CORE §0.2, пункт 3 |
| G10 | 233–240 | M28 | Запись char в известную ячейку | `records` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G11 | 242–280 | M29-M38 | Новые size, unsigned, ulong, uchar и charptr из типизированного пула | `records` | — | отброшено | CORE §0.2, пункт 3 |
| G12 | 282–297 | M39-M40 | Чтение и запись charptr в известной ячейке | `records` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G13 | 299–568 | M41-M59 | Ячейки указателей и контексты значений: пулы, канонический ABI, доступ по виду пула | `records` | — | отброшено | CORE §0.2, пункт 3 |
| G14 | 571–580 | M60 | Размер листа из поля описания через VoidArray | `records` | — | отброшено | BANNED.txt:29 (VoidArray) |
| G15 | 585–602 | M61 | Копия листа в арену по ABI скаляра, запись отсутствия | `records` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G16 | 604–715 | M62-M74 | Чтение и запись известной ячейки по типу: pointer, char, ulong, uchar, int, size, unsigned | `records` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B09-Q15.** lmx_value_context_copy и lmx_value_loaded_context копируют и сверяют контекст значения ходока LmxWalkValue (модель, ссылки, референт). Какой механизм новой линии несёт эти поля: binding (логические места), interpreter или он отпадает вместе с ходоком? Решит PORTING для lmx_walk_values.

#### `src/l2src/lmx_walk_values.lm2`

Групп: 75; элементов: 337; перенесено 0, частично 0, в очереди 49, отброшено 26, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 4–17 | M1-M14 | predef-строки заголовков значений, пулов, имён, исполнителя | `interpreter` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 18 | M15 | включение C-заголовка | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G3 | 22–79 | M16-M17 | временные векторы значений и ссылок на метке scratch | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G4 | 81–106 | M18-M20 | запись числа в слот кадра через профиль диапазона | `interpreter` | — | отброшено | CORE §0.2, пункт 3 |
| G5 | 112–138 | M21-M22 | запись и чтение селектора места по имени (OF, PUT_OF) | `interpreter` | — | отброшено | CORE §0.2, пункт 2 |
| G6 | 140–179 | M23-M25 | запись char, unsigned, ulong в слот кадра через профиль диапазона | `interpreter` | — | отброшено | CORE §0.2, пункт 3 |
| G7 | 182–295 | M26-M29 | числовой тип и загрузка-запись числа по типу ячейки в области | `interpreter` | — | отброшено | CORE §0.2, пункт 3 |
| G8 | 297–323 | M30-M33 | строки Value: очистка, ссылка с контекстом и частями | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G9 | 326–354 | M34 | допуск значения по общему принимающему описанию и паре модель/ссылки | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G10 | 357–432 | M35-M37 | хранение значения, проекция значений, чужое значение с точным C-хранилищем | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G11 | 438–484 | M38-M40 | описание, размер и признак листа по пулу | `interpreter` | — | отброшено | CORE §0.2, пункт 3 |
| G12 | 490–609 | M41-M45 | взять, установить, записать и выдать лист; ABI свидетеля листа | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G13 | 614–742 | M46-M52 | чужое значение: захват, владение, снимок и отделение скаляра | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G14 | 745–974 | M53-M58 | значения активации, место и чтение скалярного аргумента, результат вызова | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G15 | 978–1280 | M59-M69 | числовые значения: литерал, число, истина, величина, повышение, принятие, вмещение | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G16 | 1287–1336 | M70-M71 | приём значения принимающим контрактом и по графу | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G17 | 1343–1362 | M72 | нулевой литерал против указателя | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G18 | 1364–1451 | M73 | унарная операция значения по кодам операций | `interpreter` | — | отброшено | BANNED.txt:27 (LMX_WALK_OP_*) |
| G19 | 1456–1557 | M74-M76 | загрузка значения, ячейка значения, ссылка значения графа | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G20 | 1563–1801 | M77-M83 | слот-Структура, модель слота, чтение поля через карту пары, привязка и перепривязка слота | `binding` | — | отброшено | CORE §0.2, пункт 5 |
| G21 | 1803–2172 | M84-M89 | нативный литерал, ширина типа, целые бинарные операции по кодам операций | `interpreter` | — | отброшено | BANNED.txt:27 (LMX_WALK_OP_*) |
| G22 | 2174–2213 | M90-M93 | тип свидетеля, указательные ячейки, схожесть пулов, запись слота | `interpreter` | — | отброшено | CORE §0.2, пункт 3 |
| G23 | 2217–2416 | M94-M110 | чтение узлов ходока по кодам операций и ролям: вид, код, бросок, ключ, голова, операция | `interpreter` | — | отброшено | BANNED.txt:25 (LmxOp) |
| G24 | 2420–2674 | M111-M115 | источник PRIM и его фактические: поиск, значение, проверка, порядок | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G25 | 2684–2770 | M116-M118 | ширина входа активации и открытие входных ячеек | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G26 | 2778–2809 | M119 | тип, на который указывает указатель | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G27 | 2814–2916 | M120-M124 | место аргумента и свидетель листа аргумента | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G28 | 2923–3041 | M125-M128 | атомарный операнд, знак атома, запись атома в место | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G29 | 3045–3064 | M129 | место аргумента по свидетелю | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G30 | 3074–3094 | M130 | место скалярной ячейки | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G31 | 3104–3150 | M131 | место поля по имени и префиксу [] через lmx_code_* | `interpreter` | — | отброшено | BANNED.txt:33 (lmx_code_*) |
| G32 | 3152–3176 | M132-M133 | именованное место и место ячейки графа | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G33 | 3180–3275 | M134-M137 | доступ к указателю, ABI ячейки, копирование и чтение места по ABI пула | `interpreter` | — | отброшено | CORE §0.2, пункт 3 |
| G34 | 3279–3665 | M138-M148 | запись, загрузка, контекст, разыменование, адрес и приём указателя в местах | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G35 | 3668–3858 | M149-M155 | запись значения в место и поле: подготовка, писатель, объявленная модель | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G36 | 3862–4076 | M156-M165 | индекс, массив, размер, приведение и длина значения | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G37 | 4078–4118 | M166-M168 | запись аргумента и скалярное место по умолчанию | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G38 | 4121–4222 | M169-M173 | результат нативного вызова: контекст, хранилище, назначение | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G39 | 4226–4699 | M174-M186 | рабочие ячейки активации: таблицы, поиск и создание рабочих рядов, держатели | `interpreter` | — | отброшено | CORE §0.2, пункт 7 |
| G40 | 4701–4917 | M187-M191 | вход в тело и узел ходока по кодам операций | `interpreter` | — | отброшено | BANNED.txt:27 (LMX_WALK_OP_*) |
| G41 | 4921–5217 | M192-M205 | открытие кадра, приём, разрешение входов, вход и активация кадра | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G42 | 5221–5248 | M206-M207 | унарные данные вызова и запуск тела | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G43 | 5250–5330 | M208-M212 | допуск против принимающей модели, проекция модели, закрытая модель | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G44 | 5338–5431 | M213-M216 | сравнение написанной головы с кодами слов языка и модель принимающего источника | `binding` | — | отброшено | BANNED.txt:19 (LMX_ID_*) |
| G45 | 5433–5615 | M217-M223 | принимающий дом, модель заголовка, пара, допуск тела | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G46 | 5619–6141 | M224-M231 | минимальная форма, режим места и проекция по кодам операций | `interpreter` | — | отброшено | BANNED.txt:27 (LMX_WALK_OP_*) |
| G47 | 6143–6199 | M232 | привязка catch | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G48 | 6203–6368 | M233-M236 | форма операции, вызова и фактических по кодам операций; написанные имена | `interpreter` | — | отброшено | BANNED.txt:27 (LMX_WALK_OP_*) |
| G49 | 6372–7018 | M237-M246 | выбранные входы, приём формальных и написанных фактических, раскладка, хранилище аргументов | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G50 | 7020–7069 | M247-M248 | исполнение данных и индекс | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G51 | 7071–7246 | M249-M252 | throw, площадка обработчика блока и обязательство вызова | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G52 | 7248–7329 | M253-M254 | тело блока и его выполнение по кодам операций | `interpreter` | — | отброшено | BANNED.txt:27 (LMX_WALK_OP_*) |
| G53 | 7331–7413 | M255-M256 | копия ячейки и захват | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G54 | 7418–7452 | M257-M260 | кадр, роль и неизменяемость по типизированным операционным ячейкам | `interpreter` | — | отброшено | BANNED.txt:27 (LMX_WALK_OP_*) |
| G55 | 7459–7670 | M261-M263 | выбор вызываемого и подача значений диспетчу | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G56 | 7679–7835 | M264-M267 | захват принимающих фактов, текущее значение и формальный по умолчанию | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G57 | 7855–8790 | M268-M280 | связыватель вызова: форма, приём, завершение, целое, маршруты, готовые и выбранные значения, происхождение входов | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G58 | 8793–8864 | M281-M284 | корень по имени, приём в корень и поле данных, scratch запуска | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G59 | 8875–9156 | M285-M289 | значения, запись, строки, результат и вход запуска кода | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G60 | 9158–9594 | M290-M293 | вызов, прим и приём результата | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G61 | 9597–9624 | M294-M295 | селектор поля и цель записи по имени | `interpreter` | — | отброшено | CORE §0.2, пункт 2 |
| G62 | 9626–10307 | M296-M297 | вычисление результата по кодам операций | `interpreter` | — | отброшено | BANNED.txt:27 (LMX_WALK_OP_*) |
| G63 | 10313–10363 | M298-M299 | отсутствие nil и сравнение с nil | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G64 | 10365–10374 | M300 | обёртка вычисления по кодам операций | `interpreter` | — | отброшено | BANNED.txt:27 (LMX_WALK_OP_*) |
| G65 | 10376–10430 | M301-M302 | допуск значения и письма | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G66 | 10435–10470 | M303-M304 | наблюдение тела с печатью имён по кодам и загрузка тела | `interpreter` | — | отброшено | BANNED.txt:15 (lmx_ids) |
| G67 | 10474–10580 | M305-M309 | запуск корня программы: диспетч вызова, привязка и квалификация | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G68 | 10594–10726 | M310-M315 | вход активации по номеру: ячейка, имя, формальный, поиск входов, корень данных | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G69 | 10732–10833 | M316 | поиск записи активации по имени | `binding` | — | отброшено | BANNED.txt:23 (LmxActivationBinding) |
| G70 | 10840–10888 | M317-M319 | значение запуска и разрешение имени по цепочке активаций | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G71 | 10892–11039 | M320-M323 | отметка свободного имени, удержанный захват, строки вызова | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G72 | 11048–11315 | M324-M329 | запуск кода: форма, приём, запуск, захват и значения удержанных входов | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G73 | 11320–11390 | M330 | разрешение свободного входа активации по коду слова | `binding` | — | отброшено | BANNED.txt:19 (LMX_ID_*) |
| G74 | 11403–11497 | M331-M335 | форма и маршруты именованных фактических, приём выбранного | `binding` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G75 | 11511–11604 | M336-M337 | значение args вызываемого и карта значений для merge | `interpreter` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |

#### `src/l2src/p0_own.lm2`

Групп: 6; элементов: 28; перенесено 0, частично 0, в очереди 4, отброшено 2, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 3–4 | M1-M2 | Подключение прежних заголовков строками predef: | `parser` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 5 | M3 | Подключение C-заголовков | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G3 | 7–18 | M4 | Куча P0: счётчики отказов, нулевая выдача, смена размера, копия, удаление с обходом полей | — | — | отброшено | Opus Q5 |
| G3 | 20–75 | M5-M10 | Куча P0: счётчики отказов, нулевая выдача, смена размера, копия, удаление с обходом полей | `arena` | — | в очереди | CORE 0.4 arena; PORT.md 2 |
| G4 | 77–168 | M11-M19 | Стек указателей P0: init, new, push, pop, at, top, обрезка, удаление | `records` | — | в очереди | PORT.md 2; CORE 0.4 records |
| G5 | 170–321 | M20-M28 | Собственная арена P0: init, освобождение, заморозка, выдача, ленивое ребро, слияние, рост | `arena` | — | в очереди | CORE 0.4 arena; PORT.md 2 |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B09-Q16.** Помощники кучи и стека указателей P0 (calloc с внедрением отказов, ptr_stack, удаление с обходом полей). Выделяет ли новый parser узлы в арене Message (тогда носитель не переносится) или хранит кучные помощники для tool, и нужно ли внедрение отказов? Решит указание, откуда parser берёт память (CORE §0.4 parser, arena).
- **B09-Q17.** Собственная арена P0 (lm_own_arena: список выдач, ленивое ребро, absorb, grow). Новый parser строит чистый граф в арене Message, слияние арен даёт arena (присоединение донора). Нужна ли отдельная арена владения у parser или её заменяет arena? Решит CORE §0.4 arena и parser.

#### `src/l2src/p0_parser.lm2`

Групп: 49; элементов: 324; перенесено 0, частично 0, в очереди 33, отброшено 16, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 4–8 | M1-M5 | predef-строки заголовков P0, владельцев, текстов, сканеров и слов языка | `parser` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 9 | M6 | включения C-заголовков | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G3 | 12–75 | M7-M10 | арены-владельцы документа P0: создание, уничтожение, заморозка дерева | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G4 | 78–82 | M11 | роль trailer строки: dash-разрезатель или прежняя роль | `parser` | — | в очереди | PORT.md 4; CORE 0.4 parser |
| G5 | 85–95 | M12 | имя класса вида узла дерева P0 | `parser` | — | отброшено | PORT.md 3; CORE 0.2 #12 |
| G6 | 98–197 | M13-M21 | стек отступов: освобождение, добавление, создание, копирование, клонирование | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G7 | 200–385 | M22-M34 | визуальная колонка, табуляция, счёт переводов строки и позиции в строке слоя | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G8 | 388–401 | M35-M36 | прежняя роль trailer (return, until) и признак разрезателя хвоста | `parser` | — | отброшено | PORT.md 4; CORE 0.4 parser |
| G9 | 404–579 | M37-M45 | слово-голова, байты слова, пропуск, пустые квадратные скобки, суффиксы, разбор базы головы | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G10 | 583–637 | M46-M49 | простая голова, вызов, return закрывает объявление, цель trailer | `parser` | — | отброшено | PORT.md 4; CORE 0.4 parser |
| G11 | 640–700 | M50-M58 | доступ к полям узлов дерева P0: Structure, Frame, atom, trailer | `parser` | — | отброшено | PORT.md 3; CORE 0.2 #12 |
| G12 | 703–705 | M59 | событие потока как разрезатель хвоста | `parser` | — | в очереди | PORT.md 4; CORE 0.4 parser |
| G13 | 709–876 | M60-M68 | строки Python, точки уровня и разбор префикса отступа слоя | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G14 | 879–962 | M69-M72 | границы из тире и блочные строки: проверка и сопоставление ограничителей | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G15 | 965–985 | M73-M74 | вспомогательная печать размера и числа полей дампа дерева | `parser` | — | отброшено | PORT.md 3; CORE 0.2 #12 |
| G16 | 988–1074 | M75-M81 | создание текстов, Structure, Frame и trailer узлов дерева P0 | `graph` | — | отброшено | PORT.md 3; PORT.md 3 |
| G17 | 1077–1087 | M82 | диагностика как результат разбора | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G18 | 1090–1160 | M83-M84 | обрезка пробелов и строчного комментария справа | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G19 | 1163–1732 | M85-M91 | уровень по колонке, пропуск блока границы, сканирование слоя строки | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G20 | 1739–1947 | M92-M100 | метки Mix в фигурных скобках: пропуск, чтение, начальный префикс Mix | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G21 | 1950–2131 | M101-M105 | границы после комментария, сканирование ограничителей, raw-комментарий и блочная строка | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G22 | 2134–2203 | M106-M108 | создание узла дерева, связывание и добавление поля | `graph` | — | отброшено | PORT.md 3; PORT.md 3 |
| G23 | 2207–2286 | M109-M110 | сегменты с точкой с запятой: самостоятельный сегмент и группировка полей | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G24 | 2289–2398 | M111-M116 | смещения и диапазоны позиций узла в документе, пометка корневых полей | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G25 | 2402–2522 | M117-M120 | вложенные цепочки и документы, открытие и разбор группы | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G26 | 2525–2723 | M121-M125 | записи меток Mix и строк, число символов, сканирование меток строки | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G27 | 2732–2872 | M126-M131 | тело блочного атома, кавычки, символ C, срез атома, пропуск позиции | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G28 | 2878–3369 | M132-M144 | компактные части головы, индексы, префиксные типовые группы, квадратный подпарсер | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G29 | 3372–3374 | M145 | освобождение узла дерева P0 | `parser` | — | отброшено | PORT.md 3; CORE 0.2 #12 |
| G30 | 3377–3818 | M146-M158 | уровни, пропуск пробелов, строки, поиск скобок и двоеточия, точка-оператор | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G31 | 3821–4139 | M159-M168 | активный узел, метка, условные, точка и глубина, счётчик, чтение головы | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G32 | 4141–5277 | M169-M180 | разбор полей: цикл, стек циклов, добавление узла, разбор до границы с учётом слоя | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G33 | 5282–5388 | M181-M185 | уровень потока по точкам и отступу, рост и усечение стека уровней | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G34 | 5391–5403 | M186 | является ли уровень телом trailer | `parser` | — | отброшено | PORT.md 4; CORE 0.4 parser |
| G35 | 5406–5576 | M187-M205 | свёртка мягких уровней, события потока, отложенные ограничители и Mix, отключённые состояния | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G36 | 5579–5679 | M206-M211 | ребёнок-Structure узла, цепочка открытых colon-Frame, неявный анонимный уровень | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G37 | 5682–5771 | M212-M214 | слот trailer узла, присоединение и разбор trailer-элемента | `parser` | — | отброшено | PORT.md 4; CORE 0.4 parser |
| G38 | 5774–6087 | M215-M220 | поток: отложенный ограничитель, событие элемента и Mix, сброс очереди Mix | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G39 | 6090–6545 | M221-M227 | отключённые блоки %: проверка текста, события, открытие и закрытие измерения | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G40 | 6551–7162 | M228-M239 | поток: пустая строка, состояние, шаг, граница, отключённый блок, вход разбора | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G41 | 7165–7347 | M240-M250 | пересчёт и обход дерева P0 после разбора, стек пост-обработки | `parser` | — | отброшено | PORT.md 3; CORE 0.2 #12 |
| G42 | 7350–7410 | M251-M252 | перенос полей строки в тело inline-Frame, пустой colon-Frame | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G43 | 7413–7500 | M253-M257 | пустой colon-trailer, равенство атома имени, закрытие пустого двоеточия через end | `parser` | — | отброшено | PORT.md 4; CORE 0.4 parser |
| G44 | 7504–7607 | M258-M260 | проверка пар ? и : среди полей уровня | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G45 | 7620–7778 | M261-M270 | наблюдение границ ограниченных форм: строки route, how, смещения, метки Mix | — | — | отброшено | PORT.md 3 |
| G46 | 7782–8150 | M271-M288 | программный вход: документ, чтение байтов, частями, файла, head типа, уничтожение | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G47 | 8162–8556 | M289-M302 | понижение типов дерева P0 в типовую запись (lower_types) | — | — | отброшено | PORT.md, ответы, 4 |
| G48 | 8559–8568 | M303-M304 | диагностика документа и освобождение указателя | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G49 | 8571–8913 | M305-M324 | печать дерева P0 в текст, буферы и стек дампа | `parser` | — | отброшено | PORT.md 3; CORE 0.2 #12 |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B06-Q8.** The trailer machinery (trailer roles for return, end, until and dash cutters, tail cutters, trailer slots, attach and parse of a trailer item, return closes a declaration, end closes an empty colon) is removed by the closure rule of 6 and 7 December and PORT.md decision 4 (no trailers; end, until, return are ordinary nodes). No CORE 0.2 bullet or BANNED identifier names it, so discarded has no basis to cite. Confirm the drop and the basis to write (author rule or PORT.md), while the dash fence cutter (3-80 dashes) stays in the parser groups.
- **B06-Q9.** PORT.md decision 3 removes the P0 tree (Document, Node, Structure, Field, Frame, Trailer, Text) because the parser writes the clean graph directly; the Structure and Node accessors, constructors, post-process walk, free and dump of that tree have no counterpart. CORE 0.2 #12 bans the tree only as a second translator input, not as a parser-internal form. Is the basis for these groups #12, a new ban line, or are the constructors carried onto the output layer (graph component) and only the walk and dump dropped? Settled by the author's ruling or the stage-2 output layer design.
- **B06-Q10.** lm_p0_probe_* record rows of a bounded-form observation (route, how, open, close, token and resume offsets, Mix mark anchors) in a probe attached to a document; the *_observed entries feed it. It is test instrumentation for the square contract and Mix. Does the new parser keep an observation table (component parser or a test tree) or drop it? Settled by whether stage-2 checks need the observation rows.
- **B06-Q11.** lm_p0_lower_types_* rewrite the P0 tree into typed notation (11 records). PORT.md decision 4 drops lower_types because P0 keeps the written form and lowers nothing. No ban entry names it, so discarded has no basis to cite. Confirm the drop and name the basis to cite (PORT.md section 4 or CORE 0.2 #12).

#### `src/l2src/p0_scan.lm2`

Групп: 7; элементов: 19; перенесено 0, частично 0, в очереди 6, отброшено 1, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 2–3 | M1-M2 | Подключение заголовков через predef: | `parser` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 4 | M3 | Подключение C-заголовка ctype | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G3 | 6–57 | M4 | Часть компактного атома по реестру операторов | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G4 | 59–136 | M5-M8 | Начало и продолжение голого идентификатора, шестнадцатеричная цифра, числовой токен | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G5 | 138–181 | M9-M12 | Токены в C-кавычках: строка, символ, префиксная кавычка | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G6 | 187–265 | M13-M18 | Поверхность c. и py.: префикс, хвост, граница, атом и часть | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G7 | 267–306 | M19 | Часть компактного атома | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |

#### `src/l2src/p0_text.lm2`

Групп: 4; элементов: 18; перенесено 0, частично 0, в очереди 3, отброшено 1, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 3–4 | M1-M2 | Подключение прежних заголовков текстового слоя P0 | `parser` | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G2 | 5 | M3 | Подключение C-заголовков текстового слоя P0 | `cdoor` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G3 | 7–89 | M4-M15 | Предикаты и помощники текста P0: пробелы, переносы, разделители, строки Python, цифры, копирование | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |
| G4 | 91–109 | M16-M18 | Представление текста P0 из C-строки: создание, удаление, обёртка | `parser` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |

#### `src/l2src/primitive.lm2`

Групп: 1; элементов: 1; перенесено 0, частично 0, в очереди 1, отброшено 0, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 12–52 | M1 | таблица primitive.description: класс, ячейка, числовые признаки, ширина, преобразование | `types` | — | в очереди | PORTING.md: OPEN/NEEDS_MAP |

#### `tools/build.lm2`

Групп: 37; элементов: 118; перенесено 0, частично 0, в очереди 24, отброшено 13, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 12–108 | M1-M4 | запуск шагов сборки: компилятор, журнал команды, шаг с тайм-аутом | `tool` (инструменты) | — | в очереди | CORE §0.3 (инструмент сборки) |
| G2 | 115–197 | M5-M7 | запуск фронтенда, слова argv, флаги компиляции | `tool` (инструменты) | — | в очереди | CORE §0.3 (инструмент сборки) |
| G3 | 204–347 | M8-M10 | сборка и запуск программы: bld_program, bld_program_k, bld_run | `tool` (инструменты) | — | в очереди | CORE §0.3 (инструмент сборки) |
| G4 | 350–371 | M11 | число строк файла, равных заданной | `tool` (инструменты) | — | в очереди | CORE §0.3 (инструмент сборки) |
| G5 | 375–490 | M12-M13 | проверка кода имени l2_ids и native-привязки по дескриптору l2_nsp | `tool` (инструменты) | — | отброшено | BANNED.txt:17 (l2_ids) |
| G6 | 500–766 | M14-M19 | свидетель обхода, SHA-256 файла, дочерняя сборка, сравнение образов exe | `tool` (инструменты) | — | в очереди | CORE §0.3 (инструмент сборки) |
| G7 | 772–835 | M20 | запись заголовков сборки | `tool` (инструменты) | — | в очереди | CORE §0.3 (инструмент сборки) |
| G8 | 842–1230 | M21-M33 | сборка фронтенда: выбранные заголовки, манифест, части P0 и бэкенда, libc, машинный модуль | `tool` (инструменты) | — | в очереди | CORE §0.3 (инструмент сборки) |
| G9 | 1235–1281 | M34 | декларации lmx: активация, LmxOp, VoidArray, lmx_ids | `cdoor` | — | отброшено | BANNED.txt:25 (LmxOp) |
| G10 | 1285–1291 | M35 | декларации блоков арены | `cdoor` | — | в очереди | instruction 0.7; CORE 0.5 |
| G11 | 1296–1326 | M36 | декларации арены с fncall | `cdoor` | — | отброшено | BANNED.txt:39 (fncall) |
| G12 | 1330–1342 | M37 | декларации scratch | `cdoor` | — | в очереди | instruction 0.7; CORE 0.5 |
| G13 | 1347–1353 | M38 | декларации имён источника LmxSourceName | `cdoor` | — | отброшено | BANNED.txt:21 (LmxSourceName) |
| G14 | 1358–1364 | M39 | декларации кодов идентификаторов LMX_ID_* | `cdoor` | — | отброшено | BANNED.txt:19 (LMX_ID_*) |
| G15 | 1369–1373 | M40 | состояние таблиц lmx_ids | `cdoor` | — | отброшено | BANNED.txt:15 (lmx_ids) |
| G16 | 1377–1504 | M41-M44 | декларации состояния графа, типов и сборщика | `cdoor` | — | в очереди | instruction 0.7; CORE 0.5 |
| G17 | 1507–1596 | M45-M46 | декларации implements и его разрешения | `cdoor` | — | в очереди | instruction 0.7; CORE 0.5 |
| G18 | 1599–1879 | M47-M61 | декларации копирования графа, merge, post, call, часов, расписания, менеджера, ребёнка | `cdoor` | — | в очереди | instruction 0.7; CORE 0.5 |
| G19 | 1881–1917 | M62 | декларации Thread со слоем VoidArray | `cdoor` | — | отброшено | BANNED.txt:29 (VoidArray) |
| G20 | 1921–2020 | M63-M69 | декларации обхода, состояния, корня, сообщения, значения, примитива | `cdoor` | — | в очереди | instruction 0.7; CORE 0.5 |
| G21 | 2022–2064 | M70 | декларации обхода с кодами операций LMX_WALK_OP_* | `cdoor` | — | отброшено | BANNED.txt:27 (LMX_WALK_OP_*) |
| G22 | 2066–2106 | M71-M77 | декларации Win32, POSIX, роста массива, десятичных, доставки, интерпретатора | `cdoor` | — | в очереди | instruction 0.7; CORE 0.5 |
| G23 | 2109–2396 | M78-M79 | общая запись файлов деклараций и запись всех деклараций | `cdoor` | — | отброшено | instruction 0.7; CORE 0.5 |
| G24 | 2424–2455 | M80 | профиль примитивов для сборки | `tool` (инструменты) | — | в очереди | CORE §0.3 (инструмент сборки) |
| G25 | 2457–3880 | M81 | сборка ядра L2 из списка машинных модулей прежнего ядра | `tool` (инструменты) | — | отброшено | CORE §0.3 (инструмент сборки) |
| G26 | 3883–3951 | M82-M84 | декларации драйвера запуска и сборка драйвера L2 | — | — | отброшено | CORE §0.3 (инструмент сборки) |
| G27 | 3959–4664 | M85-M93 | сборка рантайма, графа, объектов и линковка фронтенда, проверка и самосборка | `tool` (инструменты) | — | в очереди | CORE §0.3 (инструмент сборки) |
| G28 | 4669–4770 | M94-M100 | декларации P0, состояния и описаний машинных типов, приёма источника | `cdoor` | — | в очереди | instruction 0.7; CORE 0.5 |
| G29 | 4774–4824 | M101 | декларации состояния прежнего фронтенда (ячейки l2_*) | `translator` | — | отброшено | CORE §0.2, пункт 13 |
| G30 | 4829–4858 | M102-M104 | агрегат, корень и хост фронтенда: тонкий main | `tool` (инструменты) | — | в очереди | CORE §0.3 (инструмент сборки) |
| G31 | 4860–4900 | M105-M110 | декларации иммутабельного запроса, портов парсера, libc ABI | `cdoor` | — | в очереди | instruction 0.7; CORE 0.5 |
| G32 | 4904–4906 | M111 | шаг сборки P0 L2 | `tool` (инструменты) | — | в очереди | CORE §0.3 (инструмент сборки) |
| G33 | 4908–7657 | M112 | выбранная сборка P0 L2 из списков машинных модулей | `tool` (инструменты) | — | отброшено | CORE §0.3 (инструмент сборки) |
| G34 | 7661–7673 | M113 | сборка бэкенда: затравочный спутник | `tool` (инструменты) | — | в очереди | CORE §0.3 (инструмент сборки) |
| G35 | 7676–7682 | M114 | декларации scratch бэкенда L1 | `cdoor` | — | в очереди | instruction 0.7; CORE 0.5 |
| G36 | 7687–7976 | M115-M116 | сборка бэкенда, выбранные машинные модули | `tool` (инструменты) | — | в очереди | CORE §0.3 (инструмент сборки) |
| G37 | 7980–7991 | M117-M118 | декларации состояния и корня бэкенда L1 | `cdoor` | — | в очереди | instruction 0.7; CORE 0.5 |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B10-Q7.** decl_write (M78) and decls_write_all (M79) write every C declaration file of the former runtime, among them lmx_ids.h and the walk tables with banned carriers, from hand-kept strings. CORE 0.5 says cdoor receivers print declarations from records. Is the generic writer dropped, kept as tool scaffolding, or replaced by cdoor? Settled by the cdoor design of declaration printing.
- **B10-Q8.** bld_kernel_l2 (1424 lines) and bld_p0_l2_selected (2750 lines) hold the module lists and recipes of the former runtime and frontend as machine modules, including banned ones (lmx_ids). The stage-0 freeze is the s5 recipe composition (plan, stage 0). Does the new build tool keep these lists, or are the lists regenerated from the new kernel files? Settled by the stage-0 recipe design.
- **B10-Q9.** decl_driver_carrier, decl_driver_state and bld_driver_l2 build the launch and observation driver of the former runtime. CORE 0.3 names no test tree and CORE 0.4 no component for the driver; thread may own the launch of R0. Is the driver tool, thread, a test tree, or dropped? Settled by the plan for stage-0 tests (same question as the driver of l2_driver.lm2).

#### `tools/docs_body.lm2`

Групп: 2; элементов: 8; перенесено 0, частично 0, в очереди 0, отброшено 0, вне ядра 2, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 7–167 | M1-M5 | Чтение потока и выдержек, строки источника, разворот тела семантики документов | — | — | вне ядра | CORE §0.3 (инструмент сборки) |
| G2 | 171–277 | M6-M8 | Разбор случаев в теле семантики, проверка и вставка якорей | — | — | вне ядра | CORE §0.3 (инструмент сборки) |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B09-Q18.** Развёртывание тела семантики документов и случаев (порт build_semantics.py) относится к документационному конвейеру: в CORE §0.3-§0.4 для него нет компонента. Остаётся ли конвейер инструментом на LMX в tools/, переносится в Python-службу lmx-dev или удаляется? Решит автор.

#### `tools/docs_check.lm2`

Групп: 1; элементов: 2; перенесено 0, частично 0, в очереди 0, отброшено 0, вне ядра 1, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 7–74 | M1-M2 | запуск проверок документации: семантика, грамматика, ссылки, концы строк, подкоманды | — | — | вне ядра | CORE §0.3 (инструмент сборки) |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B06-Q12.** docs_check_all and docs_cli are the controller of the documentation checks (semantics, grammar, opening, parser inventory, links, line endings). CORE 0.3 names no home for documentation checkers and CORE 0.4 no component. Is this tooling part of tool/ (build tooling), a separate docs tree, or outside the new line? Settled by the stage-0 decision on documentation tooling.

#### `tools/docs_check_eol.lm2`

Групп: 1; элементов: 11; перенесено 0, частично 0, в очереди 0, отброшено 0, вне ядра 1, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 7–355 | M1-M11 | проверка концов строк и управляющих байт документов по двоичному списку git | — | — | вне ядра | CORE §0.3 (инструмент сборки) |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B07-Q16.** Unselected L2 port of check_eol and check_ctrl of tools/check_docs.py (documentation checker over a git listing). CORE 0.3 and 0.4 give the documentation checkers and pipeline no component. Where does it live (tool, a docs tree, the Python service lmx-dev) or is it dropped? Settled by the ruling on the fate of the documentation pipeline.

#### `tools/docs_check_fences.lm2`

Групп: 1; элементов: 3; перенесено 0, частично 0, в очереди 0, отброшено 0, вне ядра 1, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 7–120 | M1-M3 | поиск и вырезание ограждений кода для проверки ссылок документов | — | — | вне ядра | CORE §0.3 (инструмент сборки) |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B05-Q9.** Scanner for the authored-link fences of check_docs.py (documentation checker). CORE 0.3 and 0.4 give the documentation checkers and pipeline no component. Where does it live (tool, a docs tree) or is it dropped?

#### `tools/docs_check_grammar.lm2`

Групп: 3; элементов: 11; перенесено 0, частично 0, в очереди 0, отброшено 0, вне ядра 3, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 5–212 | M1-M8 | Помощники проверки грамматики: строка, счётчик, срез, выдержка, файл, идентификаторы | — | — | вне ядра | CORE §0.3 (инструмент сборки) |
| G2 | 214–322 | M9-M10 | Проверка разделов и преамбулы корневого ключа | — | — | вне ядра | CORE §0.3 (инструмент сборки) |
| G3 | 324–435 | M11 | Проверка грамматики документов docs_grammar_check | — | — | вне ядра | CORE §0.3 (инструмент сборки) |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B09-Q19.** Проверка грамматики документов (разделы, преамбула, идентификаторы) относится к проверкам документации: компонента в CORE нет. Куда записывать проверки документов: в tool (CORE §0.3) или вне плана ядра? Решит указание автора о судьбе конвейера документации.

#### `tools/docs_check_links.lm2`

Групп: 3; элементов: 6; перенесено 0, частично 0, в очереди 0, отброшено 0, вне ядра 3, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 7–138 | M1-M3 | Цели ссылок, ссылки в коде и в документе авторских ссылок | — | — | вне ядра | CORE §0.3 (инструмент сборки) |
| G2 | 140–183 | M4 | Ветви os: сопоставление имён файлов README и перечисление в группе | — | — | вне ядра | CORE §0.3 (инструмент сборки) |
| G3 | 187–278 | M5-M6 | Перечисление группы и проверка авторских ссылок docs_authored_links_check | — | — | вне ядра | CORE §0.3 (инструмент сборки) |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B09-Q20.** Проверка авторских ссылок (близнец check_docs.py) вместе с ветвью os: сопоставления имён и перечисления файлов относится к проверкам документации: компонента в CORE нет. Нужна ли она в tool или вне плана ядра? Решит указание автора о судьбе конвейера документации.

#### `tools/docs_check_opening.lm2`

Групп: 1; элементов: 4; перенесено 0, частично 0, в очереди 0, отброшено 0, вне ядра 1, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 5–89 | M1-M4 | Порт проверки точного вступления документа: чтение текста, абзацы, авторское вступление | — | — | вне ядра | CORE §0.3 (инструмент сборки) |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B04-Q14.** Проверка вступления документа - часть конвейера проверки документации, для которого в CORE §0.4 и §0.3 нет компонента. Куда записывать проверки документов: в tool или вне плана ядра?

#### `tools/docs_check_parser.lm2`

Групп: 5; элементов: 10; перенесено 0, частично 0, в очереди 0, отброшено 0, вне ядра 5, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 7–27 | M1-M2 | помощники JSON: массив и строка пути без обрезки на NUL | — | — | вне ядра | CORE §0.3 (инструмент сборки) |
| G2 | 29–206 | M3-M6 | происхождения файлов, импорт, представленность списком, поиск члена | — | — | вне ядра | CORE §0.3 (инструмент сборки) |
| G3 | 208–231 | M7 | ветки os: имя файла .lmx без учёта регистра на Windows | — | — | вне ядра | CORE §0.3 (инструмент сборки) |
| G4 | 236–325 | M8-M9 | обход каталогов и источники дерева разбора для описи | — | — | вне ядра | CORE §0.3 (инструмент сборки) |
| G5 | 327–376 | M10 | проверка описи парсера: импортированные файлы, происхождения, покрытие дерева | — | — | вне ядра | CORE §0.3 (инструмент сборки) |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B06-Q13.** This module ports the parser-inventory assertions of the documentation checker (provenance/parser-tests.json, origins, source-tree coverage). Documentation checkers have no component in CORE 0.3/0.4. Is it tool/, a docs tree, or dropped when the stage-2 parser inventory moves to the new test set? Settled by the stage-0 decision on documentation tooling.

#### `tools/docs_control.lm2`

Групп: 1; элементов: 4; перенесено 0, частично 0, в очереди 0, отброшено 0, вне ядра 1, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 7–248 | M1-M4 | сборка семантики документов: архив, путь, сохранённый источник, docs_semantics_build | — | — | вне ядра | CORE §0.3 (инструмент сборки) |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B05-Q10.** Controller of tools/build_semantics.py (docs_semantics_build, archive, saved source). Documentation pipeline: no component in CORE 0.3 or 0.4. Where does it live (tool, a docs tree) or is it dropped?

#### `tools/docs_equal.lm2`

Групп: 2; элементов: 7; перенесено 0, частично 0, в очереди 0, отброшено 0, вне ядра 2, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 9–115 | M1-M4 | Сравнение JSON инвентаря: поиск свойства, целые и числа с плавающей точкой | — | — | вне ядра | CORE §0.3 (инструмент сборки) |
| G2 | 120–249 | M5-M7 | Сравнение объектов и значений JSON, равенство инвентаря семантики | — | — | вне ядра | CORE §0.3 (инструмент сборки) |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B01-Q8.** Равенство инвентаря семантики документов (JSON): у документационного конвейера нет компоненты в CORE §0.4 и нет строки в §0.3. Решит указание автора: переносится ли конвейер документации в src/tool, остаётся ли отдельным инструментом вне ядра или удаляется.

#### `tools/docs_grammar.lm2`

Групп: 2; элементов: 7; перенесено 0, частично 0, в очереди 0, отброшено 0, вне ядра 2, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 5–62 | M1-M4 | Запись байтов, литерала, элемента и поля при построении грамматики документов | — | — | вне ядра | CORE §0.3 (инструмент сборки) |
| G2 | 64–254 | M5-M7 | Построение грамматики документов: вывод, публикация, сборка из проверенного JSON | — | — | вне ядра | CORE §0.3 (инструмент сборки) |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B08-Q19.** dg_* и docs_grammar_build строят грамматику документов из проверенного JSON (миграция tools/build_docs.py). У документационного конвейера нет компоненты в CORE §0.4 и нет строки в §0.3. Неясно, переносится ли конвейер в новую линию и под каким именем. Решит указание автора или строка CORE §0.3 о конвейере документации.

#### `tools/docs_inventory.lm2`

Групп: 2; элементов: 7; перенесено 0, частично 0, в очереди 0, отброшено 0, вне ядра 2, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 7–115 | M1-M5 | Чтение источника документации, главы, примеры, строки и представления строк для описи | — | — | вне ядра | CORE §0.3 (инструмент сборки) |
| G2 | 117–214 | M6-M7 | Сравнение описей и запись JSON описи документации | — | — | вне ядра | CORE §0.3 (инструмент сборки) |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B03-Q13.** Конвейер документации (опись источников и примеров документации, проверки) не имеет компонента в CORE §0.3-§0.4: остаётся ли он инструментом на LMX в tools/, переносится ли в Python-службу lmx-dev или удаляется? Решит автор.

#### `tools/docs_json.lm2`

Групп: 3; элементов: 10; перенесено 0, частично 0, в очереди 0, отброшено 0, вне ядра 3, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 6–253 | M1-M5 | Чтение JSON: пробелы, hex, UTF-8, разбор и пропуск строк | — | — | вне ядра | CORE §0.3 (инструмент сборки) |
| G2 | 258–440 | M6-M9 | Пропуск значения, документ, поиск свойства, обход массива JSON | — | — | вне ядра | CORE §0.3 (инструмент сборки) |
| G3 | 445–492 | M10 | Запись строки JSON в поток | — | — | вне ядра | CORE §0.3 (инструмент сборки) |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B01-Q9.** Читатель и писатель JSON для документационного конвейера (строгий UTF-8, пропуск, поиск свойства): компоненты в CORE нет. Решит указание автора: общий ли это читатель JSON инструмента сборки (tool, CORE 0.3) или принадлежность только конвейера документации.

#### `tools/docs_matcher.lm2`

Групп: 1; элементов: 6; перенесено 0, частично 0, в очереди 0, отброшено 0, вне ядра 1, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 57–385 | M1-M6 | сопоставление строк документов: цепочки, самая длинная, слияние, коды изменений | — | — | вне ядра | CORE §0.3 (инструмент сборки) |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B10-Q10.** Line matching and pair checks of documents (dm_*, dp_*: opcodes, longest match, link and language checks of EN/RU document pairs) belong to the documentation pipeline, which has no component in CORE 0.3 or 0.4. Do they stay as tools outside the kernel, move to the Python service, or are dropped? Settled by the author decision on the documentation pipeline.

#### `tools/docs_pairs.lm2`

Групп: 1; элементов: 8; перенесено 0, частично 0, в очереди 0, отброшено 0, вне ядра 1, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 7–260 | M1-M8 | проверка пар документов на двух языках: маркеры, ссылки, абзацы, языки | — | — | вне ядра | CORE §0.3 (инструмент сборки) |

#### `tools/docs_render.lm2`

Групп: 3; элементов: 6; перенесено 0, частично 0, в очереди 0, отброшено 0, вне ядра 3, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 5–87 | M1-M3 | Подготовка и освобождение тел семантики документов для парной записи | — | — | вне ядра | CORE §0.3 (инструмент сборки) |
| G2 | 89–131 | M4-M5 | Псевдонимы глав и уникальность якорей результата | — | — | вне ядра | CORE §0.3 (инструмент сборки) |
| G3 | 137–240 | M6 | Запись документов семантики на двух языках с фазами отказа | — | — | вне ядра | CORE §0.3 (инструмент сборки) |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B01-Q10.** Подготовка тел семантики и запись парных документов (на двух языках) — часть документационного конвейера, компоненты в CORE нет. Решит указание автора о судьбе конвейера документации (см. Q8); модуль помечен как ещё не интегрированный с инвентарём и check_docs.

#### `tools/docs_semantics.lm2`

Групп: 2; элементов: 5; перенесено 0, частично 0, в очереди 0, отброшено 0, вне ядра 2, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 9–108 | M1-M2 | Вид файла и чтение источника семантики с защитой снимка | — | — | вне ядра | CORE §0.3 (инструмент сборки) |
| G2 | 112–251 | M3-M5 | Заголовки глав, их поля и чтение книги семантики | — | — | вне ядра | CORE §0.3 (инструмент сборки) |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B09-Q21.** Чтение источника и книги семантики (порт build_semantics.py) относится к документационному конвейеру: компонента в CORE нет. Остаётся ли в tools/, переносится в службу lmx-dev или удаляется? Решит указание автора о судьбе конвейера документации.

#### `tools/docs_text.lm2`

Групп: 1; элементов: 7; перенесено 0, частично 0, в очереди 0, отброшено 0, вне ядра 1, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 12–220 | M1-M7 | Текстовые помощники проверок документов: UTF-8, пробелы, строки, обрезка, поиск | — | — | вне ядра | CORE §0.3 (инструмент сборки) |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B04-Q15.** Текстовые помощники dt_* обслуживают проверки документации, для которых в CORE нет компонента. Относить ли их к tool (CORE §0.3) или вне плана ядра? Решит то же указание, что для docs_check_opening.

#### `tools/docs_unicode.lm2`

Групп: 1; элементов: 2; перенесено 0, частично 0, в очереди 0, отброшено 0, вне ядра 1, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 46–239 | M1-M2 | десятичное значение точки Unicode Nd и прогон десятичных цифр | — | — | вне ядра | CORE §0.3 (инструмент сборки) |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B07-Q17.** Unselected helpers dt_decimal and dt_decimal_run (Unicode Nd decimal values) for the documentation decimal regex. CORE 0.3 and 0.4 give the documentation pipeline no component. Is it tool, a docs tree, or dropped with the pipeline? Settled by the same ruling as the other documentation checkers.

#### `tools/graph_trans.lm2`

Групп: 3; элементов: 13; перенесено 0, частично 0, в очереди 2, отброшено 1, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 6 | M1 | включения C-заголовков | `translator` | — | в очереди | CORE 0.4 translator |
| G2 | 7–9 | M2-M4 | predef-строки модулей графа, переписывания, инструмента | `tool` (инструменты) | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G3 | 11–38 | M5-M13 | входы и main инструмента графа: parser, builder, интерпретатор и эмиттер одной программой | `translator` | — | в очереди | Opus, review; CORE 0.4 translator |

#### `tools/l2trans.lm2`

Групп: 3; элементов: 11; перенесено 0, частично 0, в очереди 2, отброшено 1, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 8 | M1 | включение C-заголовков и вход графа | `translator` | — | в очереди | CORE 0.4 translator |
| G2 | 9 | M2 | predef-строка | `tool` (инструменты) | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G3 | 11–42 | M3-M11 | вход l2trans: письмо MainLetter и main со списком аргументов | `translator` | — | в очереди | Opus, review; CORE 0.4 translator |

#### `tools/lmxchild.lm2`

Групп: 2; элементов: 14; перенесено 0, частично 0, в очереди 0, отброшено 2, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 8–10 | M1-M3 | включения C-заголовков stdio, stdlib, string | — | — | отброшено | CORE §0.3 (инструмент сборки) |
| G2 | 12–185 | M4-M14 | дочерняя программа самопроверки запуска: echo-args, exit-with, streams, cwd, sleep-touch | — | — | отброшено | Opus, review; CORE 0.3 |

#### `tools/lmxtool.lm2`

Групп: 3; элементов: 11; перенесено 0, частично 0, в очереди 2, отброшено 1, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 2 | M1 | C-заголовок единицы native-методов | `tool` (инструменты) | — | в очереди | CORE §0.3 (инструмент сборки) |
| G2 | 3 | M2 | predef-строка | `tool` (инструменты) | — | отброшено | ворота: `predef:` (план, раздел 3) |
| G3 | 5–32 | M3-M11 | точка входа lmxtool: письмо MainLetter и main со списком аргументов | `tool` (инструменты) | — | в очереди | CORE §0.3 (инструмент сборки) |

#### `tools/lmxtool_methods.lm2`

Групп: 9; элементов: 27; перенесено 0, частично 0, в очереди 4, отброшено 5, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 7–9 | M1-M3 | включения частей text, winargs, sha256 | `tool` (инструменты) | — | в очереди | CORE §0.3 (инструмент сборки) |
| G2 | 11–845 | M4 | ветка os: платформенные приёмники инструмента | `tool` (инструменты) | — | в очереди | CORE §0.3 (инструмент сборки) |
| G3 | 848–850 | M5 | хеш файла, сумма проверок, поиск строки, запуск себя дочерним | `tool` (инструменты) | — | в очереди | Opus, review; CORE 0.3 |
| G3 | 854–927 | M6-M9 | хеш файла, сумма проверок, поиск строки, запуск себя дочерним | — | — | отброшено | Opus, review |
| G4 | 932–1105 | M10-M16 | самопроверки: аргументы, выходы, потоки, cwd, тайм-аут, отказ запуска, поток хеша | — | — | отброшено | Opus, review |
| G5 | 1112–1347 | M17-M20 | проверки хеша, свидетельств, копии исполняемого и записи | — | — | отброшено | Opus, review |
| G6 | 1352–1486 | M21-M23 | схема набора проверок, воспроизведение строк, списки проверок | — | — | отброшено | Opus, review |
| G7 | 1490–1554 | M24-M25 | самотест, дочерние команды, запуск проверок и главный вход | — | — | отброшено | Opus, review |
| G7 | 1563–1874 | M26-M27 | самотест, дочерние команды, запуск проверок и главный вход | `tool` (инструменты) | — | в очереди | Opus, review; CORE 0.3 |

#### `tools/migrate.lm2`

Групп: 1; элементов: 7; перенесено 0, частично 0, в очереди 0, отброшено 1, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 22–452 | M1-M7 | миграция записей с двоеточием по переписи транслятора: места, пути, отчёт, запись | — | — | отброшено | CORE §0.3 (инструмент сборки) |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B05-Q11.** One-time source migration (colon writes to :=, census of translator sites). It is not build tooling in the sense of CORE 0.3. Is it tool, an archived migration tool, or dropped after the migration?

#### `tools/os_file_open.lm2`

Групп: 2; элементов: 2; перенесено 0, частично 0, в очереди 2, отброшено 0, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 4 | M1 | Подключение C-заголовков stdio и stdlib | `tool` (инструменты) | — | в очереди | CORE §0.3 (инструмент сборки) |
| G2 | 5–74 | M2 | Ветви os: открытие и удаление двоичных файлов по пути UTF-16 в Windows | `tool` (инструменты) | — | в очереди | CORE §0.3 (инструмент сборки) |

#### `tools/os_filesystem.lm2`

Групп: 3; элементов: 4; перенесено 0, частично 0, в очереди 0, отброшено 0, вне ядра 3, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 9 | M1 | включение C-заголовков | — | — | вне ядра | CORE §0.3 (инструмент сборки) |
| G2 | 11–70 | M2-M3 | список записей каталога: освобождение и добавление | — | — | вне ядра | Opus, review; CORE 0.3 |
| G3 | 72–302 | M4 | ветка os: обход каталогов платформы | — | — | вне ядра | Opus, review; CORE 0.3 |

#### `tools/os_native_path.lm2`

Групп: 2; элементов: 2; перенесено 0, частично 0, в очереди 2, отброшено 0, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 4 | M1 | Подключение C-заголовка stdlib | `tool` (инструменты) | — | в очереди | CORE §0.3 (инструмент сборки) |
| G2 | 5–25 | M2 | Ветви os: преобразование UTF-8 пути в родную форму (win широкая строка, иначе копия) | `tool` (инструменты) | — | в очереди | CORE §0.3 (инструмент сборки) |

#### `tools/os_paths.lm2`

Групп: 2; элементов: 4; перенесено 0, частично 0, в очереди 0, отброшено 0, вне ядра 2, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 59–124 | M1-M3 | Помощники разрешения пути: обратный стек частей, множество виденных ключей | — | — | вне ядра | CORE §0.3 (инструмент сборки) |
| G2 | 126–392 | M4 | Ветка os: POSIX-разрешитель пути без strict и платформенные заголовки | — | — | вне ядра | CORE §0.3 (инструмент сборки) |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B01-Q11.** POSIX-разрешитель путей (порт posixpath.realpath, strict=False) написан для инструментов документации; Windows-разрешитель — отдельная часть. Неясно, нужен ли он сборочному инструменту (tool, CORE 0.3) или только конвейеру документации; решит список зависимостей src/tool и указание по конвейеру документации.

#### `tools/os_windows_paths.lm2`

Групп: 1; элементов: 1; перенесено 0, частично 0, в очереди 0, отброшено 0, вне ядра 1, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 59–892 | M1 | Ветвь os: разрешитель путей Windows, порт ntpath realpath без strict | — | — | вне ядра | CORE §0.3 (инструмент сборки) |

Вопросы пакетов (группы, которые на них ссылались, решены: см. таблицу модуля):

- **B08-Q20.** Ветвь os win: разрешитель путей Windows (порт ntpath join, split, normpath, realpath без strict) для адаптера инструментов. Неясно, нужен ли он сборочному инструменту (tool, CORE §0.3) или только документационному конвейеру, у которого нет компоненты. Решит указание, какие инструменты в новой линии используют разрешитель путей.

#### `tools/replay.lm2`

Групп: 5; элементов: 24; перенесено 0, частично 0, в очереди 0, отброшено 5, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 11–63 | M1-M4 | создание каталогов и копирование файла с правом запуска | — | — | отброшено | Opus, review; CORE 0.3 |
| G2 | 66–255 | M5-M14 | разбор строк таблиц фикстур, поля, TSV и строки | — | — | отброшено | Opus, review; CORE 0.3 |
| G3 | 259–385 | M15-M17 | копия стадии и манифест хешей: запись и проверка | — | — | отброшено | Opus, review; CORE 0.3 |
| G4 | 388–541 | M18-M21 | запись и проверка исполняемых файлов записи воспроизведения | — | — | отброшено | Opus, review; CORE 0.3 |
| G5 | 545–784 | M22-M24 | воспроизведение строк таблицы: стадия, одна трансляция, итог DIFF | — | — | отброшено | Opus, review; CORE 0.3 |

#### `tools/sha256.lm2`

Групп: 4; элементов: 10; перенесено 0, частично 0, в очереди 4, отброшено 0, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 5–24 | M1-M4 | Помощники SHA-256: вращение, байт, слово, запись слова | `tool` (инструменты) | — | в очереди | Opus Q6; CORE 0.3; CORE §0.7 |
| G2 | 26–104 | M5-M6 | Начальное состояние и константы раундов SHA-256 | `tool` (инструменты) | — | в очереди | Opus Q6; CORE 0.3; CORE §0.7 |
| G3 | 107–187 | M7-M8 | Блок сжатия и завершение SHA-256 | `tool` (инструменты) | — | в очереди | Opus Q6; CORE 0.3; CORE §0.7 |
| G4 | 191–253 | M9-M10 | Хэш байтов в памяти и потока файла в виде шестнадцатеричной строки | `tool` (инструменты) | — | в очереди | Opus Q6; CORE 0.3; CORE §0.7 |

#### `tools/suite.lm2`

Групп: 8; элементов: 53; перенесено 0, частично 0, в очереди 0, отброшено 8, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 28–102 | M1-M5 | классы отказов сборки и проверок, счётчик проверок | — | — | отброшено | Opus, review; CORE 0.3 |
| G2 | 104–345 | M6-M15 | пути и схема строки набора: режимы, списки, библиотеки, проверка строки | — | — | отброшено | Opus, review; CORE 0.3 |
| G3 | 347–843 | M16-M25 | запуск строк набора: runs, machine, links, refuses, twins, fixtures | — | — | отброшено | Opus, review; CORE 0.3 |
| G4 | 848–957 | M26-M29 | проверка контроля набора, первая строка файла, размер файла | — | — | отброшено | Opus, review; CORE 0.3 |
| G5 | 967–1260 | M30-M33 | ворота сборки: снимок, выбор ОС, run_expect, итог GATE | — | — | отброшено | Opus, review; CORE 0.3 |
| G6 | 1263–1315 | M34-M36 | сравнение файлов по SHA-256, проверка инструмента, итог начальной сборки | — | — | отброшено | Opus, review; CORE 0.3 |
| G7 | 1327–1639 | M37-M42 | поколения сборки: снимок, пакет, продвижение, build_generation, bootstrap, rebuild | — | — | отброшено | Opus, review; CORE 0.3 |
| G8 | 1643–2151 | M43-M53 | набор проверок диагностики парсера P0 и границ: случаи, тексты, итоги | — | — | отброшено | Opus, review; CORE 0.3 |

#### `tools/text.lm2`

Групп: 2; элементов: 15; перенесено 0, частично 0, в очереди 2, отброшено 0, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 7–97 | M1-M10 | текстовые помощники инструмента: копия, склейка, сравнение, число, путь, hex | `tool` (инструменты) | — | в очереди | CORE §0.3 (инструмент сборки) |
| G2 | 102–187 | M11-M15 | чтение и запись файла целиком, предел размера, существование, равенство файлов | `tool` (инструменты) | — | в очереди | CORE §0.3 (инструмент сборки) |

#### `tools/unicode_lower.lm2`

Групп: 1; элементов: 8; перенесено 0, частично 0, в очереди 1, отброшено 0, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 48–247 | M1-M8 | сравнение путей Windows через простой нижний регистр Unicode 16 | `tool` (инструменты) | — | в очереди | CORE §0.3 (инструмент сборки) |

#### `tools/winargs.lm2`

Групп: 1; элементов: 4; перенесено 0, частично 0, в очереди 1, отброшено 0, вне ядра 0, открыто 0.

| Группа | Строки | Элементы | Назначение | Компонент | Модуль черновика | Исход | Основание |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| G1 | 7–81 | M1-M4 | сборка командной строки Windows с кавычками и обратными слэшами | `tool` (инструменты) | — | в очереди | CORE §0.3 (инструмент сборки) |

<!-- stage-0 section 2 end -->
