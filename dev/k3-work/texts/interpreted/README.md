# What the interpreter gives a method (24 December 2026)

Files over c3282ae20: `kernel/` interpreter, records, arena, arrays; `tests/` interpreter_inputs with its row, memory, physical. `apply.py KERNELFOLDER` lays the same by words, for a kernel that has moved on.

**The second cut (opus's whole table, case `memory`, 137).** In b5855ee82 the room of the zero was asked by the width of the element, so every `[]int` had one element more, and the region of the Array counted it: one past the last element was no longer the end of the region. Now the TYPE is asked (`char`, `wchar_t`; Records `character`), and the zero lies behind the region: `Arena arena_count_alignment_owner_behind allocate` takes the bytes that belong to no one. `memory` runs `past` for ints, for `char` and for `wchar_t`, and `ended` says for the lengths 1 to 40 that the region is the characters and the zero stands after them.

**On main till this is laid, the gravest first:**

1. **`""` given where `@char` is wanted ends the program.** An empty string has no storage, its address was 0. A document of an agent can do so from outside: `Memory\text\measure("")`.
2. **A string of 7, 15, 23… characters has no ending zero.** A string is held by exactly its length; the compiled program gives a C literal there. Interpreted `Memory\text\measure("abcdefg")` gave 12; the case `lexer` gave 12 for 0.
3. **A string with `\0` inside was cut at it** when taken as an Array.
4. Inputs under `const:` (or `required:`) and in `@: a b`, pointers of no TYPE, were not counted: a right call was refused with «more arguments than the method has inputs».

**The zero**: `Records create` keeps one zero element behind the characters. Neither the length nor the region of the Array counts it, so the book's «without a trailing NUL» (LMX_semantics :2256) holds.

**What it costs** (measured on the first cut, where ints paid too; macOS, both tools built the same way; instructions of the processor): a translation by the tool's own kernel 25.08–25.16 G before, 25.11–25.13 after; a whole translation of another kernel 137.5–137.7 before, 137.5 after; a start 8.88–8.92 before, 8.90–8.92 after. The sealed arena of a start: 101 141 153 bytes before, 101 217 866 after, +0.08 %, the new text of the kernel among them. So the names keep it too.

**Proof**: the first cut, RN41 over 0437c5044 with `../joint`: 223 of 223, without `memory`. The second cut over c3282ae20 on the Mac: memory, physical, interpreter_inputs, collect_waits 0 by a tool built once; generations and the cases (RN43) run as this is written.

**Not done**: `text[i]` and arithmetic on a pointer (22 cases of haiku's count stop there); a write to a `const:` input is not refused by the interpreter; `sys.c\zero` of a TYPE of C is refused lawfully, its words should say so.
