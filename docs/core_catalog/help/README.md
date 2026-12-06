# LMX library help

This collection has one help topic for every C
component in the pinned `SOURCES.json`: **181 components**. Each topic contains
an English `Brief` followed by its Russian translation in `BriefTranslations\ru`.
The topic is
an ordinary LMX graph. Its usage example and behavioral test are ordinary LMX
method bodies, rather than strings containing code.

Start with [the LMX index](../bindings/_help_index.lmx), then open
`bindings/<component>.help.lmx`. Colons and other non-identifier characters in
the component ID become underscores in the filename and root key. Adapters
are grouped by top-level package in `bindings/<package>.lm2`; the topic's
`adapterFile` identifies the package file containing its selected operation.
Within a package, each library keeps its own namespace and reuses DATA for
methods with identical argument declarations and return type.

## Reading a topic

The structure follows the short-help / example / test organization of classic
Pascal help:

| Section | Contents |
| --- | --- |
| `Brief` | Purpose, selected operation, C declaration, result models, pinned version and license. |
| `BriefTranslations` | Adjacent translations of the title, summary, selected operation and Brief notes, grouped by language tag. Technical fields are shared with `Brief`. |
| `Requirements` | Native build profile, bridge dependencies and operation-specific preconditions. |
| `Fixture` | Catalog ID, public adapter alias, actual call path and every native argument needed for the scenario. |
| `Contracts` | Ordinary `::` signatures for any explicitly supplied observation functions. |
| `Examples\usage\run` | Actual LMX code that invokes the selected existing adapter. |
| `Tests` | The example/test entry paths, expected behavior and execution status. |
| `Tests\behavior\check` | Actual LMX assertions; returns `1` for a pass and `0` for a mismatch. Unexpected exceptions propagate. |
| `Sources` | Retained source paths, line numbers, SHA-256 hashes and upstream URLs with review status. |

The root `language` identifies the original prose language. The index retains
titles in that language, and the source reader shows both language blocks.
Additional languages follow the same [translation format](FORMAT.md#brief-translations).

Paths stored in string fields use normal LMX string escaping. File paths are
relative to the help file. `Tests.file` points to an LMX file, and `Tests.entry`
points to a real method in that file. Retained C examples/tests are cited as
evidence for the scenario; they are not substituted for the LMX test entry.

The links at the topic root lead to the full existing catalog, typed plans and
signature collection. A short topic demonstrates one selected operation; it
does not claim that every function of the component has a behavioral test.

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
@size_t: place reserve_query\find(arena; item)
if: place = 0
    \result := item.length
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
    int: x
    return: int
    square:
        return: x * x
```

Here `return: int` belongs to DATA, while `return: x * x` is inside `square`.
Placing the latter beside `square` would not make it that method's return.

The same parser/semantic-checker boundary governs future MIX support: nested
documents preserve their written structure, and semantic handlers do not
rewrite it. This rule does not claim that the temporary bootstrap implements
MIX or that the help corpus has passed a production semantic check.

## Direct examples

There are **28 direct scalar examples**. Their test calls contain literal
arguments and concrete expected results. Load the existing adapter and its
required native profile before invoking a topic.

For example, after loading the Jansson adapter and its help topic, these are
LMX calls to the example and to its two-case check:

```lmx
C99Help_acoustic_jansson\Examples\usage\run(major := 2; minor := 15; micro := 1)

C99Help_acoustic_jansson\Tests\behavior\check()
```

The first call returns `0` for the pinned version. The check tests equal and
lower version inputs and returns `1` only if both comparisons succeed. Other
topics cover ordinary computations, conversions, bounds and target properties.
The portable TLSF check accepts exactly `4` or `8`, rather than every integer
between those values.

An explicit call supplies its arguments again. An example's literal DATA
initializers describe a fresh activation; they do not change the existing rule
that an active shared DATA frame can be reused along a call chain.

## Prepared requests and observations

The other **153 examples** take an explicit, complete
`@BridgeData\CallRequest` and invoke the library's
`package\library\prepared\method` route. The topic identifies the exact operation,
native arguments, initialization, ownership and expected result. The fixture
must admit the request for that operation under its selected native profile.

The help files take an admitted request as an explicit parameter of the example
and the test. The common request builder now initializes writable fields in its
existing model, and typed facades collect actual values into a fresh Structure.
Those source corrections do not replace native-profile admission or the fixture's
ownership and resource requirements; the help does not invent native pointers.

For a primitive return, the check verifies the bridge result, verifies that a
value record exists, dereferences it and compares the primitive value. A zero
primitive value and a zero reference are different cases.

**51 topics** also require typed observation functions. These are normal LMX
callables supplied with the fixture. They project actual native output into
an admitted scalar or a live `[]u8` array. They are needed for opaque typedefs,
enum/aggregate results, native pointer identity, output buffers or state held
by a native resource. They are required parameters, not successful placeholder
implementations. A fixture may implement them in LMX over already published
graph data; its native representation and resource access still need admission.

The generated check performs the assertions itself. For example, a Nanopb
fixture publishes the actual output bytes and byte count; LMX checks the array
length, the two bytes `150` and `1`, the count `2`, and the encoder's result.
Byte observation functions must return the indicated output span, not unused
buffer capacity, a `Structure`, a buffer descriptor or a prefilled answer.

Each observation has a specific contract. When it necessarily performs a
follow-up operation, the contract states its order: the heatshrink output
observer drains the same decoder only after the pending-output assertion;
the sqlite-vec observer runs the stated SQL on the same connection after
registration. The corresponding results are then checked in LMX.

No generic cast turns `BridgeAbi\NativeValue` into a number. A nullable native
pointer is interpreted through its admitted publication contract; testing only
the outer result wrapper is insufficient. Conversely, the two direct adapters
whose generic scanner metadata is conservative use their actual declared LMX
result types; their topics explain this distinction.

## State, lifetime and exceptions

Requests, independent expected values and observation functions are captured
in CODE locals before the foreign call. This prevents callback reentry from
changing those particular formal values through reused DATA. Native fixtures
must still have exclusive or otherwise valid access to their resources, and
observers must inspect the same operation's output.

Use fresh or explicitly reset native fixture state for independent checks.
An independent LMX activation has fresh DATA; a native object can outlive that
activation and retain its own state. Keep request owners, callbacks, decoded
results and returned array storage alive for the documented period, then use
the library's matching cleanup operation. The topics identify ownership and
cleanup requirements for their selected fixtures.

The check copies `throws` from the actual supplied observation functions.
The `::` type shape does not declare them nonthrowing. Unexpected failures
propagate; no catch-all converts them to success. Synchronous C callbacks must
produce their required immediate return value. No example introduces blocking
`Message` exchange, implicit copy-back or executable nested function declarations.

## Verification and execution status

All example and behavioral-test bodies in this collection are **LMX**. Python
files in `tools/` generate and audit source files; they are maintenance tools,
not substitutes for the library usage examples or behavioral tests.

The current result is a documented adapter integration draft. Production P0,
the production translator and execution through the LMX runtime are
**`NOT_RUN`**. The existing `BridgeLower` integration and any required fixture
providers are prerequisites. A source-layout pass or a native-library probe
does not establish that these LMX methods executed successfully.

The verification report covers exact component coverage, real adapter entry
paths and formal names, source hashes and lines, example/test links, concrete
assertions, bounded lexical/layout checks and deterministic regeneration.
It is available in
[the validation directory](../validation/library_help_checks_20261205.json).
Small native probes used while reviewing certain expected values are recorded
separately; their scope is expected-value research, not LMX execution.

## Maintenance

[The format contract](FORMAT.md) describes the fields and splitting rule.
`library_topics.json` is the reviewed generation input, including source
provenance and adjacent `brief_translations` entries. Its `brief_languages` list
sets the complete language coverage checked for every topic. The delivered `.help.lmx` files contain the user-facing help and
the actual LMX bodies; no JSON interpreter is needed to read their graph.

From the project root, the maintenance commands are:

```sh
python3 -B docs/core_catalog/tools/build_library_help.py --check
python3 -B docs/core_catalog/tools/check_library_help.py --report docs/core_catalog/validation/library_help_checks_20261205.json
```

To regenerate reviewed changes, run the first command without `--check`.
Changed evidence or adapters stop generation until the selected scenario and
its saved hashes are reviewed. Keep the component set equal to the current
`SOURCES.json`, and preserve the original distinction between a runtime result,
a static check and source-derived expectations.
