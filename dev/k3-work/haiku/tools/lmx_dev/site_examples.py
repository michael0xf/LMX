#!/usr/bin/env python3
"""The examples of the site through the native syntax checker of the cycle, in one start.

Every ```lmx block of html/**/*.en.md, and of every html/**/*.ru.md that has no .en.md twin, is one source (the same fences as
doc_examples.blocks: closed, lmx only; the pages are chosen by that rule, not by name). They are
written to a folder under /tmp, and the native checker runs once over all of them (the binary takes the files as arguments,
as syntax_many_wsl.sh runs it). Stdlib only; the daily cycle runs it in the clone, inside WSL.

Usage: python3 tools/lmx_dev/site_examples.py [--clone DIR] [--binary PATH] [--pin PIN_JSON | --expect-sha256 HEX]
                                              [--pages PAGE ...]

Output: one line for the site, «examples of the site: N blocks, accepted A, not written yet U (by form: K "form"; ...),
refused R», then one line for each refused block: «refused: FILE:LINE: MESSAGE» (LINE is the block's first line in the file
plus the checker's line in the block, counted as doc_examples counts). A run that cannot count prints one line,
«examples of the site: not run (REASON)», and exits 2. Exit 0 where the count ran, refusals or not.
A form the Reader does not write yet is not a refusal; it is counted by form.
"""

import argparse
import hashlib
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

LANGUAGES = ("lmx",)
OPENING = re.compile(r"^ {0,3}(`{3,}|~{3,})\s*([^\s`]*)[^\n]*$")
DIAGNOSTIC = re.compile(r"^(\d+):(\d+): (.*)$")
RESULT_HEAD = re.compile(r"^### (\d+) (-?\d+)$")
PRODUCER_LINE = "producer: "
NOT_WRITTEN_PREFIX = "form not written yet: "
NOT_WRITTEN_CODE = 3
REFUSED_CODE = 2
DEFAULT_BINARY = "/opt/apps/lmx-syntax/syntax_check_kernel3"


def not_run(reason):
    print("examples of the site: not run (" + " ".join(str(reason).split()) + ")")
    return 2


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def fences(text, source):
    """The closed ```lmx blocks of a page: (the page's name, the number of the body's first line, the body)."""
    found, fence, body, start = [], None, [], 0
    for number, line in enumerate(text.splitlines(keepends=True), 1):
        if fence is not None:
            if re.match(r"^ {0,3}" + re.escape(fence[0]) + r"{" + str(fence[1]) + r",}\s*$", line):
                if fence[2] in LANGUAGES:
                    found.append((source, start, "".join(body)))
                fence, body = None, []
            else:
                body.append(line)
            continue
        opening = OPENING.match(line)
        if opening:
            fence = (opening[1][0], len(opening[1]), opening[2].lower())
            start, body = number + 1, []
    return found


def pages(clone, only):
    """The site's pages: every html/**/*.en.md, and every html/**/*.ru.md that has no .en.md twin (a rule, not a list of names)."""
    if only:
        return [clone / name for name in only]
    found = set((clone / "html").rglob("*.en.md"))
    for ru in (clone / "html").rglob("*.ru.md"):
        if not ru.with_name(ru.name[: -len(".ru.md")] + ".en.md").is_file():
            found.add(ru)
    return sorted(found, key=lambda path: path.relative_to(clone).as_posix())


def main():
    parser = argparse.ArgumentParser(description="The examples of the site through the native syntax checker, in one start.")
    parser.add_argument("--clone", default=".", help="the checkout (the folder that holds html/)")
    parser.add_argument("--binary", default=DEFAULT_BINARY, help="the native syntax checker the cycle built")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--pin", default=None, help="the pin of the checker (JSON, binarySha256); the binary must match it")
    group.add_argument("--expect-sha256", default=None, help="the SHA-256 the binary must have")
    parser.add_argument("--pages", nargs="*", default=None, help="only these pages, relative to the clone (a test)")
    args = parser.parse_args()

    clone = pathlib.Path(args.clone).resolve()
    binary = pathlib.Path(args.binary)
    if not binary.is_file():
        return not_run(f"no native syntax checker at {binary}")
    got = sha256_of(binary)
    want = args.expect_sha256
    if args.pin is not None:
        pin = pathlib.Path(args.pin)
        if not pin.is_file():
            return not_run(f"no pin of the checker at {pin}")
        try:
            want = json.loads(pin.read_text(encoding="utf-8"))["binarySha256"]
        except (ValueError, KeyError) as error:
            return not_run(f"the pin {pin} does not hold binarySha256: {error}")
    if want is not None and got != want.lower():
        return not_run(f"binary sha256 {got} differs from the pinned {want}")

    blocks = []
    for page in pages(clone, args.pages):
        if not page.is_file():
            return not_run(f"no page {page.relative_to(clone).as_posix() if page.is_relative_to(clone) else page}")
        blocks.extend(fences(page.read_text(encoding="utf-8-sig"), page.relative_to(clone).as_posix()))

    if not blocks:
        print("examples of the site: 0 blocks, accepted 0, not written yet 0, refused 0")
        return 0
    work = pathlib.Path(tempfile.mkdtemp(prefix="k3-coder-site.", dir="/tmp"))
    try:
        paths = []
        for number, (_, _, body) in enumerate(blocks, 1):
            path = work / f"f{number:06d}.lm2"
            path.write_bytes(body.encode("utf-8"))
            paths.append(str(path))
        done = subprocess.run([str(binary), *paths], capture_output=True, check=False)
    finally:
        shutil.rmtree(work, ignore_errors=True)

    results, current = [], None
    for raw in done.stdout.decode("utf-8", "replace").split("\n"):
        head = RESULT_HEAD.match(raw)
        if head:
            current = {"number": int(head[1]), "code": int(head[2]), "lines": []}
            results.append(current)
        elif current is not None and raw.strip():
            current["lines"].append(raw.rstrip("\r"))
    if [row["number"] for row in results] != list(range(1, len(blocks) + 1)):
        tail = (done.stderr or done.stdout).decode("utf-8", "replace").strip()[-200:]
        return not_run(f"the checker answered for {len(results)} of {len(blocks)} blocks, exit {done.returncode}: {tail}")

    accepted, not_written, unavailable = 0, 0, 0
    forms, refused = {}, []
    for (name, start, _), row in zip(blocks, results):
        diagnostics = [(int(m[1]), int(m[2]), m[3]) for m in
                       (DIAGNOSTIC.match(line) for line in row["lines"] if not line.startswith(PRODUCER_LINE)) if m]
        code = row["code"]
        if code == 0:
            accepted += 1
        elif code == REFUSED_CODE:
            line, _, message = diagnostics[0] if diagnostics else (1, 1, "refused")
            refused.append(f"refused: {name}:{start + line - 1}: {message}")
        elif code == NOT_WRITTEN_CODE:
            not_written += 1
            message = diagnostics[0][2] if diagnostics else NOT_WRITTEN_PREFIX + "unnamed form"
            form = message[len(NOT_WRITTEN_PREFIX):] if message.startswith(NOT_WRITTEN_PREFIX) else message
            forms[form] = forms.get(form, 0) + 1
        else:
            unavailable += 1

    summary = f"examples of the site: {len(blocks)} blocks, accepted {accepted}, not written yet {not_written}"
    if forms:
        summary += " (by form: " + "; ".join(f'{count} "{form}"' for form, count in
                                            sorted(forms.items(), key=lambda kv: (-kv[1], kv[0]))) + ")"
    summary += f", refused {len(refused)}"
    if unavailable:
        summary += f", unavailable {unavailable}"
    print(summary)
    for line in refused:
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
