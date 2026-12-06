# LMX library help format, version 2

The form uses ordinary LMX structures, arrays, `::` signatures and DATA/CODE
methods. Reading the help as a graph preserves its example and test bodies as
data.

## Identity and links

The root key is `C99Help_<slug>`, where `<slug>` is the exact component ID with
characters outside `A–Z`, `a–z`, `0–9` and `_` replaced by `_`. The filename is
`bindings/<slug>.help.lm2`. Adapters share package trees in
`bindings/<package>.lm2`; `adapterFile` selects the file containing this topic's
operation. A component can provide operations in several package files.

The `.lm2` source supplies the L2 role for exact native `c.*` type names in
example DATA, signatures and CODE locals. The graph needs no additional `L2:`
wrapper. The navigation index and any source-only companion remain ordinary
`.lmx` data files.

Ready root fields include `int: formatVersion 2` and string fields `language`,
`component`, `revision`, `adapterFile`, `nativeFile` and `methodGuide`. `language` identifies the language of the original `Brief`
and the other prose sections. All file links are relative to the topic file. Versions and
licenses come from the retained source manifest, rather than being inferred
from current upstream releases.

`bindings/_help_index.lmx` contains `C99LibraryHelpIndex` with the component
count and one ready entry per component. Each entry stores component, title,
file and root key. It is navigation data, not an automatic loader or a runner.
Its titles use the original `Brief` language.

## Brief and fixture

`Brief` stores the library summary and the selected operation. `nativeResult`
records the source C type; `resultModel` and `adapterResult` record the exact
native type used by the generated adapter DATA. Its header, parameters and
result must agree with the native binding index.

### Brief translations

`BriefTranslations` immediately follows `Brief`. Each child is a language tag,
such as `ru`; a tag containing a hyphen is written as an exact LMX identifier,
such as `` `pt-BR` ``. Tags contain 2–8 letters followed by optional hyphenated
subtags of 1–8 letters or digits. Tags that differ only in case identify the
same language and cannot appear twice.

```lmx
Help:
    []char: language "en"
    Brief:
        []char: title "JSON values"
        []char: summary "Parse, build and serialize JSON."
        []char: operation "Compare the library version."
        []char: nativeSymbol "jansson_version_cmp"
    ---
    BriefTranslations:
        ru:
            []char: title "Значения JSON"
            []char: summary "Разбор, создание и сериализация JSON."
            []char: operation "Сравнение версии библиотеки."
```

A translation contains `title`, `summary`, `operation` and every `upstreamNoteNN`
or `resultNote` present in the original. Technical fields such as `nativeSymbol`,
`cDeclaration`, result types, version, license and native availability remain
shared in `Brief`. To obtain a localized view, replace its human-readable fields
with those from the selected translation and retain the shared fields.

The data supports future language selection: compare tags without regard to
case, try the requested tag, then successively less specific tags (`pt-BR` →
`pt`), and finally use the original `Brief`. The source reader displays every
block as written. Existing paths through `Brief` remain valid; the additional
container remains compatible with the original translation representation.

In `help/library_topics.json`, `brief_languages` lists all languages, including
the original `language`. Each topic has `brief_translations` entries for every
other listed language. Their source keys are `title`, `brief`, `operation`,
plus `upstream_notes` and `native_result_note` when present in the original.
Translations must be complete, nonempty and use the same note order. Add a
language to this list and supply the corresponding topic entries; generation
and validation use the declared languages without language-specific branches.

### Fixture

`Requirements` records native-profile restrictions and initialization/lifetime
conditions. `Fixture.entry` retains the exact `capi_...` catalog ID as metadata.
`Fixture.adapter` identifies the public callable alias, and `Fixture.call`
records the public route used by the example. The example forwards its native
inputs explicitly because its own DATA and the adapter DATA are separate.
Lexical sharing within a common DATA does not establish caller-scope capture.
`Fixture.argumentNN` records a native argument name and its meaning. An optional
`valueNotation` string is explanatory fixture notation; it is not executed.
Actual literal direct-call arguments occur in the LMX method bodies.

A fixture establishes native ownership, initialization, extent and the
selected header/build profile. It retains input storage and resources through
the call and performs the documented cleanup. The method reference supplies
source-derived per-operation details after its Arguments block.

## Example and behavioral check

`Examples\usage` is DATA, and `Examples\usage\run` is its executable method.
`Tests\behavior` is DATA, and `Tests\behavior\check` is its executable method.
The `return` declaration remains in each method's parent. The test metadata
stores both callable paths and the LMX file containing them.

### Source structure and semantic completion

Every topic and every generated example uses the same source rule. The parser
constructs nesting from indentation, records ordinary level decreases, and
keeps `return` and `end` forms where they are written. Block completion is
optional everywhere, including CODE and decreases through several indentation
levels. Neither parsing nor semantic checking requires a fence, return or end
to close every block. A fence of 3–80 dashes remains an explicit boundary;
blank-line boundaries and matching brackets retain their structural contracts.

`return` is never a trailer. Its DATA form describes a result, and its CODE
form acts only at its written level. It never reattaches to an earlier Frame.
An empty inline tail does not create an exception. The semantic handler may
interpret the optional completion role of an ordinary `end` node; it preserves
that node's written graph position. Result and control-flow checks remain
semantic checks, without an obligatory block-closing rule.

A headed form in CODE calls its target; Structure declarations belong to DATA.
Keep a method's result description in its DATA and its executable return
inside its CODE. One occurrence does not simultaneously describe a result and
complete the preceding method; the [square example](README.md#source-layout-and-completion)
shows the two forms at their own levels.

For example, a `return: 0` at the same indentation as an `if`/`else` pair
belongs to their enclosing body; it is not the final field of the `else`
body. The [complete fragment](README.md#source-layout-and-completion) fixes
that expected placement for help writers and generators. Existing explicit
markers can remain in written examples, but a generator must not insert a
marker merely to compensate for a parser that moves the following return.
[The parser/checker boundary](../../spec/LMX_grammar.en.md#parser-semantic-boundary)
and [completion checks](../../spec/LMX_semantics.en.md#completion-semantics)
are the common contract.

Future MIX support retains this division inside each nested document. The
help format adds no separate parser or completion mechanism, and does not
assert MIX support in the temporary first-build translator. The maintenance
audits below remain source-format checks, not evidence of production semantic
validation or execution.

A check must call the selected adapter through the example, then compare a
concrete operation-specific result. Merely finding a signature, reading help
metadata or checking source-file checksums is not a behavioral test. A void operation needs observable output assertions. A status-return
operation that primarily produces output should check that output as well.

Supported assertions in the generator are exact scalar equality, a finite
accepted set, a bounded numerical range, absolute-error tolerance, an independent
fixture expectation and exact byte-array length/content. Floating comparisons
with a tolerance reject NaN. Byte comparisons check length before indexing.

The method returns `1` only after every assertion succeeds and `0` on mismatch.
It preserves unexpected exceptions. `Tests.status` describes the actual
execution status and remains `NOT_RUN` for this delivery.

## Observation contracts

When native output cannot be read as the declared primitive return, `Contracts`
contains ordinary named signatures. Each signature takes `input0`, `input1`,
and so on in the exact native parameter types, followed by `nativeResult` in
the exact native result type for a non-void operation. It returns its declared
scalar or `[]u8` shape. The test saves the selected observer references and
input values in CODE locals before the native call and copies the observers'
real `throws` contracts. The call supplies those snapshots and the actual
native result to each observation after the operation completes.

Observation metadata identifies the argument, meaning, result type and expected
value. Providers must inspect the real operation and retain the proper owners;
they must not return the expected value merely because it appears in the help.
Follow-up side effects, when necessary for a scenario, are stated explicitly
and occur in the documented sequence. Their checked outcomes remain visible in
the LMX test body.

An observation signature describes a dependency. It is not an implementation
of native decoding, an ABI certificate or evidence of test execution.

## Source evidence and size

Each `Sources.localNNN` records a project file through a relative path, a
one-based line number, a note and the file's SHA-256. The source can be an API
declaration, implementation, retained usage example or retained test; these
roles are explained in the note. `Sources.upstreamNNN` stores a URL and whether
that primary page was actually read during this review or was only retained as
source provenance.

At more than **48 KiB** for a component topic, the generator moves the source
section into adjacent `<slug>.help.sources.lmx` and writes `SourcesLink` with
its filename and root key. The executable example and test remain in the main
file. If the remaining body still exceeds the limit, generation stops so that
the author can design an explicit adjacent example/test split with real entry
links. No component in the present delivery reaches this limit.

The index is a separate navigation graph and does not count toward an
individual component's help limit.

## Per-method references

`bindings/help/<slug>.md` contains one stable `method-<capi-id>` section for
every published candidate. Arguments come first, followed by the exact C
signature, available source description, result, notes and usage. An
unspecified C99 `f()` prototype is marked unspecified; a variadic declaration
retains its variable-argument condition. An unknown result is recorded as
unknown.

`bindings/help/index.json.gz` is the generated search/index projection;
`coverage.json` counts source descriptions, documented parameters, original
upstream excerpts and written examples separately from call shapes. Exact
header/implementation locations and hashes accompany the claims. The
implementation fallback accepts only a definition with its own adjacent
comment and the same ordered C parameter types. Parameter descriptions follow
their positions when the header and definition use different formal names.
Declaration type/export lines remain part of the same declaration; a prior
statement or body boundary prevents comment association. The bounded macro
case checks the exact invocation, name-mangling macro and `##` concatenator
before attributing a generated declaration's source comment.

The
reviewed supplements and public-primary-source URLs are stored in
`bindings/method_help_sources.json`. Its explicit `source_revision` pins links
to the retained primary files; generation checks those files against that
Git revision. A new project commit alone does not change the generated help.
A changed primary file requires review and an updated source pin. Upstream
example files with a different hash from their source manifest are recorded
in `coverage.json` under `evidence_issues` and are not presented as original
upstream examples. Upstream excerpts retain their source
license and link to the complete program, including initialization and
cleanup. Every example's execution status is explicit.
