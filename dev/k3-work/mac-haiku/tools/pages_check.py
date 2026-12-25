# dev/k3-work/mac-haiku/tools/pages_check.py (mac-haiku, 24 December 2026): the HTTP part of the check of one site. Read-only.
# For every row of a list written by pages_list.py (documents, static pages, pictures and the new .svg files) it fetches the path under
# the site root with curl and compares the bytes and sha256 with the expected blob of the commit. Rows of kind anchor are judged in
# the browser (see the table) and are not fetched here.
#
#   python3 -B dev/k3-work/mac-haiku/tools/pages_check.py <site root URL> <list TSV> <out TSV> [poll tries] [poll seconds]
#
# poll tries > 1: the first document (LMX_semantics.en.md) is polled until it matches, for a site that builds after the push.
import csv, hashlib, os, subprocess, sys, tempfile, time


def fetch(url):
    tmp = tempfile.mkstemp(prefix="pages-check-")[1]
    try:
        r = subprocess.run(["curl", "-sS", "-L", "--max-time", "300", "-o", tmp, "-w", "%{http_code}\t%{url_effective}\t%{content_type}",
                            url], capture_output=True, text=True)
        if r.returncode != 0:
            return {"http": "curl-error", "final": "", "type": "", "body": b"", "error": r.stderr.strip()[:120]}
        code, final, ctype = (r.stdout.split("\t") + ["", ""])[:3]
        return {"http": code, "final": final, "type": ctype, "body": open(tmp, "rb").read(), "error": ""}
    finally:
        os.unlink(tmp)


def main(argv):
    root, list_path, out_path = argv[0], argv[1], argv[2]
    tries = int(argv[3]) if len(argv) > 3 else 1
    seconds = int(argv[4]) if len(argv) > 4 else 60
    if not root.endswith("/"):
        root += "/"
    rows = [r for r in csv.DictReader(open(list_path, encoding="utf-8"), delimiter="\t")
            if r["kind"] in ("doc", "static", "image", "svg-new")]
    out_rows = []
    for row in rows:
        want_bytes, want_sha = int(row["bytes"]), row["sha256"]
        attempts, got = 0, None
        allowed = tries if row["id"].startswith("semantics_en") else 1
        while True:
            attempts += 1
            got = fetch(root + row["path"])
            body = got["body"]
            ok = got["http"] == "200" and len(body) == want_bytes and hashlib.sha256(body).hexdigest() == want_sha
            if ok or attempts >= allowed:
                break
            print(f"{time.strftime('%H:%M:%S')} {row['id']} attempt {attempts}: {got['http']} {len(body)} bytes; next in {seconds}s",
                  file=sys.stderr)
            time.sleep(seconds)
        verdict = "OK" if ok else ("DIFF" if got["http"] == "200" else f"HTTP {got['http']}")
        out_rows.append([row["id"], row["kind"], row["path"], got["http"], got["final"], got["type"], len(got["body"]), want_bytes,
                         "yes" if hashlib.sha256(got["body"]).hexdigest() == want_sha else "no", verdict, attempts])
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["id", "kind", "path", "http", "final_url", "content_type", "bytes_served", "bytes_expected", "sha256_match", "verdict",
                    "attempts"])
        for r in out_rows:
            w.writerow(r)
    ok = sum(1 for r in out_rows if r[9] == "OK")
    svg = [r for r in out_rows if r[1] == "svg-new"]
    print(f"{root}: {ok} of {len(out_rows)} rows OK; new svg {sum(1 for r in svg if r[9] == 'OK')} of {len(svg)}; written {out_path}",
          file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
