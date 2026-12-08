# Prism 1.30.0 for comparison languages in the document reader

The reader uses a local, pinned Prism bundle for the **18 foreign languages**
present in the project comparisons and grammar examples. **C and C++ have
separate grammars**: C labels and `.c`/`.h` files use `Prism.languages.c`;
C++ labels and `.cpp`/`.hpp` files use `Prism.languages.cpp`. Their visual
roles share the same EGA-like palette with the other comparison languages.
LMX continues to use its own renderer, with corresponding roles using the same
EGA colours. Its lexical categories and source parsing are unchanged.

`prism-languages.mjs` contains 20 unmodified upstream components, including
the required `core` and `clike` dependencies, in dependency order. It is
**52,318 bytes** before compression. The small `html/code-languages.mjs`
registry recognizes labels and file extensions. The browser then loads
the bundle through the compatible `html/c-highlight.mjs` adapter only when
a supported code block is encountered. Plain or unsupported text does not
load the grammar bundle. There is no CDN request, npm installation or
runtime build step.

Upstream: <https://github.com/PrismJS/prism/tree/v1.30.0>.
The [MIT licence](LICENSE) is included. [LANGUAGES.json](LANGUAGES.json) records the
release commit, original URLs, byte lengths and SHA-256 hashes of the unmodified
minified components, their exact offsets inside `prism-languages.mjs`, required
dependencies, upstream aliases and the bundle hash. The earlier C/C++-only
`prism-c.mjs` and its [UPSTREAM.json](UPSTREAM.json) remain unchanged as a
compatibility artifact; the active reader uses the new bundle.
The wrapper places Prism in a private browser-like object with `manual: true`
and `disableWorkerMessageHandler: true`. It exposes no global `Prism`, DOM
auto-highlighting, worker message handler or CommonJS side effect.
The reader imports the adapter and registry with `?v=47`; the new bundle has a
distinct URL, so it cannot accidentally reuse a cached C/C++-only bundle.

## Languages and routing

Labels are case-insensitive and may have one leading dot. The same registry
handles fenced labels and the extensions of raw comparison files. It never
guesses a language from source contents.

| Grammar | Accepted labels and raw-file aliases |
| --- | --- |
| C | `c`, `c99`, `h`, `inc`, `inl` |
| C++ | `cpp`, `c++`, `cc`, `cxx`, `hh`, `hpp`, `h++`, `hxx` |
| C# | `csharp`, `c#`, `cs`, `dotnet` |
| Java | `java` |
| Python | `python`, `py`, `py3` |
| JavaScript | `javascript`, `js`, `mjs`, `cjs` |
| TypeScript | `typescript`, `ts`, `mts`, `cts` |
| Go | `go` |
| Rust | `rust`, `rs` |
| Haskell | `haskell`, `hs` |
| Scala | `scala`, `sc` |
| Erlang | `erlang`, `erl`, `hrl` |
| JSON | `json`, `webmanifest` |
| Lisp | `lisp`, `common-lisp`, `commonlisp`, `cl`, `lsp`, `elisp`, `emacs`, `emacs-lisp` |
| Perl | `perl`, `pl`, `pm` |
| Julia | `julia`, `jl` |
| Shell | `bash`, `sh`, `shell` |
| EBNF | `ebnf` |

Header templates ending in `.h.in` or `.h.generic` use C. `.C` and `.H` retain
the reader's case-insensitive C routing. Plain, untagged and unsupported blocks
remain terminal green with exact source text and copying. JSX/TSX are not in the
comparison corpus and are not silently treated as ordinary JavaScript or
TypeScript.

## Reader adapter

`html/c-highlight.mjs` calls `Prism.tokenize`, never `Prism.highlight` or an HTML
renderer. It flattens nested tokens into ordered `{start, end, kind}` ranges over
the original UTF-16 string. Adjacent ranges of one category are coalesced.
`html/reader.js` creates text nodes from the unchanged source slices, preserving
spaces, CRLF, a final newline, strings containing HTML and non-BMP characters.
Line numbers remain CSS decoration outside copied source text. Copying a selection
inside one source block uses its original DOM text, retaining CRLF and a final
newline that browser-rendered selection text can otherwise omit. Input controls
and selections outside source blocks keep their normal copy behavior. On a raw
source page, Select All followed by Copy copies the fully selected source without
the viewer's navigation. This also applies to terminal-green fallback text.
Search continues across token boundaries.

Source rows are built in detached batches before insertion. For Prism source over one
million UTF-16 code units, groups of 1,000 rows use CSS `content-visibility: auto`
to defer offscreen layout. Every source line remains in the DOM; this does not
truncate the file or replace text with placeholders. Line anchors and source
search still address the original physical lines. Printing lays out all groups.
Raw-source navigation uses direct line IDs and a binary viewport lookup so an
anchor deep in a large amalgamation does not measure every preceding row.

The local grammar adjustments give built-in scalar types and explicit standard
C type names (`size_t`, `ptrdiff_t`, the standard integer typedefs and the other
standard-library names listed in the adapter) their own category. They recognize
C99 `restrict`, preserve encoding prefixes and C++ raw literals as complete
string ranges, and include `union` tags. C++ class/enum declarations, template
calls and a bounded list of qualified standard-library types such as
`std::function` retain their own categories. An arbitrary name ending in `_t`
does not establish a type. General typedef or scope resolution is not performed,
and source validity is not checked. The upstream grammar also recognizes some post-C99 words; colouring is
not a claim that those words belong to C99. No preprocessing or source execution
occurs. A source tree and code folding are outside this adapter's scope.

Other languages use the same role mapping for keywords, functions, types,
numbers, strings, comments and punctuation. Explicit primitive types receive
the type colour even when an upstream grammar calls them keywords or built-ins.
Built-in functions such as Python `len`, Go `append` and shell `printf` remain
functions; TypeScript `console` remains an ordinary object name. Small lexical
rules cover Julia/Scala declarations, Common Lisp definitions and simple
Haskell function definitions. A Haskell value's type signature alone does not
establish that the value is a function. General scope or type inference is not
performed. These are display grammars, not compilers or language validators.

Recognized symbolic constants and object-like macro names retain a separate
`constant` role. Function-like macro names retain the function role. Boolean
values and explicit null literals use the constant role too; shell `true` and
`false` remain commands, Go's `_` remains a name, and JavaScript `undefined`
remains an ordinary name. Shell environment names are not treated as constants.
Prism's classifications are lexical display hints, not proof that a binding is
immutable or that a macro expands to a value.

Unknown identifiers keep the name colour. For example, the uses of `fdb_db_t`
and `FDB_BYTE_WRITTEN` in FlashDB's `src/fdb_utils.c` stay ordinary names:
their declarations are in `inc/fdb_def.h` and `inc/fdb_low_lvl.h`, respectively.
The reader does not resolve includes, imports or external declarations, and does
not infer a C type from `_t` or a C constant from capital letters. Changing the
palette distinguishes the roles that were recognized; it does not invent
missing semantic information.

## Colours

| Category | CSS colour |
| --- | --- |
| Numbers | `#FF5555` |
| Functions, including function-like macro names | `#55FFFF` |
| Ordinary names | `#FFFF55` |
| Operators | `#FFFFFF` |
| Punctuation | `#FF55FF` |
| Recognized symbolic constants, literal values and object-like macro names | `#AAAAFF` |
| Keywords | `#55AAFF` |
| Types | `#55FF55` |
| Comments | `#AAAAAA` |
| Preprocessor directive words and `#` | `#AA55FF` |
| Strings, character literals and include paths | `#FFAA00` |

All eleven recognized Prism roles have distinct colours. Names, punctuation,
operators and directive words no longer collapse into green. These saturated,
EGA-like colours are shared by all 18 Prism languages. Nested
expressions inside macros and interpolated strings retain their own token
categories. C/C++ keep the existing `c-highlight` / `c-token-*` classes; other
languages use `prism-highlight` / `prism-token-*` with the same role names. In
print, source text is black. Both sets remain separate from the LMX classes.

### LMX roles

LMX uses nine distinct colours with the same associations for ordinary names,
calls, numbers, strings, comments, operators and punctuation:

| LMX role | Meaning recognized by the existing display lexer | Colour |
| --- | --- | --- |
| `name` | Ordinary name | `#FFFF55` |
| `call` | Name followed by `(` on the same line, with optional horizontal whitespace | `#55FFFF` |
| `number` | Numeric literal | `#FF5555` |
| `string` | String or character literal | `#FFAA00` |
| `comment` | Comment text | `#AAAAAA` |
| `operator` | Operator spelling | `#FFFFFF` |
| `punctuation` | Structural punctuation | `#FF55FF` |
| `head` | Name followed by a single `:` on the same line, with optional horizontal whitespace | `#55FF55` |
| `door` | Qualified foreign spelling starting with `c.` or `py.` | `#AA55FF` |

The head colour identifies the written structural head; it does not assert that
the name is a type or declaration. A door may select foreign fields or calls.
Neither category performs name lookup. Plain and unsupported source text keeps
its terminal-green fallback.

## Reproduce the bundle

Use an offline checkout of the official `v1.30.0` tag at commit
`76dde18a575831c91491895193f56081ac08b0c5`:

```sh
python3 html/vendor/prism-1.30.0/build_bundle.py --source-dir /path/to/prism-1.30.0 --check
```

The check verifies the upstream dependency registry, licence and every component
against their recorded SHA-256 hashes, then reconstructs the wrapper and exact
bundle bytes. `--generate` writes that same verified bundle. Neither mode
downloads anything or accepts unrecorded component changes.

## Verification

From the repository root:

```sh
node --test tests/viewer/prism_c.test.mjs tests/viewer/prism_languages.test.mjs tests/viewer/reader_tables.test.mjs tests/viewer/reader_routing.test.mjs lmx-dev/js-parser/tests/viewer.test.mjs tests/viewer/navigation_large_source.test.mjs
node tests/viewer/prism_browser.mjs
node tests/viewer/prism_browser.mjs --palette-only --browser chromium --output-dir build2/viewer-v47-palette
node tests/viewer/languages_browser.mjs --browser chromium --output-dir build2/viewer-languages-chromium
```

The browser test uses Playwright, supplied by the test environment. It starts
its own local HTTP server and exercises the actual reader, CSS and modules;
Playwright is not a dependency of the published site.
