# Catalogue maintenance tools

The current generators and source checks are the `.py` programs in this
directory. They emit or inspect the current documented `.lmx` / `.lm3` forms.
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
