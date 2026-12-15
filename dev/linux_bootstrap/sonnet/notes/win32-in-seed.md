# Привязка сида к Windows: совпадения в C-файлах сида

Request ID: SONNET-HAIKU-WSL-20261204-01, задание A. Только чтение, `grep`-подобный поиск по файлам сида (`seed/c`, `seed/rt0`, `seed/headers`, `seed/rt0/headers`). Файлы: 136, строк: 799131.

Правило свёртки: если символ встречается больше 40 раз в файле, в полном списке показаны первые 5 строк и общее число.

## 1. Число совпадений по символам (файл → символ: число)

| файл | символы (ненулевые) | всего |
| --- | --- | ---: |
| seed/c/driver.c | GetTickCount: 4, WaitForSingleObject: 7, Sleep(: 2, <direct.h>: 1, _WIN32: 1, _mkdir: 1 | 16 |
| seed/c/lmxtool.c | _WIN32: 3, WideCharToMultiByte: 4, CreateFile: 8, CreateProcess: 1, WaitForSingleObject: 5, Sleep(: 2, GetTickCount: 2, GetModuleFileName: 1, CommandLineToArgv: 1, BCrypt: 6, .exe: 56, mingw (any case): 8, shell32: 2, windows.h: 1, WIN32: 1, HANDLE: 1, DWORD: 7, pthread: 1, MultiByteToWideChar: 2, _wfopen: 2, MAX_PATH: 1, \\?\ prefix: 3 | 118 |
| seed/c/l2trans.c | _WIN32: 1, wchar_t: 2, .exe: 2 | 5 |
| seed/c/backend.c | _WIN32: 2, .exe: 1 | 3 |
| seed/c/l2_libc.c | — | 0 |
| seed/rt0/driver.c | GetTickCount: 4, WaitForSingleObject: 7, Sleep(: 2, <direct.h>: 1, _WIN32: 1, _mkdir: 1 | 16 |
| seed/headers/l1src/l1_backend_scratch.lm1.h | — | 0 |
| seed/headers/l1src/p0.lm1.h | — | 0 |
| seed/headers/l2src/convert_impl.lm1.h | — | 0 |
| seed/headers/l2src/l1_backend_emit.lm1.h | — | 0 |
| seed/headers/l2src/l1_backend_platform_posix.lm1.h | unistd.h: 1 | 1 |
| seed/headers/l2src/l1_backend_platform_win.lm1.h | windows.h: 1, <direct.h>: 1 | 2 |
| seed/headers/l2src/l1_backend_state_helpers.lm1.h | — | 0 |
| seed/headers/l2src/l1_backend_text.lm1.h | — | 0 |
| seed/headers/l2src/l2_application.lm1.h | — | 0 |
| seed/headers/l2src/l2_consumer_uses.lm1.h | — | 0 |
| seed/headers/l2src/l2_consumer_uses_abi.lm1.h | — | 0 |
| seed/headers/l2src/l2_copy_uses.lm1.h | — | 0 |
| seed/headers/l2src/l2_driver.lm1.h | — | 0 |
| seed/headers/l2src/l2_frontend_alloc.lm1.h | — | 0 |
| seed/headers/l2src/l2_frontend_context.lm1.h | — | 0 |
| seed/headers/l2src/l2_frontend_coords.lm1.h | — | 0 |
| seed/headers/l2src/l2_frontend_core.lm1.h | — | 0 |
| seed/headers/l2src/l2_frontend_emit.lm1.h | — | 0 |
| seed/headers/l2src/l2_frontend_graph.lm1.h | — | 0 |
| seed/headers/l2src/l2_frontend_helpers.lm1.h | — | 0 |
| seed/headers/l2src/l2_frontend_intern.lm1.h | — | 0 |
| seed/headers/l2src/l2_frontend_lower.lm1.h | — | 0 |
| seed/headers/l2src/l2_frontend_resolve.lm1.h | — | 0 |
| seed/headers/l2src/l2_frontend_types.lm1.h | — | 0 |
| seed/headers/l2src/l2_frontend_useplan.lm1.h | — | 0 |
| seed/headers/l2src/l2_frontend_values.lm1.h | — | 0 |
| seed/headers/l2src/l2_frontend_views.lm1.h | — | 0 |
| seed/headers/l2src/l2_graph_build.lm1.h | — | 0 |
| seed/headers/l2src/l2_machine_types.lm1.h | — | 0 |
| seed/headers/l2src/l2_machine_types_abi.lm1.h | — | 0 |
| seed/headers/l2src/l2_receiving_source.lm1.h | — | 0 |
| seed/headers/l2src/l2_receiving_source_abi.lm1.h | — | 0 |
| seed/headers/l2src/lmx.lm1.h | — | 0 |
| seed/headers/l2src/lmxtool_methods.lm1.h | windows.h: 5 | 5 |
| seed/headers/l2src/lmx_arena.lm1.h | — | 0 |
| seed/headers/l2src/lmx_arena_blocks.lm1.h | — | 0 |
| seed/headers/l2src/lmx_arena_refs.lm1.h | — | 0 |
| seed/headers/l2src/lmx_array_owned.lm1.h | — | 0 |
| seed/headers/l2src/lmx_array_ref_owned.lm1.h | — | 0 |
| seed/headers/l2src/lmx_call.lm1.h | — | 0 |
| seed/headers/l2src/lmx_chars.lm1.h | — | 0 |
| seed/headers/l2src/lmx_chars_owned.lm1.h | — | 0 |
| seed/headers/l2src/lmx_checks.lm1.h | — | 0 |
| seed/headers/l2src/lmx_child.lm1.h | — | 0 |
| seed/headers/l2src/lmx_clock.lm1.h | — | 0 |
| seed/headers/l2src/lmx_gc.lm1.h | — | 0 |
| seed/headers/l2src/lmx_graph.lm1.h | — | 0 |
| seed/headers/l2src/lmx_graph_copy_owned.lm1.h | — | 0 |
| seed/headers/l2src/lmx_graph_run.lm1.h | — | 0 |
| seed/headers/l2src/lmx_ids.lm1.h | — | 0 |
| seed/headers/l2src/lmx_implements.lm1.h | — | 0 |
| seed/headers/l2src/lmx_implements_resolve.lm1.h | — | 0 |
| seed/headers/l2src/lmx_language_words.lm1.h | — | 0 |
| seed/headers/l2src/lmx_list_owned.lm1.h | — | 0 |
| seed/headers/l2src/lmx_manager.lm1.h | — | 0 |
| seed/headers/l2src/lmx_manager_running.lm1.h | — | 0 |
| seed/headers/l2src/lmx_merge_owned.lm1.h | — | 0 |
| seed/headers/l2src/lmx_message.lm1.h | — | 0 |
| seed/headers/l2src/lmx_orphan.lm1.h | — | 0 |
| seed/headers/l2src/lmx_pool.lm1.h | — | 0 |
| seed/headers/l2src/lmx_post.lm1.h | — | 0 |
| seed/headers/l2src/lmx_primitive.lm1.h | — | 0 |
| seed/headers/l2src/lmx_primitive_profile.lm1.h | — | 0 |
| seed/headers/l2src/lmx_process_deadline.lm1.h | — | 0 |
| seed/headers/l2src/lmx_reparent.lm1.h | — | 0 |
| seed/headers/l2src/lmx_root.lm1.h | — | 0 |
| seed/headers/l2src/lmx_schedule.lm1.h | — | 0 |
| seed/headers/l2src/lmx_scratch.lm1.h | — | 0 |
| seed/headers/l2src/lmx_service.lm1.h | — | 0 |
| seed/headers/l2src/lmx_settle.lm1.h | — | 0 |
| seed/headers/l2src/lmx_source_names.lm1.h | — | 0 |
| seed/headers/l2src/lmx_thread.lm1.h | — | 0 |
| seed/headers/l2src/lmx_turn.lm1.h | — | 0 |
| seed/headers/l2src/lmx_types.lm1.h | — | 0 |
| seed/headers/l2src/lmx_value.lm1.h | — | 0 |
| seed/headers/l2src/lmx_value_owned.lm1.h | — | 0 |
| seed/headers/l2src/lmx_walk.lm1.h | — | 0 |
| seed/headers/l2src/lmx_walk_values.lm1.h | — | 0 |
| seed/headers/l2src/lmx_win32_api.lm1.h | GetTickCount: 1, Sleep(: 1, WaitForSingleObject: 1 | 3 |
| seed/headers/l2src/p0_own.lm1.h | — | 0 |
| seed/headers/l2src/p0_parser.lm1.h | — | 0 |
| seed/headers/l2src/p0_scan.lm1.h | — | 0 |
| seed/headers/l2src/p0_text.lm1.h | — | 0 |
| seed/rt0/headers/l2src/l2_driver.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_arena.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_arena_blocks.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_arena_refs.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_array_owned.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_array_ref_owned.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_call.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_chars.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_chars_owned.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_checks.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_child.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_clock.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_gc.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_graph.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_graph_copy_owned.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_graph_run.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_ids.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_implements.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_implements_resolve.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_language_words.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_list_owned.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_manager.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_manager_running.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_merge_owned.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_message.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_orphan.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_pool.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_post.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_primitive.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_primitive_profile.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_process_deadline.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_reparent.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_root.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_schedule.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_scratch.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_service.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_settle.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_source_names.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_thread.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_turn.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_types.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_value.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_value_owned.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_walk.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_walk_values.lm1.h | — | 0 |
| seed/rt0/headers/l2src/lmx_win32_api.lm1.h | GetTickCount: 1, Sleep(: 1, WaitForSingleObject: 1 | 3 |

## 2. Системные #include и число использований

Число использований — сумма совпадений по заранее заданному словарю имён для заголовка (строки #include не считаются). Словарь не полный, это ориентир.

### seed/c/driver.c

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| <direct.h> | 1 | 2 |
| <errno.h> | 1 | 2 |
| (словарь float.h, без #include) | 0 | 6 |
| <limits.h> | 4 | 62 |
| <stddef.h> | 29 | 11685 |
| <stdint.h> | 30 | 227 |
| <stdio.h> | 6 | 292 |
| <stdlib.h> | 17 | 756 |
| <string.h> | 14 | 678 |
| (словарь unistd.h, без #include) | 0 | 7 |
| (словарь windows.h, без #include) | 0 | 13 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/c/lmxtool.c

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 6 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 2 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 6 |
| (словарь stddef.h, без #include) | 0 | 6063 |
| <stdint.h> | 1 | 15 |
| <stdio.h> | 2 | 904 |
| <stdlib.h> | 2 | 1028 |
| <string.h> | 2 | 480 |
| (словарь unistd.h, без #include) | 0 | 4 |
| (словарь windows.h, без #include) | 0 | 33 |
| (словарь winioctl.h, без #include) | 0 | 1 |

### seed/c/l2trans.c

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 2 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| <limits.h> | 1 | 158 |
| (словарь stddef.h, без #include) | 0 | 8518 |
| <stdint.h> | 1 | 7 |
| <stdio.h> | 5 | 2792 |
| <stdlib.h> | 4 | 361 |
| <string.h> | 4 | 618 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/c/backend.c

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 2 |
| (словарь direct.h, без #include) | 0 | 1 |
| <errno.h> | 1 | 2 |
| (словарь float.h, без #include) | 0 | 0 |
| <limits.h> | 1 | 6 |
| (словарь stddef.h, без #include) | 0 | 4939 |
| (словарь stdint.h, без #include) | 0 | 51 |
| <stdio.h> | 2 | 155 |
| <stdlib.h> | 2 | 194 |
| <string.h> | 2 | 103 |
| (словарь unistd.h, без #include) | 0 | 1 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/c/l2_libc.c

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 0 |
| <stdint.h> | 1 | 0 |
| <stdio.h> | 1 | 2 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/driver.c

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| <direct.h> | 1 | 2 |
| <errno.h> | 1 | 2 |
| (словарь float.h, без #include) | 0 | 4 |
| <limits.h> | 4 | 42 |
| <stddef.h> | 29 | 10628 |
| <stdint.h> | 30 | 87 |
| <stdio.h> | 5 | 213 |
| <stdlib.h> | 17 | 700 |
| <string.h> | 14 | 638 |
| (словарь unistd.h, без #include) | 0 | 7 |
| (словарь windows.h, без #include) | 0 | 13 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l1src/p0.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 89 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/convert_impl.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| <float.h> | 1 | 0 |
| <limits.h> | 1 | 0 |
| <stddef.h> | 1 | 8 |
| <stdint.h> | 2 | 72 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/l1_backend_emit.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 2 | 3 |
| <stdint.h> | 1 | 0 |
| <stdio.h> | 1 | 0 |
| <stdlib.h> | 1 | 0 |
| <string.h> | 1 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/l1_backend_platform_posix.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 2 | 1 |
| <stdint.h> | 1 | 0 |
| <stdio.h> | 1 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| <unistd.h> | 1 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/l1_backend_platform_win.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| <direct.h> | 1 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 2 | 1 |
| <stdint.h> | 1 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| <windows.h> | 1 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/l1_backend_state_helpers.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| <limits.h> | 1 | 0 |
| <stddef.h> | 2 | 4 |
| <stdint.h> | 1 | 0 |
| <stdio.h> | 1 | 0 |
| <stdlib.h> | 1 | 0 |
| <string.h> | 1 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/l1_backend_text.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 2 | 24 |
| <stdint.h> | 1 | 0 |
| <stdio.h> | 1 | 0 |
| <stdlib.h> | 1 | 0 |
| <string.h> | 1 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/l2_application.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| (словарь stddef.h, без #include) | 0 | 20 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/l2_consumer_uses.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| <limits.h> | 1 | 0 |
| <stddef.h> | 1 | 0 |
| <stdint.h> | 1 | 0 |
| <stdio.h> | 1 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| <string.h> | 1 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/l2_consumer_uses_abi.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| (словарь stddef.h, без #include) | 0 | 3 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/l2_copy_uses.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| <limits.h> | 1 | 0 |
| <stddef.h> | 1 | 2 |
| <stdint.h> | 2 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| <stdlib.h> | 1 | 0 |
| <string.h> | 1 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/l2_driver.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| <limits.h> | 1 | 0 |
| <stddef.h> | 1 | 20 |
| <stdint.h> | 2 | 0 |
| <stdio.h> | 1 | 0 |
| <stdlib.h> | 1 | 0 |
| <string.h> | 1 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/l2_frontend_alloc.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| <limits.h> | 1 | 0 |
| <stddef.h> | 2 | 13 |
| <stdint.h> | 2 | 0 |
| <stdio.h> | 1 | 0 |
| <stdlib.h> | 1 | 0 |
| <string.h> | 1 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/l2_frontend_context.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| <limits.h> | 1 | 0 |
| <stddef.h> | 2 | 8 |
| <stdint.h> | 1 | 0 |
| <stdio.h> | 1 | 0 |
| <stdlib.h> | 1 | 0 |
| <string.h> | 1 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/l2_frontend_coords.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| <limits.h> | 1 | 0 |
| <stddef.h> | 2 | 11 |
| <stdint.h> | 1 | 0 |
| <stdio.h> | 1 | 0 |
| <stdlib.h> | 1 | 0 |
| <string.h> | 1 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/l2_frontend_core.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 2 | 16 |
| <stdint.h> | 1 | 0 |
| <stdio.h> | 1 | 0 |
| <stdlib.h> | 1 | 0 |
| <string.h> | 1 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/l2_frontend_emit.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 2 | 4 |
| <stdint.h> | 1 | 0 |
| <stdio.h> | 1 | 0 |
| <stdlib.h> | 1 | 0 |
| <string.h> | 1 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/l2_frontend_graph.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 0 |
| <stdint.h> | 1 | 0 |
| <stdio.h> | 1 | 0 |
| <stdlib.h> | 1 | 0 |
| <string.h> | 1 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/l2_frontend_helpers.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| <limits.h> | 1 | 0 |
| <stddef.h> | 2 | 39 |
| <stdint.h> | 1 | 0 |
| <stdio.h> | 1 | 0 |
| <stdlib.h> | 1 | 0 |
| <string.h> | 1 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/l2_frontend_intern.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 2 | 10 |
| <stdint.h> | 1 | 0 |
| <stdio.h> | 1 | 0 |
| <stdlib.h> | 1 | 0 |
| <string.h> | 1 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/l2_frontend_lower.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 2 | 12 |
| <stdint.h> | 1 | 0 |
| <stdio.h> | 1 | 0 |
| <stdlib.h> | 1 | 0 |
| <string.h> | 1 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/l2_frontend_resolve.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 2 | 14 |
| <stdint.h> | 1 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| <stdlib.h> | 1 | 0 |
| <string.h> | 1 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/l2_frontend_types.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| <limits.h> | 1 | 0 |
| <stddef.h> | 2 | 3 |
| <stdint.h> | 1 | 0 |
| <stdio.h> | 1 | 0 |
| <stdlib.h> | 1 | 0 |
| <string.h> | 1 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/l2_frontend_useplan.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 2 | 2 |
| <stdint.h> | 1 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| <stdlib.h> | 1 | 0 |
| <string.h> | 1 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/l2_frontend_values.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| <limits.h> | 1 | 0 |
| <stddef.h> | 2 | 9 |
| <stdint.h> | 1 | 0 |
| <stdio.h> | 1 | 0 |
| <stdlib.h> | 1 | 0 |
| <string.h> | 1 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/l2_frontend_views.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| <limits.h> | 1 | 0 |
| <stddef.h> | 2 | 2 |
| <stdint.h> | 1 | 0 |
| <stdio.h> | 1 | 0 |
| <stdlib.h> | 1 | 0 |
| <string.h> | 1 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/l2_graph_build.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| <limits.h> | 1 | 0 |
| <stddef.h> | 1 | 0 |
| <stdint.h> | 1 | 0 |
| <stdio.h> | 1 | 0 |
| <stdlib.h> | 1 | 0 |
| <string.h> | 1 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/l2_machine_types.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 2 | 0 |
| <stdint.h> | 1 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/l2_receiving_source.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 0 |
| <stdint.h> | 1 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 26 |
| <stdint.h> | 1 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmxtool_methods.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| <bcrypt.h> | 1 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| <limits.h> | 1 | 0 |
| <stddef.h> | 2 | 0 |
| <stdint.h> | 1 | 0 |
| <stdio.h> | 3 | 0 |
| <stdlib.h> | 5 | 0 |
| <string.h> | 3 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| <windows.h> | 5 | 0 |
| <winioctl.h> | 1 | 0 |

### seed/headers/l2src/lmx_arena.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| (словарь stddef.h, без #include) | 0 | 74 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_arena_blocks.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 2 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_arena_refs.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 13 |
| <stdint.h> | 1 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| <stdlib.h> | 1 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_array_owned.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 15 |
| <stdint.h> | 1 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| <stdlib.h> | 1 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_array_ref_owned.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 4 |
| <stdint.h> | 1 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| <stdlib.h> | 1 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_call.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 15 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_chars.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 0 |
| <stdint.h> | 1 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_chars_owned.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 0 |
| <stdint.h> | 1 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| <stdlib.h> | 1 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_checks.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 0 |
| <stdint.h> | 1 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_clock.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| (словарь stddef.h, без #include) | 0 | 7 |
| <stdint.h> | 1 | 3 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_gc.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 0 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_graph.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| <float.h> | 1 | 0 |
| <limits.h> | 1 | 0 |
| <stddef.h> | 1 | 43 |
| <stdint.h> | 1 | 0 |
| <stdio.h> | 1 | 0 |
| <stdlib.h> | 1 | 0 |
| <string.h> | 1 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_graph_copy_owned.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 61 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_graph_run.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 49 |
| <stdint.h> | 1 | 0 |
| <stdio.h> | 1 | 0 |
| <stdlib.h> | 1 | 0 |
| <string.h> | 1 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_ids.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 14 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_implements.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 78 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_implements_resolve.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| (словарь stddef.h, без #include) | 0 | 8 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_language_words.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 1 |
| <stdint.h> | 1 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| <string.h> | 1 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_list_owned.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 5 |
| <stdint.h> | 1 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_manager.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 3 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 1 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_manager_running.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| (словарь stddef.h, без #include) | 0 | 2 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_merge_owned.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| <limits.h> | 1 | 0 |
| <stddef.h> | 1 | 68 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_message.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| (словарь stddef.h, без #include) | 0 | 0 |
| <stdint.h> | 1 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_orphan.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 3 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_pool.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| <limits.h> | 1 | 0 |
| <stddef.h> | 1 | 24 |
| <stdint.h> | 1 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| <stdlib.h> | 1 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_post.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 13 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_primitive.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 4 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_primitive_profile.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| <limits.h> | 1 | 44 |
| (словарь stddef.h, без #include) | 0 | 9 |
| <stdint.h> | 1 | 30 |
| <stdio.h> | 1 | 0 |
| <stdlib.h> | 1 | 0 |
| <string.h> | 1 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_process_deadline.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| (словарь stddef.h, без #include) | 0 | 1 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_reparent.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| (словарь stddef.h, без #include) | 0 | 5 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_root.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 6 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 1 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_schedule.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 0 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_scratch.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| (словарь stddef.h, без #include) | 0 | 9 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_service.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 8 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_settle.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| (словарь stddef.h, без #include) | 0 | 1 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_source_names.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| (словарь stddef.h, без #include) | 0 | 15 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_thread.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 12 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_types.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 40 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_value_owned.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 4 |
| <stdint.h> | 1 | 0 |
| <stdio.h> | 1 | 0 |
| <stdlib.h> | 1 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_walk.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| (словарь stddef.h, без #include) | 0 | 80 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_walk_values.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| <limits.h> | 1 | 0 |
| <stddef.h> | 1 | 149 |
| <stdint.h> | 1 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| <string.h> | 1 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/lmx_win32_api.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 1 |
| <stdint.h> | 1 | 1 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 4 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/p0_own.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 11 |
| <stdint.h> | 1 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| <stdlib.h> | 1 | 0 |
| <string.h> | 1 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/p0_parser.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| <ctype.h> | 1 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| <limits.h> | 1 | 0 |
| <stddef.h> | 1 | 21 |
| <stdint.h> | 1 | 0 |
| <stdio.h> | 1 | 0 |
| <stdlib.h> | 1 | 0 |
| <string.h> | 1 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/p0_scan.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| <ctype.h> | 1 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 21 |
| <stdint.h> | 1 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/headers/l2src/p0_text.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 6 |
| <stdint.h> | 1 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| <string.h> | 1 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/l2_driver.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| <limits.h> | 1 | 0 |
| <stddef.h> | 1 | 20 |
| <stdint.h> | 2 | 0 |
| <stdio.h> | 1 | 0 |
| <stdlib.h> | 1 | 0 |
| <string.h> | 1 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 23 |
| <stdint.h> | 1 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_arena.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| (словарь stddef.h, без #include) | 0 | 67 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_arena_blocks.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 2 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_arena_refs.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 13 |
| <stdint.h> | 1 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| <stdlib.h> | 1 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_array_owned.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 11 |
| <stdint.h> | 1 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| <stdlib.h> | 1 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_array_ref_owned.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 4 |
| <stdint.h> | 1 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| <stdlib.h> | 1 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_call.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 15 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_chars.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 0 |
| <stdint.h> | 1 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_chars_owned.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 0 |
| <stdint.h> | 1 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| <stdlib.h> | 1 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_checks.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 0 |
| <stdint.h> | 1 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_clock.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| (словарь stddef.h, без #include) | 0 | 7 |
| <stdint.h> | 1 | 3 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_gc.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 0 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_graph.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| <float.h> | 1 | 0 |
| <limits.h> | 1 | 0 |
| <stddef.h> | 1 | 40 |
| <stdint.h> | 1 | 0 |
| <stdio.h> | 1 | 0 |
| <stdlib.h> | 1 | 0 |
| <string.h> | 1 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_graph_copy_owned.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 61 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_graph_run.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 48 |
| <stdint.h> | 1 | 0 |
| <stdio.h> | 1 | 0 |
| <stdlib.h> | 1 | 0 |
| <string.h> | 1 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_ids.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 14 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_implements.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 78 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_implements_resolve.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| (словарь stddef.h, без #include) | 0 | 8 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_language_words.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 1 |
| <stdint.h> | 1 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| <string.h> | 1 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_list_owned.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 5 |
| <stdint.h> | 1 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_manager.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 3 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 1 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_manager_running.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| (словарь stddef.h, без #include) | 0 | 2 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_merge_owned.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| <limits.h> | 1 | 0 |
| <stddef.h> | 1 | 68 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_message.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| (словарь stddef.h, без #include) | 0 | 0 |
| <stdint.h> | 1 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_orphan.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 3 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_pool.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| <limits.h> | 1 | 0 |
| <stddef.h> | 1 | 22 |
| <stdint.h> | 1 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| <stdlib.h> | 1 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_post.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 13 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_primitive.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 4 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_primitive_profile.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| (словарь stddef.h, без #include) | 0 | 3 |
| <stdint.h> | 1 | 8 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_process_deadline.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| (словарь stddef.h, без #include) | 0 | 1 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_reparent.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| (словарь stddef.h, без #include) | 0 | 5 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_root.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 6 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 1 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_schedule.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 0 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_scratch.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| (словарь stddef.h, без #include) | 0 | 9 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_service.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 8 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_settle.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| (словарь stddef.h, без #include) | 0 | 1 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_source_names.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| (словарь stddef.h, без #include) | 0 | 15 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_thread.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 12 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_types.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 30 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_value_owned.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 4 |
| <stdint.h> | 1 | 0 |
| <stdio.h> | 1 | 0 |
| <stdlib.h> | 1 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_walk.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| (словарь stddef.h, без #include) | 0 | 80 |
| (словарь stdint.h, без #include) | 0 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_walk_values.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| <limits.h> | 1 | 0 |
| <stddef.h> | 1 | 149 |
| <stdint.h> | 1 | 0 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| <string.h> | 1 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 0 |
| (словарь winioctl.h, без #include) | 0 | 0 |

### seed/rt0/headers/l2src/lmx_win32_api.lm1.h

| заголовок | строк #include | ориентировочно использований |
| --- | ---: | ---: |
| (словарь bcrypt.h, без #include) | 0 | 0 |
| (словарь ctype.h, без #include) | 0 | 0 |
| (словарь direct.h, без #include) | 0 | 0 |
| (словарь errno.h, без #include) | 0 | 0 |
| (словарь float.h, без #include) | 0 | 0 |
| (словарь limits.h, без #include) | 0 | 0 |
| <stddef.h> | 1 | 1 |
| <stdint.h> | 1 | 1 |
| (словарь stdio.h, без #include) | 0 | 0 |
| (словарь stdlib.h, без #include) | 0 | 0 |
| (словарь string.h, без #include) | 0 | 0 |
| (словарь unistd.h, без #include) | 0 | 0 |
| (словарь windows.h, без #include) | 0 | 4 |
| (словарь winioctl.h, без #include) | 0 | 0 |

## 3. Полный список совпадений (файл:строка | символ | 100 символов контекста)

### seed/c/driver.c

#### GetTickCount — 4

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/c/driver.c:67606 | GetTickCount | return (((uint64_t)GetTickCount64())); |
| seed/c/driver.c:67610 | GetTickCount | return (((unsigned long)GetTickCount64())); |
| seed/c/driver.c:67621 | GetTickCount | return lmx_clock_elapsed(l2_p3_0_start, (((uint64_t)GetTickCount64()))); |
| seed/c/driver.c:67625 | GetTickCount | return (((size_t)GetTickCount64())); |

#### WaitForSingleObject — 7

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/c/driver.c:67690 | WaitForSingleObject | WaitForSingleObject(l2_p1_0_d->thread, INFINITE); |
| seed/c/driver.c:67708 | WaitForSingleObject | l2_q3_code = WaitForSingleObject(l2_q2_d->event, (((unsigned long)l2_q2_d -> wait_ms))); |
| seed/c/driver.c:72560 | WaitForSingleObject | if (WaitForSingleObject(l2_p7_0_slot->lane, 0U) != WAIT_OBJECT_0) { |
| seed/c/driver.c:72678 | WaitForSingleObject | WaitForSingleObject(l2_q13_slot->lane, INFINITE); |
| seed/c/driver.c:80164 | WaitForSingleObject | if (WaitForSingleObject(l2_p0_0_slot->lane, 0U) == WAIT_OBJECT_0) { |
| seed/c/driver.c:80195 | WaitForSingleObject | if (WaitForSingleObject(l2_p4_0_handle, 0U) == WAIT_TIMEOUT) { |
| seed/c/driver.c:80205 | WaitForSingleObject | WaitForSingleObject(l2_p5_0_handle, INFINITE); |

#### Sleep( — 2

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/c/driver.c:72455 | Sleep( | Sleep(1U); |
| seed/c/driver.c:80171 | Sleep( | Sleep(((((unsigned long)l2_p1_0_ms)))); |

#### <direct.h> — 1

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/c/driver.c:118729 | <direct.h> | #include <direct.h> |

#### _WIN32 — 1

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/c/driver.c:118730 | _WIN32 | #ifdef _WIN32 |

#### _mkdir — 1

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/c/driver.c:121085 | _mkdir | l2_q126_rc = ((_mkdir(l2_p44_0_path))); |

### seed/c/lmxtool.c

#### _WIN32 — 3

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/c/lmxtool.c:7 | _WIN32 | #ifdef _WIN32 |
| seed/c/lmxtool.c:40013 | _WIN32 | char * l2_t99 = (((char *)("#ifdef _WIN32"))); |
| seed/c/lmxtool.c:40018 | _WIN32 | char * l2_t102 = (((char *)(": the C's only #ifdef _WIN32 is the target guard's"))); |

#### WideCharToMultiByte — 4

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/c/lmxtool.c:441 | WideCharToMultiByte | l2_q1_n = ((WideCharToMultiByte(CP_UTF8, 0, l2_q0_w, -1, 0, 0, 0, 0))); |
| seed/c/lmxtool.c:452 | WideCharToMultiByte | if (WideCharToMultiByte(CP_UTF8, 0, l2_q0_w, -1, l2_q2_s, l2_t0, 0, 0) != l2_q1_n) { |
| seed/c/lmxtool.c:45436 | WideCharToMultiByte | l2_q1209_needed = ((WideCharToMultiByte(CP_UTF8, WC_ERR_INVALID_CHARS, l2_p266_0_wide, l2_t12, 0, 0, |
| seed/c/lmxtool.c:45448 | WideCharToMultiByte | if (WideCharToMultiByte(CP_UTF8, WC_ERR_INVALID_CHARS, l2_p266_0_wide, l2_t13, l2_q1207_text, l2_t14 |

#### CreateFile — 8

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/c/lmxtool.c:645 | CreateFile | l2_q14_hin = (((void *)((CreateFileW(l2_q9_wnul, GENERIC_READ, (FILE_SHARE_READ \| FILE_SHARE_WRITE) |
| seed/c/lmxtool.c:647 | CreateFile | l2_q15_hout = (((void *)((CreateFileW(l2_q9_wnul, GENERIC_WRITE, (FILE_SHARE_READ \| FILE_SHARE_WRIT |
| seed/c/lmxtool.c:650 | CreateFile | l2_q15_hout = (((void *)((CreateFileW(l2_q12_wout, GENERIC_WRITE, FILE_SHARE_READ, l2_q3_sa, CREATE_ |
| seed/c/lmxtool.c:661 | CreateFile | l2_q16_herr = (((void *)((CreateFileW(l2_q9_wnul, GENERIC_WRITE, (FILE_SHARE_READ \| FILE_SHARE_WRIT |
| seed/c/lmxtool.c:669 | CreateFile | l2_q16_herr = (((void *)((CreateFileW(l2_q13_werr, GENERIC_WRITE, FILE_SHARE_READ, l2_q3_sa, CREATE_ |
| seed/c/lmxtool.c:44936 | CreateFile | l2_q1175_handle = (((void *)((CreateFileW(l2_q1174_wpath, 0U, (FILE_SHARE_READ \| FILE_SHARE_WRITE \ |
| seed/c/lmxtool.c:45487 | CreateFile | l2_q1211_handle = (((void *)((CreateFileW(l2_q1210_wpath, 0U, 0U, 0, OPEN_EXISTING, FILE_FLAG_BACKUP |
| seed/c/lmxtool.c:45673 | CreateFile | l2_q1223_handle = (((void *)((CreateFileW(l2_q1222_wpath, 0U, 0U, 0, OPEN_EXISTING, (FILE_FLAG_OPEN_ |

#### CreateProcess — 1

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/c/lmxtool.c:703 | CreateProcess | if (CreateProcessW(l2_q8_wexe, l2_q10_wcmd, 0, 0, TRUE, (CREATE_NO_WINDOW \| CREATE_SUSPENDED), 0, l |

#### WaitForSingleObject — 5

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/c/lmxtool.c:742 | WaitForSingleObject | WaitForSingleObject(l2_q5_pi->hProcess, INFINITE); |
| seed/c/lmxtool.c:749 | WaitForSingleObject | l2_q25_w = ((WaitForSingleObject(l2_q5_pi->hProcess, l2_q24_limit))); |
| seed/c/lmxtool.c:769 | WaitForSingleObject | WaitForSingleObject(l2_q5_pi->hProcess, INFINITE); |
| seed/c/lmxtool.c:780 | WaitForSingleObject | WaitForSingleObject(l2_q5_pi->hProcess, INFINITE); |
| seed/c/lmxtool.c:16095 | WaitForSingleObject | if (fputs("# THE WIN32 NAMES THE KERNEL CALLS, declared here instead of <windows.h> (next_core_tasks |

#### Sleep( — 2

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/c/lmxtool.c:814 | Sleep( | Sleep(5U); |
| seed/c/lmxtool.c:884 | Sleep( | Sleep(l2_p4_0_ms); |

#### GetTickCount — 2

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/c/lmxtool.c:880 | GetTickCount | return ((((size_t)GetTickCount64()))); |
| seed/c/lmxtool.c:16095 | GetTickCount | if (fputs("# THE WIN32 NAMES THE KERNEL CALLS, declared here instead of <windows.h> (next_core_tasks |

#### GetModuleFileName — 1

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/c/lmxtool.c:936 | GetModuleFileName | l2_q33_n = ((GetModuleFileNameW(0, l2_q34_w, l2_q32_cap))); |

#### CommandLineToArgv — 1

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/c/lmxtool.c:976 | CommandLineToArgv | l2_q37_list = (((WCHAR **)((CommandLineToArgvW(GetCommandLineW(), l2_q36_count))))); |

#### BCrypt — 6

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/c/lmxtool.c:1269 | BCrypt | l2_t4 = (BCryptOpenAlgorithmProvider(l2_q54_alg, BCRYPT_SHA256_ALGORITHM, 0, 0U) == 0) != 0; |
| seed/c/lmxtool.c:1276 | BCrypt | if (BCryptCreateHash(l2_t13, l2_q55_hh, 0, 0U, 0, 0U, 0U) == 0) { |
| seed/c/lmxtool.c:1303 | BCrypt | l2_t19 = (BCryptHashData(l2_t24, ((((void *)l2_q57_buf))), ((((unsigned)l2_q59_got))), 0U) != 0) !=  |
| seed/c/lmxtool.c:1325 | BCrypt | l2_t25 = (BCryptFinishHash(l2_t31, ((((void *)l2_q56_digest))), 32U, 0U) == 0) != 0; |
| seed/c/lmxtool.c:1343 | BCrypt | BCryptDestroyHash(l2_t39); |
| seed/c/lmxtool.c:1349 | BCrypt | BCryptCloseAlgorithmProvider(l2_t44, 0U); |

#### .exe — 56

(свёрнуто: показаны первые 5 из 56)

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/c/lmxtool.c:2258 | .exe | char * l2_t1 = (((char *)("no such program.exe"))); |
| seed/c/lmxtool.c:2864 | .exe | char * l2_t20 = (((char *)("copy.exe"))); |
| seed/c/lmxtool.c:2982 | .exe | l2_q140_text = (((char *)(("$ C:/t/gcc.exe -c a.c -o a.o\n  kind 0 exit 0 log a.log\n$ C:/t/gcc.exe  |
| seed/c/lmxtool.c:2997 | .exe | l2_q140_text = (((char *)(("$ C:/t/gcc.exe -c a.c\n$ C:/Windows/System32/WindowsPowerShell/v1.0/powe |
| seed/c/lmxtool.c:3475 | .exe | char * l2_t41 = (((char *)("fe.exe"))); |

#### mingw (any case) — 8

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/c/lmxtool.c:11386 | mingw (any case) | l2_q441_gcc = (((char *)(("C:/Qt/Tools/mingw1310_64/bin/gcc.exe")))); |
| seed/c/lmxtool.c:13924 | mingw (any case) | (*l2_t209) = "C:/Qt/Tools/mingw1310_64/bin/gcc.exe"; |
| seed/c/lmxtool.c:14717 | mingw (any case) | (*l2_t57) = "C:/Qt/Tools/mingw1310_64/bin/gcc.exe"; |
| seed/c/lmxtool.c:16095 | mingw (any case) | if (fputs("# THE WIN32 NAMES THE KERNEL CALLS, declared here instead of <windows.h> (next_core_tasks |
| seed/c/lmxtool.c:22075 | mingw (any case) | (*l2_t77) = "C:/Qt/Tools/mingw1310_64/bin/gcc.exe"; |
| seed/c/lmxtool.c:23153 | mingw (any case) | l2_q704_gcc = (((char *)(("C:/Qt/Tools/mingw1310_64/bin/gcc.exe")))); |
| seed/c/lmxtool.c:23708 | mingw (any case) | l2_q727_gcc = (((char *)(("C:/Qt/Tools/mingw1310_64/bin/gcc.exe")))); |
| seed/c/lmxtool.c:34725 | mingw (any case) | (*l2_t787) = "C:/Qt/Tools/mingw1310_64/bin/gcc.exe"; |

#### shell32 — 2

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/c/lmxtool.c:13031 | shell32 | char * l2_t52 = (((char *)("-lshell32"))); |
| seed/c/lmxtool.c:24627 | shell32 | char * l2_t340 = (((char *)("-lshell32,-lbcrypt"))); |

#### windows.h — 1

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/c/lmxtool.c:16095 | windows.h | if (fputs("# THE WIN32 NAMES THE KERNEL CALLS, declared here instead of <windows.h> (next_core_tasks |

#### WIN32 — 1

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/c/lmxtool.c:16095 | WIN32 | if (fputs("# THE WIN32 NAMES THE KERNEL CALLS, declared here instead of <windows.h> (next_core_tasks |

#### HANDLE — 1

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/c/lmxtool.c:16095 | HANDLE | if (fputs("# THE WIN32 NAMES THE KERNEL CALLS, declared here instead of <windows.h> (next_core_tasks |

#### DWORD — 7

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/c/lmxtool.c:16095 | DWORD | if (fputs("# THE WIN32 NAMES THE KERNEL CALLS, declared here instead of <windows.h> (next_core_tasks |
| seed/c/lmxtool.c:45619 | DWORD | DWORD * l2_q1225_returned = 0; |
| seed/c/lmxtool.c:45633 | DWORD | l2_q1225_returned = (((DWORD *)(0))); |
| seed/c/lmxtool.c:45658 | DWORD | l2_q1225_returned = (((DWORD *)((calloc(1U, sizeof(DWORD)))))); |
| seed/c/lmxtool.c:45690 | DWORD | DWORD * l2_t19 = l2_q1225_returned; |
| seed/c/lmxtool.c:45691 | DWORD | DWORD * l2_t20 = (& (l2_t19[(0)])); |
| seed/c/lmxtool.c:45692 | DWORD | DWORD * l2_t22 = l2_t20; |

#### pthread — 1

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/c/lmxtool.c:16102 | pthread | if (fputs("include: \"<pthread.h>\" \"<time.h>\" \"<errno.h>\"\n\n# Names the POSIX bodies need and  |

#### MultiByteToWideChar — 2

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/c/lmxtool.c:44577 | MultiByteToWideChar | l2_q1155_n = ((MultiByteToWideChar(CP_UTF8, MB_ERR_INVALID_CHARS, l2_p253_0_s, -1, 0, 0))); |
| seed/c/lmxtool.c:44588 | MultiByteToWideChar | if (MultiByteToWideChar(CP_UTF8, MB_ERR_INVALID_CHARS, l2_p253_0_s, -1, l2_q1156_w, l2_t0) != l2_q11 |

#### _wfopen — 2

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/c/lmxtool.c:44640 | _wfopen | l2_q1159_stream = (((FILE *)((_wfopen(l2_q1157_wpath, l2_q1158_wmode))))); |
| seed/c/lmxtool.c:44686 | _wfopen | l2_q1165_stream = (((FILE *)((_wfopen(l2_q1161_path, l2_q1164_mode))))); |

#### MAX_PATH — 1

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/c/lmxtool.c:44654 | MAX_PATH | l2_q1160_path_units = ((((((size_t)MAX_PATH))))); |

#### \\?\ prefix — 3

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/c/lmxtool.c:47491 | \\?\ prefix | l2_t24 = (memcmp(l2_q1313_path, "\\\\?\\", 4U) == 0) != 0; |
| seed/c/lmxtool.c:47546 | \\?\ prefix | l2_t40 = (memcmp(l2_q1317_target, "\\\\?\\", 4U) == 0) != 0; |
| seed/c/lmxtool.c:47552 | \\?\ prefix | l2_t41 = (memcmp(l2_q1317_target, "\\\\?\\UNC\\", 8U) == 0) != 0; |

### seed/c/l2trans.c

#### _WIN32 — 1

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/c/l2trans.c:189772 | _WIN32 | #ifdef _WIN32 |

#### wchar_t — 2

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/c/l2trans.c:197407 | wchar_t | const char * l2_t80 = (((const char *)("wchar_t"))); |
| seed/c/l2trans.c:197411 | wchar_t | return ((((const char *)("by-value wchar_t local not yet implemented")))); |

#### .exe — 2

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/c/l2trans.c:333547 | .exe | fputs("usage: l2trans.exe [--library (--construct NAME \| --machine NAME ...)] [--provider NAME ...] |
| seed/c/l2trans.c:333551 | .exe | fputs("usage: l2trans.exe [--primitive-profile \| --walk-methods] [--library (--construct NAME \| -- |

### seed/c/backend.c

#### _WIN32 — 2

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/c/backend.c:24778 | _WIN32 | #ifdef _WIN32 |
| seed/c/backend.c:45732 | _WIN32 | if (l1_write_cstr(((((FILE *)(l2_p35_0_out)))), ((((const char *)("#ifdef _WIN32\n"))))) != 0) { |

#### .exe — 1

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/c/backend.c:48021 | .exe | l2_q293_usage = (((const char *)(("usage: l1trans.exe [--unit-root DIR] <source.lm1> <output>\n")))) |

### seed/rt0/driver.c

#### GetTickCount — 4

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/rt0/driver.c:50577 | GetTickCount | return (((uint64_t)GetTickCount64())); |
| seed/rt0/driver.c:50581 | GetTickCount | return (((unsigned long)GetTickCount64())); |
| seed/rt0/driver.c:50592 | GetTickCount | return lmx_clock_elapsed(l2_p3_0_start, (((uint64_t)GetTickCount64()))); |
| seed/rt0/driver.c:50596 | GetTickCount | return (((size_t)GetTickCount64())); |

#### WaitForSingleObject — 7

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/rt0/driver.c:50661 | WaitForSingleObject | WaitForSingleObject(l2_p1_0_d->thread, INFINITE); |
| seed/rt0/driver.c:50679 | WaitForSingleObject | l2_q3_code = WaitForSingleObject(l2_q2_d->event, (((unsigned long)l2_q2_d -> wait_ms))); |
| seed/rt0/driver.c:55076 | WaitForSingleObject | if (WaitForSingleObject(l2_p7_0_slot->lane, 0U) != WAIT_OBJECT_0) { |
| seed/rt0/driver.c:55194 | WaitForSingleObject | WaitForSingleObject(l2_q13_slot->lane, INFINITE); |
| seed/rt0/driver.c:62436 | WaitForSingleObject | if (WaitForSingleObject(l2_p0_0_slot->lane, 0U) == WAIT_OBJECT_0) { |
| seed/rt0/driver.c:62467 | WaitForSingleObject | if (WaitForSingleObject(l2_p4_0_handle, 0U) == WAIT_TIMEOUT) { |
| seed/rt0/driver.c:62477 | WaitForSingleObject | WaitForSingleObject(l2_p5_0_handle, INFINITE); |

#### Sleep( — 2

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/rt0/driver.c:54971 | Sleep( | Sleep(1U); |
| seed/rt0/driver.c:62443 | Sleep( | Sleep(((((unsigned long)l2_p1_0_ms)))); |

#### <direct.h> — 1

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/rt0/driver.c:99953 | <direct.h> | #include <direct.h> |

#### _WIN32 — 1

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/rt0/driver.c:99954 | _WIN32 | #ifdef _WIN32 |

#### _mkdir — 1

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/rt0/driver.c:102309 | _mkdir | l2_q126_rc = ((_mkdir(l2_p44_0_path))); |

### seed/headers/l2src/l1_backend_platform_posix.lm1.h

#### unistd.h — 1

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/headers/l2src/l1_backend_platform_posix.lm1.h:8 | unistd.h | #include <unistd.h> |

### seed/headers/l2src/l1_backend_platform_win.lm1.h

#### windows.h — 1

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/headers/l2src/l1_backend_platform_win.lm1.h:7 | windows.h | #include <windows.h> |

#### <direct.h> — 1

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/headers/l2src/l1_backend_platform_win.lm1.h:8 | <direct.h> | #include <direct.h> |

### seed/headers/l2src/lmxtool_methods.lm1.h

#### windows.h — 5

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/headers/l2src/lmxtool_methods.lm1.h:9 | windows.h | #include <windows.h> |
| seed/headers/l2src/lmxtool_methods.lm1.h:12 | windows.h | #include <windows.h> |
| seed/headers/l2src/lmxtool_methods.lm1.h:15 | windows.h | #include <windows.h> |
| seed/headers/l2src/lmxtool_methods.lm1.h:19 | windows.h | #include <windows.h> |
| seed/headers/l2src/lmxtool_methods.lm1.h:21 | windows.h | #include <windows.h> |

### seed/headers/l2src/lmx_win32_api.lm1.h

#### GetTickCount — 1

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/headers/l2src/lmx_win32_api.lm1.h:13 | GetTickCount | uint64_t GetTickCount64(void); |

#### Sleep( — 1

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/headers/l2src/lmx_win32_api.lm1.h:14 | Sleep( | void Sleep(unsigned long ms); |

#### WaitForSingleObject — 1

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/headers/l2src/lmx_win32_api.lm1.h:15 | WaitForSingleObject | unsigned long WaitForSingleObject(void * handle, unsigned long ms); |

### seed/rt0/headers/l2src/lmx_win32_api.lm1.h

#### GetTickCount — 1

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/rt0/headers/l2src/lmx_win32_api.lm1.h:13 | GetTickCount | uint64_t GetTickCount64(void); |

#### Sleep( — 1

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/rt0/headers/l2src/lmx_win32_api.lm1.h:14 | Sleep( | void Sleep(unsigned long ms); |

#### WaitForSingleObject — 1

| файл:строка | символ | контекст |
| --- | --- | --- |
| seed/rt0/headers/l2src/lmx_win32_api.lm1.h:15 | WaitForSingleObject | unsigned long WaitForSingleObject(void * handle, unsigned long ms); |


## Замечания по чтению (вне списка поручения)

Эти пункты найдены чтением файлов рядом со сканом, их не покрывает список символов. Компилятором не проверялось.

- **Безусловный Windows-заголовок в `lmxtool.c`.** `seed/c/lmxtool.c:5–6` подключают `l2src/lmx_graph.lm1.h` и `l2src/lmxtool_methods.lm1.h` без `#if`; `#ifdef _WIN32` начинается только в строке 7. Файл `seed/headers/l2src/lmxtool_methods.lm1.h` подключает `<windows.h>` (строки 9, 12, 15, 19, 21), `<bcrypt.h>` (10) и `<winioctl.h>` (22). Единственный `#if` в этом файле — защита заголовка (строка 2). Файла `windows.h` в репозитории вне `build/` и `build2/` нет, shim не найден.
- **Неопределённый идентификатор в `#else`-ветке.** `seed/c/lmxtool.c:9`, `seed/c/driver.c:118732`, `seed/c/l2trans.c:189774`, `seed/rt0/driver.c:99956`: в `#else` ветке `#ifdef _WIN32` стоит `int l2_os_target_guard = l2_os_translated_for_win;`. Идентификатор `l2_os_translated_for_win` не определён нигде в сиде, в `tools/` и `dev/linux_bootstrap/` (вне `notes/`) и не передаётся через `-D` в `tools/build_from_seed.sh`. По чтению: вне Windows, где `_WIN32` не задан, эта строка не соберётся. В `lmxtool.c:9` она стоит на уровне файла.
- **Платформенный выбор в `backend.c` — полный.** `seed/c/backend.c:24778` `#ifdef _WIN32` → `#include "l2src/l1_backend_platform_win.lm1.h"`, функция `l1_replace_file` с `MoveFileExA(...)` (строка 24782). `:24860` `#else` → `#include "l2src/l1_backend_platform_posix.lm1.h"`, та же функция через `rename(...)` (строка 24864). `MoveFileExA` в список поручения не входит.
- **Префикс длинного пути.** В `lmxtool.c` 3 вхождения префикса `\?\` в C-экранированной записи. Сканер искал строку `\?\` (4 символа) и нашёл 3 совпадения; в файле она записана с удвоенными обратными слэшами, поэтому совпадения в таблице выше.
