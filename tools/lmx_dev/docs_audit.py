"""Read-only document checks with independent findings and saved continuations."""
from __future__ import annotations

import difflib
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from threading import Event
import time
import uuid

from .process import execute
from .server_state import relative_paths
from .spec import sections


GENERATED = {f"docs/spec/LMX_{kind}.{lang}.md": f"provenance/{source}"
             for kind, source in (("semantics", "semantics-book.md"), ("grammar", "grammar.json"))
             for lang in ("ru", "en")}
DOC_ROOTS = ("docs/", "html/", "provenance/", "design/", "steps/", "LMX_blog/")
DOC_SUFFIXES = {".md", ".json", ".txt", ".yml", ".yaml", ".html"}


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def write_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


class DocsAudit:
    def __init__(self, root: Path, catalogue: Path | None = None):
        self.root = root.resolve()
        self.catalogue = catalogue or self.root / "tools/lmx_dev/catalogue.json"
        self.output = self.root / "build2/lmx_dev/docs-checks"
        if not self.output.resolve().is_relative_to(self.root / "build2/lmx_dev"):
            raise ValueError("Document reports must stay under build2/lmx_dev")

    @staticmethod
    def environment() -> dict:
        return dict(os.environ, GIT_NO_LAZY_FETCH="1", GIT_OPTIONAL_LOCKS="0",
                    PYTHONDONTWRITEBYTECODE="1")

    def path(self, value: str) -> Path:
        path = (self.root / value).resolve()
        if not path.is_relative_to(self.root) or path.is_relative_to(self.root / "build2"):
            raise ValueError("Document inputs must be repository files outside build2")
        if not path.is_file():
            raise ValueError("Document input does not exist: " + value)
        return path

    def selected_files(self, files: list[str]) -> list[str]:
        if files:
            return sorted({self.path(name).relative_to(self.root).as_posix() for name in files})
        result = subprocess.run(["git", "-C", str(self.root), "ls-files", "--cached", "--others",
                                 "--exclude-standard", "-z"], stdin=subprocess.DEVNULL,
                                capture_output=True, timeout=30, env=self.environment())
        top = subprocess.run(["git", "-C", str(self.root), "rev-parse", "--show-toplevel"],
                             stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=10,
                             env=self.environment())
        own_git = top.returncode == 0 and Path(top.stdout.strip()).resolve() == self.root
        if result.returncode == 0 and own_git:
            candidates = [os.fsdecode(part) for part in result.stdout.split(b"\0") if part]
        else:
            candidates = [path.relative_to(self.root).as_posix() for path in self.root.rglob("*")
                          if path.is_file() and not set(path.relative_to(self.root).parts) & {".git", "build2"}]
        names = sorted({name for name in candidates
                        if Path(name).suffix.lower() in DOC_SUFFIXES
                        and (name.startswith(DOC_ROOTS) or "/" not in name)})
        # Verbatim imported source snapshots have an explicit -text attribute.
        # Preserve the same exemption as check_docs, including their BOM/CR bytes.
        attr = subprocess.run(["git", "-C", str(self.root), "check-attr", "-z", "--stdin", "text"],
                              input=b"".join(os.fsencode(name) + b"\0" for name in names),
                              capture_output=True, timeout=30, env=self.environment())
        exempt = set()
        if attr.returncode == 0 and own_git:
            values = attr.stdout.split(b"\0")
            exempt = {os.fsdecode(values[i]) for i in range(0, len(values) - 2, 3)
                      if values[i + 2] == b"unset"}
        return [name for name in names if name not in exempt]

    def snapshot(self, selected: list[str]) -> str:
        watched = set(selected) | set(GENERATED) | set(GENERATED.values())
        watched.update({"docs/spec/ARCHIVE_MANIFEST.json", "tools/lmx_dev/catalogue.json",
                        "tools/check_docs.py", "tools/build_docs.py", "tools/build_semantics.py",
                        "docs/spec/tools/verify_documentation.py"})
        watched.update(path.relative_to(self.root).as_posix()
                       for path in (self.root / "tools/lmx_dev").glob("*.py"))
        content = {}
        for name in sorted(watched):
            path = self.root / name
            content[name] = sha(path.read_bytes()) if path.is_file() else None
        changes = subprocess.run(["git", "-C", str(self.root), "diff", "--no-ext-diff", "--binary", "HEAD", "--"],
                                 stdin=subprocess.DEVNULL, capture_output=True, timeout=30,
                                 env=self.environment())
        content["gitWorkingChanges"] = sha(changes.stdout) if changes.returncode == 0 else None
        return sha(json.dumps(content, sort_keys=True, separators=(",", ":")).encode())

    def command(self, name: str, argv: list[str], run: Path, cancel: Event) -> dict:
        log = run / (name + ".log")
        started = time.monotonic()
        # check_docs.py reads every tracked file: 70-185 s on this machine under load, so the limit is not 180 s
        state, code = execute(argv, self.root, self.environment(),
                              log, 600, cancel, 0)
        raw = log.read_text(encoding="utf-8", errors="replace") if log.is_file() else ""
        lines = raw.splitlines()
        useful = [line for line in lines if line.strip() and not line.startswith(" ")]
        locations = re.findall(r'File "([^"]+)", line (\d+)', raw)
        location = {"file": relative_paths(locations[-1][0], self.root), "line": int(locations[-1][1])} \
            if locations else None
        return {"name": name, "status": "pass" if state == "completed" and code == 0 else "fail",
                "execution": state, "exitCode": code, "durationSeconds": round(time.monotonic() - started, 3),
                "command": relative_paths(argv, self.root), "log": log.relative_to(self.root).as_posix(),
                "logSha256": sha(log.read_bytes()) if log.is_file() else None,
                "firstLines": [line.replace(str(self.root) + os.sep, "") for line in useful[:8]],
                "failureLocation": location, "logTruncated": len(useful) > 8}

    def generated_checks(self, run: Path, cancel: Event) -> tuple[list[dict], list[dict]]:
        checks, items = [], []
        for kind in ("semantics", "grammar"):
            output = run / f"{kind}-render.json"
            check = self.command("render-" + kind,
                                 [sys.executable, "-B", str(Path(__file__).with_name("doc_render_worker.py")),
                                  str(self.root), kind, str(output)], run, cancel)
            check["source"] = "provenance/semantics-book.md" if kind == "semantics" else "provenance/grammar.json"
            if output.is_file():
                rendered = json.loads(output.read_bytes())
                if rendered.get("result") != "passed":
                    items.append({"check": check["name"], "status": "fail", "file": check["source"],
                                  "line": 1, "message": rendered.get("message", "The document renderer refused its source")})
                for name, expected in rendered.get("outputs", {}).items():
                    target = self.root / name
                    actual = target.read_text(encoding="utf-8") if target.is_file() else ""
                    if actual != expected:
                        check["status"] = "fail"
                        left, right = actual.splitlines(), expected.splitlines()
                        position = next((i for i, pair in enumerate(zip(left, right)) if pair[0] != pair[1]),
                                        min(len(left), len(right)))
                        delta = list(difflib.unified_diff(left, right, fromfile=name,
                                                        tofile="rendered from " + check["source"], n=2))
                        items.append({"check": check["name"], "status": "fail", "file": name,
                                      "line": position + 1, "source": check["source"],
                                      "message": "Generated document differs from its source; edit the source, not this file.",
                                      "diff": "\n".join(delta[:18]), "diffTruncated": len(delta) > 18})
            checks.append(check)
        return checks, items

    def manifest_check(self) -> tuple[dict, list[dict]]:
        name = "docs/spec/ARCHIVE_MANIFEST.json"
        manifest = self.root / name
        items = []
        try:
            manifest_text = manifest.read_text(encoding="utf-8")
            data = json.loads(manifest_text)
            records = data["files"]
            if not isinstance(records, list):
                raise ValueError("Manifest files must be a list")
            seen = set()
            for row in records:
                relative = row["path"]
                path = (manifest.parent / relative).resolve()
                if not path.is_relative_to(manifest.parent) or relative in seen:
                    raise ValueError("Manifest contains an escaping or repeated path: " + relative)
                seen.add(relative)
                present = path.is_file()
                raw = path.read_bytes() if present else b""
                actual_hash = sha(raw) if present else None
                expected_size = row.get("bytes", row.get("size"))
                if not present or actual_hash != row.get("sha256") or len(raw) != expected_size:
                    spelling = json.dumps(relative, ensure_ascii=False)
                    line = next((n for n, text in enumerate(manifest_text.splitlines(), 1)
                                 if re.search(r'"path"\s*:\s*' + re.escape(spelling), text)), 1)
                    items.append({"check": "manifest", "status": "fail", "file": name, "line": line,
                                  "target": path.relative_to(self.root).as_posix(),
                                  "message": "Archive manifest entry is missing or stale",
                                  "expectedSha256": row.get("sha256"), "actualSha256": actual_hash,
                                  "expectedBytes": expected_size, "actualBytes": len(raw) if present else None})
            return {"name": "manifest", "status": "fail" if items else "pass",
                    "entries": len(records), "staleEntries": len(items)}, items
        except (OSError, ValueError, KeyError, TypeError) as error:
            return {"name": "manifest", "status": "fail", "entries": None}, [
                {"check": "manifest", "status": "fail", "file": name, "line": 1, "message": str(error)}]

    def catalogue_check(self, files: list[str], budget: int) -> tuple[dict, list[dict]]:
        items, cache, failures = [], {}, 0
        try:
            config = json.loads(self.catalogue.read_bytes())
            for rule in config["rules"]:
                name, _, anchor = rule["source"].partition("#")
                if files and name not in files:
                    continue
                row = {"check": "catalogue", "ruleId": rule["id"], "file": name, "anchor": anchor}
                try:
                    if name not in cache:
                        path = self.path(name)
                        parsed = sections(path, name, config["documents"][name])
                        mapping = {entry["source"]["anchor"]: entry for entry in parsed}
                        if len(mapping) != len(parsed):
                            raise ValueError("Duplicate Markdown anchors")
                        cache[name] = mapping
                    entry = cache[name][anchor]
                    declared = rule.get("budget", budget)
                    if not isinstance(declared, int) or isinstance(declared, bool) or not 500 <= declared <= 80000:
                        raise ValueError("Rule budget must be 500..80000 characters")
                    length = len(entry["text"])
                    row.update(status="pass" if length <= declared else "fail", line=entry["source"]["lineStart"],
                               endLine=entry["source"]["lineEnd"], sectionHash=entry["sectionHash"],
                               characters=length, budget=declared, budgetSource="rule" if "budget" in rule else "request",
                               defaultReplyBudget=2600, defaultReplyStatus="sectionTooLarge" if length > 2600 else "found",
                               truncated=False,
                               continuation={"topic": rule["id"], "max_chars": length} if length > 2600 else None)
                    if length > declared:
                        row["message"] = "The exact section exceeds its declared response budget"
                except (OSError, ValueError, KeyError) as error:
                    row.update(status="fail", line=1, message="Catalogue rule cannot be resolved: " + str(error))
                failures += row["status"] == "fail"
                items.append(row)
            return {"name": "catalogue", "status": "fail" if failures else "pass",
                    "rules": len(items), "failedRules": failures,
                    "largerReplyBudgetRequired": sum(row.get("defaultReplyStatus") == "sectionTooLarge" for row in items)}, items
        except (OSError, ValueError, KeyError) as error:
            return {"name": "catalogue", "status": "fail"}, [
                {"check": "catalogue", "status": "fail", "file": "tools/lmx_dev/catalogue.json",
                 "line": 1, "message": str(error)}]

    def byte_check(self, selected: list[str]) -> tuple[dict, list[dict]]:
        items = []
        for name in selected:
            path = self.root / name
            if not path.is_file():
                items.append({"check": "bytes", "status": "fail", "file": name, "line": 1,
                              "message": "Tracked document is missing from the working tree"})
                continue
            raw = path.read_bytes()
            if raw.startswith((b"\xef\xbb\xbf", b"\xff\xfe", b"\xfe\xff")):
                items.append({"check": "bytes", "status": "fail", "file": name, "line": 1, "column": 1,
                              "message": "Byte order mark in an authored document"})
            for line_number, line in enumerate(raw.split(b"\n"), 1):
                for column, value in enumerate(line, 1):
                    if value < 32 and value != 9:
                        items.append({"check": "bytes", "status": "fail", "file": name, "line": line_number,
                                      "column": column, "byte": value,
                                      "message": "CR byte; authored documents use LF" if value == 13
                                                 else "Control byte in an authored document"})
                        break
        return {"name": "bytes", "status": "fail" if items else "pass",
                "files": len(selected), "findings": len(items)}, items

    def page(self, report: dict, offset: int, limit: int) -> dict:
        result = {key: value for key, value in report.items() if key != "items"}
        rows = report["items"]
        result.update(items=rows[offset:offset + limit], offset=offset, totalItems=len(rows),
                      truncated=offset + limit < len(rows),
                      nextOffset=offset + limit if offset + limit < len(rows) else None)
        result["continuation"] = {"report_id": report["reportId"], "offset": result["nextOffset"], "limit": limit} \
            if result["truncated"] else None
        return result

    def run(self, files: list[str] | None = None, budget: int = 2600, offset: int = 0,
            limit: int = 100, report_id: str = "", cancel: Event | None = None) -> dict:
        if not isinstance(budget, int) or isinstance(budget, bool) or not 500 <= budget <= 80000:
            raise ValueError("budget must be 500..80000 characters")
        if not 0 <= offset or not 1 <= limit <= 200:
            raise ValueError("offset must be nonnegative; limit must be 1..200")
        if report_id:
            if not re.fullmatch(r"[0-9]{8}-[0-9]{6}-[0-9a-f]{12}", report_id):
                raise ValueError("Invalid documentation report ID")
            saved = (self.output / report_id / "report.json").resolve()
            if not saved.is_relative_to(self.output.resolve()):
                raise ValueError("Saved report path escapes the report directory")
            report = json.loads(saved.read_bytes())
            return self.page(report, offset, limit)
        files = files or []
        selected = self.selected_files(files)
        explicit = [self.path(name).relative_to(self.root).as_posix() for name in files]
        cancel = cancel or Event()
        before = self.snapshot(selected)
        run = self.output / (time.strftime("%Y%m%d-%H%M%S-") + uuid.uuid4().hex[:12])
        run.mkdir(parents=True)
        checks, items = [], []
        commands = [
            ("check_docs", [sys.executable, "-B", str(self.root / "tools/check_docs.py")]),
            ("build_semantics", [sys.executable, "-B", str(self.root / "tools/build_semantics.py"), "--check"]),
            ("verify_documentation", [sys.executable, "-B", str(self.root / "docs/spec/tools/verify_documentation.py"),
                                      "--report", str(run / "verify-documentation.json")]),
        ]
        for name, argv in commands:
            checks.append(self.command(name, argv, run, cancel))
        verification = run / "verify-documentation.json"
        if verification.is_file():
            details = json.loads(verification.read_bytes())
            for error in details.get("errors", []):
                location = error.get("details", {})
                text = location.get("location", "") if isinstance(location, dict) else str(location)
                line = re.search(r"\bline (\d+)", text)
                items.append({"check": "verify_documentation", "status": "fail",
                              "file": "docs/spec/" + error.get("path", ""),
                              "line": int(line[1]) if line else 1, "code": error.get("check"),
                              "message": "Documentation validation failed", "details": location})
        generated, differences = self.generated_checks(run, cancel)
        checks.extend(generated)
        items.extend(differences)
        for check, findings in (self.manifest_check(), self.catalogue_check(explicit, budget), self.byte_check(selected)):
            checks.append(check)
            items.extend(findings)
        for name in explicit:
            if name in GENERATED:
                items.append({"check": "generated-source", "status": "warning", "file": name,
                              "line": 1, "source": GENERATED[name],
                              "message": "Edit the source, not this file; regenerate the document from its source."})
        items.sort(key=lambda row: {"fail": 0, "warning": 1, "pass": 2}.get(row["status"], 3))
        for check in checks:
            findings = [row for row in items if row["check"] == check["name"] and row["status"] == "fail"]
            if findings:
                check["firstFindings"] = [{key: value for key, value in row.items()
                                            if key in {"file", "line", "column", "message", "source", "target", "ruleId"}}
                                           for row in findings[:3]]
        after = self.snapshot(selected)
        stale = before != after
        passed = all(check["status"] == "pass" for check in checks)
        report = {"format": "lmx-document-edit-check-1", "operation": "check_docs_edit",
                  "result": "indeterminate" if stale or cancel.is_set() else "passed" if passed else "rejected",
                  "execution": "cancelled" if cancel.is_set() else "completed", "stale": stale,
                  "revisionBefore": before, "revisionAfter": after, "reportId": run.name,
                  "report": (run / "report.json").relative_to(self.root).as_posix(),
                  "files": explicit, "byteFileCount": len(selected), "budget": budget,
                  "executesProgram": False, "takesMachineLock": False,
                  "checks": checks, "items": items}
        write_json(run / "report.json", report)
        return self.page(report, offset, limit)
