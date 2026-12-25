# dev/k3-work/mac-haiku/tools/site_check.py (mac-haiku, 24 December 2026): the check of one published LMX site for the table of
# dev/k3-work/mac-haiku/SITES-CHECK-20261224.md. Read-only: it fetches the site with curl and reads git objects of one repository.
#
#   python3 -B dev/k3-work/mac-haiku/tools/site_check.py <site name> <root URL> <repo dir or github> <path prefix> <out TSV> [poll tries] [poll seconds]
#
# repo dir: the git repository whose blobs the site serves (HEAD); the words "github" make the expected revision the newest successful
# run of the Deploy GitHub Pages workflow (its headSha), read with gh.
# prefix: "" when the site is served from the repository root, "lmx/" for a folder of a repository (the Bitbucket Pages repository).
#
# Each file of the site (the twelve files of the table and the routing file and the shards the manifest lists) is fetched once; the
# commander page is polled with the given tries and seconds first, when tries > 1. A file is OK when the HTTP status is 200 and its bytes
# and sha256 equal those of the expected blob. The search index has two checks that need no builder:
#   1. the served manifest against the repository's manifest, when the repository holds the same folder (the Bitbucket Pages repository);
#   2. the routing file and the shards: each served file has the bytes and sha256 that the served manifest records, and its name is that sha256.
import csv, hashlib, json, os, subprocess, sys, tempfile, time

SITE_FILES = [
    ("index", "index.html"),
    ("grammar_en", "html/LMX_grammar.en.md"), ("grammar_ru", "html/LMX_grammar.ru.md"),
    ("semantics_en", "html/LMX_semantics.en.md"), ("semantics_ru", "html/LMX_semantics.ru.md"),
    ("commander_en", "html/commander.en.md"), ("commander_ru", "html/commander.ru.md"),
    ("image1", "docs/com.mtk.map/lmx_commander/lmx-commander.png"),
    ("image2", "docs/com.mtk.map/lmx_commander/lmx-commander-vertical.png"),
    ("read_html", "html/read.html"), ("reader_js", "html/reader.js"), ("notfound", "404.html"),
]
MANIFEST = "html/search-index/manifest.json"


def sh(args, check=True):
    return subprocess.run(args, capture_output=True, check=check).stdout


def git(repo, *args):
    return sh(["git", "-C", repo, *args])


def blob(repo, rev, path):
    data = git(repo, "cat-file", "blob", f"{rev}:{path}")
    return data


def fetch(url):
    """the HTTP status, the final URL and the body of one GET (redirects followed)"""
    tmp = tempfile.mkstemp(prefix="site-check-")[1]
    try:
        r = subprocess.run(["curl", "-sS", "-L", "--max-time", "300", "-o", tmp, "-w", "%{http_code}\t%{url_effective}", url],
                           capture_output=True, text=True)
        if r.returncode != 0:
            return {"http": "curl-error", "final": "", "body": None, "error": r.stderr.strip()[:160]}
        code, final = r.stdout.split("\t", 1)
        return {"http": code, "final": final, "body": open(tmp, "rb").read(), "error": ""}
    finally:
        os.unlink(tmp)


def live_github_revision():
    out = sh(["gh", "run", "list", "--repo", "michael0xf/LMX", "--workflow", "Deploy GitHub Pages", "--status", "success",
              "--limit", "1", "--json", "headSha,databaseId,updatedAt"]).decode()
    run = json.loads(out)[0]
    return run["headSha"], run["databaseId"], run["updatedAt"]


def main(argv):
    name, root, repo, prefix, out_path = argv[:5]
    tries = int(argv[5]) if len(argv) > 5 else 1
    seconds = int(argv[6]) if len(argv) > 6 else 60
    if not root.endswith("/"):
        root += "/"
    if repo == "github":
        rev, run_id, run_time = live_github_revision()
        repo = "/Users/mtk0xf/nyahska_planet/git/LMX"
    else:
        rev, run_id, run_time = git(repo, "rev-parse", "HEAD").decode().strip(), "-", "-"
    print(f"{name}: expected revision {rev[:9]} (run {run_id}, {run_time}); root {root}", file=sys.stderr)
    rows = []

    def check_file(ident, path, attempts_allowed=1):
        expected = blob(repo, rev, prefix + path)
        want_sha, want_size = hashlib.sha256(expected).hexdigest(), len(expected)
        attempts = 0
        while True:
            attempts += 1
            got = fetch(root + path)
            body = got["body"] or b""
            same = got["http"] == "200" and len(body) == want_size and hashlib.sha256(body).hexdigest() == want_sha
            if same or attempts >= attempts_allowed:
                break
            print(f"{time.strftime('%H:%M:%S')} {ident} attempt {attempts}: {got['http']} {len(body)} bytes; next in {seconds}s", file=sys.stderr)
            time.sleep(seconds)
        verdict = "OK" if same else ("DIFF" if got["http"] == "200" else f"HTTP {got['http']}")
        rows.append([name, ident, path, got["http"], got["final"], len(body), want_size, "yes" if hashlib.sha256(body).hexdigest() == want_sha else "no", verdict, attempts])

    for ident, path in SITE_FILES:
        check_file(ident, path, tries if ident == "commander_en" else 1)

    # the served manifest, against the repository's manifest when the repository holds the same folder (exact), always self-checked
    served = fetch(root + MANIFEST)
    manifest_body = served["body"] or b""
    try:
        listed_repo = blob(repo, rev, prefix + MANIFEST)
        repo_has_manifest = True
    except subprocess.CalledProcessError:
        listed_repo = b""
        repo_has_manifest = False
    if repo_has_manifest:
        rows.append([name, "manifest_vs_repo", MANIFEST, served["http"], served["final"], len(manifest_body), len(listed_repo),
                     "yes" if hashlib.sha256(manifest_body).hexdigest() == hashlib.sha256(listed_repo).hexdigest() else "no",
                     "OK" if manifest_body == listed_repo and served["http"] == "200" else "DIFF", 1])
    else:
        rows.append([name, "manifest", MANIFEST, served["http"], served["final"], len(manifest_body), "-", "-",
                     "served (built by the site's pipeline, not in this repository)" if served["http"] == "200" else f"HTTP {served['http']}", 1])
    manifest = json.loads(manifest_body) if served["http"] == "200" else None
    if manifest:
        listed = [("routing", manifest["routing"])] + [(f"shard{i}", e) for i, e in enumerate(manifest["shards"], 1)]
        for ident, entry in listed:
            path = "html/search-index/" + entry["path"]
            got = fetch(root + path)
            body = got["body"] or b""
            sha = hashlib.sha256(body).hexdigest()
            named = entry["path"].endswith(sha + ".json.gz")
            same = got["http"] == "200" and len(body) == entry["bytes"] and sha == entry["sha256"] and named
            rows.append([name, ident + "_self", path, got["http"], got["final"], len(body), entry["bytes"],
                         "yes" if sha == entry["sha256"] else "no", "OK" if same else "DIFF", 1])
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["site", "id", "path", "http", "final_url", "bytes_served", "bytes_expected", "sha256_match", "verdict", "attempts"])
        for r in rows:
            w.writerow(r)
    ok = sum(1 for r in rows if r[8] == "OK")
    print(f"{name}: {ok} of {len(rows)} rows OK; revision {rev}; manifest sha256 {hashlib.sha256(manifest_body).hexdigest()[:16]}"
          f" ({len(manifest_body)} bytes); written {out_path}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
