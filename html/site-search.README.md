# Full-site text search

The **all** button in the Lingvamyxa (LMX) reader opens a results page for the
current search text. The normal search controls still search the open document.
The full-site index is loaded only on the results page, never when an ordinary
document opens. Results arrive progressively, one entry per matching file, with
an occurrence count, a matching excerpt and a link to its location. The page
shows 50 results at a time and can be cancelled.

## Search contents and locations

The corpus is the complete text surface admitted by the site's existing Jekyll
include/exclude rules, using tracked files and new, nonignored working files.
It includes the published documents, examples, native sources, LMX sources and
other text files. Allowed sibling source files are included even when no method
card links to them. Staging copies the same text files, so a search result does
not rely on an unstaged local path.

Markdown is parsed by the same vendored `markdown-it` as the reader. Visible
prose, link labels, table text and code blocks are searched; invisible link URLs
and image attributes are not substituted for document contents. The parser
implements the reader's two explicit inline conventions and its actual heading
IDs. An explicit ASCII section or method anchor takes precedence within its
section. A result for Markdown uses that real anchor and `find=` to select the
query in the rendered page; a physical Markdown source line is never presented
as a numbered viewer row. Source files retain their original text and physical
line numbers, including CRLF and lone CR separators.

Both document languages are indexed. `bindings/help/name.md` is the English
edition and `name.ru.md` is Russian. Pattern documents conventionally use
`name.md` for Russian and `name.en.md` for English. A result retains the language
of its indexed document; a language-neutral source retains the reader's chosen
language. It does not silently redirect a match to an untranslated location.

The generated manifest records every input hash and every excluded file with
its reason. Images, binary downloads (including PDF/XLSX), binary content,
generated sitemap/source-provenance metadata and the search index itself are
not full-text indexed. Binary files do not receive misleading title-only matches.
Ignored build directories and files blocked by the site's publication policy
are outside the published corpus.

Generation and check mode both require every indexed path to have a supported
reader text route. A newly published text format cannot silently produce a
search result that the reader refuses to open; it must first be added to the
shared source-link rules. Those routing rules are retained as a checked input.

## Loading and exact matching

The browser and generator share `site-search-core.mjs`. Matching uses JavaScript
`String.toLowerCase()`; only the query is trimmed. Unicode lowercase expansions
are mapped back to original text offsets for excerpts and physical line links.
CRLF is not silently rewritten in source text.

Files are assigned to 256 stable buckets by the first SHA-256 byte of their path.
Each gzip shard has a content-addressed name. A separate trigram routing table
selects possible shards using the same normalization as substring matching.
It cannot discard a real substring match. Documents stay intact, so matches do
not disappear at arbitrary shard boundaries. A very large document can make its
shard larger than the average. One- and two-character queries honestly scan all
shards; they do not return a fake empty result.

A module worker fetches and checks only candidate shards, scans one at a time,
and reports results and progress. Hash checks also accept an HTTP server's
transparent gzip decoding by verifying the uncompressed hash. Requests are
cancelled on a new mount or page exit; late messages cannot replace a newer
search. All result text is inserted with DOM text nodes, never as HTML.

## Generation and verification

The Python publication tool calls the Node.js generator; no npm installation or
network service is needed. It reuses unchanged shards by their input hashes.
Only files recorded in the previous generated manifest, with matching hashes,
can be removed as stale output. Other files in the index directory are preserved.

```sh
python3 tools/build_site_index.py --refresh-source-files
python3 tools/build_site_index.py --refresh-search-index
python3 tools/build_site_index.py --check-search-index
node --test tests/viewer/site_search.test.mjs
python3 -B -m unittest discover -s tests/viewer -p test_site_search_publication.py
```

The check mode hashes the publication inventory, source inputs, generator inputs
and compressed outputs. It does not reparse all Markdown or regenerate shards.
The normal site producer updates the index and copies its files when staging.

The related `source-files.json` file is an independent exact-revision manifest
for source navigation. Existing revisions are reverified against their Git blobs
and retained. A current Git revision is used only when no retained pin applies
and the actual bytes match that commit's Git blob. Advancing HEAD without changing
the source does not make the manifest stale or grow a list of commit aliases.
Changed working bytes receive no guessed reference to `main`.
