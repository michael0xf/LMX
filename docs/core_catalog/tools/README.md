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

## Retained-input help generation

`build_method_help.py` renders both English and Russian full help from
`bindings/help/index.json.gz`, the binding contracts, current adapter sources,
component metadata, `bindings/method_help.ru.json` and the optional argument
supplement described below. Run from the project root:

```sh
python docs/core_catalog/tools/build_method_help.py --catalog-root docs/core_catalog --generate
python docs/core_catalog/tools/build_method_help.py --catalog-root docs/core_catalog --check
```

The argument table uses the exact LMX type from the adapter DATA after checking
the C-parameter mapping, names and order. Source type resolutions preserve the
original C spelling and link the resolved type to its header and implementation.
C `...` is one ordinary `[]lmx` array argument. The [type registry](../types/README.en.md#type-registry)
records native and library implementations. An argument with no documented
meaning displays `—`. Each call-shape heading links the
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
reference such as `math\sdl_sqrt` or `math\cephes_sqrt`. The common `math\sqrt`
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
python docs/core_catalog/tools/argument_documentation.py --project-root . --output build2/argument-help/source-proposal.json
```

This also writes `source-proposal-coverage.json`. The collector requires evidence
that associates the text with the named parameter; an API name alone is not an
argument description. Review the proposal before admitting it to the supplement.

For Khronos, first prepare local checkouts at the revisions selected for the
refresh. The importer reads them without fetching repositories and records each
revision and XML content hash. The following example uses local directories
under `build2/upstream/`:

```sh
python docs/core_catalog/tools/import_khronos_arguments.py \
  --opengl-refpages build2/upstream/OpenGL-Refpages \
  --egl-registry build2/upstream/EGL-Registry \
  --opengl-registry build2/upstream/OpenGL-Registry \
  --help-index docs/core_catalog/bindings/help/index.json.gz \
  --output build2/argument-help/khronos-proposal.json
```

The importer matches the complete parameter signature. It follows extension
aliases only when the registry explicitly records them and the signatures match.
The proposals preserve source and registry evidence for these matches.

Prepare a JSON object whose keys are exact English descriptions and whose values
are their reviewed Russian translations, then assemble the supplement:

```sh
python docs/core_catalog/tools/build_argument_help.py \
  --catalog-root docs/core_catalog \
  --proposal build2/argument-help/source-proposal.json \
  --proposal build2/argument-help/khronos-proposal.json \
  --translations build2/argument-help/reviewed-ru.json \
  --report build2/argument-help/refresh-report.json
```

The default output is `bindings/argument_help_sources.json.gz`. `--proposal` and
`--translations` may each be repeated. Existing general help translations are
also available to this operation. Only entries with both languages and matching
contract/evidence data are admitted; missing translations and competing proposals
are listed in the refresh report. Rebuild both full help editions after updating
the supplement. Coverage describes the evidence actually found; remaining gaps
stay `—` in the argument tables.
