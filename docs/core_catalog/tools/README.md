# Catalogue maintenance tools

The current generators and source checks are the `.py` programs in this
directory. They emit or inspect the current documented `.lmx` / `.lm2` forms.
Their source consistency results do not establish P0 parsing, translation,
LMX execution or native ABI acceptance.

## Maintained source checks

The redundant bootstrap port and its Windows executable have been removed.
They depended on a withdrawn source dialect and could not be rebuilt from
this documentation-only snapshot. Their former validation receipts describe
only the original inputs; they are not results for the current sources.

Use `check_lmx_sources.py` for the current bounded source-layout check. It is
the maintained counterpart; its own docstring states the supported subset
and the limitations. Use `build_adapter_drafts.py --bindings-only` to rebuild
the current binding bodies while preserving the existing typed plans.
`check_adapter_drafts.py` then compares the canonical declarations, plans and
generated bodies, including the zero/singleton/mixed argument-vector cases.

`selfbuild_signatures.py` reads and writes the current, explicit L2 `::`
catalogue in `core/selfbuild_index.lmx`. `rebuild_core.py` retains that curated
set of declarations even when the source snapshot is unavailable. It does not
guess callable roles from source headers. The source result qualifier, when
present, stays in separate native-contract metadata; it is not an LMX binding
modifier or proof of the C pointee's qualification.

Write fresh reports to new paths. Older validation receipts remain evidence
for their original inputs and must not be relabelled as runs of new sources.

## File roots and lookup coordinates

Each package file contains its fields directly. `render_package` emits those
fields, and `source_locations(text, filename)` takes the first component from
the filename without shifting source lines. The machine index keeps its
existing component separator. Only LMX expressions use a dot at the first
step. `standard.lm2` and the files in `extensions/` are authored sources.

To migrate a checkout that still has the former wrappers, run these commands
before rebuilding method help and its links. The first command updates the
authored sources and their callers together. It leaves the C headers alone.

```sh
python3 docs/core_catalog/tools/apply_package_notation_docs.py --file-roots
python3 docs/core_catalog/tools/refresh_readable_types.py --generate
python3 docs/core_catalog/tools/refresh_binding_aliases.py --generate
python3 docs/core_catalog/tools/build_library_help.py --refresh-binding-sources
python3 docs/core_catalog/tools/render_type_table.py --generate
python3 docs/core_catalog/tools/build_method_help.py --catalog-root docs/core_catalog --generate
python3 tools/build_site_index.py --refresh-adapter-help
python3 docs/core_catalog/tools/build_reading_pages.py --write
```

## Retained-input help generation

`build_method_help.py` renders both English and Russian full help from
`bindings/help/index.json.gz`, the binding contracts, current adapter sources,
component metadata, `bindings/method_help.ru.json`, the argument supplement and
the retained external-reading catalogue described below. Run from the project root:

```sh
python docs/core_catalog/tools/build_method_help.py --catalog-root docs/core_catalog --generate
python docs/core_catalog/tools/build_method_help.py --catalog-root docs/core_catalog --check
```

The argument table uses the exact LMX type from the adapter DATA after checking
the C-parameter mapping, names and order. Source type resolutions preserve the
original C spelling and link the resolved type to its header and implementation.
C `...` is one ordinary `[]lmx` array argument. The [type registry](../types/README.en.md#type-registry)
records native and library implementations. Reviewed meanings inferred from a
parameter name, its exact C type and the operation's context carry `†`; a short
legend explains the mark at the beginning of each affected full-reference page.
An argument whose purpose remains unresolved displays `—`. Each call-shape heading links the
native symbol to the first body declaration beside its DATA. The renderer checks
the current adapter hash and body line before producing either language edition.

Generation updates both editions, their hashes and the retained help-index input
hash in `bindings/index.json.gz`. It leaves adapter sources, native declarations
and the retained help index unchanged. The separate
`bindings/verification/help_translations.json` report records input and output
hashes, bilingual coverage, exact DATA projection and first-declaration links.
`--check` compares all expected outputs without writing. This command does not
scan headers, compile native code or replace `bindings/verification/generation.json`.

After the retained help data and full pages are current, refresh the compact
cards, reviewed component examples and adapter links used by Pages:

```sh
python tools/build_site_index.py --refresh-adapter-help
python tools/build_site_index.py --check-method-help
python tools/build_site_index.py
```

The refresh prints method, page, example and link counts and checks the Pages
publication allowlist. The final command updates the site index and sitemap,
including new type-reference pages. It does not rebuild adapter bodies or native profiles.

## Paired C99 and LMX examples

`help/worked_data.json`, `help/worked_systems.json` and `help/worked_science.json`
describe practical scenarios, their primary methods and native build inputs.
The programs themselves live in `examples/*.c` and `examples/*.lm2`. The help
generator reads the standalone LMX file into both editions and both reference
layouts, so there is only one authored copy of its code. A scenario has its own
stable `scenario-…` anchor; several scenarios can illustrate the same method.

Each listing ends with exactly two source-viewer links. These examples explicitly
select `ref=main`, which the viewer also uses for its Git button. A patch cannot
know the receiving repository's future commit SHA. This explicit branch selection
does not change the immutable revisions used for library implementation citations.

Run the following from the repository root to check the published listings,
compile and link each C99 program against its recorded vendored sources, and
execute it with assertions enabled. Every program must exit successfully and
produce the exact output recorded in its registry.

```sh
python3 -B docs/core_catalog/tools/check_worked_examples.py --run-c99
```

For one scenario, add `--only zlib-message-roundtrip`. During authoring,
`--native-only` runs the C99 programs before regenerating documentation.
`--output-dir` and `--report` save build output and the optional result outside
the source tree. Without these options, temporary native output is removed
automatically. Dependency objects are shared only within that invocation.

After regenerating the full and compact references, synchronize their test
mirrors and source links:

```sh
python3 -B tests/doc_examples/tools/author/merge_doc_examples.py . --site
python3 -B tests/doc_examples/tools/author/merge_doc_examples.py . --site --check
```

The `tests/doc_examples/site/paired/` catalogue links each LMX test copy back to
its documentation and C99 counterpart. Synchronization rejects a listing that
differs from its standalone source or lacks a translated reference page.

## External reading beside each function

`bindings/external_references.json` maps every component and reviewed symbol
family to related concepts and its actual upstream source. The companion
`bindings/external_reference_indexes.json.gz` retains the DevDocs entries,
official-documentation matches and upstream-file proofs used by the resolver.
`external_references.py` adds the same ordered links to both full and compact
method cards. Rendering is offline; the generator records both input hashes.

Each card starts with a matching DevDocs entry when one is available. Otherwise
it uses an explicitly labelled related C concept or operation from the retained
DevDocs C index. A similarly named package in another language is not accepted
as documentation for the native library. Wikipedia links cover the library's
subject and more specific concepts selected by its function family. The final
link leads to the actual upstream repository or, for authors who distribute
sources without a public VCS, the author's source distribution.

The Russian edition uses the exact article's Russian counterpart when a
successful Wikipedia language-links query confirms one. If that counterpart
does not exist, the exact English article remains in the Russian card with
`(англ.)`. Broader articles are additional links in **both** editions; they never
replace the exact article. The retained topic metadata records the language-link
evidence, including a confirmed absence of a Russian counterpart.

Source-line links into an upstream repository require the same SHA-256 as the
retained C source and a valid line number. A repository root remains a valid
fallback when those bytes cannot be matched. Official function-documentation
links require a retained index entry. Reading links are separate from the
declarations and argument evidence that define the binding contract.

```sh
python docs/core_catalog/tools/external_references.py --root docs/core_catalog --check
python docs/core_catalog/tools/build_method_help.py --catalog-root docs/core_catalog --generate
python tools/build_site_index.py --refresh-adapter-help
python tools/build_site_index.py
```

The external-reference check validates routes against the retained indexes,
component coverage, Wikipedia language decisions and the final upstream link.
It does not claim that every remote URL has been fetched again. A changed
upstream metadata identity requires review of its component mapping before
generation continues.

## Source-backed argument types

`refresh_argument_types.py` resolves retained source annotations, callback macros
and declarator extraction errors, and gives a C `...` tail one ordinary
`[]lmx` array formal. Each added mapping records the source header, component,
build targets and normalization evidence in the binding index.

```sh
python docs/core_catalog/tools/refresh_argument_types.py --catalog-root docs/core_catalog --generate
python docs/core_catalog/tools/refresh_argument_types.py --catalog-root docs/core_catalog --check
```

The refresh updates only affected retained contracts, source plans and native
facts. Available native bodies and DATA retain their existing bytes. Corrected
source identities keep their old routes and full-help anchors. A resolved type
does not by itself admit a native call: a variadic array still needs its concrete
C adapter. `bindings/verification/argument_types.json` records type coverage,
source evidence and preservation checks. Refresh aliases and then full help
after this operation so their reports and links match the retained contracts.

## Public aliases and library priorities

`refresh_binding_aliases.py` updates only the public-reference lines from the
retained binding contracts and `bindings/defaults.lmx`:

```sh
python docs/core_catalog/tools/refresh_binding_aliases.py --catalog-root docs/core_catalog --generate
python docs/core_catalog/tools/refresh_binding_aliases.py --catalog-root docs/core_catalog --check
```

For colliding available methods, each library retains a package-level prefixed
reference such as `math.sdl_sqrt` or `math.cephes_sqrt`. The common `math.sqrt`
reference points to the selected prefixed reference. Library-specific paths and
original bodies remain available.

The policy is ordinary LMX data. A `libraryPriority` row lists preferred
libraries for one package group; `math` prefers `sdl`. A `choice` row selects one
specific public/library path pair and takes precedence over that group priority.
Existing explicit choices are retained. A collision with a real graph name is
reported rather than overwriting that name.

The refresh verifies the adapter input hashes, preserves every byte outside the
managed public-reference lines, and updates path routes, line coordinates and
hashes in the binding index. `bindings/verification/aliases.json` records these
checks separately from native generation. Rebuild the help after this operation
so that its links use the updated declaration lines. Full adapter generation
uses the same alias and selection functions.

<a id="argument-meanings"></a>
## Refreshing argument meanings

`bindings/argument_help_sources.json.gz` is the canonical offline supplement.
Each method entry records component, symbol and signature; each argument records
its C name/type, English and Russian explanations, and evidence references.
Evidence retains the source path, revision, content hash and location. Ordinary
help and adapter generators consume this file through `argument_help.py`.
They validate its contracts and preserve an existing independently documented
argument description. They do not run collectors or contact translation services.

Collectors are explicit refresh operations. To inspect retained project sources:

```sh
python docs/core_catalog/tools/argument_documentation.py --project-root . --output build/argument-help/source-proposal.json
```

This also writes `source-proposal-coverage.json`. The collector requires evidence
that associates the text with the named parameter. This prose extractor does
not treat an API name alone as source documentation. The separate interpretation
collectors below can use names together with exact types and function context;
they keep that evidence category explicit. Review each proposal before admitting
it to the supplement.

The following collectors extend that source evidence. Each accepts
`--project-root . --output PATH` and writes a proposal for review:

| Collector | Evidence and scope |
| --- | --- |
| `argument_preprocessed_documentation.py` | Retained C99 preprocessing profiles for cglm and liquid-dsp, original comment locations and complete parameter-vector matching; `--component` selects a component. |
| `argument_cglm_semantics.py` | Reviewed bilingual operation roles from those expanded cglm declarations, with exact wrapper/implementation evidence and corrections for values passed by value. |
| `argument_decimal_semantics.py` | mpdecimal operand/result roles, context and status contracts, including static-storage setters. |
| `argument_hdf5_documentation.py` | Versioned Doxygen parameter aliases; async inheritance additionally requires an explicit relationship and a complete remaining name/type match. |
| `argument_nuklear_semantics.py` | Unnamed header parameters matched to named implementation parameters by the full declaration/definition type vector. |
| `argument_prepared_contents.py` | Documented information in native contexts/configuration objects, tied to exact structure fields and public type declarations. |

HDF5 additionally requires `--alias-file PATH`: a local copy of
[`HDF5/hdf5` tag `2.3.0`, `docs/doxygen/aliases`](https://github.com/HDFGroup/hdf5/blob/2.3.0/docs/doxygen/aliases).
The collector verifies SHA-256
`80518f4db002fd5285dd62e7d7f0d92116e74d3e24a8ed42ccb9e784986574e9`;
it does not fetch or substitute another revision.

Run the prepared-content collector after the specific operation-role collectors.
Its repeatable `--preceding PROPOSAL` option applies reviewed proposals in the
given order before filling remaining gaps. Existing supplement/source meanings
take precedence; the first preceding proposal for a still-empty argument wins.
Prepared-content prose therefore cannot displace a more specific operation role:

```sh
python docs/core_catalog/tools/argument_hdf5_documentation.py --project-root . \
  --alias-file ../upstream/hdf5-2.3.0-aliases --output build/argument-help/hdf5-proposal.json
python docs/core_catalog/tools/argument_prepared_contents.py --project-root . \
  --preceding build/argument-help/source-proposal.json \
  --preceding build/argument-help/hdf5-proposal.json \
  --output build/argument-help/prepared-proposal.json
```

For Khronos, first prepare local checkouts at the revisions selected for the
refresh. The importer reads them without fetching repositories and records each
revision and XML content hash. The following example uses local directories
under `../upstream/`:

```sh
python docs/core_catalog/tools/import_khronos_arguments.py \
  --opengl-refpages ../upstream/OpenGL-Refpages \
  --egl-registry ../upstream/EGL-Registry \
  --opengl-registry ../upstream/OpenGL-Registry \
  --help-index docs/core_catalog/bindings/help/index.json.gz \
  --output build/argument-help/khronos-proposal.json
```

The importer matches the complete parameter signature. It follows extension
aliases only when the registry explicitly records them and the signatures match.
The proposals preserve source and registry evidence for these matches.
The comparison accepts equivalent qualifier order and typedefs whose complete
declarations are identical in the registry; pointer levels and callback calling
conventions remain significant. `--registry-roles` additionally imports explicit
enum/object roles and content annotations such as matrix dimensions, coordinates
and stencil masks. A numeric storage annotation alone is not an argument meaning.

Prepare a JSON object whose keys are exact English descriptions and whose values
are their reviewed Russian translations. Save and commit this authored file in
`docs/core_catalog/bindings/source/reviewed-ru.json`, then assemble the supplement:

```sh
python docs/core_catalog/tools/build_argument_help.py \
  --catalog-root docs/core_catalog \
  --proposal build/argument-help/source-proposal.json \
  --proposal build/argument-help/khronos-proposal.json \
  --translations docs/core_catalog/bindings/source/reviewed-ru.json \
  --merge-existing \
  --report build/argument-help/refresh-report.json
```

The default output is `bindings/argument_help_sources.json.gz`. `--proposal` and
`--translations` may each be repeated. Existing general help translations are
also available to this operation. Only entries with both languages and matching
contract/evidence data are admitted; missing translations and competing proposals
are listed in the refresh report. Rebuild both full help editions after updating
the supplement. Coverage describes the evidence actually found; remaining gaps
stay `—` in the argument tables.

`--merge-existing` retains earlier reviewed meanings and source evidence while
adding the new batch. A translation or explanation can be replaced only under
the same method signature and exact C parameter contract. Prepared configuration
and context values may be described by their documented contents; their pointer
type alone does not establish an operation's ownership or transfer direction.

`argument_miniaudio_semantics.py` supplies reviewed roles for the miniaudio
families, including the contents of graph nodes and configuration objects.
`argument_inferred_semantics.py` applies the bilingual rules in
`argument_inference_roles.json` to other components. Proposals retain the exact
C contract and a checked source-file hash at the pinned revision. The miniaudio
collector also matches the complete original header declaration. Where a header
has anonymous `argN` parameters, an implementation name is usable only after the
full ordered parameter types match; conflicting definitions are left unresolved.
The native parameter names and adapter DATA are preserved.

```sh
python docs/core_catalog/tools/argument_miniaudio_semantics.py \
  --output build/argument-help/miniaudio-proposal.json
python docs/core_catalog/tools/argument_inferred_semantics.py \
  --output-dir build/argument-help/inferred
python docs/core_catalog/tools/build_argument_help.py \
  --catalog-root docs/core_catalog \
  --proposal build/argument-help/miniaudio-proposal.json \
  --proposal build/argument-help/inferred/proposal.json \
  --merge-existing --report build/argument-help/inference-admission.json
```

These proposals contain both reviewed language editions. For a shallow checkout,
fetch the exact `source_revision` recorded in `method_help_sources.json` before
rerunning the source collectors. Review their reports and unresolved rows before
the supplement merge, then regenerate the full and compact help as above.

Interpretation categories begin with `inferred_`. The renderer marks these
meanings with `†` and coverage counts them separately from source prose.
`arguments_with_meaning` includes every displayed meaning;
`arguments_with_inferred_meaning` identifies this reviewed subset. Descriptions
explain the value's role or information contents. An ordinal label, the word
"pointer", or a guessed transfer direction is not a substitute for a meaning.

## Refreshing readable types

The editable `types/type_table.lmx` is an ordinary LMX settings Structure.
`native_type_table.py` reads its exact source spellings and exposes shared names;
library-specific declarations are placed beside the library's operation aliases.
The retained `native_types` registration keeps the previous native type for every
parameter and result, including qualifiers and the declarator role.

```sh
python docs/core_catalog/tools/refresh_readable_types.py --catalog-root docs/core_catalog --generate
python docs/core_catalog/tools/render_type_table.py --generate
python docs/core_catalog/tools/build_method_help.py --catalog-root docs/core_catalog --generate
```

The first command verifies the existing DATA and C forwarding calls before
writing. It rebuilds the readable DATA groups and source coordinates, preserves
legacy routes and rejects changes to native contracts or admission. It does not
scan headers or rebuild the kernel. The second command derives both language
editions of the type table from the same settings. Each command also supports
`--check`; refresh the ordinary method help and site after changes.
