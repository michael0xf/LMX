# The TYPE word of a declaration becomes a TypeRef once, in the Builder

20 December 2026, fable_pc. Accepted by the lead (Opus) the same day. **A step after the generations are equal:**
the twelve old natives and the walk both read the present word heads, so nothing here changes before that.

Every sentence quoted below was opened by me. What I derive is marked **Derivation**.

## The measurement that raised it

Helper counted the walk's lookups of a declaration by name: 282 466, with 2 misses. The twenty words asked most are
all TYPE words of declarations (`KernelLmx` 205 672 level reads, `KernelArena` 96 422, `WalkState` 54 220). Whenever
the walk meets a place it finds the declaration and then resolves the word of its TYPE again, back and up, through
the module and the import. Today the head of a declaration whose value is no literal stays a word (`:@KernelLmx`)
in the clean graph.

## Tasks, in order

1. **Not checked, first task:** is there ONE table of pointer descriptions in kernel-3 today, or is `@T` made per
   place? If there is none, find-or-create of the description of `@T` is part of this step (section 2).
2. The Builder writes the TypeRef at the declaration where `T` is found back and up.
3. The Builder keeps a list of the declarations whose `T` it did not find, and links those when the root of the
   one graph is complete.
4. The walk reads the TypeRef and looks up no TYPE word.
5. The Printer writes the word back from the description and the one address-to-name table.

## 1. Who links the word, and when

**The Builder; not the walk; the parser may, and has no duty.**

- Not the walk. `docs/spec/CORE.md:810`: «The program graph is built once from its source and then only walked.»
  `CORE.md:836`: the walk is «looking names up back and up and returning each node's TYPE to its caller». It returns
  the TYPE; it writes nothing into the graph.
- The Builder. `docs/spec/kernel-implementation.en.md:145`: «The builder links records to type descriptions and
  fills the finished primitive values. The translator and interpreter receive one graph.»
  `html/LMX_semantics.en.md:221`: «Before a graph enters compilation, the descriptions referenced by its finished
  records must be available.»
- At the declaration, where `T` is already there. `CORE.md:831`: «`:T` after a name finds `T` back and up and writes
  `{T value}`». The parser «may build as much of the graph in the same pass as it manages» (`CORE.md:823-824`).
- Where `T` comes through an `import` whose source stands later, no sentence names the moment.
  `html/LMX_semantics.en.md:2777`: «An `import` record may be stored in DATA, but it acts only when reached by the
  consumer.» `:957`: «inspecting a path, preparing a namespace or reading a signature does not execute it early».
  `:853`: «A method described earlier in DATA can use a later sibling after that DATA has been completed before the
  method's execution.»

  **Derivation.** The lookup of `T` is the consumer of the import. It cannot be served before the source has its
  address. So such a word is linked when the root DATA of the one graph is complete: the end of the Builder's work on
  the last file, before the graph goes to the translator. This is no second walk of the graph: the Builder returns
  only to the declarations on its list. Cycles need the same already (`kernel-implementation.en.md:750`: «Direct
  paths from already available Structures can link to later fields and form cycles during clean-graph
  construction.»).
- A word still not found at that end is no refusal of the Builder. `CORE.md:838-839`: «the parser refuses only what
  it cannot read, the walk only where it cannot write code». It stays a word, and the walk refuses where it needs the
  TYPE. The 2 misses of the measurement belong there.
- **No change of the file order.** The order by name is my own choice, with no sentence behind it
  ([BUILD-TOOL-20261218.md](BUILD-TOOL-20261218.md), section on open points: «No sentence says how; the files by name
  is the plain way»). `layout` is the only import source in `kernel/` (99 files hold `import: @layout`, and no file
  imports anything else), so "layout first" would empty the list. That would be a special case in the tool. The
  general list costs less and serves every program.

## 2. What stands in the cell

**The TypeRef, and nothing beside it.**

- `kernel-implementation.en.md:176-179`: «Every graph value record starts with a TypeRef, the direct address of the
  type. Primitives, pointers and Arrays use the address of a shared complete type description. A user Structure
  serves as its own type. The reference contains no integer index or packed flags.»
- `:189`: «A word carrying only a name needs a single TypeRef. A declaration without a value also has
  `sizeof(value) = 0`, but every such atom still receives its own record address».
- `html/LMX_semantics.en.md:2061`: «Constructors such as `[]T`, `[N]T`, `@T` and `->` form complete type
  descriptions.» `:221`: «When a new requirement becomes known … the same mechanism finds or creates its complete
  type description.»
- So for `p :@KernelLmx` the record of `p` starts with the address of the one description of `@KernelLmx`. That
  description holds the address of the Structure `KernelLmx`, which is its own type.

  **Derivation.** The Structure's address never goes straight into the TypeRef of the pointer place, or `@T` and `T`
  become one.

## 3. Writing the source back

- `html/LMX_semantics.en.md:2836`: «Terminal primitive declarations are reconstructed from type, value, and name.»
  `kernel-implementation.en.md:845`: «The value-address-to-name table supports name resolution, field selection and
  graph output.» The Printer writes `@` from the description and the word from the name of the Structure's address
  in the one table. No second table, no kept word.
- The limit, as the document states it. `html/LMX_semantics.en.md:2834`: «The graph holds interned name bytes; an
  earlier spelling can be recovered only from retained source text.»

  **Derivation.** The Printer writes the bare name where the Structure is found back and up from the place (the
  written `import` stays: `:2836` «It preserves written `import`, `copy`, and `merge`»), and a path where it is not.
  In `kernel/` every TYPE word is bare and every import stays, so the text returns the same. A source that wrote a
  path where the bare name would do comes back with the bare name. That is the stated limit, not a defect.

## 4. A name used before its declaration at the root

Three sentences of `html/LMX_semantics.en.md` settle section 1:

- `:847`: «DATA declarations become visible in order at their lexical level.»
- `:853`, after the sentence quoted in section 1: «This does not permit an earlier direct DATA atom to refer forward
  to a declaration not yet visible, nor make a future CODE local available before its declaration is reached.»
- `:856`: «A direct reference atom can resolve backward and upward through the visible lexical tree, including self
  and ancestors. … An unresolved word does not retroactively become a reference because a matching declaration later
  appears.» `docs/spec/LMX_semantics.en.md:1541` adds who checks: «The translator-interpreter checks this when it
  resolves the reference, not the parser: resolution refuses a forward reference atom.»

So the parser is not the obliged place, and a later sibling is reached only «after that DATA has been completed».

**The reading of `import: @layout`** (mine and the lead's). In `arena.lm2` the import names a later root sibling by
a direct atom. `html/LMX_semantics.en.md:2777` («Its sources follow the CODE-argument contract … acts only when
reached by the consumer») puts that source under `:853`: it acts when its consumer is reached, so it is no forward
atom, and the form stands. The two sentences do not contradict each other; there is no question for the author.
