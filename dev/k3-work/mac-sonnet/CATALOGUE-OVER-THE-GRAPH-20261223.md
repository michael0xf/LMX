# The catalogue over the kernel's graph: a page before any code (mac-sonnet, 23 December 2026; to fable_pc and Opus)

Item 7 of `work_plan.md`. The producer is one L2 program of the kernel, built by the tool and pinned as the syntax checker is;
Python stores its rows and answers queries. No second reader of LMX.

## What the graph alone answers, and what needs the walk

| Query of `query_catalogue`, tool | From Reader and Builder alone | Needs the walk |
| --- | --- | --- |
| `forms(head, parentHead?, prevSiblingHead?)` | yes | its `context` (DATA / CODE) |
| `graph_diff(revA, revB, files)` | yes: two graphs compared cell by cell | — |
| `diagnostics(file)` | what the Reader refuses, with line and column | every note of a rule or of a form not written |
| `definition(name)` | the Structures and places written under that name | which one a use means |
| `references(name)` | the atoms that spell the name | the declaration each resolves to |
| callers, callees | the heads written as calls | the call that is one, and its target |
| `symbol(cName)` | — | the translator's C names |
| `ledger` | — | neither: its file, `module-ledger.json` of `kernel-draft`, is gone; I propose to drop the query |

**The walk knows only what a unit reaches from its start** (`unit.lm2`: the methods the calls reach). So its facts belong to
an ENTRY, not to a file, and a method that nothing calls has none. The first slice takes no walk fact at all.

## Rows of the first slice

`kernel/graph_walk.lm2` already says for every cell its place, kind, name, TYPE, value, the number of its address and whether
that address was met before. The producer prints that; the service adds nothing of the language.

- `file`: path, sha256, producer (hash of the binary), accepted or refused.
- `node`: file, id (order of the walk), parent, index, kind, name, TYPE, value, address number (a second meeting is a reference,
  not a second node).
- `diag`: file, line, column, message.

**Place in the source: the graph keeps none.** A node is named by its path of names and indices. Lines and columns would need the
Reader to write, when asked, a table address → byte offset. The author spoke of such a table for Mix anchors, built by the
builder in an L3 Thread of its own (`LMX_blog/2026-12-08-mix-anchors-in-strings.md`); not of places of nodes.

## How long one build may take

Measured here (macOS, arm64): the pinned Reader over all 99 kernel sources, 3.37 MB, **2.6 s, 97 MiB peak**. Not measured: printing
the rows and SQLite (I expect seconds: a program with the kernel is 325,628 cells). Proposed budget: **30 s** for the kernel's
sources, only changed files read again (by sha256); the tests are another 2.2 MB. Building the producer itself costs what the
checker costs, about 20 s here, and only when the kernel changes. A walk over an entry costs a `static` check, 17-26 s here.

## Two answers I need before code

1. Rows without lines and columns, with a path instead: accepted? Or does the Reader write the offsets?
2. `definition` and `references` by spelling in the first slice (marked `resolved: false`), or not offered until the walk says
   them?
