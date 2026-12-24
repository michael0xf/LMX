# `context:` in the interpreter: what is not there, and how it goes in (sonnet, 24 December; nothing run in the interpreter)

**Native, done** (`12b26e5b8`, `b244b304a`): a `context:` line in the code of a method (with a value: a local; with none: a local filled where the line stands from the
caller's place), a callee that takes the caller's place for a `context:` place above it (17.3.3), a plain caller read but never written (11).

**The interpreter** (`kernel/interpreter.lm2`, 201) has no `context` at all: a search for the word finds nothing. Its frames know one chain, `frame\parent`, and that is the
lexical owner, never the caller (:1169). So the answers differ today on every case of `tests/context_chain.lm2`.

**What it needs, in order.**
1. A second link in the frame, `caller`: the frame that made the activation, set at method entry. No ordinary lookup reads it (mac-opus: a method without `context:` must
   still refuse a name that only its caller has, and `state\heads` must not learn a caller's place).
2. One search, used by the three cases: the nearest place of the name the caller sees — its own list, its lexical owners, and, where that frame has none, its caller.
3. A `context:` line reached in a body: make the place in this frame as for any declaration; with no value in the line, copy the value the search of 2 finds; where it finds
   none, the place stays with no value. With a value in the line nothing is searched. It is made where the line stands, not at the head of the method (mac-opus: not in coder's
   list of places filled at the head).
4. A `context:` input of a group, left out of a call: the same search (the native call does this already by `context_source`).
5. A name that resolves to a place of a lexical owner declared with `context:`: search the caller first; a place found there is used by address. A write to it, where the
   caller's declaration has no `context:`, is refused by the words the translator uses.

**Proof.** `context_chain`, `book_e120`, `book_e121`, `refused_context_write` run native and interpreted with equal answers; one more case where a method without `context:`
names a place only its caller has, and both refuse.

**Size.** Items 1–3 are one evening. Item 5 needs the interpreter to know of a found place which declaration line made it; that is the part I cannot size without reading the
frame's construction. Three others are in the file now (mac: C calls; mac-sonnet: the root's turns; coder and examples: places filled at the head of a method, the nearest to
this), so it goes after their parts are on main.
