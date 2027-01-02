#!/usr/bin/env python3
"""Check or refresh source links, regenerate sitemap.xml, or stage with --publish-to DIR."""
import argparse
from bisect import bisect_left, bisect_right
from collections import defaultdict
from fnmatch import fnmatchcase, translate as fnmatch_translate
from functools import lru_cache
import gzip
import hashlib
import json
import posixpath
from pathlib import Path
import re
import shlex
import shutil
import sys
import subprocess
import tempfile
from urllib.parse import parse_qs, unquote, urlencode, urljoin, urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from build_c_api_catalog import refresh as refresh_c_api_catalog
sys.path.insert(0, str(ROOT / "docs/core_catalog/tools"))
from package_notation import package_path, source_path as package_source_path
SITEMAP = "http://www.sitemaps.org/schemas/sitemap/0.9"
XHTML = "http://www.w3.org/1999/xhtml"
LMX_SUFFIXES = {".lmx", ".lm3", ".lm2", ".lm1"}
SOURCE_SUFFIXES = LMX_SUFFIXES | {
    ".c", ".h", ".cc", ".cpp", ".cxx", ".hh", ".hpp", ".hxx", ".cs",
    ".erl", ".hrl", ".go", ".hs", ".lhs", ".java", ".js", ".mjs", ".cjs",
    ".jsx", ".json", ".jl", ".lisp", ".cl", ".lsp", ".pl", ".pm", ".py",
    ".py3", ".rs", ".scala", ".sc", ".sh", ".bash", ".zsh", ".sql", ".ts", ".mts",
    ".cts", ".tsx", ".ebnf", ".bnf", ".inc", ".inl",
}
DOCUMENT_SUFFIXES = {".md", ".txt"} | SOURCE_SUFFIXES
IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".avif"}
DOWNLOAD_SUFFIXES = {".pdf", ".xlsx"}
# Release files are served directly, even signatures and extensionless checksums.
DOWNLOADS_ROOT = Path("html/downloads")
PUBLISHED_SUFFIXES = DOCUMENT_SUFFIXES | IMAGE_SUFFIXES | DOWNLOAD_SUFFIXES
# Bulk-copy readable bindings, while other source files require a public link.
BINDING_SUFFIXES = {".md", ".txt"} | LMX_SUFFIXES | IMAGE_SUFFIXES | DOWNLOAD_SUFFIXES
BOOKS = {"grammar": "grammar", "semantics": "semantics", "guide": "semantics_guide"}
READER_MODULES = tuple(Path("lmx-dev/js-parser") / name
                       for name in ("highlight.mjs", "lexer.mjs", "model.mjs"))
MARKDOWN_READER_ASSETS = (Path("html/markdown-details.mjs"),)
C_READER_ASSETS = tuple(Path("html") / name for name in (
    "c-highlight.mjs", "code-languages.mjs", "vendor/prism-1.30.0/prism-c.mjs",
    "vendor/prism-1.30.0/prism-languages.mjs", "vendor/prism-1.30.0/LANGUAGES.json", "vendor/prism-1.30.0/LICENSE",
    "vendor/prism-1.30.0/README.md", "vendor/prism-1.30.0/UPSTREAM.json"))
SEARCH_ASSETS = tuple(Path("html") / name for name in (
    "site-search.mjs", "site-search-core.mjs", "site-search-worker.mjs"))
SOURCE_LINK_ASSETS = (Path("html/source-links.mjs"), Path("html/source-files.json"))
NAVIGATION_TRAIL_ASSETS = (Path("html/navigation-trail.mjs"), Path("html/navigation-context-codec.mjs"),
                           Path("html/reading-navigation-titles.mjs"))
SOURCE_FILES_MANIFEST = Path("html/source-files.json")
SEARCH_INDEX = Path("html/search-index")
METHOD_HELP_DIR = Path("docs/core_catalog/bindings/help")
IMPLEMENTATION_INCLUDE_START = "  # BEGIN native implementation publication (generated)"
IMPLEMENTATION_INCLUDE_END = "  # END native implementation publication (generated)"
# GitHub Pages' published dependency table selects Jekyll 3.10.0. Its Reader
# filters Dir.entries at each directory; EntryFilter checks included basenames
# before excluded paths, using File.fnmatch? or a literal prefix match.
JEKYLL_POLICY_PROVENANCE = {
    "validation": "OFFICIAL_TAGGED_SOURCE_REVIEW_AND_SITE_PATTERN_FIXTURES",
    "runtime_build": "NOT_RUN",
    "version": "3.10.0",
    "pages_versions": "https://pages.github.com/versions/",
    "commit": "715f33b874445a8e5d0adf36e0ffa67f7d7627d3",
    "entry_filter": {
        "url": "https://github.com/jekyll/jekyll/blob/v3.10.0/lib/jekyll/entry_filter.rb",
        "blob_sha1": "91d7961c94b63f913c0bce0ce8eff99795956794",
    },
    "reader": {
        "url": "https://github.com/jekyll/jekyll/blob/v3.10.0/lib/jekyll/reader.rb",
        "blob_sha1": "fed76a163031085e331f93d4f7301a562b4b5198",
    },
    "scope": "REPOSITORY_STRING_PATTERNS_AND_REGULAR_FILES",
}


def markdown_target_matches(text):
    """Locate link destinations, keeping their offsets in the original Markdown."""
    lines = []
    fence = None
    for line in text.splitlines(keepends=True):
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if fence:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= len(fence):
                fence = None
        elif marker:
            fence = marker[1]
        else:
            lines.append(line)
            continue
        # Mask code without shifting the destinations that follow it.
        lines.append(" " * (len(line) - 1) + "\n")
    prose = "".join(lines)
    # Inline links/images and reference definitions use the same destination syntax.
    target = r"(?:<([^>\n]+)>|((?:\\.|[^\s)])+))"
    for pattern in (r"\]\(\s*" + target, r"(?m)^ {0,3}\[[^\]\n]+\]:\s*" + target):
        for match in re.finditer(pattern, prose):
            start, end = match.span(1 if match[1] else 2)
            href = re.sub(r"\\([\\ ()])", r"\1", text[start:end])
            yield start, end, href


def markdown_targets(text):
    """Read local link destinations without treating code blocks as documentation."""
    for _, _, href in markdown_target_matches(text):
        yield href


def method_help_document(relative, language):
    """Full method references keep English .md and Russian .ru.md siblings."""
    path = Path(relative)
    if path.parent != METHOD_HELP_DIR or path.suffix.lower() != ".md":
        return path
    stem = re.sub(r"\.(?:en|ru)$", "", path.stem)
    return path.with_name(stem + (".ru.md" if language == "ru" else ".md"))


@lru_cache(maxsize=8)
def html_document_names(directory):
    """Snapshot the reader's directory once per publication pass."""
    return frozenset(p.name for p in directory.iterdir() if p.is_file()) if directory.is_dir() else frozenset()


PROJECT_PAGES = ("language", "c-api", "commander", "agents", "microservice",
                 "tools", "calculator", "player", "keyboard", "notes", "archives", "processes",
                 "paint", "db-navigator", "ssh", "ide", "math", "chat")


def reader_document(doc, base, lang="en"):
    """Map read.html?doc= to a repository path; site docs avoid html-relative ../."""
    if doc in PROJECT_PAGES:
        return f"html/{doc}.{lang}.md"
    if doc in ("catalog", "introduction", "index"):
        return f"html/index.{lang}.md"
    if doc in BOOKS:
        return f"docs/spec/LMX_{BOOKS[doc]}.{lang}.md"
    html_aliases = html_document_names(ROOT / "html")
    if doc.startswith(("../", "./", "operators/")) or doc in html_aliases:
        # Legacy html-relative values such as ../docs/... or operators/....md.
        doc = urlsplit(urljoin(base + "html/", doc)).path[len(urlsplit(base).path):]
    return method_help_document(doc, lang).as_posix()


def local_document(href, source, base, reader=False, *, resolve=Path.resolve):
    """Resolve a local document link; reader links to the six books use html/."""
    if href.startswith("#"):
        return None
    site = urlsplit(base)
    url = urlsplit(urljoin(urljoin(base, source.as_posix()), href))
    language = "ru" if source.name.endswith(".ru.md") else "en"
    if (url.scheme, url.netloc) != (site.scheme, site.netloc):
        return None
    if url.path == urljoin(site.path, "html/read.html"):
        query = parse_qs(url.query)
        doc = query.get("doc", [""])[0]
        if not doc:
            return None
        language = query.get("lang", [language])[0]
        relative = reader_document(doc, base, language)
        url = urlsplit(urljoin(base, relative))
    elif reader:
        for book in BOOKS.values():
            for lang in ("en", "ru"):
                if url.path == urljoin(site.path, f"docs/spec/LMX_{book}.{lang}.md"):
                    url = urlsplit(urljoin(base, f"html/LMX_{book}.{lang}.md"))
    if (url.scheme, url.netloc) != (site.scheme, site.netloc) or not url.path.startswith(site.path):
        return None
    relative = Path(unquote(url.path[len(site.path):]))
    resolved = resolve(ROOT / relative)
    if (not resolved.is_relative_to(ROOT) or
            (not resolved.is_relative_to(ROOT / DOWNLOADS_ROOT)
             and relative.suffix.lower() not in PUBLISHED_SUFFIXES
             and not str(relative).lower().endswith((".h.in", ".h.generic", ".lm2.in")))):
        return None
    relative = resolved.relative_to(ROOT)
    return method_help_document(relative, language) if reader else relative


def jekyll_filters(text=None):
    """Read this site's plain YAML block lists without adding a YAML dependency."""
    result = {"include": [], "exclude": []}
    current = None
    if text is None:
        text = (ROOT / "_config.yml").read_text(encoding="utf-8")
    for line in text.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if not line[0].isspace():
            key, _, value = line.partition(":")
            current = key if key in result else None
            if current and value.strip():
                raise ValueError(f"_config.yml: {current} must be a block list of string patterns")
        elif current:
            item = line.strip()
            values = shlex.split(item[2:], comments=True) if item.startswith("- ") else []
            if len(values) != 1:
                raise ValueError(f"_config.yml: unsupported {current} item: {line}")
            result[current].append(values[0])
    return result


def jekyll_blocked_at(relative, filters):
    """Jekyll 3 EntryFilter checks included basenames before excluded full paths."""
    def matches(patterns, name):
        return any(name.startswith(pattern) or
                   (not name.startswith(".") or pattern.startswith(".")) and fnmatchcase(name, pattern)
                   for pattern in patterns)

    for index, entry in enumerate(relative.parts):
        current = Path(*relative.parts[:index + 1])
        if matches(filters["include"], entry):
            continue
        if entry.startswith((".", "_", "#", "~")) or entry.endswith("~") or matches(filters["exclude"], current.as_posix()):
            return current
    return None


def check_jekyll_links(base, sources=None):
    """Reject direct reader links that Pages would omit despite a successful copy."""
    filters = jekyll_filters()
    errors = {}
    checked = set()
    sources = sources if sources is not None else (ROOT / "html").rglob("*.md")
    for source in sources:
        for href in markdown_targets(source.read_text(encoding="utf-8")):
            relative = local_document(href, source.relative_to(ROOT), base, reader=True)
            if not relative:
                continue
            if relative in checked:
                continue
            checked.add(relative)
            if not (ROOT / relative).is_file():
                errors[relative] = "source file does not exist"
            elif blocked := jekyll_blocked_at(relative, filters):
                errors[relative] = f"_config.yml excludes {blocked}"
    if errors:
        details = "\n".join(f"  {name}: {reason}" for name, reason in sorted(errors.items()))
        raise ValueError(
            "GitHub Pages (Jekyll _config.yml) cannot publish files linked by html/:\n"
            + details
        )
    return len(checked)


def check_reader_modules():
    """Check the reader's canonical JS dependencies outside html/."""
    filters = jekyll_filters()
    errors = {}
    for relative in (*READER_MODULES, *MARKDOWN_READER_ASSETS, *C_READER_ASSETS, *SEARCH_ASSETS, *SOURCE_LINK_ASSETS, *NAVIGATION_TRAIL_ASSETS):
        if not (ROOT / relative).is_file():
            errors[relative] = "module does not exist"
        elif blocked := jekyll_blocked_at(relative, filters):
            errors[relative] = f"_config.yml excludes {blocked}"
    if errors:
        details = "\n".join(f"  {name}: {reason}" for name, reason in sorted(errors.items()))
        raise ValueError("GitHub Pages cannot publish the reader modules:\n" + details)
    return len(READER_MODULES) + len(MARKDOWN_READER_ASSETS) + len(C_READER_ASSETS) + len(SEARCH_ASSETS) + len(SOURCE_LINK_ASSETS) + len(NAVIGATION_TRAIL_ASSETS)


def _pattern_matcher(patterns):
    """Answer what the pattern loop answers, with the patterns split once and compiled once.

    A pattern without * ? or [ matches only a name it is a prefix of (the name equal to it included), and
    the prefix test asks every pattern first, so such a pattern needs no fnmatch. The patterns with a
    wildcard keep the leading-dot rule: a name that starts with a dot is matched only by a pattern that
    starts with one. Each compiled expression is the one fnmatchcase builds (fnmatch.translate).
    """
    prefixes = tuple(patterns)
    wild = [pattern for pattern in patterns if any(char in pattern for char in "*?[")]
    every = tuple(re.compile(fnmatch_translate(pattern)).match for pattern in wild)
    dotted = tuple(re.compile(fnmatch_translate(pattern)).match for pattern in wild if pattern.startswith("."))

    def matches(name):
        if name.startswith(prefixes):
            return True
        return any(match(name) for match in (dotted if name.startswith(".") else every))
    return matches


def _allowed_paths(filters):
    """Reuse one immutable allowlist and its directory decisions for this traversal."""
    include_matches = _pattern_matcher(filters["include"])
    exclude_matches = _pattern_matcher(filters["exclude"])

    @lru_cache(maxsize=None)
    def included(name):
        return include_matches(name)

    @lru_cache(maxsize=None)
    def allowed(name):
        if name == Path("."):
            return True
        if not allowed(name.parent):
            return False
        entry = name.name
        if included(entry):
            return True
        return not (entry.startswith((".", "_", "#", "~")) or entry.endswith("~")
                    or exclude_matches(name.as_posix()))

    return allowed


def published_git_files(root=None, filters=None, candidates=None):
    """Actual Pages eligibility, without ignored local build trees.

    Basename overrides can expose more files than the hand-picked staging set.
    Search and staging use this same superset rather than silently omitting it.
    """
    root = Path(root or ROOT)
    filters = filters if filters is not None else jekyll_filters()
    if candidates is None:
        listing = subprocess.check_output(
            ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"], cwd=root)
        candidates = [Path(value.decode("utf-8")) for value in listing.split(b"\0") if value]

    allowed = _allowed_paths(filters)
    return sorted({Path(name) for name in candidates
                   if not Path(name).is_absolute() and ".." not in Path(name).parts
                   and allowed(Path(name)) and (root / name).is_file() and not (root / name).is_symlink()})


def search_publication_inputs(root=None, filters=None, candidates=None):
    """All published text, with a complete explicit exclusion inventory."""
    root = Path(root or ROOT)
    paths, exclusions = [], []
    binary = IMAGE_SUFFIXES | DOWNLOAD_SUFFIXES | {
        ".gz", ".zip", ".7z", ".bz2", ".xz", ".woff", ".woff2", ".ttf", ".ico",
        ".mp3", ".mp4", ".wav", ".ogg", ".webm", ".exe", ".dll", ".so", ".a", ".o", ".wasm", ".bin",
    }
    for name in published_git_files(root, filters, candidates):
        if name.is_relative_to(SEARCH_INDEX):
            continue  # An index must never index its own changing generated bytes.
        reason = None
        if name == SOURCE_FILES_MANIFEST or name == Path("sitemap.xml"):
            reason = "generated_navigation_or_source_provenance"
        elif name.is_relative_to(DOWNLOADS_ROOT) or name.suffix.lower() in binary:
            reason = "binary_download_or_image"
        else:
            with (root / name).open("rb") as stream:
                if b"\0" in stream.read(8192):
                    reason = "binary_content"
        if reason:
            exclusions.append({"path": name.as_posix(), "bytes": (root / name).stat().st_size, "reason": reason})
        else:
            paths.append(name.as_posix())
    return {"paths": paths, "exclusions": exclusions,
            "controls": ["_config.yml", "tools/build_site_index.py", "html/source-links.mjs",
                         "docs/core_catalog/bindings/help/implementations.json.gz"]}


def source_files_document(root=None, implementation=None, published=None, head=None, tree=None, previous=None, trees=None):
    """Pin available source bytes to proven commits; never guess a main ref."""
    root = Path(root or ROOT)
    if implementation is None:
        implementation = json.loads(gzip.decompress((root / "docs/core_catalog/bindings/help/implementations.json.gz").read_bytes()))
    head = head or subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
    if not re.fullmatch(r"[0-9a-f]{40}", head):
        raise ValueError("Source file manifest requires an exact SHA-1 Git commit")
    trees = dict(trees or {})
    if tree is not None:
        trees[head] = tree

    def revision_tree(revision):
        if revision in trees:
            return trees[revision]
        result = {}
        try:
            listing = subprocess.check_output(["git", "ls-tree", "-r", "-z", revision], cwd=root, stderr=subprocess.DEVNULL)
        except subprocess.CalledProcessError:
            trees[revision] = result
            return result
        for entry in listing.split(b"\0"):
            if not entry:
                continue
            metadata, path = entry.split(b"\t", 1)
            mode, kind, oid = metadata.split()
            if kind == b"blob" and mode != b"120000":
                result[path.decode("utf-8")] = oid.decode("ascii")
        trees[revision] = result
        return result

    if previous is None:
        previous_path = root / SOURCE_FILES_MANIFEST
        previous = json.loads(previous_path.read_bytes()) if previous_path.is_file() else {}
    retained = previous.get("files", {}) if previous.get("format") == "lmx.source-files.v1" and previous.get("repository") == "michael0xf/LMX" else {}
    known = defaultdict(list)
    for locations in implementation["entries"].values():
        for location in locations:
            for proof in [location, *location.get("evidence", [])]:
                if (proof.get("provenance") == "git_blob_verified"
                        and re.fullmatch(r"[0-9a-f]{40}", proof.get("revision") or "")):
                    known[proof["path"]].append((proof.get("sha256"), proof["revision"]))
    names = set(implementation["source_files"])
    published = published if published is not None else published_git_files(root)
    for name in published:
        if (Path(name).suffix.lower() in LMX_SUFFIXES | {".c", ".h", ".cc", ".cpp", ".cxx", ".hh", ".hpp", ".hxx", ".inc", ".inl"}
                or str(name).lower().endswith((".h.in", ".h.generic", ".lm2.in"))):
            names.add(Path(name).as_posix())
    files, unpinned = {}, []
    for name in sorted(names):
        relative = Path(name)
        if relative.is_absolute() or ".." in relative.parts or (root / relative).is_symlink():
            raise ValueError("Invalid source provenance path: " + name)
        content = (root / relative).read_bytes()
        sha256 = hashlib.sha256(content).hexdigest()
        if name in implementation["source_files"] and implementation["source_files"][name] != sha256:
            raise ValueError("Native source manifest changed: " + name)
        blob = hashlib.sha1(b"blob " + str(len(content)).encode("ascii") + b"\0" + content).hexdigest()
        old = retained.get(name, {})
        candidates = ([old.get("revision"), *old.get("revisions", [])] if old.get("sha256") == sha256 else [])
        candidates += [revision for expected, revision in known.get(name, []) if expected == sha256]
        revisions = []
        for revision in dict.fromkeys(candidates):
            if (isinstance(revision, str) and re.fullmatch(r"[0-9a-f]{40}", revision)
                    and revision_tree(revision).get(name) == blob):
                revisions.append(revision)
        # A source commit is not a delivery commit. Adding each newer HEAD
        # would make a committed manifest immediately stale after its own commit.
        if not revisions and revision_tree(head).get(name) == blob:
            revisions.append(head)
        if not revisions:
            unpinned.append(name)
            continue
        files[name] = {"sha256": sha256, "revision": revisions[0]}
        if len(revisions) > 1:
            files[name]["revisions"] = revisions[1:]
    return {"format": "lmx.source-files.v1", "repository": "michael0xf/LMX", "files": files}, unpinned


def refresh_source_files(check=False):
    document, unpinned = source_files_document()
    path = ROOT / SOURCE_FILES_MANIFEST
    content = (json.dumps(document, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")
    old = path.read_bytes() if path.is_file() else None
    if check and old != content:
        raise ValueError("Source file provenance is stale; run --refresh-source-files")
    if not check and old != content:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
    return {"result": "PASS", "files": len(document["files"]), "unpinned": unpinned,
            "sha256": hashlib.sha256(content).hexdigest(), "bytes": len(content), "changed": old != content}


def run_site_search(check=False, report=None, inputs=None):
    inputs = inputs if inputs is not None else search_publication_inputs()
    with tempfile.TemporaryDirectory(prefix="lmx-site-search-") as temporary:
        path = Path(temporary) / "inputs.json"
        path.write_text(json.dumps(inputs, ensure_ascii=False), encoding="utf-8", newline="\n")
        command = ["node", str(ROOT / "tools/build_site_search.mjs"), "--root", str(ROOT),
                   "--output", str(ROOT / SEARCH_INDEX), "--inputs", str(path)]
        if check:
            command.append("--check")
        if report:
            command += ["--report", str(report)]
        result = subprocess.run(command, cwd=ROOT, text=True, capture_output=True)
        if result.returncode:
            raise ValueError(result.stderr.strip() or result.stdout.strip())
        return json.loads(result.stdout)


def implementation_publication():
    """Read the generated body index and preserve its libraries' notices."""
    catalogue = ROOT / "docs/core_catalog"
    sys.path.insert(0, str(catalogue / "tools"))
    from implementation_help import load_index, published_locations, repository_path

    document = load_index(catalogue, required=True)
    sources = {Path(location["path"]) for location in published_locations(document)}
    used_components = {document["methods"][eid]["component"]
                       for eid, locations in document["entries"].items() if locations}
    compact = ROOT / "third_party/lmx_c99_compact"
    components = json.loads((compact / "SOURCES.json").read_bytes())["components"]
    licenses = set()
    for component in components:
        if component["id"] not in used_components:
            continue
        for name in [*component.get("licenses_notices", []), *component.get("embedded_notices", [])]:
            repository_path(name)
            path = compact / name
            candidates = sorted(path.rglob("*")) if path.is_dir() else [path]
            for candidate in candidates:
                if candidate.is_dir():
                    continue
                if not candidate.is_file() or not candidate.resolve().is_relative_to(ROOT):
                    raise ValueError("Missing implementation license or notice: " + str(candidate))
                licenses.add(candidate.relative_to(ROOT))
    lines = {}
    for location in published_locations(document):
        name = Path(location["path"])
        if name not in lines:
            lines[name] = len((ROOT / name).read_bytes().splitlines())
        if not 1 <= location["line"] <= location.get("end_line", location["line"]) <= lines[name]:
            raise ValueError("Implementation viewer line outside source: " + str(name))
    return document, sources, licenses


def implementation_include_text(original, paths):
    """Jekyll 3 filters every basename; override only required ancestors/files."""
    pattern = (r"(?m)^" + re.escape(IMPLEMENTATION_INCLUDE_START) + r"\n.*?^"
               + re.escape(IMPLEMENTATION_INCLUDE_END) + r"\n?")
    base = re.sub(pattern, "", original, flags=re.S)
    filters = jekyll_filters(base)
    additions = set()
    for path in sorted(paths):
        while blocked := jekyll_blocked_at(path, filters):
            name = blocked.name
            escaped = "".join({"[": "[[]", "]": "[]]", "*": "[*]", "?": "[?]"}.get(c, c)
                              for c in name)
            # A bracketed first character prevents the filter's prefix shortcut
            # from including every basename that merely begins with this name.
            exact = ("[" + name[0] + "]" + escaped[1:]
                     if name[0] not in "[]*?" else escaped)
            additions.add(exact)
            filters["include"].append(exact)
    block = [IMPLEMENTATION_INCLUDE_START,
             "  # Source bodies and their license notices; regenerated from the implementation index."]
    block += ["  - '" + value.replace("'", "''") + "'" for value in sorted(additions)]
    block.append(IMPLEMENTATION_INCLUDE_END)
    if "\nexclude:" not in base:
        raise ValueError("_config.yml has no exclude block for implementation publication")
    return base.replace("\nexclude:", "\n" + "\n".join(block) + "\nexclude:", 1)


def check_implementation_publication(document, sources, licenses):
    """Check exact targets and measure extra files reachable through Jekyll."""
    filters = jekyll_filters()
    for name in sorted(sources | licenses):
        if blocked := jekyll_blocked_at(name, filters):
            raise ValueError("Native implementation publication excludes " + str(blocked)
                             + "; run --refresh-implementation-publication")
    reachable = set()
    # The existing basename rules can also admit sibling sources. Report that
    # actual Pages surface rather than claiming its set equals the manifest.
    pending = [ROOT / "third_party"]
    while pending:
        parent = pending.pop()
        if not parent.is_dir():
            continue
        for path in parent.iterdir():
            relative = path.relative_to(ROOT)
            if path.is_symlink() or jekyll_blocked_at(relative, filters) is not None:
                continue
            if path.is_dir():
                pending.append(path)
            elif path.is_file():
                reachable.add(relative)
    def size(paths):
        return sum((ROOT / name).stat().st_size for name in paths)
    intended = sources | licenses
    return {"status": "PASS", "coverage": document["coverage"]["counts"],
            "jekyll_policy": JEKYLL_POLICY_PROVENANCE,
            "manifest_sources": len(sources), "manifest_source_bytes": size(sources),
            "license_notices": len(licenses), "license_notice_bytes": size(licenses),
            "staged_manifest_files": len(intended),
            "github_pages_reachable_third_party_files": len(reachable),
            "github_pages_reachable_third_party_bytes": size(reachable),
            "github_pages_additional_files": len(reachable - intended),
            "github_pages_additional_bytes": size(reachable - intended),
            "line_anchors": "PHYSICAL_SOURCE_LINES_NO_HEADER_OFFSET",
            "sources_sha256": {str(name): hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
                               for name in sorted(intended)}}


def publish_implementation_files(target, sources, licenses):
    """Stage actual source bytes and notices at their repository-relative URLs."""
    for name in sorted(sources | licenses):
        dest = Path(target) / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / name, dest)
    return len(sources | licenses)


def method_help_sources():
    """Use the canonical method index to enumerate full references and anchors."""
    index = json.loads(gzip.decompress((ROOT / METHOD_HELP_DIR / "index.json.gz").read_bytes()))
    sources = defaultdict(set)
    for record in index["entries"].values():
        source = Path("docs/core_catalog") / record["help_file"]
        if source.parent != METHOD_HELP_DIR or source.suffix != ".md":
            raise ValueError(f"Invalid method reference path: {source}")
        sources[method_help_document(source, "en")].update(
            [record["help_anchor"], *record.get("legacy_help_anchors", [])])
    return sources


def check_method_help_pages():
    """Every method has the same reachable anchor in both published editions."""
    filters = jekyll_filters()
    errors = []
    sources = method_help_sources()
    for source, expected in sorted(sources.items()):
        for language in ("en", "ru"):
            edition = method_help_document(source, language)
            path = ROOT / edition
            if not path.is_file():
                errors.append(f"{edition}: source file does not exist")
                continue
            if blocked := jekyll_blocked_at(edition, filters):
                errors.append(f"{edition}: _config.yml excludes {blocked}")
            anchors = re.findall(r'<a id="(method-[^"]+)">', path.read_text(encoding="utf-8"))
            if len(anchors) != len(set(anchors)):
                errors.append(f"{edition}: repeated method anchors")
            actual = set(anchors)
            if actual != expected:
                errors.append(f"{edition}: {len(expected - actual)} missing and {len(actual - expected)} unexpected method anchors")
    if errors:
        raise ValueError("Full method references are incomplete or excluded from Pages:\n  " + "\n  ".join(errors[:20]))
    return len(sources) * 2


def check_examples_index(base):
    """Keep both example indexes complete, including their documentation copies."""
    directory = ROOT / "docs/spec/examples"
    lmx_suffixes = {".lmx", ".lm3", ".lm2", ".lm1"}
    expected = {path.relative_to(ROOT) for path in directory.rglob("*")
                if path.is_file() and path.suffix.lower() in lmx_suffixes}
    if not expected:
        raise ValueError("The source-example corpus is missing: docs/spec/examples/")
    # This runnable Python example accompanies the two LMX listings in its README.
    expected.update(Path("docs/spec/examples/external_gpl_operators") / name
                    for name in ("README.md", "run.py"))
    if missing := {path for path in expected if not (ROOT / path).is_file()}:
        raise ValueError(f"Source-example files are missing: {', '.join(map(str, sorted(missing)))}")
    # Non-LMX companions (especially .py) are not Pages-routed the same way as .lm3;
    # require relative index links so mirror host rewriting cannot hide them.
    require_relative = {path for path in expected if path.suffix.lower() not in lmx_suffixes}
    # Absolute blob links: source may use GitHub; sync rewrites html/ to GitLab.
    blob_prefixes = (
        ("https://github.com/michael0xf/LMX/blob/main/", "/michael0xf/LMX/blob/main/"),
        ("https://gitlab.com/michael0xf/lmx/-/blob/main/", "/michael0xf/lmx/-/blob/main/"),
    )
    pages = [ROOT / f"html/examples.{lang}.md" for lang in ("en", "ru")]
    for page in pages:
        page_rel = page.relative_to(ROOT)
        targets = list(markdown_targets(page.read_text(encoding="utf-8")))
        linked = {local_document(href, page_rel, base, reader=True) for href in targets}
        linked.discard(None)
        relative_hits = set()
        for href in targets:
            for prefix, strip in blob_prefixes:
                if href.startswith(prefix):
                    linked.add(Path(unquote(urlsplit(href).path.removeprefix(strip))))
                    break
            else:
                # Count relative corpus companions independently of reader routing.
                url = urlsplit(href)
                if href.startswith("#") or url.scheme or url.netloc:
                    continue
                candidate = (ROOT / page_rel.parent / unquote(url.path)).resolve()
                if candidate.is_file() and candidate.is_relative_to(ROOT):
                    rel = candidate.relative_to(ROOT)
                    if rel in expected:
                        linked.add(rel)
                        relative_hits.add(rel)
        if missing := expected - linked:
            details = "\n".join(f"  {name}" for name in sorted(missing))
            raise ValueError(f"{page.relative_to(ROOT)} omits source examples:\n{details}")
        if missing_rel := require_relative - relative_hits:
            details = "\n".join(f"  {name}" for name in sorted(missing_rel))
            raise ValueError(
                f"{page.relative_to(ROOT)} must list non-LMX companions with relative links "
                f"(not host blob URLs alone):\n{details}"
            )
    return check_jekyll_links(base, pages)


def canonical_method_id(index, entry_id):
    """Follow explicit source-identity migrations without inventing an alias."""
    migrations, seen = index.get("legacy_ids", {}), set()
    while entry_id in migrations:
        if entry_id in seen:
            raise ValueError("Cyclic native method identity migration: " + entry_id)
        seen.add(entry_id)
        entry_id = migrations[entry_id]
        if not isinstance(entry_id, str):
            raise ValueError("Native method identity migration needs an ID string")
    return entry_id


def adapter_index_routes(index):
    """Map current and retained source paths to one recorded API identity."""
    routes = {}
    records = {**index.get("unavailable", {}), **index["entries"]}
    for old_id in index.get("legacy_ids", {}):
        if old_id in records or canonical_method_id(index, old_id) not in records:
            raise ValueError("Native method identity migration does not name one current record: " + old_id)
    for eid, row in records.items():
        source_names = {row.get("adapter_file"), row.get("old_adapter_file")}
        # Older compact pages link to the implementation filename. Resolve
        # them by the same public route when the typed package spans libraries.
        if row.get("typed"):
            prior = {r"net\curl": "curl", r"audio\dsp\liquid_dsp": "polynomial",
                     r"crypto\mbedtls": "session"}.get(row["library_path"])
            if prior:
                source_names.add("bindings/typed/" + prior + ".lm2")
        paths = {row.get(key) for key in ("public_path", "alias_path", "prefixed_path", "body_path", "prepared_binding_path")}
        paths.update(row.get("old_routes", ()))
        paths.update(package_path(name) for name in tuple(paths) if name)
        for source_name in source_names - {None, ""}:
            source = Path("docs/core_catalog") / source_name
            for name in paths - {None, ""}:
                key = (source, name)
                if key in routes and routes[key] != eid:
                    raise ValueError(f"Ambiguous retained adapter path: {source}: {name}")
                routes[key] = eid
    return records, routes


def prose_without_fences(text):
    """Keep offsets intact while excluding fenced examples from link edits."""
    prose, fence = [], None
    for line in text.splitlines(keepends=True):
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        hidden = fence is not None or marker is not None
        if fence and marker and marker[1][0] == fence[0] and len(marker[1]) >= len(fence):
            fence = None
        elif not fence and marker:
            fence = marker[1]
        prose.append(re.sub(r"[^\r\n]", " ", line) if hidden else line)
    return "".join(prose)


def markdown_link_label(label):
    """Match adapter routes against labels that reading pages escape with md_text."""
    # build_reading_pages.md_text escapes \ ` * _ [ ] < > !
    return re.sub(r"\\([\\`*_\[\]<>!])", r"\1", label.strip("` "))


def package_reference_labels(text, paths):
    """Update exact catalogue labels outside code, preserving local examples."""
    names = {package_source_path(path): package_path(path) for path in paths}
    replacements = []
    for match in re.finditer(r"`([^`\n]+)`", prose_without_fences(text)):
        wanted = names.get(match[1])
        if wanted is not None and wanted != match[1]:
            replacements.append((match.start(1), match.end(1), wanted))
    for start, end, wanted in reversed(replacements):
        text = text[:start] + wanted + text[end:]
    return text


def reader_bindings(catalogue, index):
    """Resolve handwritten LM2 bodies while retaining the native admission ledger."""
    sys.path.insert(0, str(catalogue / "tools"))
    from typed_adapters import load_adapters, site_index
    return site_index(index, load_adapters(catalogue))


def adapter_source_links(base, refresh=False):
    """Open the first real declaration, or the source card of an unavailable API."""
    catalogue = ROOT / "docs/core_catalog"
    index = json.loads(gzip.decompress((catalogue / "bindings/index.json.gz").read_bytes()))
    index = reader_bindings(catalogue, index)
    from lmx_declarations import single_from_old
    from render_type_table import expected_catalogue_sections, validated_catalogue_span
    type_catalogues = expected_catalogue_sections(ROOT)
    for page in type_catalogues:
        if not (ROOT / page).is_file():
            raise ValueError("Missing generated type catalogue: " + str(page))
    records, routes = adapter_index_routes(index)
    migrated_ids = {canonical_method_id(index, eid) for eid in index.get("legacy_ids", {})}
    named, libraries, source_only_libraries, sources, help_sources = {}, defaultdict(dict), {}, {}, {}
    native_symbols = defaultdict(list)
    paired_adapter_lines = defaultdict(set)
    known_sources = {key[0] for key in routes}
    for eid, row in records.items():
        component = re.sub(r"[^A-Za-z0-9_]", "_", row["component"])
        if eid not in index["entries"]:
            help_file = row.get("help_file", "bindings/help/" + component + ".md")
            help_anchor = row.get("help_anchor", "method-" + eid)
            target = Path("docs/core_catalog") / help_file
            if target not in help_sources:
                if not (ROOT / target).is_file():
                    raise ValueError(f"Missing source-only method card: {target}")
                help_sources[target] = set(re.findall(r'<a id="([^"]+)">', (ROOT / target).read_text(encoding="utf-8")))
            if help_anchor not in help_sources[target]:
                raise ValueError(f"Missing source-only method anchor: {target}#{help_anchor}")
            for source_name in {row.get("adapter_file"), row.get("old_adapter_file")} - {None, ""}:
                source_only_libraries[Path("docs/core_catalog") / source_name, component] = (target, None)
            continue
        source = Path("docs/core_catalog") / row["adapter_file"]
        known_sources.add(source)
        native_symbols[source, row["symbol"]].append(eid)
        if source not in sources:
            sources[source] = (ROOT / source).read_text(encoding="utf-8").splitlines()
        for field, line_field in (("data_path", "data_line"), ("library_path", "library_line")):
            if row.get(field) and row.get(line_field):
                key, number = (source, row[field]), row[line_field]
                if key in named and named[key] != number:
                    raise ValueError(f"Ambiguous adapter path: {row[field]}")
                named[key] = number
                named[source, package_path(row[field])] = number
        number = row["body_line"]
        if sources[source][number - 1].strip() != row["body_path"].rsplit("\\", 1)[-1] + ":":
            raise ValueError(f"Regenerate the adapter index: {source}#L{number}")
        paired_adapter_lines[source].add(number)
        if row.get("data_line"):
            paired_adapter_lines[source].add(row["data_line"])
            if row.get("data"):
                first = row["data"][0]
                declaration_line = row["data_line"] + 1
                parameters = []
                for field in row["data"]:
                    if field["type"] != first["type"]:
                        break
                    parameters.append(field["name"])
                expected = single_from_old(first["type"], " ".join(parameters))
                if sources[source][declaration_line - 1].strip() != expected:
                    raise ValueError(f"Regenerate the first adapter parameter: {source}#L{declaration_line}")
                paired_adapter_lines[source].add(declaration_line)
        libraries[source, component][row["package"]] = row["library_line"]

    link = re.compile(r"\[([^\]\n]+)\]\(([^\s)]+)#((?:L|line-)[0-9]+|method-capi_[A-Za-z0-9_]+)\)")
    component_link = re.compile(r"(?:catalog|adapter_plans|source/plans)/([A-Za-z0-9_]+)\.lmx|([A-Za-z0-9_]+)\.help\.(?:lmx|lm2)")
    result = {"method_links": 0, "source_only_links": 0, "library_links": 0, "paired_adapter_links": 0,
              "type_catalogue_sections": 0, "type_catalogue_source_links": 0,
              "updated_links": 0, "changed_pages": 0}
    errors, outputs = [], {}
    pages = sorted(path for directory in ("html", "docs") for path in (ROOT / directory).rglob("*")
                   if path.is_file() and path.suffix in (".md", ".html"))
    for path in pages:
        text = path.read_bytes().decode("utf-8")
        relative_page, replacements = path.relative_to(ROOT), []
        type_span = None
        if relative_page in type_catalogues:
            # The renderer validates native declarations and matching LMX
            # bodies. Compare its entire block before accepting reader labels
            # such as "LMX adapter: seq.lm2", which are not method paths.
            type_span = validated_catalogue_span(text, type_catalogues[relative_page], relative_page)
            result["type_catalogue_sections"] += 1
        language = "ru" if path.name.endswith(".ru.md") else "en"
        group = re.search(r"(?m)^(?:Группа|Group): `([^`]+)`", text)
        for match in link.finditer(prose_without_fences(text)):
            if type_span and type_span[0] <= match.start() and match.end() <= type_span[1]:
                result["type_catalogue_source_links"] += 1
                continue
            label, href, old_anchor = match.groups()
            source = local_document(href, relative_page, base, reader=True)
            label = markdown_link_label(label)
            paired = re.fullmatch(r"(?:LMX adapter|Адаптер LMX): ([^/:]+\.lm2):([0-9]+)", label)
            if paired:
                number = int(paired[2])
                if (source is None or source.name != paired[1]
                        or old_anchor not in ("L" + str(number), "line-" + str(number))
                        or number not in paired_adapter_lines.get(source, ())):
                    errors.append(f"{relative_page}: stale header/adapter pair [{label}]({href}#{old_anchor}); regenerate method help")
                else:
                    result["paired_adapter_links"] += 1
                continue
            if old_anchor.startswith("method-"):
                candidate = canonical_method_id(index, old_anchor[len("method-"):])
                row = records.get(candidate)
                if row is None:
                    continue
                route_names = {row.get(key) for key in ("public_path", "alias_path", "prefixed_path", "body_path", "prepared_binding_path")}
                route_names.update(row.get("old_routes", ()))
                route_names.update(package_path(name) for name in tuple(route_names) if name)
                if label not in route_names or source is None or method_help_document(source, "en") != Path("docs/core_catalog") / row["help_file"]:
                    # A full-reference link keeps its documentation target.
                    continue
                eid, prefix = candidate, "L"
            else:
                if source not in known_sources:
                    continue
                eid = routes.get((source, label))
                prefix = "line-" if old_anchor.startswith("line-") else "L"
                if eid is None and (source, label) in native_symbols:
                    candidates = native_symbols[source, label]
                    if len(candidates) > 1:
                        number = int(old_anchor[len(prefix):])
                        candidates = [candidate for candidate in candidates
                                      if records[candidate]["body_line"] == number]
                    if len(candidates) != 1:
                        errors.append(f"{relative_page}: ambiguous native method link [{label}]({href}#{old_anchor}); regenerate method help")
                        continue
                    eid = candidates[0]
            target, anchor, kind = source, None, "method_links"
            if eid is not None:
                row = records[eid]
                if eid in index["entries"]:
                    target = Path("docs/core_catalog") / row["adapter_file"]
                    anchor = prefix + str(row["body_line"])
                else:
                    component = re.sub(r"[^A-Za-z0-9_]", "_", row["component"])
                    target = Path("docs/core_catalog") / row.get("help_file", "bindings/help/" + component + ".md")
                    anchor = row.get("help_anchor", "method-" + eid)
                    kind = "source_only_links"
            elif (source, label) in named:
                anchor = prefix + str(named[source, label])
            elif source is not None and label == source.name:
                # Reading pages deep-link into an adapter file by its basename.
                if source not in sources:
                    sources[source] = (ROOT / source).read_text(encoding="utf-8").splitlines()
                number = int(old_anchor[len(prefix):])
                if not 1 <= number <= len(sources[source]):
                    errors.append(f"{relative_page}: adapter file link out of range [{label}]({href}#{old_anchor})")
                    continue
                result["paired_adapter_links"] += 1
                continue
            else:
                kind = "library_links"
                paragraph = text[text.rfind("\n\n", 0, match.start()) + 2:match.start()]
                components = list(component_link.finditer(paragraph))
                component = (components[-1][1] or components[-1][2]) if components else None
                if component is None and path.parent.name == "reference":
                    component = path.stem
                candidates = libraries.get((source, component), {})
                number = candidates.get(package_source_path(label))
                if number is None and group:
                    number = candidates.get(package_source_path(group[1]))
                if number is None and len(set(candidates.values())) == 1:
                    number = next(iter(candidates.values()))
                if number is not None:
                    anchor = prefix + str(number)
                elif (source, component) in source_only_libraries:
                    target, anchor = source_only_libraries[source, component]
                    kind = "source_only_links"
                else:
                    # Type/data cards: final path segment must match "Name:" at the anchor.
                    leaf = package_source_path(label).rsplit("\\", 1)[-1] + ":"
                    number = int(old_anchor[len(prefix):]) if source is not None else 0
                    if source is not None and source not in sources:
                        sources[source] = (ROOT / source).read_text(encoding="utf-8").splitlines()
                    if (source is not None and 1 <= number <= len(sources[source])
                            and sources[source][number - 1].strip() == leaf):
                        result["library_links"] += 1
                        continue
                    errors.append(f"{relative_page}: cannot identify adapter link [{label}]({href})")
                    continue
            target = method_help_document(target, language)
            result[kind] += 1
            current = href + "#" + old_anchor
            wanted = href + "#" + anchor if target == source and anchor is not None else posixpath.relpath(target.as_posix(), relative_page.parent.as_posix()) + ("#" + anchor if anchor else "")
            display_label = match[1]
            if eid and label in row.get("document_routes", {}):
                display_label = "`" + package_path(row["document_routes"][label]) + "`"
            elif eid and (eid in migrated_ids or row.get("typed")) and label in row.get("old_routes", ()):
                display_label = "`" + package_path(row["public_path"]) + "`"
            elif package_path(label) != label:
                display_label = "`" + package_path(label) + "`"
            if current != wanted or display_label != match[1]:
                if refresh:
                    replacements.append((match.start(), match.end(), "[" + display_label + "](" + wanted + ")"))
                else:
                    errors.append(f"{relative_page}: [{label}]({current}) must use [{display_label}]({wanted})")
        if replacements:
            fragments, cursor = [], 0
            for start, end, replacement in replacements:
                fragments.extend((text[cursor:start], replacement))
                cursor = end
            fragments.append(text[cursor:])
            outputs[path] = "".join(fragments)
            result["updated_links"] += len(replacements)
    if errors:
        details = "\n".join("  " + error for error in errors[:20])
        raise ValueError(f"{len(errors)} adapter source links need attention; run --refresh-adapter-links:\n{details}")
    for path, text in outputs.items():
        path.write_bytes(text.encode("utf-8"))
    result["changed_pages"] = len(outputs)
    return result


def selected_example(example, record, level, language, worked=()):
    """Use the same lesson as the library reference, with links to native fixtures."""
    from method_help import library_example

    lines = library_example(example, record, language, level, compact=True)
    component = re.sub(r"[^A-Za-z0-9_]", "_", record["component"])
    source = ROOT / "docs/core_catalog/bindings" / (component + ".help.lm2")
    source_lines = source.read_text(encoding="utf-8").splitlines()
    run = source_lines.index("            run:", source_lines.index("    Examples:")) + 1
    check = source_lines.index("            check:", source_lines.index("    Tests:")) + 1
    href = "../../docs/core_catalog/bindings/" + source.name
    if language == "ru":
        lines[-1] += f" · [Исходные данные]({href}#L{run}) · [Проверка вызова]({href}#L{check})"
    else:
        lines[-1] += f" · [Reference inputs]({href}#L{run}) · [Call check]({href}#L{check})"
    practical = [item for item in worked if item["component"] == record["component"]]
    if practical:
        from worked_examples import index_links
        from method_help import localized_help_file
        lines += ["", "**Практические примеры**" if language == "ru" else "**Practical examples**", ""]
        prefix = "../../docs/core_catalog/" + localized_help_file(record["help_file"], language)
        lines += ["- " + link for link in index_links(practical, language, prefix)]
    return "\n".join(lines) + "\n\n"


def refresh_selected_examples(text, examples, language, records, worked=()):
    """Replace selected example sections, stopping before the next prose block."""
    lines, replacements = text.splitlines(keepends=True), []
    marker = re.compile(r'^<a id="example-(capi_[^"]+)"></a>\s*$')
    for i, line in enumerate(lines):
        match = marker.fullmatch(line)
        if not match:
            continue
        if match[1] not in examples:
            raise ValueError(f"Selected HTML example has no reviewed topic: {match[1]}")
        heading = re.match(r"^(#+) ", lines[i + 1])
        if not heading:
            raise ValueError(f"Selected HTML example has no heading: {match[1]}")
        level, fence, end = len(heading[1]), None, len(lines)
        for j in range(i + 2, len(lines)):
            current = lines[j]
            fence_marker = re.match(r"^ {0,3}(`{3,}|~{3,})", current)
            if fence:
                if fence_marker and fence_marker[1][0] == fence[0] and len(fence_marker[1]) >= len(fence):
                    fence = None
                continue
            if fence_marker:
                fence = fence_marker[1]
                continue
            next_heading = re.match(r"^(#+) ", current)
            if current.startswith('<a id="') or next_heading and len(next_heading[1]) <= level:
                end = j
                break
        replacements.append((i, end, selected_example(examples[match[1]], records[match[1]], level, language, worked)))
    for start, end, replacement in reversed(replacements):
        lines[start:end] = [replacement]
    return "".join(lines), len(replacements)


def method_display_record(record, source_cache):
    """Expand C display indentation while preserving characters inside literals."""
    from method_help import C_NONCODE

    def literal_continuations(text):
        starts = [0] + [match.end() for match in re.finditer("\n", text)]
        protected = set()
        for match in C_NONCODE.finditer(text):
            if text[match.start()] not in "\"'":
                continue
            protected.update(index + 1 for index in range(bisect_right(starts, match.start()),
                                                          bisect_left(starts, match.end())))
        return protected

    examples = []
    for example in record.get("examples", ()):
        code = example["code"]
        if example.get("language", "").lower() != "c" or not re.search(r"(?m)^[ \t]*\t", code):
            examples.append(example)
            continue
        first_line = 1
        if example.get("kind") == "upstream_excerpt":
            path = ROOT / example["source"]["path"]
            if path not in source_cache:
                source_cache[path] = literal_continuations(path.read_text(encoding="utf-8", errors="replace"))
            protected = source_cache[path]
            first_line = example["start_line"]
        else:
            protected = literal_continuations(code)
        displayed = []
        for number, line in enumerate(code.splitlines(keepends=True), first_line):
            prefix = re.match(r"^[ \t]*", line)[0]
            if number not in protected:
                line = prefix.expandtabs(8) + line[len(prefix):]
            displayed.append(line)
        examples.append(dict(example, code="".join(displayed)))
    return dict(record, examples=examples)


def current_method_help(catalogue, index, help_index):
    """Use the same binding and meaning projection as full help generation."""
    sys.path.insert(0, str(catalogue / "tools"))
    from method_help import enrich_binding_contracts
    from argument_help import enrich_argument_meanings, load_argument_help
    from external_references import enrich_external_references, load_external_references
    from reading_links import attach_reading_topics, load_reading_topics
    from build_adapter_drafts import source_locations
    from implementation_help import enrich_records, load_index

    records = enrich_binding_contracts(help_index["entries"], index)
    records = enrich_argument_meanings(records, load_argument_help(catalogue))
    reference_config = load_external_references(catalogue)
    if reference_config is not None:
        source_document = json.loads((catalogue.parents[1] /
            "third_party/lmx_c99_compact/SOURCES.json").read_bytes())
        components = {row["id"]: row for row in source_document["components"]}
        records = enrich_external_references(records, components, reference_config)
    records = attach_reading_topics(records, load_reading_topics(catalogue))
    locations = {}
    for record in records.values():
        if not record["available"]:
            continue
        source = record["adapter_source"]
        name = source["path"]
        if name not in locations:
            try:
                content = (catalogue / name).read_bytes()
            except OSError as error:
                raise ValueError("Missing adapter source for method help: " + name) from error
            if index["generated_files"].get(name) != hashlib.sha256(content).hexdigest():
                raise ValueError("Native adapter differs from its recorded hash: " + name)
            prefix = name if source["body_path"].startswith(Path(name).stem + "\\") else None
            locations[name] = source_locations(content.decode("utf-8"), prefix)
        if locations[name].get(source["body_path"]) != source["line"]:
            raise ValueError("Binding index does not locate the first adapter body: " + record["id"])
    from typed_adapters import load_adapters, project_help
    from method_source_links import enrich_source_catalogue
    records = enrich_records(records, load_index(catalogue, records, required=True))
    return enrich_source_catalogue(project_help(records, load_adapters(catalogue)), catalogue)


def compact_adapter_terms(markdown, language):
    """Keep adapter captions and their first explanation consistent in cards.

    This is a display-only projection of retained card framing and prose.
    Method help supplies its own current captions; old published cards can use
    the same projection without rescanning sources or regenerating method code.
    """
    introductions = {
        "ru": (
            "Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).",
            "**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).",
        ),
        "en": (
            "Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).",
            "An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).",
        ),
    }
    replacements = [("[Адаптер LMX:", "[LMX adapter:")]
    if language == "ru":
        replacements += [("| Адаптеры |", "| Adapters |"),
                         ("[Адаптеры]", "[Adapters]"),
                         ("## Примеры адаптеров на LMX", "## Примеры adapters на LMX"),
                         ("Вызвать нативную функцию через её адаптер.",
                          "Вызвать нативную функцию через **adapter** — метод LMX, передающий ей аргументы."),
                         ("Построить адаптер с явно заданным внешним контрактом и обработкой входов и результата.",
                          "Построить **adapter** — вызываемый объект, который организует вызов другой цели, — с явно заданным внешним контрактом и обработкой входов и результата."),
                         ("тело нативного адаптера", "тело native adapter"),
                         ("Адаптер LMX, MIT.", "LMX adapter, MIT."),
                         ("Получите index адаптера и выхода DXGI для указанного дисплея.",
                          "Получите index graphics adapter и выхода DXGI для указанного дисплея. **Graphics adapter** — объект API, представляющий графическое устройство; эти индексы выбирают устройство и выход дисплея."),
                         ("index адаптера", "index graphics adapter")]
    else:
        replacements += [("Call a native function through its adapter.",
                          "Call a native function through an **adapter**, an LMX method that passes arguments to it."),
                         ("Build an adapter with an explicit external contract and input/result processing.",
                          "Build an **adapter**, a callable that arranges a call to another target, with an explicit external contract and input/result processing."),
                         ("Get the DXGI Adapter and Output indices for the specified display.",
                          "Get the DXGI graphics adapter and Output indices for the specified display. A **graphics adapter** is an API object representing a graphics device; these indices select the device and display output."),
                         ("The DXGI Adapter and Output indices", "The DXGI graphics adapter and Output indices"),
                         ("D3D9 adapter index", "D3D9 graphics adapter index"),
                         ("The returned adapter index", "The returned graphics adapter index")]
    replacements.insert(0, introductions[language])
    protected = re.compile(r"(`+)(.*?)\1|<[^>]*>|\]\([^)]*\)")
    russian_adapter = re.compile(r"\b[Аа]даптер(?:ами|ах|ам|ов|ы|а|у|ом|е)?\b")
    plural = {"адаптеры", "адаптеров", "адаптерам", "адаптерами", "адаптерах"}

    def english_adapter(match):
        original = match[0]
        term = "adapters" if original.lower() in plural else "adapter"
        return term.capitalize() if original[0].isupper() else term

    def prose_terms(line):
        """Leave inline code, link destinations and explicit anchor IDs intact."""
        pieces, start = [], 0
        for match in protected.finditer(line):
            pieces += [russian_adapter.sub(english_adapter, line[start:match.start()]), match[0]]
            start = match.end()
        pieces.append(russian_adapter.sub(english_adapter, line[start:]))
        return "".join(pieces)

    example_anchor = '<a id="примеры-адаптеров-на-lmx"></a>'
    result, fence = [], None
    for line in markdown.splitlines(keepends=True):
        delimiter = re.match(r"^[ \t]*(`{3,}|~{3,})", line)
        if delimiter:
            token = delimiter[1]
            if fence is None:
                fence = token
            elif token[0] == fence[0] and len(token) >= len(fence):
                fence = None
            result.append(line)
            continue
        if fence is None and not line.lstrip().startswith(">"):
            for before, after in replacements:
                line = line.replace(before, after)
            if language == "ru":
                line = prose_terms(line)
            if (language == "ru" and line.rstrip("\r\n") == "## Примеры adapters на LMX"
                    and example_anchor not in markdown):
                result.extend([example_anchor + "\n", "\n"])
        result.append(line)
    return "".join(result)


def refresh_adapter_terms():
    """Update only card prose and captions, leaving every source target intact."""
    changed = 0
    inspected = 0
    for path in sorted((ROOT / "html/operators").glob("*.md")):
        language = "ru" if path.name.endswith(".ru.md") else "en"
        original = path.read_text(encoding="utf-8")
        updated = compact_adapter_terms(original, language)
        inspected += 1
        if updated != original:
            path.write_text(updated, encoding="utf-8")
            changed += 1
    return {"operation": "adapter_display_terms", "pages": inspected,
            "changed_pages": changed, "source_rescan": False}


def refresh_adapter_help(base):
    """Place sourced method notes under the method lists following Arguments."""
    catalogue = ROOT / "docs/core_catalog"
    index = json.loads(gzip.decompress((catalogue / "bindings/index.json.gz").read_bytes()))
    help_index = json.loads(gzip.decompress((catalogue / "bindings/help/index.json.gz").read_bytes()))
    help_records = current_method_help(catalogue, index, help_index)
    index = reader_bindings(catalogue, index)
    records, routes = adapter_index_routes(index)
    from method_help import READER_INPUTS, reader_material, render_markdown
    inputs = {key: (catalogue / key).read_bytes() for key in READER_INPUTS if (catalogue / key).is_file()}
    examples, conditions, group_examples = reader_material(inputs, help_records)
    from worked_examples import by_method, load_examples
    worked = load_examples(catalogue, help_records)
    scenarios = by_method(worked)
    selected = {example["method"]: example for example in examples.values()}
    inventory = catalogue / "core/inventory.json"
    public_paths = {row["path"] for row in json.loads(inventory.read_bytes())} if inventory.is_file() else set()
    operator_pages = sorted((ROOT / "html/operators").glob("*.md"))
    for page in operator_pages:
        group = re.search(r"(?m)^(?:Group|Группа): `([^`]+)`", page.read_text(encoding="utf-8"))
        if group:
            public_paths.add(group[1])
    help_link = re.compile(r"(?m)^(\|[^|]*\| \[(?:Help|Справка)\]\(../../docs/core_catalog/bindings/"
                           r"([a-zA-Z0-9_]+)\.help\.lm2\))(?= \|)")
    method_link = re.compile(r"^- \[`([^`]+)`\]\(([^)]+)\)(.*)$")
    result = {"method_occurrences": 0, "methods": set(), "selected_examples": 0, "changed_pages": 0}
    outputs, errors, display_sources = {}, [], {}
    for path in operator_pages:
        original = path.read_text(encoding="utf-8")
        language = "ru" if path.name.endswith(".ru.md") else "en"
        with_examples, count = refresh_selected_examples(original, selected, language, help_records, worked)
        label, suffix = ("Пример", ".ru.md") if language == "ru" else ("Example", ".md")
        with_examples = help_link.sub(
            lambda m: f"{m[1]} · [{label}](../../docs/core_catalog/bindings/help/{m[2]}{suffix}#example)",
            with_examples)
        with_examples = package_reference_labels(with_examples, public_paths)
        result["selected_examples"] += count
        lines, updated, i = with_examples.splitlines(), [], 0
        while i < len(lines):
            match = method_link.fullmatch(lines[i])
            if match is None:
                updated.append(lines[i]); i += 1; continue
            label, href, tail = match.groups()
            source = local_document(href, path.relative_to(ROOT), base, reader=True)
            eid = routes.get((source, label))
            if eid is None:
                anchor = urlsplit(href).fragment
                if anchor.startswith("method-capi_"):
                    eid = canonical_method_id(index, anchor[len("method-"):])
            if eid is None or eid not in records:
                updated.append(lines[i]); i += 1; continue
            record = help_records.get(eid)
            if record is None:
                errors.append(f"{path.relative_to(ROOT)}: missing help for {eid}")
                updated.append(lines[i]); i += 1; continue
            if record.get("typed_adapter"):
                label = record["binding_path"]
                location = record["adapter_source"]
                href = "../../docs/core_catalog/" + location["path"] + "#L" + str(location["line"])
            label = package_path(records[eid].get("document_routes", {}).get(label, label))
            updated.append(f"- [`{label}`]({href})")
            notes = render_markdown(method_display_record(record, display_sources), language,
                                    compact=True, conditions=conditions,
                                    group_example=group_examples.get(eid), worked=scenarios.get(eid, ())).strip()
            updated.append("")
            updated.extend("  " + line if line else "" for line in notes.splitlines())
            updated.append("")
            result["method_occurrences"] += 1
            result["methods"].add(eid)
            i += 1
            # A list item's indented continuation belongs to its method card.
            while i < len(lines) and (not lines[i].strip() or lines[i].startswith("  ")):
                i += 1
        text = compact_adapter_terms("\n".join(updated).rstrip() + "\n", language)
        if text != original:
            outputs[path] = text
    for path in (ROOT / "html/operators.en.md", ROOT / "html/operators.ru.md"):
        if path.is_file():
            original = path.read_text(encoding="utf-8")
            text = package_reference_labels(original, public_paths)
            if text != original:
                outputs[path] = text
    if errors:
        raise ValueError("\n".join(errors[:20]))
    for path, text in outputs.items():
        path.write_text(text, encoding="utf-8", newline="\n")
    result["methods"] = len(result["methods"])
    result["changed_pages"] = len(outputs)
    return result


def linked_documents(seeds, base, filters=None, *, allowed=None):
    """Include reachable public files; only Markdown is scanned for links."""
    if allowed is None and filters is not None:
        allowed = _allowed_paths(filters)
    published = {Path(name) for name in seeds if allowed is None or allowed(Path(name))}
    # Many different links resolve to the same document. Keep resolution local
    # to this read-only scan. Later invocations must see a new checkout.
    resolve = lru_cache(maxsize=16384)(Path.resolve)
    pending = list(published)
    while pending:
        name = pending.pop()
        source = ROOT / name
        if source.suffix.lower() != ".md":
            continue
        targets = list(markdown_targets(source.read_text(encoding="utf-8")))
        # The reader's language switch can request the sibling without a Markdown link.
        if name.parent == METHOD_HELP_DIR and name.suffix == ".md":
            other = "en" if name.name.endswith(".ru.md") else "ru"
            targets.append(method_help_document(name, other).name)
        elif match := re.search(r"\.(en|ru)\.md$", name.name):
            other = "ru" if match[1] == "en" else "en"
            targets.append(name.name[:match.start()] + f".{other}.md")
        # A manual can point at thousands of anchors in the same source.
        # Resolve each destination once per page, retaining its query and
        # its first position. An escaped %23 is part of the URL itself.
        destinations = (href.partition("#")[0] for href in targets if not href.startswith("#"))
        for href in dict.fromkeys(destinations):
            relative = local_document(href, name, base, resolve=resolve)
            if relative is None or relative in published or not (ROOT / relative).is_file():
                continue
            if allowed is not None and not allowed(relative):
                continue
            published.add(relative)
            pending.append(relative)
    return sorted(published)


def sitemap_document(base):
    """Canonical bilingual sitemap, independently of expensive publication gates."""
    manifest = json.loads((ROOT / "html/patterns-documents.json").read_text())
    ET.register_namespace("", SITEMAP)
    ET.register_namespace("xhtml", XHTML)
    tree = ET.Element(f"{{{SITEMAP}}}urlset")

    def add_pair(paths):
        urls = {lang: urljoin(base, path) for lang, path in paths.items()}
        for url in urls.values():
            entry = ET.SubElement(tree, f"{{{SITEMAP}}}url")
            ET.SubElement(entry, f"{{{SITEMAP}}}loc").text = url
            for lang, alternate in urls.items():
                ET.SubElement(entry, f"{{{XHTML}}}link", rel="alternate", hreflang=lang, href=alternate)

    languages = ("en", "ru")
    add_pair({"en": "./", "ru": "?lang=ru"})
    for name in ("index", "patterns", "examples", "operators"):
        add_pair({lang: f"html/{name}.html?lang={lang}" for lang in languages})

    docs = []
    for reader_id, book in (("semantics", "semantics"), ("grammar", "grammar"), ("guide", "semantics_guide")):
        add_pair({lang: f"html/read.html?doc={reader_id}&lang={lang}" for lang in languages})
        docs.extend(f"docs/spec/LMX_{book}.{lang}.md" for lang in languages)
    for page in PROJECT_PAGES:
        add_pair({lang: f"html/read.html?doc={page}&lang={lang}" for lang in languages})
        docs.extend(reader_document(page, base, lang) for lang in languages)
    operator_pages = sorted({source.relative_to(ROOT / "html").as_posix().rsplit(".", 2)[0]
                             for source in (ROOT / "html/operators").rglob("*.md")
                             if source.name.endswith((".en.md", ".ru.md"))})
    for page in operator_pages:
        paths = {}
        for lang in languages:
            name = f"{page}.{lang}.md"
            docs.append("html/" + name)
            paths[lang] = "html/read.html?" + urlencode({"doc": name, "lang": lang})
        add_pair(paths)
    for source in sorted(method_help_sources()):
        paths = {}
        for lang in languages:
            name = method_help_document(source, lang).as_posix()
            docs.append(name)
            paths[lang] = "html/read.html?" + urlencode({"doc": name, "lang": lang})
        add_pair(paths)
    for pattern in manifest:
        paths = {}
        for lang in languages:
            name = pattern.removesuffix(".md") + ".en.md" if lang == "en" else pattern
            source = "docs/spec/patterns/" + name
            docs.append(source)
            paths[lang] = "html/read.html?" + urlencode({"doc": source, "lang": lang})
        add_pair(paths)
    # The same leaves belong to the reference and the reading hierarchy.
    # Publish each language pair once; no separate copies for the two trees.
    for source in sorted((ROOT / "html/reading").glob("*.en.md")):
        stem = source.name.removesuffix(".en.md")
        paths = {}
        for lang in languages:
            name = f"html/reading/{stem}.{lang}.md"
            docs.append(name)
            paths[lang] = "html/read.html?" + urlencode({"doc": name, "lang": lang})
        add_pair(paths)
    for name in docs:
        if not (ROOT / name).is_file():
            raise FileNotFoundError(ROOT / name)
    ET.indent(tree, space="  ")
    return ET.tostring(tree, encoding="utf-8", xml_declaration=True) + b"\n", docs


def staged_search_inputs(target):
    """Index only the staged site tree (not the full Jekyll-reachable repo)."""
    target = Path(target)
    paths, exclusions = [], []
    binary = IMAGE_SUFFIXES | DOWNLOAD_SUFFIXES | {
        ".gz", ".zip", ".7z", ".bz2", ".xz", ".woff", ".woff2", ".ttf", ".ico",
        ".mp3", ".mp4", ".wav", ".ogg", ".webm", ".exe", ".dll", ".so", ".a", ".o", ".wasm", ".bin",
    }
    for path in target.rglob("*"):
        if not path.is_file():
            continue
        name = path.relative_to(target)
        if name.is_relative_to(SEARCH_INDEX) or name.as_posix() in {
                "sitemap.xml", "index.html", "404.html", "robots.txt", ".nojekyll"}:
            continue
        if name == SOURCE_FILES_MANIFEST:
            reason = "generated_navigation_or_source_provenance"
        elif name.is_relative_to(DOWNLOADS_ROOT) or name.suffix.lower() in binary:
            reason = "binary_download_or_image"
        else:
            with path.open("rb") as stream:
                reason = "binary_content" if b"\0" in stream.read(8192) else None
        if reason:
            exclusions.append({"path": name.as_posix(), "bytes": path.stat().st_size, "reason": reason})
        else:
            paths.append(name.as_posix())
    return {"paths": sorted(paths), "exclusions": exclusions,
            "controls": ["_config.yml", "tools/build_site_index.py", "html/source-links.mjs",
                         "docs/core_catalog/bindings/help/implementations.json.gz"]}


def rebuild_staged_search_index(target):
    """Replace the fat full-repo search index with a site-scoped one.

    Index the rendered documents in the staged tree. Read the build tools
    and control files from the checkout, which is never changed by staging.
    """
    target = Path(target)
    output = target / SEARCH_INDEX
    if output.exists():
        shutil.rmtree(output)
    output.mkdir(parents=True, exist_ok=True)
    inputs = staged_search_inputs(target)
    with tempfile.TemporaryDirectory(prefix="lmx-pages-search-") as temporary:
        path = Path(temporary) / "inputs.json"
        path.write_text(json.dumps(inputs, ensure_ascii=False), encoding="utf-8", newline="\n")
        command = ["node", str(ROOT / "tools/build_site_search.mjs"),
                   "--root", str(target.resolve()), "--control-root", str(ROOT),
                   "--output", str(output.resolve()), "--inputs", str(path)]
        result = subprocess.run(command, cwd=ROOT, text=True, capture_output=True)
        if result.returncode:
            raise ValueError(result.stderr.strip() or result.stdout.strip())
        report = json.loads(result.stdout)
    files = [path for path in output.rglob("*") if path.is_file()]
    return {"search_documents": report.get("documents"), "search_files": len(files),
            "search_bytes": sum(path.stat().st_size for path in files)}


def version_screenshot_links(target, base):
    """Give each local PNG one content version for both the image and its full-size link."""
    versions = {}
    for page in target.rglob("*.md"):
        raw = page.read_bytes()
        if b".png" not in raw:
            continue
        text = raw.decode("utf-8", errors="surrogateescape")
        edits = []
        for start, end, href in markdown_target_matches(text):
            if ".png" not in href or not urlsplit(href).path.endswith(".png"):
                continue
            name = local_document(href, page.relative_to(target), base)
            if name is None or not (target / name).is_file():
                continue
            if name not in versions:
                versions[name] = hashlib.sha256((target / name).read_bytes()).hexdigest()[:16]
            # Retain the author's Markdown escapes, other parameters and fragment.
            url = urlsplit(text[start:end])
            params = [p for p in url.query.split("&") if p and p.partition("=")[0] != "v"]
            params.append("v=" + versions[name])
            updated = url._replace(query="&".join(params)).geturl()
            if updated != text[start:end]:
                edits.append((start, end, updated))
        if edits:
            # Inline links and reference definitions are discovered in separate passes.
            for start, end, updated in sorted(edits, reverse=True):
                text = text[:start] + updated + text[end:]
            page.write_bytes(text.encode("utf-8", errors="surrogateescape"))


def stage_site(target, docs, search_inputs):
    """Copy the site-only tree (docs/ + html/ + reader modules) for public Pages."""
    target = Path(target)
    if target.exists():
        shutil.rmtree(target)
    target.mkdir(parents=True, exist_ok=True)
    # Keep the normal site tree. Other project trees stay outside.
    # Native third_party bodies stay on the full GitHub/GitLab/bb project trees;
    # sync verify rejects non-site top-level paths under public lmx/.
    site_roots = {"docs", "html"}
    # Adapter plan/catalog and native bodies are huge. Bulk-copy still skips
    # bindings/source|native, but linked_documents() must keep the few paths
    # operator pages open in the reader — omitting them made those fetches 404.
    bindings_bulk_skip = {"source", "native"}

    def bindings_bulk_skipped(name: Path) -> bool:
        return (len(name.parts) >= 4 and name.parts[0] == "docs"
                and name.parts[1] == "core_catalog" and name.parts[2] == "bindings"
                and name.parts[3] in bindings_bulk_skip)

    sitemap_url, = [line.split(None, 1)[1] for line in (ROOT / "robots.txt").read_text().splitlines()
                    if line.startswith("Sitemap: ")]
    base = urljoin(sitemap_url, "./")
    seeds = [*docs, *(p.relative_to(ROOT) for p in (ROOT / "html").rglob("*.md"))]
    filters = jekyll_filters()
    published = set()
    allowed = _allowed_paths(filters)
    for name in linked_documents(seeds, base, allowed=allowed):
        if name.parts[0] not in site_roots:
            continue
        published.add(name)
        dest = target / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / name, dest)
    bindings = ROOT / "docs/core_catalog/bindings"
    if bindings.is_dir():
        for path in bindings.rglob("*"):
            if not path.is_file() or path.suffix.lower() not in BINDING_SUFFIXES:
                continue
            name = path.relative_to(ROOT)
            if bindings_bulk_skipped(name):
                continue
            if name in published or not allowed(name):
                continue
            dest = target / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, dest)
            published.add(name)
    for name in READER_MODULES:
        dest = target / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / name, dest)
    # Match the staged Pages text surface only (docs/ + html/).
    # Project trees indexed for local search (seed/, src/, third_party/, …)
    # stay out of the public site; html/ is copied wholesale below.
    for value in search_inputs["paths"]:
        name = Path(value)
        if name.parts[0] not in site_roots or name.parts[0] == "html" or name in published:
            continue
        if bindings_bulk_skipped(name):
            continue
        dest = target / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / name, dest)
    for name in ("index.html", "404.html", "robots.txt"):
        shutil.copy2(ROOT / name, target / name)
    # linked_documents already staged the downloads referenced by the manuals.
    # Leave historical, unlinked binaries in Git. Copying every release again
    # would grow the Pages artifact by a full set of archives on each update.
    def skip_generated(directory, names):
        ignored = {".DS_Store", "search-index"}
        if Path(directory) == ROOT / "html":
            ignored.add(DOWNLOADS_ROOT.name)
        return ignored

    shutil.copytree(ROOT / "html", target / "html", dirs_exist_ok=True,
                    ignore=skip_generated)
    refresh_c_api_catalog(ROOT, destination=target)
    version_screenshot_links(target, base)
    search_report = rebuild_staged_search_index(target)
    # Actions Pages deploys the artifact as static files; keep Jekyll off.
    (target / ".nojekyll").write_text("", encoding="utf-8", newline="\n")
    files = [path for path in target.rglob("*") if path.is_file()]
    return {"files": len(files), "bytes": sum(path.stat().st_size for path in files), **search_report}


def main():
    html_document_names.cache_clear()
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--publish-to", type=Path)
    mode.add_argument("--check", action="store_true", help="check linked files against Pages include/exclude rules without writing output")
    mode.add_argument("--check-examples", action="store_true", help="check both source-example indexes and their Pages publication without loading the adapter catalog")
    mode.add_argument("--check-method-help", action="store_true", help="check English/Russian method references, anchors and Pages publication")
    mode.add_argument("--refresh-adapter-links", action="store_true", help="refresh method and library source anchors from the current grouped adapter index")
    mode.add_argument("--refresh-adapter-help", action="store_true", help="refresh sourced method help after argument blocks and source links")
    mode.add_argument("--refresh-adapter-terms", action="store_true", help="refresh only compact-card adapter captions and their first explanation; no source scan or publication")
    mode.add_argument("--refresh-implementation-publication", action="store_true",
                      help="refresh the exact Jekyll ancestor allowlist for recorded source implementations and notices")
    mode.add_argument("--refresh-source-files", action="store_true", help="generate exact-revision source provenance for the reader")
    mode.add_argument("--check-source-files", action="store_true", help="check source provenance without changing files")
    mode.add_argument("--refresh-search-index", action="store_true", help="build or incrementally update the published full-text index")
    mode.add_argument("--check-search-index", action="store_true", help="verify search input/output hashes without reparsing documents")
    mode.add_argument("--refresh-sitemap", action="store_true", help="regenerate only the canonical bilingual sitemap")
    mode.add_argument("--check-sitemap", action="store_true", help="check canonical sitemap bytes without changing files")
    parser.add_argument("--publish-committed", action="store_true",
                        help="with --publish-to, stage committed docs/html without regenerating search or source indexes")
    parser.add_argument("--search-report", type=Path)
    parser.add_argument("--source-files-report", type=Path)
    parser.add_argument("--implementation-report", type=Path,
                        help="write source coverage, physical-line and publication checks as JSON")
    args = parser.parse_args()
    if args.publish_committed and not args.publish_to:
        raise ValueError("--publish-committed requires --publish-to")
    if args.publish_committed:
        sitemap_url, = [line.split(None, 1)[1] for line in (ROOT / "robots.txt").read_text().splitlines()
                        if line.startswith("Sitemap: ")]
        base = urljoin(sitemap_url, "./")
        sitemap_content, docs = sitemap_document(base)
        # stage_site consumes only docs/ from this list. It copies html/
        # separately and computes the public index from the final site tree.
        listing = subprocess.check_output(
            ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", "docs"], cwd=ROOT)
        candidates = (Path(value.decode("utf-8")) for value in listing.split(b"\0") if value)
        report = stage_site(args.publish_to, docs, search_publication_inputs(candidates=candidates))
        (args.publish_to / "sitemap.xml").write_bytes(sitemap_content)
        print(json.dumps({"result": "PASS", **report}, ensure_ascii=False))
        return
    if args.refresh_source_files or args.check_source_files:
        report = refresh_source_files(check=args.check_source_files)
        if args.source_files_report:
            args.source_files_report.parent.mkdir(parents=True, exist_ok=True)
            args.source_files_report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n",
                                                encoding="utf-8", newline="\n")
        print(json.dumps(report, ensure_ascii=False))
        return
    if args.refresh_search_index or args.check_search_index:
        if not (ROOT / SOURCE_FILES_MANIFEST).is_file():
            raise ValueError("Generate --refresh-source-files before the search index")
        report = run_site_search(check=args.check_search_index, report=args.search_report)
        print(json.dumps({key: value for key, value in report.items() if key != "written"}, ensure_ascii=False))
        return
    if args.refresh_adapter_terms:
        print(json.dumps(refresh_adapter_terms(), ensure_ascii=False))
        return
    output = args.publish_to
    sitemap_url, = [line.split(None, 1)[1] for line in (ROOT / "robots.txt").read_text().splitlines()
                    if line.startswith("Sitemap: ")]
    base = urljoin(sitemap_url, "./")
    if args.refresh_sitemap or args.check_sitemap:
        content, docs = sitemap_document(base)
        path = ROOT / "sitemap.xml"
        changed = not path.is_file() or path.read_bytes() != content
        if args.check_sitemap and changed:
            raise ValueError("Sitemap is stale; run --refresh-sitemap")
        if args.refresh_sitemap and changed:
            path.write_bytes(content)
        print(json.dumps({"result": "PASS", "documents": len(docs), "urls": len(ET.fromstring(content)),
                          "bytes": len(content), "sha256": hashlib.sha256(content).hexdigest(), "changed": changed}))
        return
    if args.check_method_help:
        count = check_method_help_pages()
        print(f"PASS: {count} full method references have complete anchors and are allowed by _config.yml")
        return
    example_count = check_examples_index(base)
    if args.check_examples:
        print(f"PASS: both source-example indexes are complete; {example_count} linked files exist and are allowed by _config.yml")
        return
    implementations, implementation_sources, implementation_licenses = implementation_publication()
    if args.refresh_implementation_publication:
        config = ROOT / "_config.yml"
        previous = config.read_text(encoding="utf-8")
        updated = implementation_include_text(previous, implementation_sources | implementation_licenses)
        if updated != previous:
            config.write_text(updated, encoding="utf-8", newline="\n")
    implementation_report = check_implementation_publication(
        implementations, implementation_sources, implementation_licenses)
    if args.implementation_report:
        args.implementation_report.parent.mkdir(parents=True, exist_ok=True)
        args.implementation_report.write_text(json.dumps(implementation_report, ensure_ascii=False,
                                                        sort_keys=True, indent=2) + "\n",
                                             encoding="utf-8", newline="\n")
    if args.refresh_implementation_publication:
        print(json.dumps({key: value for key, value in implementation_report.items()
                          if key != "sources_sha256"}, ensure_ascii=False))
        return
    module_count = check_reader_modules()
    help_count = check_method_help_pages()
    adapter_help = refresh_adapter_help(base) if args.refresh_adapter_help else None
    adapter_links = adapter_source_links(base, refresh=args.refresh_adapter_links or args.refresh_adapter_help)
    if args.check or args.refresh_adapter_links or args.refresh_adapter_help or not output:
        refresh_c_api_catalog(ROOT, check=args.check)
    # Sync also regenerates sitemap.xml on bb/gitlab mirrors without --publish-to.
    # Validate every project-tree rebuild and staged copy against the same allowlist.
    count = check_jekyll_links(base)
    if args.check or args.refresh_adapter_links or args.refresh_adapter_help:
        if args.check:
            refresh_source_files(check=True)
            run_site_search(check=True, report=args.search_report)
        print(f"PASS: {count} linked files exist and are allowed by _config.yml")
        print(f"PASS: {module_count} reader modules exist and are allowed by _config.yml")
        print(f"PASS: {help_count} full method references have complete anchors and are allowed by _config.yml")
        print(json.dumps(adapter_links, ensure_ascii=False))
        if adapter_help is not None:
            print(json.dumps(adapter_help, ensure_ascii=False))
        print(json.dumps({key: value for key, value in implementation_report.items()
                          if key != "sources_sha256"}, ensure_ascii=False))
        return
    target = output or ROOT
    target.mkdir(parents=True, exist_ok=True)
    # Both GitHub Pages and a staged site use the same explicit publication rules.
    sitemap_content, docs = sitemap_document(base)
    refresh_source_files()
    search_inputs = search_publication_inputs()
    run_site_search(report=args.search_report, inputs=search_inputs)
    if output:
        stage_site(target, docs, search_inputs)
    (target / "sitemap.xml").write_bytes(sitemap_content)


if __name__ == "__main__":
    main()
