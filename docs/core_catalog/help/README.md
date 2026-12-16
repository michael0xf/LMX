# LMX library help

The [operator guide](../../../html/operators.en.md) groups libraries by task.
Choose **Example** in a library row to see the inputs, a short LMX method and the
meaning of its result. For instance, [zlib](../bindings/help/base_zlib.md#example)
shows how much extra space to reserve for 100 input bytes. The function link
below the example opens the argument table and the C declaration.

The **Practical examples** list leads to complete tasks beside the relevant
functions: prepare data, perform related operations and check the result.
The LMX method appears in the reference itself. Each example ends with two
links, **C99 prototype** and **LMX source**. Both open the source viewer, whose
**Git** button leads to the same file in the repository.

Package references use one dot at the first boundary and backslashes inside the
package: `math.cephes\sqrt`, `crypto.monocypher\crypto_aead_lock`. A package
import is `import: math.*`. The shared formatter in
[`package_notation.py`](../tools/package_notation.py) applies this rule to public
names and examples. Binding indexes retain physical tree coordinates for source
lookups. Local Structures with matching names keep their own paths; authored
fragments can declare `local_roots` so that, for example, `net\layers` stays local.
The formatter’s known roots are an inventory for migrating examples. Syntax
accepts the first dot with any identifier root, including `library.member` and
`import: library.*`; name resolution checks the referenced name.

## Reading a topic

Use [the topic index](../bindings/_help_index.lmx) to find the corresponding
LMX source. Each library has a file in `bindings/` named after its component
with punctuation replaced by underscores. The topic for `base:zlib` is
[base_zlib.help.lm2](../bindings/base_zlib.help.lm2).

| Section | What to look for |
| --- | --- |
| `Brief` and `BriefTranslations` | The library’s purpose and the selected operation in English and Russian. |
| `Requirements` | Which declarations and initialized inputs the operation needs. |
| `Fixture` | The starting values and objects for the example, including buffer sizes. |
| `Contracts` | Signatures of functions that read back changes to those objects. |
| `Examples\usage\run` | The direct call to the adapter. |
| `Tests\behavior\check` | The expected return value and any changes to output fields. |
| `Sources` | The declarations, implementations and examples that establish those expectations. |

The topic’s `adapterFile` identifies the package containing the chosen method.
The `methodGuide` link opens its reference entry. [How adapters share
declarations](../GROUPED_ADAPTERS.en.md) explains how several library methods
can use the same parameter list.

## Source layout and completion

The parser builds nesting from indentation and retains each written form at
that position. Block completion is optional in both DATA and CODE: a decrease
to an established indentation level, including a decrease through several
levels, requires no closing word, `return` or fence. A fence of 3–80 dashes
remains an explicit boundary. Blank lines and matching brackets retain their
structural contracts.

`return` never serves as a trailer and never attaches to the preceding
Structure. In DATA it describes the result; in CODE it acts only at its written
level. `end` is also an ordinary P0 node. Its optional completion role belongs
to the semantic handler and does not change the indentation-derived parent.
Semantic analysis still checks the applicable result and control-flow
contracts; it introduces no requirement to close every block.

Inside a method, the final `return` in this fragment is a sibling of `if` and
`else`, so it executes after either selected branch:

```lmx
place :@size_t reserve_query\find(arena item)
if: place = 0
    \result := length(item)
else:
    \result := \place
return: 0
```

No fence is needed to prevent that return from being absorbed into `else`.
This is the common placement rule, independent of the head's name or whether
its opening line has arguments. See [the parser/checker boundary](../../spec/LMX_grammar.en.md#parser-semantic-boundary),
[semantic completion](../../spec/LMX_semantics.en.md#completion-semantics) and
[return](../../spec/LMX_semantics.en.md#return-in-data).

A headed form in CODE calls its target; Structure declarations belong to DATA.
The result description and executable return are separate written forms:

```lmx
SquareData:
    x :int
    return: int
    square:
        return: x * x
```

Here `return: int` belongs to DATA, while `return: x * x` is inside `square`.
Placing the latter beside `square` would not make it that method's return.

## Direct examples

Scenarios with literal inputs contain concrete expected results. Load the
package adapter and its selected native header/build profile before invoking
a topic.

For example, after loading the Jansson adapter and its help topic, these are
LMX calls to the example and to its two-case check:

```lmx
C99Help_acoustic_jansson\Examples\usage\run(major := 2, minor := 15, micro := 1)

C99Help_acoustic_jansson\Tests\behavior\check()
```

The first call returns `0` for the pinned version. The check tests equal and
lower version inputs and returns `1` only if both comparisons succeed. Other
topics cover ordinary computations, conversions, bounds and target properties.
For example, the TLSF memory allocator can require either four-byte or
eight-byte alignment. Its check accepts those two values.

## Native inputs and observations

An example can start with a number, an open document or a writable buffer.
The caller prepares those objects, keeps their storage available through the
call and releases them when the library is finished with them.

Some functions report success in their return value and put the useful data
elsewhere. For example, [Nanopb](../bindings/help/archives_nanopb.md#example)
encodes 150 into a stream. The return value reports success. The stream holds
the two output bytes, 150 and 1.

A check can use an **observer**, an LMX function that reads the result of
the operation from its actual storage. In the Nanopb example the observer
reads the written bytes. The check compares their count and contents with the
expected values. It returns `1` on success and `0` on a mismatch. Unexpected
exceptions propagate to the caller.

## State, lifetime and exceptions

Start each independent check with a fresh or reset object. When a second
operation depends on the first, keep the same object. For example,
[sqlite-vec](../bindings/help/sqlite_vec_sqlite_vec.md#example) registers its
functions on a connection, so the follow-up query uses that connection.

## Maintenance

[The format guide](FORMAT.md) explains how to maintain these files.
`library_topics.json` supplies the direct examples and their checks.
`library_examples.json` contains the worked examples shared by the reference
and operator pages. Each entry links one adapter ID to a single LMX fragment
and two paragraphs in each language. The first paragraph sets up the task
and the second explains the result. `usage_conditions.json` describes the
inputs for the accompanying C excerpts.

`group_examples.json` supplies the shorter examples beside individual methods.
Choose a method from each group of the operator reference. Both translations
share the same code. The [example index](../../../tests/doc_examples/site/groups/README.md)
links each source to its four appearances.

Some calls need a particular C option or a small conversion. The
[explicit adapters](../bindings/typed/) declare their parameters in LM2.
`typed_adapters.json` connects each original card ID to a public path, a C
function, an optional selector and explanations in both languages. The help
generator reads the argument order and result type from that path, verifies
the C call and points to the method body. The native inventory keeps the
original declarations, including diagnostics that must never be called.

After changing the examples, regenerate both editions from the project root.

```sh
python3 -B docs/core_catalog/tools/build_library_help.py
python3 -B docs/core_catalog/tools/build_method_help.py --generate
python3 -B tools/build_site_index.py --refresh-adapter-help
python3 -B tests/doc_examples/tools/author/merge_doc_examples.py . --site
```

After changing an adapter, refresh the paths and declarations in its topic
with `build_library_help.py --refresh-binding-sources`. Review any change to
the declaration or the expected behaviour before publishing the example.
