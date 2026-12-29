# ENVIRON-CALLERS-20261229 (finder; по просьбе haiku, срочно; только поиск)

Что искал: вызовы `Platform\name\environment(` и `sys.platform\name\environment(` и `environment(` в дереве join232 (C:/Nyasha_Planet/worktrees/join232) и в main. Не учитывал: arena.lm2 (вызов LMX_POISON_FREED — отдельно, см. ниже) и строки-комментарии.

## join232

| файл | строка | вызов |
|---|---|---|
| lmx-dev/kernel-3/kernel/sys.lm2 | 61 | `                    return  Platform\name\environment(name)` |
| lmx-dev/kernel-3/tests/atoms_in_graph.lm2 | 35 | `        root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| lmx-dev/kernel-3/tests/doc_examples.lm2 | 14 | `        root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| lmx-dev/kernel-3/tests/extents.lm2 | 16 | `        root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| lmx-dev/kernel-3/tests/fold.lm2 | 21 | `        root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| lmx-dev/kernel-3/tests/forms.lm2 | 34 | `            root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| lmx-dev/kernel-3/tests/form_gate.lm2 | 47 | `        file  @char sys.platform\name\environment("LMX_GATE_FILE")` |
| lmx-dev/kernel-3/tests/form_gate.lm2 | 51 | `        banned_path  @char sys.platform\name\environment("LMX_GATE_BANNED")` |
| lmx-dev/kernel-3/tests/form_gate.lm2 | 225 | `                if  kind = 13 && sys.platform\name\environment("LMX_GATE_TEST") = 0 && name != 0 && Records.value\type_of((cast  (@byte) name)) = Type` |
| lmx-dev/kernel-3/tests/form_gate.lm2 | 233 | `                    if  kind = 15 && sys.platform\name\environment("LMX_GATE_TEST") = 0 && FormGate\arena_lmx_int_to_int\extent(arena held 0) != 0` |
| lmx-dev/kernel-3/tests/form_gate.lm2 | 742 | `                        if  sys.platform\name\environment("LMX_GATE_TEST") = 0 && FormGate\words_to_int\extent_in_word(type_word) != 0` |
| lmx-dev/kernel-3/tests/form_gate.lm2 | 745 | `            if  kind = 4 && sys.platform\name\environment("LMX_GATE_TEST") = 0` |
| lmx-dev/kernel-3/tests/graph_copy_make.lm2 | 10 | `        folder  @char Platform\name\environment("LMX_KERNEL_TEST_OUT")` |
| lmx-dev/kernel-3/tests/graph_tool.lm2 | 26 | `        listing  @char Platform\name\environment("GT_SOURCES")` |
| lmx-dev/kernel-3/tests/graph_tool.lm2 | 27 | `        folder  @char Platform\name\environment("GT_OUT")` |
| lmx-dev/kernel-3/tests/graph_tool.lm2 | 33 | `        spelled  @char Platform\name\environment("GT_BOUND")` |
| lmx-dev/kernel-3/tests/graph_tool.lm2 | 363 | `            if  LowerOut\text_word_to_int\add(out "include  \"<stddef.h>\"\n\n# coder  written by tests/graph_tool.lm2 (GraphToolCheck\\make)  the sec` |
| lmx-dev/kernel-3/tests/kernel_lines_check.lm2 | 16 | `        root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| lmx-dev/kernel-3/tests/kernel_lines_check.lm2 | 17 | `        modules  @char Platform\name\environment("LMX_KERNEL_TEST_MODULES")` |
| lmx-dev/kernel-3/tests/l1_emit_header.lm2 | 27 | `        root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| lmx-dev/kernel-3/tests/l1_emit_header.lm2 | 62 | `            root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| lmx-dev/kernel-3/tests/l1_receivers.lm2 | 11 | `        root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| lmx-dev/kernel-3/tests/l1_two_routes.lm2 | 63 | `            root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| lmx-dev/kernel-3/tests/l1_unit.lm2 | 48 | `            output  @char Platform\name\environment("LMX_P2_TLS_PROBE_OUT")` |
| lmx-dev/kernel-3/tests/lexer.lm2 | 51 | `        root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| lmx-dev/kernel-3/tests/pair.lm2 | 32 | `        root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| lmx-dev/kernel-3/tests/pair.lm2 | 170 | `            modules  @char Platform\name\environment("LMX_KERNEL_TEST_MODULES")` |
| lmx-dev/kernel-3/tests/pair.lm2 | 499 | `            modules  @char Platform\name\environment("LMX_KERNEL_TEST_MODULES")` |
| lmx-dev/kernel-3/tests/parser_set.lm2 | 18 | `        root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| lmx-dev/kernel-3/tests/parser_stream.lm2 | 10 | `        root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| lmx-dev/kernel-3/tests/platform_file.lm2 | 19 | `            root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| lmx-dev/kernel-3/tests/printer.lm2 | 25 | `        root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| lmx-dev/kernel-3/tests/reader_check.lm2 | 17 | `        root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| lmx-dev/kernel-3/tests/reader_check.lm2 | 427 | `            if  printed = 0 && Platform\name\environment("LMX_READER_BUILDER") != 0 && document\code = 0` |
| lmx-dev/kernel-3/tests/reader_check.lm2 | 432 | `            if  printed = 0 && (Platform\name\environment("LMX_READER_BUILDER") = 0 \|\| document\code != 0)` |
| lmx-dev/kernel-3/tests/service_text.lm2 | 44 | `                root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| lmx-dev/kernel-3/tests/service_text.lm2 | 54 | `                from  @char Platform\name\environment("SERVICE_FROM")` |
| lmx-dev/kernel-3/tests/service_text.lm2 | 55 | `                span  @char Platform\name\environment("SERVICE_COUNT")` |
| lmx-dev/kernel-3/tests/splice_check.lm2 | 13 | `            if  Platform\name\environment("SPLICE_TAKEN") != 0` |
| lmx-dev/kernel-3/tests/splice_check.lm2 | 42 | `            taken  @char Platform\path_out_count\read(Platform\name\environment("SPLICE_TAKEN") @taken_count)` |
| lmx-dev/kernel-3/tests/splice_check.lm2 | 43 | `            product  @char Platform\path_out_count\read(Platform\name\environment("SPLICE_PRODUCT") @product_count)` |
| lmx-dev/kernel-3/tests/splice_check.lm2 | 52 | `            if  Platform\folder_name_bytes_count\write(Platform\name\environment("SPLICE_OUT") Names\arena_bytes_count\intern(own "joined.c" 8U) joine` |
| lmx-dev/kernel-3/tests/walk_check.lm2 | 18 | `        root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| lmx-dev/kernel-3/tests/writer_marks.lm2 | 10 | `        root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| tools/lmx_dev/docs_audit.py | 46 | `    def environment() -> dict ` |
| tools/lmx_dev/docs_audit.py | 63 | `                                capture_output=True, timeout=30, env=self.environment())` |
| tools/lmx_dev/docs_audit.py | 66 | `                             env=self.environment())` |
| tools/lmx_dev/docs_audit.py | 80 | `                              capture_output=True, timeout=30, env=self.environment())` |
| tools/lmx_dev/docs_audit.py | 101 | `                                 env=self.environment())` |
| tools/lmx_dev/docs_audit.py | 109 | `        state, code = execute(argv, self.root, self.environment(),` |

Всего в join232: 50 строк (без arena.lm2).

## main

| файл | строка | вызов |
|---|---|---|
| lmx-dev/kernel-3/kernel/sys.lm2 | 61 | `                    return  Platform\name\environment(name)` |
| lmx-dev/kernel-3/tests/atoms_in_graph.lm2 | 35 | `        root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| lmx-dev/kernel-3/tests/doc_examples.lm2 | 14 | `        root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| lmx-dev/kernel-3/tests/extents.lm2 | 16 | `        root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| lmx-dev/kernel-3/tests/fold.lm2 | 21 | `        root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| lmx-dev/kernel-3/tests/forms.lm2 | 34 | `            root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| lmx-dev/kernel-3/tests/form_gate.lm2 | 47 | `        file  @char sys.platform\name\environment("LMX_GATE_FILE")` |
| lmx-dev/kernel-3/tests/form_gate.lm2 | 51 | `        banned_path  @char sys.platform\name\environment("LMX_GATE_BANNED")` |
| lmx-dev/kernel-3/tests/form_gate.lm2 | 225 | `                if  kind = 13 && sys.platform\name\environment("LMX_GATE_TEST") = 0 && name != 0 && Records.value\type_of((cast  (@byte) name)) = Type` |
| lmx-dev/kernel-3/tests/form_gate.lm2 | 233 | `                    if  kind = 15 && sys.platform\name\environment("LMX_GATE_TEST") = 0 && FormGate\arena_lmx_int_to_int\extent(arena held 0) != 0` |
| lmx-dev/kernel-3/tests/form_gate.lm2 | 742 | `                        if  sys.platform\name\environment("LMX_GATE_TEST") = 0 && FormGate\words_to_int\extent_in_word(type_word) != 0` |
| lmx-dev/kernel-3/tests/form_gate.lm2 | 745 | `            if  kind = 4 && sys.platform\name\environment("LMX_GATE_TEST") = 0` |
| lmx-dev/kernel-3/tests/graph_copy_make.lm2 | 10 | `        folder  @char Platform\name\environment("LMX_KERNEL_TEST_OUT")` |
| lmx-dev/kernel-3/tests/graph_tool.lm2 | 26 | `        listing  @char Platform\name\environment("GT_SOURCES")` |
| lmx-dev/kernel-3/tests/graph_tool.lm2 | 27 | `        folder  @char Platform\name\environment("GT_OUT")` |
| lmx-dev/kernel-3/tests/graph_tool.lm2 | 33 | `        spelled  @char Platform\name\environment("GT_BOUND")` |
| lmx-dev/kernel-3/tests/graph_tool.lm2 | 363 | `            if  LowerOut\text_word_to_int\add(out "include  \"<stddef.h>\"\n\n# coder  written by tests/graph_tool.lm2 (GraphToolCheck\\make)  the sec` |
| lmx-dev/kernel-3/tests/kernel_lines_check.lm2 | 16 | `        root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| lmx-dev/kernel-3/tests/kernel_lines_check.lm2 | 17 | `        modules  @char Platform\name\environment("LMX_KERNEL_TEST_MODULES")` |
| lmx-dev/kernel-3/tests/l1_emit_header.lm2 | 27 | `        root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| lmx-dev/kernel-3/tests/l1_emit_header.lm2 | 62 | `            root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| lmx-dev/kernel-3/tests/l1_receivers.lm2 | 11 | `        root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| lmx-dev/kernel-3/tests/l1_two_routes.lm2 | 63 | `            root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| lmx-dev/kernel-3/tests/l1_unit.lm2 | 48 | `            output  @char Platform\name\environment("LMX_P2_TLS_PROBE_OUT")` |
| lmx-dev/kernel-3/tests/lexer.lm2 | 51 | `        root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| lmx-dev/kernel-3/tests/pair.lm2 | 32 | `        root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| lmx-dev/kernel-3/tests/pair.lm2 | 170 | `            modules  @char Platform\name\environment("LMX_KERNEL_TEST_MODULES")` |
| lmx-dev/kernel-3/tests/pair.lm2 | 499 | `            modules  @char Platform\name\environment("LMX_KERNEL_TEST_MODULES")` |
| lmx-dev/kernel-3/tests/parser_set.lm2 | 18 | `        root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| lmx-dev/kernel-3/tests/parser_stream.lm2 | 10 | `        root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| lmx-dev/kernel-3/tests/platform_file.lm2 | 19 | `            root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| lmx-dev/kernel-3/tests/printer.lm2 | 25 | `        root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| lmx-dev/kernel-3/tests/reader_check.lm2 | 17 | `        root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| lmx-dev/kernel-3/tests/reader_check.lm2 | 427 | `            if  printed = 0 && Platform\name\environment("LMX_READER_BUILDER") != 0 && document\code = 0` |
| lmx-dev/kernel-3/tests/reader_check.lm2 | 432 | `            if  printed = 0 && (Platform\name\environment("LMX_READER_BUILDER") = 0 \|\| document\code != 0)` |
| lmx-dev/kernel-3/tests/service_text.lm2 | 44 | `                root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| lmx-dev/kernel-3/tests/service_text.lm2 | 54 | `                from  @char Platform\name\environment("SERVICE_FROM")` |
| lmx-dev/kernel-3/tests/service_text.lm2 | 55 | `                span  @char Platform\name\environment("SERVICE_COUNT")` |
| lmx-dev/kernel-3/tests/splice_check.lm2 | 13 | `            if  Platform\name\environment("SPLICE_TAKEN") != 0` |
| lmx-dev/kernel-3/tests/splice_check.lm2 | 42 | `            taken  @char Platform\path_out_count\read(Platform\name\environment("SPLICE_TAKEN") @taken_count)` |
| lmx-dev/kernel-3/tests/splice_check.lm2 | 43 | `            product  @char Platform\path_out_count\read(Platform\name\environment("SPLICE_PRODUCT") @product_count)` |
| lmx-dev/kernel-3/tests/splice_check.lm2 | 52 | `            if  Platform\folder_name_bytes_count\write(Platform\name\environment("SPLICE_OUT") Names\arena_bytes_count\intern(own "joined.c" 8U) joine` |
| lmx-dev/kernel-3/tests/walk_check.lm2 | 18 | `        root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| lmx-dev/kernel-3/tests/writer_marks.lm2 | 10 | `        root  @char Platform\name\environment("LMX_KERNEL_TEST_ROOT")` |
| tools/claude_bridge.py | 56 | `def environment(directory) ` |
| tools/claude_bridge.py | 67 | `        env=environment(directory), timeout=timeout,` |
| tools/claude_bridge.py | 148 | `            return subprocess.call([executable(), 'auth', 'login'], cwd=ROOT, env=environment(local))` |
| tools/lmx_dev/docs_audit.py | 46 | `    def environment() -> dict ` |
| tools/lmx_dev/docs_audit.py | 63 | `                                capture_output=True, timeout=30, env=self.environment())` |
| tools/lmx_dev/docs_audit.py | 66 | `                             env=self.environment())` |
| tools/lmx_dev/docs_audit.py | 80 | `                              capture_output=True, timeout=30, env=self.environment())` |
| tools/lmx_dev/docs_audit.py | 101 | `                                 env=self.environment())` |
| tools/lmx_dev/docs_audit.py | 109 | `        state, code = execute(argv, self.root, self.environment(),` |

Всего в main: 53 строк (без arena.lm2).

## arena.lm2 (вне поиска — LMX_POISON_FREED)

main: 355:                # a chain of chunks goes back to the heap. The debug switch LMX_POISON_FREED (off by default) overwrites the bytes of each
main: 359:                if: Platform\name\environment("LMX_POISON_FREED") != 0
join232: 407:                # a chain of chunks goes back to the heap. The debug switch LMX_POISON_FREED (off by default) overwrites the bytes of each
join232: 411:                if: Platform\name\environment("LMX_POISON_FREED") != 0

Комментарии с этим словом в тестах (не вызовы) — не перечислены.
