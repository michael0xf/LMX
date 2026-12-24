# What the interpreter gives a method (24 December 2026)

Files over c3282ae20: `kernel/interpreter.lm2`, `kernel/records.lm2`, `tests/interpreter_inputs.lm2` with its row. `apply.py KERNELFOLDER` lays the same by words (thirteen places), for a kernel that has moved on.

**On main till this is laid, the gravest first:**

1. **`""` given where `@char` is wanted ends the program.** An empty string has no storage, its address was 0. A document of an agent can do so from outside: `Memory\text\measure("")`.
2. **A string of 7, 15, 23… characters has no ending zero.** A string is held by exactly its length; the compiled program gives a C literal there. Interpreted `Memory\text\measure("abcdefg")` gave 12; the case `lexer` gave 12 for 0.
3. **A string with `\0` inside was cut at it** when taken as an Array.
4. Inputs under `const:` (or `required:`) and in `@: a b`, pointers of no TYPE, were not counted: a right call was refused with «more arguments than the method has inputs».

**The zero**: `Records create` keeps one zero element after characters (elements of the size of `char` and of `wchar_t`), which the length does not count; so the book's «without a trailing NUL» (LMX_semantics :2256) holds.

**What it costs** (macOS, both tools built the same way; instructions of the processor): a translation by the tool's own kernel 25.08–25.16 G before, 25.11–25.13 after; a whole translation of another kernel 137.5–137.7 before, 137.5 after; a start 8.88–8.92 before, 8.90–8.92 after. The sealed arena of a start: 101 141 153 bytes before, 101 217 866 after, +0.08 %, the new text of the kernel among them. So the names keep it too.

**Proof**: RN41 on the Mac, over 0437c5044 with `../joint`: generations equal, main's C and text the same, 223 of 223. `interpreter_inputs` gives 1 without the mend, 0 with it. `interpreter.lm2` and `records.lm2` of c3282ae20 are word for word those the mend was proved over; the other files of c3282ae20 were not in that run.

**Not done**: `text[i]` and arithmetic on a pointer (22 cases of haiku's count stop there); a write to a `const:` input is not refused by the interpreter; `sys.c\zero` of a TYPE of C is refused lawfully, its words should say so.
