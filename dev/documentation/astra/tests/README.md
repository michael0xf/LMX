# Native parser-inventory regression

`docs_parser_inventory_revision.lm2` calls the maintained
`docs_parser_inventory_check` function with small, independent inventories.
It creates all case data beneath `parser-inventory-revision-cases` in the
suite's fresh working directory. It does not modify the project inventory or
imported fixtures.

The twelve checks distinguish the retirement and revision paths from the
ordinary import checks:

| Case | Expected verifier status |
|---|---:|
| Ordinary import matches its size, SHA-256 and origin | 0 |
| Ordinary import has a wrong recorded size | 1 |
| Ordinary import has a wrong SHA-256 at the correct size | 1 |
| Ordinary import differs from an existing origin | 1 |
| Retired import is absent and its revision record is a file | 0 |
| Retired import reappears | 1 |
| Retired import has no revision record | 1 |
| Retirement record is a directory instead of a file | 1 |
| Revised import matches current size/hash and differs from its old origin | 0 |
| Revised import has no revision record | 1 |
| Revised import has a wrong recorded size | 1 |
| Revised import has a wrong SHA-256 at the correct size | 1 |

Each successful inventory must also report one imported entry, including a
retired entry. File-creation errors fail the fixture before the verifier is
called, so an unavailable input cannot satisfy a negative case.

## Run

Compile the fixture in the same native machine profile as the documentation
checker, then run its small ordinary L2 owner through the existing suite.
Use an explicit tool, frontend, backend, runtime and stage from the same
build. The stage must contain the verifier sources being tested. Substitute
absolute paths for the uppercase names below.

### 1. Generate the native library and header

Run the selected frontend from `STAGE/src`. This uses the maintained tool
modules selected by `bld_self` in `selfbuild/tools/build.lm2`, with the fixture
as the first source and `pir_run` as the exported entry. The module list is
kept complete because the source files share JSON, filesystem and text
helpers with other tool functions. All these methods compile in their
native machine profile.

`FRONTEND_LAUNCH` means the selected frontend followed by the words in its
`launch.txt` (for the hosted frontend, `FRONTEND 0 entry 0 --`). Line breaks
below separate arguments for readability; invoke this as one command:

```text
FRONTEND_LAUNCH --library --machine pir_run
  --header STAGE/src/l2src/docs_parser_inventory_revision.h.lm1
  REPO/dev/documentation/astra/tests/docs_parser_inventory_revision.lm2
  STAGE/tools/lmxtool_methods.lm2
  STAGE/tools/text.lm2
  STAGE/tools/winargs.lm2
  STAGE/tools/sha256.lm2
  STAGE/tools/replay.lm2
  STAGE/tools/build.lm2
  STAGE/tools/suite.lm2
  STAGE/tools/os_native_path.lm2
  STAGE/tools/os_file_open.lm2
  STAGE/tools/os_filesystem.lm2
  STAGE/tools/os_paths.lm2
  STAGE/tools/os_windows_paths.lm2
  STAGE/tools/unicode_lower.lm2
  STAGE/tools/docs_json.lm2
  STAGE/tools/docs_grammar.lm2
  STAGE/tools/docs_matcher.lm2
  STAGE/tools/docs_text.lm2
  STAGE/tools/docs_semantics.lm2
  STAGE/tools/docs_pairs.lm2
  STAGE/tools/docs_unicode.lm2
  STAGE/tools/docs_body.lm2
  STAGE/tools/docs_render.lm2
  STAGE/tools/docs_inventory.lm2
  STAGE/tools/docs_equal.lm2
  STAGE/tools/docs_control.lm2
  STAGE/tools/docs_check_grammar.lm2
  STAGE/tools/docs_check_opening.lm2
  STAGE/tools/docs_check_fences.lm2
  STAGE/tools/docs_check_eol.lm2
  STAGE/tools/docs_check_parser.lm2
  STAGE/tools/docs_check_links.lm2
  STAGE/tools/docs_check.lm2
  STAGE/tools/migrate.lm2
  STAGE/src/l2src/convert.lm2
  STAGE/src/l2src/primitive.lm2
  STAGE/src/l2src/docs_parser_inventory_revision.lm1
```

Generate the C header with the matching backend, also from `STAGE/src`:

```text
BACKEND STAGE/src/l2src/docs_parser_inventory_revision.h.lm1 STAGE/headers/l2src/docs_parser_inventory_revision.lm1.h
```

Keep both commands' exit statuses and logs. A failure in either step stops
the regression run. The generated library and headers stay under the build
stage; they are not authored copies of the checker.

### 2. Run the owner

```text
TOOL 0 entry 0 -- suite REPO/dev/documentation/astra/tests/docs_parser_inventory_revision.tsv REPO STAGE BASE FRONTEND RUNTIME_OBJECT NEW_OUT
```

`RUNTIME_OBJECT` is the selected production `driver.o`. `STAGE` and `BASE`
have the meanings used by the existing component build. `NEW_OUT` is a fresh
directory under `build2/`; start the command in a fresh private working
directory as required by the project build policy.

The TSV selects only `docs_parser_inventory_owner.lm2`, native execution and
root 0 (`n0`). Its `predef` names the generated library, and `c.pir_run()`
enters the actual native verifier tests. The suite supplies the ordinary
owner's `convert.lm2` and `primitive.lm2` from the selected stage. The fixture
uses the same maintained L2 tool dialect as the verifier modules.

The successful case log ends with:

```text
PARSER-INVENTORY 12 cases, 0 failed
```

The fixture's LMX result is 7, which the suite checks through the normal
driver. A nonzero suite exit or any failed build/run check rejects the run.
The `record.txt`, `failures.tsv` and case log under `NEW_OUT` retain the
actual result; this source file does not assert that a run has occurred.
