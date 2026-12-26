# Which of the project's services start whole, and why (speed, 26 December 2026)

Main of that night (kernel 219), a tool built with prints at the places that ask (`start/why.py` reads them). D: the
reasons are read off one translation of each; the attribution is by `state\writing`, so an ask made while a
declaration is typed may be shown at the root. Nothing mended.

| program | starts | `lmx.lmx` | asking places reached from its own methods |
| --- | --- | --- | --- |
| runtime server (`docs/runtime_server`) | **whole** | 5.15 MB | `reads-graph`: `mcp_server start_run`; `required-default`: `mcp_server request_handle`, `mcp_owner call_invoke`; `held-splice`: `mcp_owner binding_install`, `call_invoke` |
| astra provider (`tools/astra_mcp`) | **whole** | 5.24 MB | `reads-graph`: `mcp_server start_run`, `mcp_checks call_run`, `lower_check`; `required-default`: `call_run`; `held-splice`: `lower_check`; `writes-pointer-member`: `mcp_walk reach_walk` |
| wwm | **whole** | 5.15 MB | `reads-graph`: `wwm start_run` (6 places in all); `required-default`: `MixExchange message_handle`; `held-splice`: `MapDocumentMessage request_send` |
| the tool's catalogue program | **whole** | 5.09 MB | `required-default`: `catalogue start_run`, `positions_read`; `writes-pointer-member`: `positions_read` |
| LM3 runner | **whole** | 5.05 MB | not printed (its build removes the tool's output); an interpreter reads the graph |
| stock service | own | 34 KB | |
| orders (both) | own | 33 KB | |
| service generator | own | 56 KB | |
| Commander | own | 334 KB | |
| the server's catalogue | own | 31 KB | |

What the places are:

- `reads-graph` — the method reads the graph of a Thread (it holds the root);
- `required-default` — a group the method reaches has a `required` line in its CODE (walk.lm2, `state_default_to_int`);
- `held-splice` — the method calls a kernel method, taken as written, whose walk did not find it free of the graph;
- `writes-pointer-member` — the method writes a pointer member of a record that is no graph Structure.

**No single one explains them.** Each whole server has at least `reads-graph` (in its `start_run`),
`required-default` and `held-splice`; removing one leaves it whole. Only the catalogue program has no `reads-graph`.
