# LMX library help format, version 2

A [library topic](README.md) is an LMX structure containing a short description,
a direct call and a check. Its entries can be inspected as data. Calling the
example or the check evaluates its method body.

## Identity and links

For component `base:zlib`, the topic file is
[base_zlib.help.lm2](../bindings/base_zlib.help.lm2) and the root key is
`C99Help_base_zlib`. Replace every character outside `A–Z`, `a–z`, `0–9` and
`_` in a component ID with an underscore to form the filename stem.

`formatVersion` identifies this format. `component`, `revision` and `language`
identify the library, the topic revision and the language of the original
description. Paths in `adapterFile`, `nativeFile` and `methodGuide` are relative
to the topic file. They lead to the adapter, its C declarations and the
selected function’s reference.

The `.lm2` extension selects L2. A common type such as `size_t` is used
directly. A type defined by a library includes the library path when used
outside that library, as in `archive\zlib\uLong`. See the
[type registry](../types/README.en.md#type-registry).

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
    language :[]char "en"
    Brief:
        title :[]char "JSON values"
        summary :[]char "Parse, build and serialize JSON."
        operation :[]char "Compare the library version."
        nativeSymbol :[]char "jansson_version_cmp"
    ---
    BriefTranslations:
        ru:
            title :[]char "Значения JSON"
            summary :[]char "Разбор, создание и сериализация JSON."
            operation :[]char "Сравнение версии библиотеки."
```

These are published named leaves: `Help\Brief\title` selects the title directly. A same-type series used as a formal group elsewhere may retain its grouped declaration; metadata fields do not add an intervening `[]char` path step.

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

Each method has its own body. The parent holds its parameter and result
declarations. Indentation determines which statements belong to the method,
as shown in the [square example](README.md#source-layout-and-completion).
See [the grammar](../../spec/LMX_grammar.en.md#parser-semantic-boundary) and
[the completion rules](../../spec/LMX_semantics.en.md#completion-semantics).

A check calls the example and examines its effect. When the operation writes
an output buffer, inspect the bytes and their count as well as any status
code. For a method without a return value, use the change it made to an
object or stream.

Supported assertions in the generator are exact scalar equality, a finite
accepted set, a bounded numerical range, absolute-error tolerance, an independent
fixture expectation and exact byte-array length/content. Floating comparisons
with a tolerance reject NaN. Byte comparisons check length before indexing.

The method returns `1` only after every assertion succeeds and `0` on mismatch.
Unexpected exceptions propagate to the caller.

## Observation contracts

When native output cannot be read as the declared primitive return, `Contracts`
contains ordinary named signatures. Each signature takes `input0`, `input1`,
and so on in the exact native parameter types, followed by `nativeResult` in
the exact native result type for a non-void operation. It returns its declared
scalar or `[]uint8_t` shape. The test saves the selected observer references and
input values in CODE locals before the native call and copies the observers'
real `throws` contracts. The call supplies those snapshots and the actual
native result to each observation after the operation completes.

Observation metadata identifies the argument, meaning, result type and expected
value. Providers must inspect the real operation and retain the proper owners;
they must not return the expected value merely because it appears in the help.
Follow-up side effects, when necessary for a scenario, are stated explicitly
and occur in the documented sequence. Their checked outcomes remain visible in
the LMX test body.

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
cleanup.
