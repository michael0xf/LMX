#!/usr/bin/env python3
"""relink.py: move the GitHub links of LMX main to the SHAs of the cleaned history.

Usage:
  python3 -B relink.py REPORT.json N [--write] [--gitlab-map REPORT2.json]
                       [--prev-map RECEIVED.json] [--old-repo PATH] [--new-repo PATH]
                       [--old-main SHA] [--report-tsv PATH] [--accept-pins-without-paths]
                       [--allow-dirty] [--extra-map PATH] [--gitlab-repo PATH]
                       [--scan-rev REV [--scan-repo PATH] | --scan-dir DIR]
                       [--count-plain] [--go-list FILE] [--preview FILE] [--preview-prefix PREFIX]
                       [--progress FILE]

REPORT.json  the report of rewrite.py; its key "commits" maps old commit -> new commit (full SHA).
N            the new main commit (full SHA).
--gitlab-map REPORT2.json: "commits" old -> new on the GitLab full-history branch (rule 4).
--prev-map   received-report.json of the cleaning of 11 December 2026: "commits" old -> 11-Dec SHA (rule 3).
--old-repo   a repository that still holds the old main commit: the byte check of rule 1 reads its trees.
--new-repo   the repository of the new main (default: the current checkout).
--scan-rev   read the files from this commit's tree (git ls-tree, git cat-file): no checkout, no extraction.
             --scan-repo names the repository that holds it (default: --new-repo). Dry runs and timing.
--scan-dir   read the files from a folder holding N's content (the older way; the list comes from N's tree).

Without --write the script only counts and prints; --report-tsv writes every decision to a file.
With --write it changes the files: only the matched link text (and the pinned SHA), atomically, and it
refuses to touch a file that has uncommitted changes in this checkout (--allow-dirty overrides that).
It never commits.

Rules (the order of mac-opus, 25 December 2026):
 1. The old main (OLD_MAIN, 43981fc2...) -> N. Before a link changes, the file or tree at the old commit
    must be the same object as at N (git compares blob and tree ids, which is byte equality). A link
    whose path differs, is missing on one side, or has no path (a commit link) is kept and named.
    The pinned places (PINS) follow the same rule for every repository path their file names; a pin
    with no path to check is kept unless --accept-pins-without-paths is given.
 2. A SHA in REPORT's commits -> the new SHA. A short SHA stays short: git gives the shortest unique
    form of at least the same length in the new repository.
 3. A SHA in --prev-map (11 December) -> its SHA in the 11-December history, then rule 2
    (or rule 4 when that commit was cut).
 4. A commit cut from GitHub (in --gitlab-map): https://gitlab.com/michael0xf/lmx/-/<blob|tree|commit|raw>/
    <full SHA on the GitLab branch>/<same path and anchor>. GitLab links always carry full SHAs.
 5. Found nowhere (no map entry and not in the repositories): kept and listed.

Never changed: plain-text SHAs (not links and not pinned places; they are counted only with --count-plain),
and links in skipped files: BASE, RECEIPT-*, dev/history_rewrite/mapping-* and paused-*, LMX_blog/, dev/archive/,
and dev/k3-work/*/COMMIT-LINKS*.tsv (the finder's table is rebuilt, not edited). Links in skipped files are
counted only, except the lines named in --go-list ('file:line', one per line): those change like any other link.

Speed: only the files that can hold a link are searched: a text file that contains michael0xf/LMX (case ignored)
or is a pinned file. The other text files are read whole only for the binary test and are not searched.

--preview FILE writes, for every link in the files under --preview-prefix (default LMX_blog/), the line before and
after the change that --write would make (the --go-list lines counted as allowed). --progress FILE writes a line
every 1000 links with the elapsed seconds.
"""
import argparse
import bisect
import collections
import fnmatch
import json
import os
import re
import subprocess
import sys
import time
import urllib.parse
from pathlib import Path

OLD_MAIN = "43981fc237f54a0f3aba678fe2af357a6956b472"
FULL_SHA = re.compile(r"[0-9a-f]{40}")
URL_RE = re.compile(
    rb"(?P<head>(?:https?://)?(?:www\.)?"
    rb"(?:github\.com/michael0xf/lmx/(?P<gkind>blob|tree|commit|raw)/|raw\.githubusercontent\.com/michael0xf/lmx/))"
    rb"(?P<sha>[0-9a-f]{7,40})(?![0-9a-z])"
    rb"(?P<rest>(?:/(?:\([^\s()\"'<>\[\]`]*\)|(?!,https?://|,www\.)[^\s\"'<>()\[\]`])*)?)",
    re.IGNORECASE,
)
TAIL_RE = re.compile(rb"[.,;:!?*]+$")
PLAIN_SHA_RE = re.compile(rb"(?<![0-9a-zA-Z])[0-9a-f]{40}(?![0-9a-zA-Z])")
JSON_PIN = rb'"source_revision"\s*:\s*"(?P<sha>[0-9a-f]{40})"'
JS_PIN = rb'\b(?:const|let|var)\s+(?:ref|PIN|REV)\s*=\s*"(?P<sha>[0-9a-f]{40})"'
PINS = {
    "docs/core_catalog/bindings/help/coverage.json": JSON_PIN,
    "docs/core_catalog/bindings/method_help_sources.json": JSON_PIN,
    "tests/viewer/reader_routing.test.mjs": JS_PIN,
    "tests/viewer/source_browser.mjs": JS_PIN,
    "tests/viewer/source_links.test.mjs": JS_PIN,
}
PIN_PATH_LITERAL = re.compile(rb'"([^"\n]{3,300})"')
# URL_RE can match only where this text is (whatever the case of its letters): a file without it has no link
CANDIDATE = b"michael0xf/lmx"
BINARY_HEAD = 8000  # git's own rule: a NUL in the first 8000 bytes makes a file binary


def die(message, code=2):
    print(message, file=sys.stderr)
    sys.exit(code)


def skip_reason(rel):
    name = rel.rsplit("/", 1)[-1]
    if name == "BASE":
        return "BASE"
    if name.startswith("RECEIPT-"):
        return "receipt"
    if rel.startswith("dev/history_rewrite/") and name.startswith(("mapping-", "paused-")):
        return "record of a past cleaning"
    if rel.startswith("LMX_blog/"):
        return "author's journal LMX_blog"
    if rel.startswith("dev/archive/"):
        return "archive"
    if fnmatch.fnmatch(rel, "dev/k3-work/*/COMMIT-LINKS*.tsv"):
        return "finder's table (rebuilt, not edited)"
    if fnmatch.fnmatch(rel, "dev/k3-work/*/LMX-BLOG-LINK-FORMS*"):
        return "finder's census of the journal's link forms (a record, not edited)"
    return None


def load_commits(path):
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        die(f"{path}: cannot read JSON: {error}")
    commits = data.get("commits") if isinstance(data, dict) else None
    if not isinstance(commits, dict):
        die(f"{path}: no object 'commits' (old SHA -> new SHA)")
    out = {}
    for old, new in commits.items():
        old = old.lower()
        if not FULL_SHA.fullmatch(old):
            die(f"{path}: key is not a full SHA: {old[:16]}")
        if new is not None:
            new = str(new).lower()
            if not FULL_SHA.fullmatch(new):
                die(f"{path}: value for {old[:12]} is not a full SHA")
        out[old] = new
    return out


def read_go_list(path):
    """The lines the author allows inside skipped files: one 'file:line' per line; blank and '#' lines are ignored."""
    if not path:
        return set()
    out = set()
    for raw in Path(path).read_text(encoding="utf-8").splitlines():
        text = raw.strip()
        if not text or text.startswith("#"):
            continue
        name, _, number = text.rpartition(":")
        if not name or not number.isdigit():
            die(f"{path}: not a 'file:line' entry: {text}")
        out.add((name, int(number)))
    return out


def path_of(core):
    """Repository path of a GitHub link: the text after the SHA, without anchor or query. The anchor and the query are
    cut from the raw text first, so an encoded %23 (#) or %3F (?) stays inside the path."""
    raw = core.decode("utf-8", "replace").lstrip("/")
    return urllib.parse.unquote(re.split(r"[#?]", raw, maxsplit=1)[0]).rstrip("/")


class Repo:
    def __init__(self, path):
        self.path = str(path)
        self.cache = {}
        self.shorts = {}
        self.batch = None  # one long-lived `git cat-file --batch-check` answers every name looked up here
        # a missing object is missing: a partial clone must not fetch it from its remote (it is not there either)
        self.env = dict(os.environ, GIT_NO_LAZY_FETCH="1")

    def run(self, *args):
        return subprocess.run(["git", "-C", self.path, *args], capture_output=True, text=True, env=self.env)

    def rev(self, spec):
        """Object id of a name (commit^{commit}, commit:path, ...), or None when it is missing or ambiguous."""
        if spec not in self.cache:
            name = spec.split(":", 1)[1] if ":" in spec else ""
            parts = name.split("/")
            # a relative path is not a path of the repository; git refuses it and would end the batch process
            if "\n" in spec or any(part in (".", "..") for part in parts):
                self.cache[spec] = None
            else:
                self.cache[spec] = self._ask(spec)
        return self.cache[spec]

    def _ask(self, spec):
        for _attempt in (1, 2):
            try:
                if self.batch is None or self.batch.poll() is not None:
                    self.batch = subprocess.Popen(["git", "-C", self.path, "cat-file", "--batch-check"],
                                                  stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                                  stderr=subprocess.DEVNULL, text=True, encoding="utf-8",
                                                  errors="surrogateescape", env=self.env)
                self.batch.stdin.write(spec + "\n")
                self.batch.stdin.flush()
                line = self.batch.stdout.readline()
                if not line:
                    raise OSError("the batch process ended")
                line = line.rstrip("\n")
                found = line.split(" ", 1)[0]
                ok = not line.endswith((" missing", " ambiguous")) and FULL_SHA.fullmatch(found) is not None
                return found if ok else None
            except (BrokenPipeError, OSError, ValueError):
                self.batch = None  # restart once; a second failure is a 'missing'
        return None

    def close(self):
        if self.batch is not None and self.batch.poll() is None:
            self.batch.stdin.close()
            self.batch.wait()
        self.batch = None

    def short(self, full, length):
        key = (full, length)
        if key not in self.shorts:
            r = self.run("rev-parse", f"--short={length}", full)
            found = r.stdout.strip() if r.returncode == 0 else ""
            self.shorts[key] = found or None
        return self.shorts[key]


class Blobs:
    """Contents of blobs, read in one long-lived `git cat-file --batch` process (--scan-rev)."""

    def __init__(self, path):
        self.proc = subprocess.Popen(["git", "-C", str(path), "cat-file", "--batch"], stdin=subprocess.PIPE,
                                     stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                                     env=dict(os.environ, GIT_NO_LAZY_FETCH="1"))

    def read(self, sha):
        self.proc.stdin.write(sha.encode() + b"\n")
        self.proc.stdin.flush()
        header = self.proc.stdout.readline().split()
        if len(header) != 3 or header[1] != b"blob":
            answer = b" ".join(header).decode("utf-8", "replace") or "no answer"
            die(f"cannot read blob {sha}: {answer}")
        size = int(header[2])
        data = self.proc.stdout.read(size)
        if len(data) != size or self.proc.stdout.read(1) != b"\n":
            die(f"short answer for blob {sha}")
        return data

    def close(self):
        if self.proc.poll() is None:
            self.proc.stdin.close()
            self.proc.wait()


class Relinker:
    def __init__(self, args):
        self.args = args
        self.t0 = time.time()
        self.report = load_commits(args.report)
        self.doc = json.loads(Path(args.report).read_text(encoding="utf-8"))
        self.gitlab = load_commits(args.gitlab_map) if args.gitlab_map else {}
        self.prev = load_commits(args.prev_map) if args.prev_map else None
        self.extra = load_commits(args.extra_map) if args.extra_map else {}  # rule 6: resolve_unmapped.py's output
        self.gl = Repo(args.gitlab_repo) if args.gitlab_repo else None
        report_n = str(self.doc.get("N") or "").lower()
        given = args.new_main.lower() if args.new_main else ""
        if given and report_n and given != report_n:
            die(f"N given ({given[:12]}) differs from the report's N ({report_n[:12]})")
        self.N = given or report_n
        if not FULL_SHA.fullmatch(self.N or ""):
            die("N must be a full 40-hex commit SHA: give it, or the report must hold it under N")
        # the commits the cut removed (keys of dropped_frontiers, and gone): their links need the GitLab map
        self.dropped = {str(x).lower() for x in (self.doc.get("dropped_frontiers") or {})}
        self.gone = {str(x).lower() for x in (self.doc.get("gone") or [])}
        self.old_main = args.old_main.lower()
        self.new = Repo(args.new_repo)
        top = self.new.run("rev-parse", "--show-toplevel")
        if top.returncode == 0 and top.stdout.strip():
            # the listing and the files are the whole checkout, even when the script starts in a subfolder
            self.new.path = top.stdout.strip()
        self.old = Repo(args.old_repo) if args.old_repo else None
        if self.new.rev(self.N + "^{commit}") is None:
            die(f"N is not a commit of {args.new_repo}")
        self.old_ok = bool(self.old and self.old.rev(self.old_main + "^{commit}"))
        self.keys = sorted({*self.report, *self.gitlab, *(self.prev or {}), *self.extra, self.old_main,
                            *self.dropped, *self.gone})
        self.new_values = {v for v in self.report.values() if v} | {self.N}
        self.rows = []
        self.edits = collections.defaultdict(list)
        self.scanned = {}  # the bytes each edited file had at the scan: written only if they are still the same
        self.skipped = collections.Counter()
        self.files_seen = 0
        self.binary = 0
        self.plain = collections.Counter()
        self.warnings = 0
        # the options added for speed and for the review of a dry run; the defaults apply to older callers' namespaces
        self.count_plain = bool(getattr(args, "count_plain", False))
        self.go = read_go_list(getattr(args, "go_list", None))
        self.previews = []
        self.preview_prefix = getattr(args, "preview_prefix", "LMX_blog/") if getattr(args, "preview", None) else None
        self.candidates = 0
        self.progress = open(args.progress, "w", encoding="utf-8") if getattr(args, "progress", None) else None
        self.scan_commit = None
        self.scan_path = None
        if getattr(args, "scan_rev", None):
            if getattr(args, "scan_dir", None):
                die("give --scan-rev or --scan-dir, not both")
            self.scan_path = str(getattr(args, "scan_repo", None) or self.new.path)
            found = subprocess.run(["git", "-C", self.scan_path, "rev-parse", "--verify", "-q",
                                    args.scan_rev + "^{commit}"], capture_output=True, text=True)
            if found.returncode != 0 or not FULL_SHA.fullmatch(found.stdout.strip()):
                die(f"--scan-rev {args.scan_rev} is not a commit of {self.scan_path}")
            self.scan_commit = found.stdout.strip()

    # --- SHA resolution -------------------------------------------------------------------

    def resolve(self, token):
        """Full SHA for a link's SHA (full or abbreviated): from the maps first, then the repositories."""
        i = bisect.bisect_left(self.keys, token)
        hits = []
        while i < len(self.keys) and self.keys[i].startswith(token) and len(hits) < 2:
            hits.append(self.keys[i])
            i += 1
        if len(hits) > 1:
            return None, "ambiguous"
        if hits:
            return hits[0], "ok"
        for repo in (self.new, self.old):
            if repo is None:
                continue
            full = repo.rev(token + "^{commit}")
            if full:
                return full.lower(), "ok"
        return None, "unknown"

    def decide(self, full):
        """(rule, target SHA, note) for a full SHA of a link."""
        if full == self.old_main:
            return "1", self.N, "old main -> N"
        if self.report.get(full):
            return "2", self.report[full], "report map"
        if full in self.new_values:
            return "0", full, "already new"
        if self.prev is not None and self.prev.get(full):
            mid = self.prev[full]
            if self.report.get(mid):
                return "3", self.report[mid], "11-Dec map, then report map"
            if self.gitlab.get(mid):
                return "4", self.gitlab[mid], "11-Dec map, cut: GitLab"
            return "5", None, "11-Dec map: cut and not in GitLab map"
        if self.gitlab.get(full):
            return "4", self.gitlab[full], "cut: GitLab"
        if self.extra.get(full):
            return "6", self.extra[full], "unique match by author date, author, e-mail and message (rule 6)"
        if full in self.report and self.report[full] is None:
            return "5", None, "cut: the report gives it no new SHA"
        if full in self.dropped or full in self.gone:
            return "5", None, "cut (dropped or gone) and not in GitLab map"
        if self.prev is None:
            return "5", None, "not in report or GitLab map; no --prev-map"
        return "5", None, "not in any map"

    # --- byte check of rule 1 -------------------------------------------------------------

    def path_verdict(self, kind, path):
        if self.old is None:
            return "no-old-repo"
        if not self.old_ok:
            return "old-commit-missing"
        if path == "":
            if kind != "tree":
                return "no-path"
            spec_old, spec_new = self.old_main + "^{tree}", self.N + "^{tree}"
        else:
            spec_old, spec_new = f"{self.old_main}:{path}", f"{self.N}:{path}"
        before = self.old.rev(spec_old)
        if before is None:
            return "absent-at-old"
        after = self.new.rev(spec_new)
        if after is None:
            return "absent-at-new"
        return "same" if before == after else "differs"

    def pair_verdict(self, old_sha, new_sha, path):
        """Rule 6's byte check: the file at the old commit and at its GitLab commit must be the same object."""
        if self.old is None or self.gl is None:
            return "no-repository"
        if self.old.rev(old_sha + "^{commit}") is None:
            return "old-commit-missing"
        if self.gl.rev(new_sha + "^{commit}") is None:
            return "new-commit-missing"
        if path == "":
            return "no-path"
        before = self.old.rev(f"{old_sha}:{path}")
        if before is None:
            return "absent-at-old"
        after = self.gl.rev(f"{new_sha}:{path}")
        if after is None:
            return "absent-at-new"
        return "same" if before == after else "differs"

    def short_text(self, target, token):
        if len(token) >= 40:
            return target
        found = self.new.short(target, len(token))
        if found is None:
            self.warnings += 1
            return target[: len(token)]
        return found

    @staticmethod
    def gitlab_bytes(head, kind, gl_full, core, tail):
        low = head.lower()
        scheme = b"https://" if low.startswith(b"https://") else (b"http://" if low.startswith(b"http://") else b"")
        return scheme + b"gitlab.com/michael0xf/lmx/-/" + kind.encode() + b"/" + gl_full.encode() + core + tail

    # --- scanning -------------------------------------------------------------------------

    def add_row(self, row):
        self.rows.append(row)
        if self.progress is not None and len(self.rows) % 1000 == 0:
            self.progress.write(f"{len(self.rows)} links, {time.time() - self.t0:.1f} s, at {row['file']}:{row['line']}\n")
            self.progress.flush()

    def scan_links(self, rel, data, skip, spans):
        line_at, line_pos = 1, 0  # line numbers are counted forward from the last match, not from the start each time
        for m in URL_RE.finditer(data):
            line_at += data.count(b"\n", line_pos, m.start())
            line_pos = m.start()
            spans.append((m.start("sha"), m.end("sha")))
            # a line the author allowed (--go-list) changes even in a skipped file
            link_skip = None if (skip and (rel, line_at) in self.go) else skip
            token = m.group("sha").decode().lower()
            head = m.group("head")
            gkind = (m.group("gkind") or b"raw").decode().lower()
            kind = "raw" if b"raw.githubusercontent" in head.lower() else gkind
            rest = m.group("rest")
            tail_match = TAIL_RE.search(rest)
            tail = tail_match.group(0) if tail_match else b""
            core = rest[: len(rest) - len(tail)]
            row = {"file": rel, "line": line_at, "kind": kind, "token": token,
                   "full": "", "rule": "", "check": "", "action": "", "target": "", "reason": ""}
            full, status = self.resolve(token)
            if status != "ok":
                row.update(rule="5", action="keep", reason=status)
                self.add_row(row)
                continue
            row["full"] = full
            rule, target, note = self.decide(full)
            if rule in ("2", "3") and self.new.rev(target + "^{commit}") is None:
                # a map value that is not a commit of the new repository must not be written into a link
                rule, target, note = "5", None, f"{note}: {target[:12]} is not a commit of the new repository"
            row.update(rule=rule, reason=note)
            if rule == "0":
                row.update(action="keep", target=full)
            elif rule == "5":
                row.update(action="keep")
            if rule in ("1", "2", "3", "4", "6") and target:
                if rule == "1":
                    # a bracket right after the link may belong to the path (the match stops before it): no check then
                    cut_risk = data[m.end():m.end() + 1] in (b"(", b"[")
                    row["check"] = "cut-path-risk" if cut_risk else self.path_verdict(kind, path_of(core))
                    row["reason"] = f"{note}; byte check {row['check']}"
                    allowed = row["check"] == "same"
                elif rule == "6":
                    cut_risk = data[m.end():m.end() + 1] in (b"(", b"[")
                    row["check"] = "cut-path-risk" if cut_risk else self.pair_verdict(full, target, path_of(core))
                    row["reason"] = f"{note}; byte check {row['check']}"
                    allowed = row["check"] == "same"
                else:
                    allowed = True
                if rule in ("4", "6"):
                    new_bytes = self.gitlab_bytes(head, kind, target, core, tail)
                else:
                    new_bytes = head + self.short_text(target, token).encode() + core + tail
                row["target"] = target
                if link_skip:
                    row["action"] = f"skip: {link_skip}"
                elif not allowed:
                    row["action"] = "blocked"
                elif new_bytes == data[m.start():m.end()]:
                    row["action"] = "same"
                else:
                    row["action"] = "change"
                    self.edits[rel].append((m.start(), m.end(), new_bytes))
                if self.preview_prefix is not None and rel.startswith(self.preview_prefix):
                    line_start = data.rfind(b"\n", 0, m.start()) + 1
                    line_end = data.find(b"\n", m.end())
                    line_end = len(data) if line_end < 0 else line_end
                    self.previews.append((rel, line_at, data[line_start:line_end], m.start() - line_start,
                                          m.end() - line_start, new_bytes, allowed, row["action"], rule, target,
                                          row["check"]))
            elif rule in ("0", "5"):
                if link_skip:
                    row["action"] = f"skip: {link_skip}"
            self.add_row(row)

    def scan_pins(self, rel, data, spans):
        pattern = PINS.get(rel)
        if not pattern:
            return
        line_at, line_pos = 1, 0
        for m in re.finditer(pattern, data):
            line_at += data.count(b"\n", line_pos, m.start())
            line_pos = m.start()
            sha = m.group("sha").decode()
            spans.append((m.start("sha"), m.end("sha")))
            row = {"file": rel, "line": line_at, "kind": "pin", "token": sha,
                   "full": sha, "rule": "", "check": "", "action": "", "target": "", "reason": ""}
            if sha == self.old_main:
                verdict, detail = self.pin_verdict(data)
                row.update(rule="1", check=verdict, reason=f"pin: {detail}")
                if verdict == "changed":
                    row.update(action="change", target=self.N)
                    self.edits[rel].append((m.start("sha"), m.end("sha"), self.N.encode()))
                else:
                    row["action"] = "blocked" if verdict == "blocked" else "keep"
            else:
                row.update(rule="0" if sha == self.N else "5", action="keep", reason="pin at another SHA")
            self.add_row(row)

    def pin_verdict(self, data):
        if self.old is None:
            return "blocked", "no --old-repo"
        if not self.old_ok:
            return "blocked", "old commit missing in --old-repo"
        candidates = set()
        for literal in PIN_PATH_LITERAL.findall(data):
            text = literal.decode("utf-8", "replace")
            if "/" not in text and "." not in text:
                continue
            # a string that is a path at the old commit or at N is a path the file names; a path that differs or is missing
            # on one side blocks the pin. Prose and code strings are neither, so they are not candidates.
            if self.old.rev(f"{self.old_main}:{text}") is None and self.new.rev(f"{self.N}:{text}") is None:
                continue
            candidates.add(text)
        if not candidates:
            if self.args.accept_pins_without_paths:
                return "changed", "no path to check (accepted by flag)"
            return "keep", "no repository path to check in this file"
        bad = []
        for text in sorted(candidates):
            verdict = self.path_verdict("blob", text)
            if verdict != "same":
                bad.append(f"{text} ({verdict})")
        if bad:
            return "blocked", f"{len(bad)} of {len(candidates)} paths differ: " + "; ".join(bad[:3])
        return "changed", f"{len(candidates)} paths the same"

    def listed_contents(self):
        """(path, bytes) for every regular file of the scan; bytes is None for a binary file. The files come from a
        commit's tree (--scan-rev), from a folder holding N's content (--scan-dir), or from the checkout."""
        if self.scan_commit:
            listing = subprocess.run(["git", "-C", self.scan_path, "ls-tree", "-r", "-z", self.scan_commit],
                                     capture_output=True, check=True).stdout
            blobs = Blobs(self.scan_path)
            try:
                for entry in listing.split(b"\0"):
                    if not entry:
                        continue
                    meta, _, raw = entry.partition(b"\t")
                    mode, kind, sha = meta.decode().split()
                    if kind != "blob" or mode == "120000":  # submodules and symbolic links are not files
                        continue
                    data = blobs.read(sha)
                    yield raw.decode("utf-8", "surrogateescape"), (None if b"\0" in data[:BINARY_HEAD] else data)
            finally:
                blobs.close()
            return
        scan_dir = getattr(self.args, "scan_dir", None)
        if scan_dir:
            listing = subprocess.run(["git", "-C", self.new.path, "ls-tree", "-r", "--name-only", "-z", self.N],
                                     capture_output=True, check=True).stdout
            base = Path(scan_dir)
        else:
            listing = subprocess.run(["git", "-C", self.new.path, "ls-files", "-z"], capture_output=True, check=True).stdout
            base = Path(self.new.path)
        for raw in listing.split(b"\0"):
            if not raw:
                continue
            rel = raw.decode("utf-8", "surrogateescape")
            path = base / rel
            if path.is_symlink() or not path.is_file():
                continue
            with path.open("rb") as stream:
                head = stream.read(BINARY_HEAD)  # binary files are recognised by their first bytes
                if b"\0" in head:
                    yield rel, None
                    continue
                data = head + stream.read()
            yield rel, data

    def scan_all(self):
        for rel, data in self.listed_contents():
            self.files_seen += 1
            if data is None:
                self.binary += 1
                continue
            skip = skip_reason(rel)
            if skip:
                self.skipped[skip] += 1
            spans = []
            if rel in PINS or CANDIDATE in data.lower():
                self.candidates += 1
                self.scan_links(rel, data, skip, spans)
                if not skip:
                    self.scan_pins(rel, data, spans)
            if self.count_plain and not skip:
                starts = {start for start, _ in spans}
                plain = sum(1 for m in PLAIN_SHA_RE.finditer(data) if m.start() not in starts)
                if plain:
                    self.plain[rel] = plain
            if rel in self.edits:
                self.scanned[rel] = data

    # --- output ---------------------------------------------------------------------------

    def summary(self):
        a = self.args
        old_state = "not given" if self.old is None else ("commit present" if self.old_ok else "commit MISSING")
        print(f"N {self.N}")
        print(f"old main {self.old_main}: old repo {old_state}; new repo {a.new_repo}")
        print(f"maps: report {len(self.report)}, GitLab {len(self.gitlab)}, 11-Dec "
              f"{'not given' if self.prev is None else len(self.prev)}")
        scanned_from = f"commit {self.scan_commit[:12]} of {self.scan_path}" if self.scan_commit else (
            "folder" if getattr(a, "scan_dir", None) else "checkout")
        print(f"files: {self.files_seen} tracked, binary {self.binary}; skipped: "
              + (", ".join(f"{k} {v}" for k, v in self.skipped.most_common()) or "none")
              + f"; read from {scanned_from}")
        print(f"text files searched for links: {self.candidates} (containing michael0xf/LMX, or a pinned file)")
        links = [r for r in self.rows if r["kind"] != "pin"]
        pins = [r for r in self.rows if r["kind"] == "pin"]
        kinds = collections.Counter(r["kind"] for r in links)
        print(f"URL links: {len(links)}; by kind: " + ", ".join(f"{k} {v}" for k, v in sorted(kinds.items())))
        table = collections.Counter((r["rule"] or "-", r["action"] or "-") for r in links)
        print("rule / action:")
        for (rule, action), count in sorted(table.items()):
            print(f"  rule {rule:>2}  {action:<28} {count}")
        checks = collections.Counter(r["check"] for r in links if r["rule"] == "1")
        if checks:
            print("rule 1 byte check: " + ", ".join(f"{k} {v}" for k, v in checks.most_common()))
        unresolved = collections.defaultdict(list)
        for r in links:
            if r["rule"] == "5":
                unresolved[r["token"]].append(r)
        print(f"rule 5 (found nowhere): {sum(len(v) for v in unresolved.values())} links, "
              f"{len(unresolved)} SHAs")
        for token, items in sorted(unresolved.items(), key=lambda kv: -len(kv[1]))[:60]:
            first = items[0]
            print(f"  {token} x{len(items)}  e.g. {first['file']}:{first['line']}  ({first['reason']})")
        print(f"pinned places: {len(pins)}")
        for r in pins:
            print(f"  {r['file']}:{r['line']} rule {r['rule']} {r['action']}: {r['reason']}")
        files_changed = collections.Counter()
        for rel, items in self.edits.items():
            files_changed[rel] = len(items)
        print(f"files to change: {len(self.edits)}; links and pins to change: {sum(files_changed.values())}")
        for rel, count in files_changed.most_common(12):
            print(f"  {count:>6}  {rel}")
        if self.count_plain:
            plain_total = sum(self.plain.values())
            print(f"plain-text SHAs kept (not links, not pins): {plain_total} in {len(self.plain)} files")
            for rel, count in self.plain.most_common(8):
                print(f"  {count:>6}  {rel}")
        else:
            print("plain-text SHAs: not counted (add --count-plain)")
        if self.warnings:
            print(f"warnings: {self.warnings} short SHA(s) could not be abbreviated in the new repository")

    def write_tsv(self, path):
        columns = ["file", "line", "kind", "token", "full", "rule", "check", "action", "target", "reason"]
        with open(path, "w", encoding="utf-8") as out:
            out.write("\t".join(columns) + "\n")
            for r in self.rows:
                out.write("\t".join(str(r.get(c, "")).replace("\t", " ") for c in columns) + "\n")
        print(f"decisions written: {path} ({len(self.rows)} rows)")

    def write_preview(self, path):
        """For each line that holds a link under the preview prefix: the line before, and the line after the change --write
        would make (a change counts as allowed here whether or not the file is skipped, so the review sees it)."""
        groups = collections.OrderedDict()
        for rel, line_at, line, start, end, new_bytes, allowed, action, rule, target, check in self.previews:
            groups.setdefault((rel, line_at), {"line": line, "links": []})["links"].append(
                (start, end, new_bytes, allowed, action, rule, target, check))
        with open(path, "w", encoding="utf-8") as out:
            for (rel, line_at), group in groups.items():
                line = group["line"]
                links = sorted(group["links"], key=lambda item: item[0])
                after = line
                for start, end, new_bytes, allowed, action, rule, target, check in reversed(links):
                    if allowed and new_bytes != line[start:end]:
                        after = after[:start] + new_bytes + after[end:]
                out.write(f"== {rel}:{line_at}  ({len(links)} link(s) on this line)\n")
                out.write(f"before: {line.decode('utf-8', 'replace')}\n")
                out.write(f"after:  {after.decode('utf-8', 'replace')}\n")
                for start, end, new_bytes, allowed, action, rule, target, check in links:
                    changes = allowed and new_bytes != line[start:end]
                    shown = new_bytes if changes else line[start:end]
                    out.write(f"  rule {rule}: {line[start:end].decode('utf-8', 'replace')} -> "
                              f"{shown.decode('utf-8', 'replace')}  [{'changes' if changes else 'no change'}; "
                              f"row action: {action}; check: {check or '-'}; target: {target[:12] if target else '-'}]\n")
                out.write("\n")
        print(f"preview written: {path} ({len(groups)} lines, {len(self.previews)} links)")

    def apply(self):
        if self.scan_commit or getattr(self.args, "scan_dir", None):
            die("--write changes the checkout itself; drop --scan-rev and --scan-dir (their files are not the checkout's)")
        if not self.edits:
            print("nothing to write")
            return
        # a file that changed after the scan (an edit, or a commit that took new text) would take the offsets of old text
        moved = [rel for rel in self.edits if (Path(self.new.path) / rel).read_bytes() != self.scanned.get(rel)]
        if moved:
            print("STOP: these files changed after the scan; nothing was written; scan again:", file=sys.stderr)
            for rel in moved[:50]:
                print(f"  {rel}", file=sys.stderr)
            sys.exit(3)
        if not self.args.allow_dirty:
            status = self.new.run("status", "--porcelain", "-z", "--no-renames", "--untracked-files=no").stdout
            dirty = {entry[3:] for entry in status.split("\0") if len(entry) > 3}
            clash = sorted(rel for rel in self.edits if rel in dirty)
            if clash:
                print("STOP: these files have uncommitted changes in this checkout; nothing was written:",
                      file=sys.stderr)
                for rel in clash[:50]:
                    print(f"  {rel}", file=sys.stderr)
                sys.exit(3)
        for rel, items in sorted(self.edits.items()):
            path = Path(self.new.path) / rel
            data = path.read_bytes()
            for start, end, new_bytes in sorted(items, reverse=True):
                data = data[:start] + new_bytes + data[end:]
            temp = path.with_name(path.name + ".relink-tmp")
            temp.write_bytes(data)
            os.chmod(temp, path.stat().st_mode & 0o777)
            os.replace(temp, path)
        print(f"written: {len(self.edits)} files, {sum(len(v) for v in self.edits.values())} links and pins")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("report", type=Path, help="REPORT.json of rewrite.py (key 'commits')")
    parser.add_argument("new_main", nargs="?", default="",
                        help="N: the new main commit, full SHA (default: the report's key N)")
    parser.add_argument("--write", action="store_true", help="change the files (default: count only)")
    parser.add_argument("--gitlab-map", type=Path, help="REPORT2.json: old -> new on the GitLab branch (rule 4)")
    parser.add_argument("--prev-map", type=Path, help="received-report.json of 11 December (rule 3)")
    parser.add_argument("--old-repo", type=Path, help="repository holding the old main (byte check of rule 1)")
    parser.add_argument("--new-repo", type=Path, default=Path("."), help="repository of the new main")
    parser.add_argument("--old-main", default=OLD_MAIN, help="the old main commit (default: %(default)s)")
    parser.add_argument("--report-tsv", type=Path, help="write every decision to this TSV file")
    parser.add_argument("--accept-pins-without-paths", action="store_true",
                        help="change a pinned SHA even when its file names no repository path")
    parser.add_argument("--allow-dirty", action="store_true", help="write even if a file has uncommitted changes")
    parser.add_argument("--scan-dir", type=Path,
                        help="read the content of N's files from this folder (list from N's tree); dry runs only")
    parser.add_argument("--scan-rev", help="read the files from this commit's tree (no checkout, no extraction)")
    parser.add_argument("--scan-repo", type=Path, help="repository that holds --scan-rev (default: --new-repo)")
    parser.add_argument("--extra-map", type=Path,
                        help="rule 6: old -> new GitLab SHA for the commits no map knows (resolve_unmapped.py)")
    parser.add_argument("--gitlab-repo", type=Path,
                        help="the GitLab full-history repository: the byte check of rule 6 reads its trees")
    parser.add_argument("--count-plain", action="store_true",
                        help="count the plain-text SHAs too (slower; without it the summary says so)")
    parser.add_argument("--go-list", type=Path, help="'file:line' lines inside skipped files that may change")
    parser.add_argument("--preview", type=Path, help="write the line before and after each link under --preview-prefix")
    parser.add_argument("--preview-prefix", default="LMX_blog/",
                        help="the files --preview covers (default: %(default)s)")
    parser.add_argument("--progress", type=Path, help="write a line every 1000 links with the elapsed seconds")
    args = parser.parse_args(argv)
    relinker = Relinker(args)
    relinker.scan_all()
    relinker.summary()
    if args.report_tsv:
        relinker.write_tsv(args.report_tsv)
    if args.preview:
        relinker.write_preview(args.preview)
    if args.write:
        relinker.apply()
    else:
        print("dry run: nothing was written (add --write to change the files)")
    elapsed = time.time() - relinker.t0
    if relinker.progress is not None:
        relinker.progress.write(f"done: {len(relinker.rows)} links in {elapsed:.1f} s\n")
        relinker.progress.close()
    print(f"elapsed {elapsed:.1f} s")
    for repo in (relinker.new, relinker.old, relinker.gl):
        if repo is not None:
            repo.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
