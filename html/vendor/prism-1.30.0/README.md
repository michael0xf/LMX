# Prism 1.30.0 for C source in the document reader

Lingvamyxa (LMX) uses this local, pinned Prism build for C examples and `.c` / `.h`
files. It contains only the upstream **core**, **clike** and **c** components.
The browser loads it through `html/c-highlight.mjs` when it encounters C source;
there is no CDN request, npm installation or runtime build step.

Upstream: <https://github.com/PrismJS/prism/tree/v1.30.0>.
The [MIT licence](LICENSE) is included. [UPSTREAM.json](UPSTREAM.json) records the
release commit, original URLs, byte lengths and SHA-256 hashes of the unmodified
minified components, their exact offsets inside `prism-c.mjs`, and the bundle hash.
The wrapper places Prism in a private browser-like object with `manual: true`
and `disableWorkerMessageHandler: true`. It exposes no global `Prism`, DOM
auto-highlighting, worker message handler or CommonJS side effect.

## Reader adapter

`html/c-highlight.mjs` calls `Prism.tokenize`, never `Prism.highlight` or an HTML
renderer. It flattens nested tokens into ordered `{start, end, kind}` ranges over
the original UTF-16 string. Adjacent ranges of one category are coalesced.
`html/reader.js` creates text nodes from the unchanged source slices, preserving
spaces, CRLF, a final newline, strings containing HTML and non-BMP characters.
Line numbers remain CSS decoration outside copied source text. Copying a selection
inside one source block uses its original DOM text, retaining CRLF and a final
newline that browser-rendered selection text can otherwise omit. Input controls
and selections outside source blocks keep their normal copy behavior. Search
continues across token boundaries.

Source rows are built in detached batches before insertion. For C text over one
million UTF-16 code units, groups of 1,000 rows use CSS `content-visibility: auto`
to defer offscreen layout. Every source line remains in the DOM; this does not
truncate the file or replace text with placeholders. Line anchors and source
search still address the original physical lines. Printing lays out all groups.
Raw-source navigation uses direct line IDs and a binary viewport lookup so an
anchor deep in a large amalgamation does not measure every preceding row.

Recognized tags are `c`, `h`, `c99`, `inc`, `inl`, case-insensitively, with an optional
leading dot. This includes `.C` / `.H` source filenames. Header templates ending
in `.h.in` or `.h.generic` also use C highlighting; arbitrary `.in` files do not.
LMX highlighting retains its
existing palette. Other explicitly labelled languages retain terminal green.

The small local grammar adjustments give built-in C type words their
own category, recognize C99 `restrict`, keep the `L` prefix inside wide string and
character literals, and colour a tag following `union` like Prism's existing
`struct` / `enum` tags. Prism's `_t` name convention remains a
visual heuristic. Arbitrary typedefs are not resolved and source validity is not
checked. The upstream grammar also recognizes some post-C99 words; colouring is
not a claim that those words belong to C99. No preprocessing or source execution
occurs. A source tree and code folding are outside this adapter's scope.

## Colours

| Category | CSS colour |
| --- | --- |
| Numbers | `#C586C0` |
| Functions, including function-like macro names | `#B5CEA8` |
| Ordinary names, operators and punctuation | `#569CD6` |
| Keywords | `#DCDCAA` |
| Types | `#4EC9B0` |
| Comments | `#CE9178` |
| Preprocessor directive words and `#` | `#6A9955` |
| Strings, character literals and include paths | `#D4D4D4` |

Nested tokens inside macros keep their categories. In print, source text is
black. All C colour rules are separate from the LMX classes.

## Verification

From the repository root:

```sh
node --test tests/viewer/prism_c.test.mjs tests/viewer/navigation_large_source.test.mjs
node tests/viewer/prism_browser.mjs
```

The browser test uses Playwright, supplied by the test environment. It starts
its own local HTTP server and exercises the actual reader, CSS and modules;
Playwright is not a dependency of the published site.
