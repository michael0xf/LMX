# Bootstrap emitter: seven C functions per method (haiku, 17 Dec 2026)

Status: known limitation of the temporary Python bootstrap (`lmx-dev/bootstrap/compiler.py`). It is not reworked:
Opus decided on 17 Dec that the bootstrap is removed after B2/B3 (`AGENTS.md`: «Remove the bootstrap only after B2/B3
and clean seed restoration»), and that its TinyCC compile of about 17 MB takes about a second. This note is the
requirement for the kernel's own lowering (Sonnet's switch to the walk), which must not inherit the limitation.

## 1. Counts

callback's translated.c, counted by Opus on 17 Dec (`fill_` 0, `instance_` 0):

| function | count | per method |
| --- | ---: | --- |
| `body_` | 888 | the written operations |
| `prepare_` | 888 | preparation of the call's frame |
| `prepared_` + `prepared_complete_` | 1776 | 888 + 888 |
| `invoke_` + `invoke_complete_` + `invoke_callback_` | 1778 | 888 + 888 + 2 (per signature) |
| `call_` | 888 | native entry |

callback reaches 888 methods, so each method gives seven functions. base reaches 147 methods, all through call edges and
none only through DATA (reach measurement, `dev/k3-message/haiku/reach_measure.py`, Opus's window of 17 Dec).

## 2. The quoted lines (`lmx-dev/bootstrap/compiler.py`, line numbers of origin/main 08fd79273)

Each quote is taken by a script from the file, and each line number is checked against its key text.

### body_ (the written operations): compile()

```text
1396: for method in self.program.methods:
1399: emitter.line(f"static {self.ctype(result)} body_{self.name(method)}(LmContext *e) {{")
1412: bodies.extend(emitter.lines)
```

### prepare_ (preparation of the call's frame): target_preparations()

```text
969: def target_preparations(self) -> str:
970: """Prepare one call's own frame and its proven lexical links without publishing them."""
972: for method in self.program.methods:
980: emitter.line(f"static LmPrepared *prepare_{name}(LmContext *e, void *storage, LmActivation *const *outer, unsigned depth) {{")
987: emitter.line(f"prepared->frame = lm_prepare_{self.name(owner)}(e, {'&local->frame' if self.stack_safe(owner) else 'NULL'});")
```

### prepared_ (stores supplied arguments, then body_): wrappers()

```text
1159: for method in self.program.methods:
1162: emitter.line(f"static {self.ctype(result)} prepared_{self.name(method)}({self.parameters(method)}, LmActivation *prepared) {{")
1172: emitter.line(f"if (has_{fname}) {{")
1195: emitter.line(f"body_{self.name(method)}(e);")
1197: emitter.line(f"{self.ctype(result)} result = body_{self.name(method)}(e);")
1274: call = f"prepared_{self.name(method)}({', '.join(args)})"
```

### prepared_complete_ (all arguments supplied): wrappers()

```text
1201: emitter.line(f"static {self.ctype(result)} prepared_complete_{self.name(method)}({self.complete_parameters(method)}, LmActivation *prepared) {{")
1229: emitter.line(f"return body_{self.name(method)}(e);")
```

### invoke_ (partial entry; publishes links, takes defaults): wrappers()

```text
1232: emitter.line(f"static {self.ctype(result)} invoke_{self.name(method)}({self.parameters(method)}, LmPrepared *call_state) {{")
1236: emitter.line("lm_publish_links(e, call_state);")
1238: emitter.line(f"if (saved && ({missing})) {{")
1267: emitter.line(f"{cell} = &local->base;")
1278: emitter.line("lm_restore_links(e, call_state);")
```

### invoke_complete_ (complete entry): wrappers()

```text
1286: emitter.line(f"static {self.ctype(result)} invoke_complete_{self.name(method)}({self.complete_parameters(method)}, LmPrepared *call_state) {{")
1289: emitter.line(f"{cell} = call_state->frame;")
1291: complete_call = f"prepared_complete_{self.name(method)}({', '.join(complete_args)})"
```

### call_ (native entry, its own storage): wrappers()

```text
1303: # Native callers keep their ABI and use the same target protocol.
1304: emitter.line(f"static {self.ctype(result)} call_{self.name(method)}({self.parameters(method)}) {{")
1307: emitter.line(f"LmPrepared *call_state = prepare_{self.name(method)}(e, &call_storage, NULL, 0u);")
1313: invocation = f"invoke_{self.name(method)}({', '.join(args)})"
```

### direct call to a known method: Body call emitter

```text
2316: if method is not None:
2320: self.line(f"LmPrepared *call_state = prepare_{self.b.name(method)}(e, &call_storage, {self.outer_frames()});")
2362: complete = all(receivers[field.name].supplied is not None for field in fields)
2366: invocation = ((f"{call}->complete" if complete else f"{call}->entry") if method is None else
2367: (f"invoke_complete_{self.b.name(method)}" if complete else f"invoke_{self.b.name(method)}")) + f"({', '.join(arguments)})"
```

### dynamic call descriptor: entry_descriptors()

```text
868: members = [f"invoke_{self.name(method)}", f"invoke_complete_{self.name(method)}", f"prepare_{self.name(method)}",
```

### registration and the program entry: native_entries(), compile()

```text
955: f"        Native_{name} entry = call_{self.name(method)};",
1461: emitter.line("lm_register_methods(e);")
1464: invocation = self.empty_call(entry)
```

The specification sentence (`docs/spec/CORE.md:765`):

```text
765: The generated C holds one function per method, whose lines follow the written operations. It never
```

## 3. What a direct L2 call between two compiled methods needs

The known-target branch (`compiler.py:2316-2368`) emits `prepare_B` (2320), writes the actuals into the local frame,
then calls `invoke_complete_B` when every actual is supplied and `invoke_B` otherwise (2362-2367). `invoke_` calls
`prepared_` (1274), `invoke_complete_` calls `prepared_complete_` (1291), and `prepared_` calls `body_` (1195, 1197).
So a direct call needs `body_B`, `prepare_B`, one invoke with its matching prepared, and no `call_B`.
The other pair is emitted for every method and is used only by call sites of the other kind.

## 4. Where each wrapper is referenced

- `call_B` is referenced by the program entry `lm_R0` (`empty_call`, 1464) and by the native table row of each typed
  entry (`native_entries`, 955, registered by `lm_register_methods` at 1461). Nothing else refers to it, although
  `wrappers()` writes it for every method of `program.methods` (1159).
- The dynamic descriptor `lm_call_B` (868-869) refers to `invoke_B`, `invoke_complete_B` and `prepare_B` only, and only for typed entries.
- `prepare_B` is referenced by direct calls (2320) and by `call_B` (1307); `body_B` by `prepared_` and `prepared_complete_`.

## 5. Requirement for the kernel's lowering

1. One function per method, whose lines follow the written operations (CORE §8, `docs/spec/CORE.md:765-768`).
2. A wrapper is emitted only when a live path references it: a direct call to a known method needs `body`, `prepare`,
   one invoke with its prepared; the native entry only for the program entry and the graph-native rows; the dynamic
   descriptor only for typed entries.
3. The emitted set must be checked by counting references in the output (see 6), not by counting definitions.

## 6. Check without a window

For a translated.c, count for each name (`call_`, `invoke_`, `invoke_complete_`, `prepared_`, `prepared_complete_`,
`prepare_`, `body_`) the references other than its own definition. A name with zero references is unused. The
expectation for the bootstrap: `call_` is referenced only by `lm_R0` and the typed entries, and one member of each
invoke/prepared pair is unused where no call site of that kind exists.
