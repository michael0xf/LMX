"""Publication and exact Git provenance for the full-site search surface."""
import hashlib
import importlib.util
from pathlib import Path
import tempfile
import unittest
from unittest import mock

MODULE = Path(__file__).resolve().parents[2] / "tools/build_site_index.py"
SPEC = importlib.util.spec_from_file_location("site_index", MODULE)
site = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(site)


class SearchPublicationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def put(self, path, data):
        destination = self.root / path
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(data)
        return Path(path)

    def test_link_scan_keeps_distinct_queries_and_paths_with_hash_characters(self):
        base = "https://example.org/LMX/"
        page = self.put("html/index.md", (
            "[a](../docs/a.md#first) [b](../docs/a.md#next)\n"
            "[x](../docs/a%23b.md#one) [self](#local)\n"
            "[fr](read.html?doc=language&lang=ru#one)\n"
            "[c](read.html?doc=commander&lang=en#two)\n"
            "[excluded](../docs/hidden/draft.md#copy)\n"
            "[outside](https://elsewhere.example/a.md#here)\n").encode())
        documents = {self.put(name, b"# Example") for name in (
            "docs/a.md", "docs/a#b.md", "html/language.ru.md", "html/commander.en.md")}
        hidden = self.put("docs/hidden/draft.md", b"# Private")
        filters = {"include": ["*.md"], "exclude": ["docs/hidden"]}
        with mock.patch.object(site, "ROOT", self.root):
            self.assertEqual(set(site.linked_documents([page], base, filters)), documents | {page})
            filters["exclude"].clear()
            self.assertEqual(set(site.linked_documents([page], base, filters)), documents | {page, hidden})

    def test_cached_filter_matches_publication_rules(self):
        filters = {"include": ["docs", "*.md", "[p]ublic", "_part"],
                   "exclude": ["docs", "tmp", "*/draft", "html/_*"]}
        allowed = site._allowed_paths(filters)
        for name in ("docs/public/a.md", "docs/draft/file.md", "docs/test.md", "html/_part/data",
                     "html/.hidden.md", "html/_tmp", "html/draft.png", "tmp/file.md", "html/test~"):
            path = Path(name)
            self.assertEqual(allowed(path), site.jekyll_blocked_at(path, filters) is None, name)

    def test_screenshot_versions_follow_only_the_published_image_bytes(self):
        base = "https://example.org/LMX/"
        first = self.put("docs/first.png", b"original")
        self.put("html/second(1).png", b"unchanged")
        other = "https://example.com/docs/first.png"
        example = "```md\n![sample](../docs/first.png)\n```\n"
        source = (example + "[full]: <../docs/first.png?v=old#top>\n"
                  "[![Окно](../docs/first.png)](../docs/first.png)\n"
                  f"![other]({other})\n![two](second\\(1\\).png?x=1#top)\n")
        pages = [self.root / self.put(f"html/manual.{lang}.md", source.encode())
                 for lang in ("ru", "en")]
        for data in (b"original", b"original", b"regenerated"):
            (self.root / first).write_bytes(data)
            site.version_screenshot_links(self.root, base)
            version = hashlib.sha256(data).hexdigest()[:16]
            unchanged = hashlib.sha256(b"unchanged").hexdigest()[:16]
            for page in pages:
                text = page.read_text()
                self.assertEqual(text.count(f"../docs/first.png?v={version}"), 3)
                self.assertIn(f"[full]: <../docs/first.png?v={version}#top>", text)
                self.assertIn(f"second\\(1\\).png?x=1&v={unchanged}#top", text)
                self.assertIn(f"![other]({other})", text)
                self.assertIn(example, text)
                self.assertEqual(text.count("v="), 4)

    def test_full_pages_rules_include_allowed_siblings_and_explicit_binary_exclusions(self):
        paths = [self.put("docs/a.md", b"# Full prose"), self.put("docs/other.md", b"# Sibling"),
                 self.put("docs/private.txt", b"excluded"), self.put("image.png", b"PNG"),
                 self.put("html/reader.js", b"const searchableBody = 42;"),
                 self.put("html/search-index/generated.json", b"must not recursively index"),
                 self.put("html/source-files.json", b"provenance metadata")]
        filters = {"include": ["docs", "*.md"], "exclude": ["docs"]}
        inputs = site.search_publication_inputs(self.root, filters, paths)
        self.assertEqual(inputs["paths"], ["docs/a.md", "docs/other.md", "html/reader.js"])
        reasons = {row["path"]: row["reason"] for row in inputs["exclusions"]}
        self.assertEqual(reasons["image.png"], "binary_download_or_image")
        self.assertEqual(reasons["html/source-files.json"], "generated_navigation_or_source_provenance")

    def test_release_files_have_direct_links_but_no_reader_or_search_entries(self):
        page = self.put("html/verify-downloads.ru.md", b"# Verify")
        names = ("tool.zip", "tool.zip.sig", "SHA256SUMS", "key.pem", "modules.pub", "modules.lmx")
        files = [self.put("html/downloads/226/" + name, b"x" * 64) for name in names]
        for path in files:
            href = path.relative_to("html").as_posix()
            self.assertEqual(site.local_document(href, page, "https://example.org/LMX/", reader=True), path)
        filters = {"include": [], "exclude": []}
        for inputs in (site.search_publication_inputs(self.root, filters, [page, *files]),
                       site.staged_search_inputs(self.root)):
            self.assertEqual(inputs["paths"], [page.as_posix()])
            self.assertEqual({entry["path"] for entry in inputs["exclusions"]},
                             {path.as_posix() for path in files})

    def test_current_git_blob_proof_pins_lmx_but_never_guesses_changed_content(self):
        body = b"root:\n    x :int 42\n"
        names = [self.put("examples/exact.lmx", body), self.put("examples/changed.lm2", body + b"# changed\n")]
        blob = hashlib.sha1(b"blob " + str(len(body)).encode() + b"\0" + body).hexdigest()
        document, unpinned = site.source_files_document(self.root, {"entries": {}, "source_files": {}}, names,
                                                       "a" * 40, {name.as_posix(): blob for name in names})
        self.assertEqual(document["files"]["examples/exact.lmx"]["revision"], "a" * 40)
        self.assertNotIn("examples/changed.lm2", document["files"])
        self.assertEqual(unpinned, ["examples/changed.lm2"])

    def test_existing_verified_revision_is_preserved_and_unverified_ref_is_ignored(self):
        body = b"int f(void) {return 1;}\n"
        path = self.put("vendor/a.c", body)
        sha = hashlib.sha256(body).hexdigest()
        blob = hashlib.sha1(b"blob " + str(len(body)).encode() + b"\0" + body).hexdigest()
        base = {"path": str(path), "sha256": sha, "revision": "b" * 40, "provenance": "git_blob_verified"}
        index = {"source_files": {str(path): sha}, "entries": {"f": [base, {**base, "revision": "c" * 40, "provenance": "worktree_sha256"}]}}
        document, _ = site.source_files_document(self.root, index, [path], "a" * 40, {str(path): blob},
                                                 trees={"b" * 40: {str(path): blob}})
        self.assertEqual(document["files"][str(path)], {"sha256": sha, "revision": "b" * 40})
        (self.root / path).write_bytes(b"different")
        with self.assertRaisesRegex(ValueError, "changed"):
            site.source_files_document(self.root, index, [path], "a" * 40, {str(path): blob})

    def test_head_advance_keeps_identical_source_manifest_and_rejects_unproven_old_pin(self):
        body = b"root:\n    value :int 42\n"
        path = self.put("examples/demo.lm2", body)
        blob = hashlib.sha1(b"blob " + str(len(body)).encode() + b"\0" + body).hexdigest()
        empty = {"entries": {}, "source_files": {}}
        first, _ = site.source_files_document(self.root, empty, [path], "a" * 40, {str(path): blob})
        advanced, _ = site.source_files_document(self.root, empty, [path], "b" * 40, {str(path): blob},
                                                 previous=first, trees={"a" * 40: {str(path): blob}})
        self.assertEqual(advanced, first, "Committing the manifest must not require another manifest commit")
        forged = {**first, "files": {str(path): {**first["files"][str(path)], "revision": "c" * 40}}}
        checked, _ = site.source_files_document(self.root, empty, [path], "b" * 40, {str(path): blob},
                                                previous=forged, trees={"c" * 40: {str(path): "0" * 40}})
        self.assertEqual(checked["files"][str(path)]["revision"], "b" * 40)


if __name__ == "__main__":
    unittest.main()
