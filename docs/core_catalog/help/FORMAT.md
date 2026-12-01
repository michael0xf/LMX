# LMX library help format, version 1

The form uses existing LMX declarations, ordinary Structures, arrays, `::`
signatures and DATA/CODE methods. It adds no receiver, primitive type, parser
mode or execution convention. Reading the help as a graph does not execute its
examples.

## Identity and links

The root key is `C99Help_<slug>`, where `<slug>` is the exact component ID with
characters outside `A–Z`, `a–z`, `0–9` and `_` replaced by `_`. The filename is
`bindings/<slug>.help.lmx`, adjacent to `bindings/<slug>.lm3`.

Ready root fields include `int: formatVersion 1` and string fields `language`,
`component`, `revision`, `adapterFile`, `catalogFile`, `plansFile` and
`signaturesFile`. All file links are relative to the topic file. Versions and
licenses come from the retained source manifest, rather than being inferred
from current upstream releases.

`bindings/_help_index.lmx` contains `C99LibraryHelpIndex` with the component
count and one ready entry per component. Each entry stores component, title,
file and root key. It is navigation data, not an automatic loader or a runner.

## Brief and fixture

`Brief` stores the library summary and the selected operation. `nativeResult`
and `resultModel` preserve the catalog description; `adapterResult` is the
actual exposed result type. A direct facade's real DATA header takes precedence
when its declaration is more precise than generic scanner metadata.

`Requirements` records native-profile restrictions and initialization/lifetime
conditions. `Fixture.entry` identifies the exact `capi_...` entry.
`Fixture.argumentNN` records a native argument name and its meaning. An optional
`valueNotation` string is explanatory fixture notation; it is not executed.
Actual literal direct-call arguments occur in the LMX method bodies.

A prepared fixture is deliberately explicit. Supplying a correctly typed
reference alone does not establish native ownership, initialization, ABI,
extent or operation-specific admission. None of the help metadata changes the
existing bridge contract.

## Example and behavioral check

`Examples\usage` is DATA, and `Examples\usage\run` is its executable method.
`Tests\behavior` is DATA, and `Tests\behavior\check` is its executable method.
The `return` declaration remains in each method's parent. The test metadata
stores both callable paths and the LMX file containing them.

A check must call the selected adapter through the example, then compare a
concrete operation-specific result. Merely finding a signature, reading help
metadata, checking a checksum or observing `CallResult.ok` is not a behavioral
test. A void operation needs observable output assertions. A status-return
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
contains ordinary named signatures. An observation accepts
`@BridgeData\CallResult: outcome` and returns its exact declared scalar or
`[]u8` shape. The test requires the selected functions explicitly, saves them
in CODE locals and copies their real `throws` contracts.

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
