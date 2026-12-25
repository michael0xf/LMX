# SCRIPTS-QUEUE-20261225 — head (finder, main f33842456 at the pull; read only)

Scope: every script tracked on main outside lmx-dev/old, third_party, dev/ and steps/ (647 files: 517 Python, 64 mjs, 40 sh, 24 js... see below). dev/ and steps/ are counted in the SCRIPTS-TO-LM3 list only.

| class | Python (517) | all languages (647) | meaning |
|---|---|---|---|
| EXCEPTION | 1 (tools/build_site_index.py) | 18 | the Pages build cannot serve the site without it; or a file the reader loads in the browser (html/*.js, *.mjs) |
| LMX-DONE | 4 (tools/astra_mcp/server.py, tool_registry.py, entry.py, backend.py) | 4 | tools/astra_mcp/native takes over the same stdio MCP (judgment by function, native/README.md) |
| LIVE-FIRST | 3 (tools/lmx_dev/entry.py 9 lines, graph_tools.py 44, sandbox.py 57) | 3 | live, at most 200 lines, needs only files, processes and text |
| LIVE-REST | 59 | 59 | live; needs json, regex, network, sqlite or other doors, or is longer than 200 lines |
| DOC-ONLY | 104 | 125 | named only in a documented command line (a .md file: run by hand, if at all) |
| LIVE-NOT-PYTHON | 0 | 25 | live, not Python (sh, mjs, js, bat, ps1, ts) — outside the Python rule |
| NOT-RUN | 346 | 413 | no living caller found: the list for the author's word, SCRIPTS-NOT-RUN-20261225.tsv |

Live Python in total: 67 (EXCEPTION 1 + LMX-DONE 4 + LIVE-FIRST 3 + LIVE-REST 59). Of the 59 LIVE-REST, 13 are reached through tools/lmx_dev (the MCP service, via .mcp.json → start.sh → entry.py).

Method (what "live" means here):
- Roots: AGENTS.md, AGENT_RULES.md, READ.ME, to_*.md, steps/current*.md, .github/workflows, .mcp.json, check.sh / build.sh of the folders, top-level tools/ files, tools/lmx_dev/start.sh, html/*.js and *.html.
- A script is live when a root names it by path, dotted module, same-directory import, or name in its directory; then the scripts it names are followed the same way.
- Documented command lines of other .md files (lines starting with python/sh/bash/node/./CC=) are a separate caller class: DOC-ONLY.
- Known gap: a script run only as a whole directory (e.g. a test discovery on tests/…) is not seen; such scripts show as NOT-RUN and need the author's word.
- Doors are found by regular expressions over the text (files, processes, network, sqlite, json, regex); they are approximate.
- Seconds: only two are stated anywhere, both in dev/k3-work/speed/SLOWEST.md (804 s index, 528 s reading validator), not on a page of ours.
- How often and by whom: from the root that keeps it alive (an agent following an instruction; the Pages workflow on each push; the MCP client per session; a browser page load).
