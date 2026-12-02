# LMX

In project prose, write the full language name as `Lingvamyxa (LMX)`. The short form `LMX` can stand alone.

**Approve the general rule, then apply it to every case.** Use examples to derive a general rule during approval. Once approved, the rule governs the specification, implementation, and tests. Use later examples to check the rule. Do not change the rule or add a special case to match an example. If a test or implementation disagrees, record the applicable rule, the expected outcome, and the observed outcome. Explain any required grouping with the exact source and the boundary it establishes or the ambiguity it resolves. Reopen the rule with the author only if its requirements contradict each other and cannot be implemented together. Explain the conflicting requirements and use a minimal example to demonstrate the contradiction.

**Merge incoming task packages by content.** Follow your personal instructions for delegation when inventorying a package, auditing the proposed merge, and checking the result. Compare each affected working file to the package base before editing. Preserve later changes and update the canonical sources for generated documentation. Keep task documents in `docs/tasks`; working documentation and plans link to the integrated contracts, never to their task copies.

**Startup.** Read your personal `to_*.md` instructions and the [shared agent rules](AGENT_RULES.md), then wait for an assignment. For a plan v3 assignment, consult the [current first task](next_core_tasks_v3.md#grammar-first-20261126).

Read and follow [the mandatory guide for all models](READ.ME), then [current working instructions](steps/current.md) and the mandatory [component build policy](to_fable2_fast_build.md). This policy supersedes older requirements for a whole bootstrap or full suite on every slice. Archive in `LMX_blog/` only the author’s technical language clarifications that directly affect the specification; exclude organizational messages. Follow the quotation rules in READ.ME.

Working agents (except the `lmx_uds` courier) use [LMX development services](tools/lmx_dev/USAGE.md) for rule lookup and coordinated checks. The [shared agent rules](AGENT_RULES.md) and personal startup instructions govern current assignments and routing. Opus authorizes opening the main compiler window (the author stopped Codex on 2026-11-30). `lmx-dev` manages its permit and lock. Report an unavailable phase or closed window as unavailable. The coordinator may use author-authorized official producers for another agreed closure (such as W4) under the shared lock while the W3 service permit stays closed.

**Parallel application builds and LMX ports.** Follow the [agent instructions and worked example](dev/APPLICATION_SCRIPT_SANDBOX.md). Independent application builds share the second slot via `lmx-dev sandbox-build` with the common LMX configuration, a pinned toolchain and private outputs.
