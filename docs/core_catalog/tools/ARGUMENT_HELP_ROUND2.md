# Remaining argument meanings: second source review

This pass fills the 19,581 empty argument-description slots present after the
pull to `d082055dda4b1192f9a3f98faf1afe9550e72613`. It preserves the previous
68,091 descriptions and their evidence. The retained catalogue contains
87,672 slots in 33,256 methods.

## Scope and result

| Source group | Ordinary new argument meanings | Catalogue-artifact explanations | Filled slots |
| --- | ---: | ---: | ---: |
| Data, networking and storage | 4,344 | 1 | 4,345 |
| Graphics, image processing and Khronos APIs | 4,962 | 19 | 4,981 |
| Numeric, scientific and archive libraries | 5,383 | 0 | 5,383 |
| Audio, video, cryptography, text and utilities | 4,872 | 0 | 4,872 |
| Total | 19,561 | 20 | 19,581 |

Every admitted explanation has English and Russian text. Both the full
component reference and the compact adapter reference consume the same
`bindings/argument_help_sources.json.gz` supplement. The retained raw help
index, C signatures, argument names and types, LMX adapter bodies and type
table remain inputs to this documentation pass.

The meanings describe the role of the value in the particular operation:
input versus output, units and array extents where established, the contents
of prepared objects, and parameters retained only for compatibility. Examples
include byte offsets in UTF-8 completion, individual samples versus PCM
frames, nanosecond versus millisecond waits, ignored compatibility parameters,
and the distinct DC/Nyquist treatment of PFFFT's zero-phase filter format.

## Reading the evidence

Authored explanations have a `meaning_kind` beginning with `inferred_` and
therefore retain the existing **†** marker. It identifies an editorial
interpretation supported by the recorded source, rather than an upstream
quotation. The 326 directly interpreted Khronos registry annotations retain
their separate `khronos_registry_parameter_role` provenance.

Every new slot records source path, revision, line and SHA-256. Local source
evidence is checked against the catalogue's pinned vendored tree at
`43981fc237f54a0f3aba678fe2af357a6956b472`. Khronos evidence retains the exact
registry repository and revision as well. These immutable source references
are distinct from the general reading links already present in the reference.

Anonymous `argN` parameters borrow definition names only when the complete
ordered C parameter vector matches. Proven macro substitutions cover PCRE2
character widths and decNumber instantiations; unrelated typedefs and
extension suffixes are not treated as equivalent. Recovered names help choose
the explanation but do not rename the native parameter in the catalogue.

The three `glCreateShaderProgramvEXT` slots use an explicitly reviewed native
declaration. Its nested pointer qualification differs from the registry.
The exception requires the exact retained ID, signature, ordered names/types
and source digest; it does not relax the general registry signature matcher.

## Twenty catalogue artefacts

Nineteen cglm entries have a function-name macro suffix such as `zero`,
`identity` or `normalize` stored as an argument. Their explanations identify
the suffix and show the real expanded declaration. The remaining entry
misreads the parenthesized function name in
`void (bson_error_reset)(bson_error_t **error, bson_error_t *localptr)`.

These rows use `inferred_catalog_artifact`. They explain why the retained
slot is not a real C parameter. They do not invent an argument role or change
the retained declaration, generated adapter or availability status. Therefore
the fill count is 19,581 slots, while the count of new ordinary argument
meanings is 19,561.

## Refresh tools

The four proposal producers are separate from ordinary help generation:

```bash
python3 -B docs/core_catalog/tools/argument_round2_data_network.py --output-dir OUTPUT_DATA
python3 -B docs/core_catalog/tools/argument_round2_khronos_graphics.py --output-dir OUTPUT_GRAPHICS
python3 -B docs/core_catalog/tools/argument_round2_numeric_archive.py --output-dir OUTPUT_NUMERIC
python3 -B docs/core_catalog/tools/argument_round2_media_utilities.py --output-dir OUTPUT_MEDIA
```

They read the enriched catalogue and propose only still-empty slots in their
assigned components. After this supplement is installed, those slots are
already described; a repeated collection intentionally does not overwrite
them. Reproducing the original proposal counts requires the pre-pass input
supplement from the base revision above. The graphics producer also uses the
retained registry data in its adjacent roles JSON; its macro contract checks
require the C preprocessor.

The graphics and data producers emit catalogue-artifact proposals separately
from ordinary meanings. Review both classes before admission. When using
`build_argument_help.py --merge-existing --output STAGED_FILE`, first copy the
current supplement to `STAGED_FILE`: the merge reads its previous contents
from that output path. Require no overlap with the frozen set of already
documented slots, `merge.updated == 0`, and exact preservation of all previous
supplement entries and source objects.

After reviewed admission, regenerate the existing references:

```bash
python3 -B docs/core_catalog/tools/build_method_help.py --generate
python3 -B tools/build_site_index.py --refresh-adapter-help
python3 -B tools/build_site_index.py
python3 -B docs/core_catalog/tools/build_method_help.py --check
python3 -B tools/build_site_index.py --check-method-help
python3 -B -m unittest discover -s docs/core_catalog/tools -p 'test_*.py'
```

The new focused tests cover complete-vector rejection, changed-source
rejection, macro expansion boundaries and reviewed semantic edge cases.
Ordinary generation remains offline and does not run the proposal producers.
