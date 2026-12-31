#!/bin/sh
# Копирование и публикация LMX в зеркале GitLab и на сайте Bitbucket (mtkravchenko.bitbucket.io).
# Репозиторий lmx на Bitbucket удалён по решению владельца: в него ничего не копируется и не отправляется.
# Папка bb/lmx на диске не читается и не меняется: сайт собирается из зеркала в рабочей папке $work.
set -eu

# Пути по умолчанию как раньше. LMX_SYNC_TEST_* переопределяют их только для локальных проверок
# (dev/k3-work/mac-haiku/mirror-try/check_mirror_publish.sh).
base=${LMX_SYNC_TEST_BASE:-/Users/mtk0xf/nyahska_planet/git}
source_dir=${LMX_SYNC_TEST_SOURCE:-$base/LMX}
gitlab=${LMX_SYNC_TEST_GITLAB:-$base/gitlab/lmx}
public_repo=${LMX_SYNC_TEST_SITE:-$base/bb/mtkravchenko.bitbucket.io}

# --gitlab: отправить только GitLab. Сайт собирается и выгружается в рабочую папку как обычно, но не отправляется.
# --dry-run: всё до отправки как обычно; ничего не отправляется, ветки не двигаются. Для сайта печатаются
# число изменённых файлов и размер пакета.
only=
dry=
for arg in "$@"; do
    case "$arg" in
        --gitlab) only=$gitlab ;;
        --dry-run) dry=1 ;;
        *)
            echo "Запустите скрипт без аргументов или с --gitlab и/или --dry-run." >&2
            exit 2
            ;;
    esac
done
for repo in "$source_dir" "$gitlab" "$public_repo"; do
    if [ ! -d "$repo" ] || [ ! -e "$repo/.git" ]; then
        echo "Не найден репозиторий: $repo" >&2
        exit 1
    fi
done
for repo in "$gitlab" "$public_repo"; do
    if [ "$(git -C "$repo" branch --show-current)" != main ]; then
        echo "Для публикации нужна ветка main в $repo." >&2
        exit 1
    fi
done

work=$(mktemp -d "${TMPDIR:-/tmp}/sync-lmx.XXXXXXXX")
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
bb_mirror=$work/bb-lmx
# The case guard (sync_case_guard.py next to this script).
# The public entry /Users/mtk0xf/nyahska_planet/git/sync_lmx_mirrors.sh is a symlink
# to tools/sync_lmx_mirrors.sh. Resolve it so the guard is found next to the real script.
script=$0
while [ -L "$script" ]; do
    target=$(readlink "$script")
    case $target in
        /*) script=$target ;;
        *) script=$(dirname "$script")/$target ;;
    esac
done
guard=$(cd "$(dirname "$script")" && pwd)/sync_case_guard.py
result=0
site_blocked=

# Публикуется только то, что уже закоммичено и отправлено в main (24 декабря 2026 года): в рабочей папке лежат
# незаконченные файлы других агентов, и раньше они попадали в зеркала. Источник — чистая выгрузка origin/main.
git -C "$source_dir" fetch --quiet origin main
revision=$(git -C "$source_dir" rev-parse refs/remotes/origin/main)
# Сборщик сайта привязывает каждый исходник к коммиту на GitHub и для этого спрашивает git. Ему даётся отдельный
# каталог git: HEAD — публикуемый коммит main, история — настоящая история LMX (объекты только читаются).
# С git самих зеркал ссылки вели на коммиты зеркал, которых на GitHub нет.
pins=$work/pins.git
git init --quiet --bare "$pins"
(cd "$source_dir" && cd "$(git rev-parse --git-common-dir)/objects" && pwd) > "$pins/objects/info/alternates"
git --git-dir="$pins" config core.bare false
git --git-dir="$pins" update-ref --no-deref HEAD "$revision"
git --git-dir="$pins" read-tree "$revision"
mkdir "$work/source"
git -C "$source_dir" archive --format=tar "$revision" > "$work/source.tar"
tar -xf "$work/source.tar" -C "$work/source"
rm -f "$work/source.tar"
source_dir=$work/source
printf 'Источник: main %s\n' "$revision"
cd "$source_dir"

# Запускает сборщик сайта в папке зеркала с историей LMX. Аргументы: зеркало, затем аргументы сборщика.
build_index() {
    built=$1
    shift
    GIT_DIR=$pins GIT_WORK_TREE=$built python3 "$built/tools/build_site_index.py" "$@"
}

# Сайт GitHub собирается тем же --publish-committed: на зеркала попадают только загрузки,
# которые этот сборщик кладёт на сайт. Исторические архивы остаются в GitHub LMX, пока Astra
# не уберёт их там; в зеркало GitLab и на сайт Bitbucket они не копируются.
keep_site=$work/keep-site
mkdir "$keep_site"
build_index "$source_dir" --publish-committed --publish-to "$keep_site"
python3 - "$keep_site" "$source_dir" "$work/keep-downloads" <<'PY'
import sys
from pathlib import Path
site, source, dest = map(Path, sys.argv[1:])
downloads = site / "html" / "downloads"
kept = sorted(p.relative_to(site).as_posix() for p in downloads.rglob("*") if p.is_file()) if downloads.is_dir() else []
source_downloads = source / "html" / "downloads"
source_files = [p for p in source_downloads.rglob("*") if p.is_file()] if source_downloads.is_dir() else []
if source_files and len(kept) == len(source_files):
    raise SystemExit("publisher staged every html/downloads file; refusing to copy the full download folder")
dest.write_text("".join(path + "\n" for path in kept), encoding="utf-8")
site_files = sorted(p.relative_to(site).as_posix() for p in site.rglob("*") if p.is_file())
(dest.parent / "keep-site-files").write_text("".join(path + "\n" for path in site_files), encoding="utf-8")
print(f"published downloads: {len(kept)} files, source downloads: {len(source_files)} files")
PY

# Локализует адреса сайта и репозитория в ресурсах зеркала после копирования.
# Аргументы: зеркало, хост (gitlab или bitbucket) и папка проекта ($source_dir): по её дереву решается,
# ссылка на ветку main ведёт на файл (/-/blob/) или на папку (/-/tree/). Адрес репозитория одинаков для
# обоих зеркал: корень — gitlab.com/michael0xf/lmx. Ссылки на коммит (blob/tree/src с 40 знаками) не заменяются
# корнем: GitHub-ссылки на коммит остаются, Bitbucket-ссылки на коммит переводятся на GitHub.
localize_mirror() {
    python3 - "$1" "$2" "$3" <<'PY'
import re
import sys
from pathlib import Path
from urllib.parse import unquote

mirror, host, project = sys.argv[1], sys.argv[2], Path(sys.argv[3])
root = Path(mirror)

if host == "gitlab":
    sites = [
        ("https://michael0xf.github.io/LMX", "https://michael0xf.gitlab.io/lmx"),
        ("https://michael0xf.github.io/lastcontact", "https://michael0xf.gitlab.io/lastcontact"),
        ("https://lmx-ff21e8.gitlab.io", "https://michael0xf.gitlab.io/lmx"),
    ]
elif host == "bitbucket":
    sites = [
        ("https://michael0xf.github.io/LMX", "https://mtkravchenko.bitbucket.io/lmx"),
        ("https://michael0xf.github.io/lastcontact/michael0xf.html",
         "https://mtkravchenko.bitbucket.io/michael0xf.html"),
        ("https://michael0xf.github.io/lastcontact", "https://mtkravchenko.bitbucket.io"),
    ]
else:
    raise SystemExit(f"unknown mirror host: {host}")
not_found = ("/LMX/", "/lmx/")

GITHUB = r"https://github\.com/michael0xf/(?:LMX|lmx)"
BITBUCKET = r"https://bitbucket\.org/mtkravchenko/lmx"
COMMIT = r"[0-9a-f]{40}(?![0-9a-f])"
BRANCH_PATH = r"""([^"'<> )\]\\`]*)"""


def commit_link(match):
    kind = "tree" if match.group(1) == "tree" else "blob"
    return f"https://github.com/michael0xf/LMX/{kind}/{match.group(2)}"


def branch_link(match):
    raw = match.group(1)
    path = unquote(re.split(r"[#?]", raw)[0]).rstrip("/.,;")
    kind = "tree" if not path or (project / path).is_dir() else "blob"
    return f"https://gitlab.com/michael0xf/lmx/-/{kind}/main/{raw}"


def repo_links(text):
    text = re.sub(BITBUCKET + r"/(blob|tree|src)/(" + COMMIT + ")", commit_link, text)
    text = re.sub(r"(?:" + GITHUB + "|" + BITBUCKET + r")/(?:blob|tree|src)/main/" + BRANCH_PATH,
                  branch_link, text)
    return re.sub(r"(?:" + GITHUB + "|" + BITBUCKET + r")(?![\w-])(?!/(?:blob|tree)/" + COMMIT + ")",
                  "https://gitlab.com/michael0xf/lmx", text)


# Читатель берёт недостающий файл с опубликованного сайта GitHub. Строка const publishedSite сохраняет этот адрес
# на всех зеркалах: замены сайтов и репозитория её не трогают.
PUBLISHED_LINE = re.compile(r"^[ \t]*const publishedSite = new URL\(\"https://michael0xf\.github\.io/LMX/\"\);[^\n]*$", re.M)


def fix(text):
    kept = []

    def keep(match):
        kept.append(match.group(0))
        return f"__LMX_PUBLISHED_SITE_{len(kept) - 1}__"

    text = PUBLISHED_LINE.sub(keep, text)
    for old, new in sites:
        text = text.replace(old, new)
    text = repo_links(text)
    for index, line in enumerate(kept):
        text = text.replace(f"__LMX_PUBLISHED_SITE_{index}__", line)
    return text


targets = [root / name for name in ("index.html", "404.html", "robots.txt", "LICENSE")]
html = root / "html"
if html.is_dir():
    targets.extend(path for path in html.rglob("*") if path.is_file())

for path in targets:
    try:
        text = path.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        continue
    updated = fix(text)
    if path.name == "404.html":
        updated = updated.replace(f'url={not_found[0]}', f'url={not_found[1]}')
        updated = updated.replace(f'href="{not_found[0]}"', f'href="{not_found[1]}"')
        updated = updated.replace(f"href='{not_found[0]}'", f"href='{not_found[1]}'")
    if updated != text:
        path.write_text(updated, encoding="utf-8")
PY
}

# Файлы на Bitbucket хранятся в git обычным способом, без Git LFS (решение владельца, 23 декабря 2026 года).
# Bitbucket Pages отдаёт вместо файлов LFS их указатели по 130 байт: не работали поиск, картинки и документы.
# История не копится и без LFS: каждая публикация — один коммит поверх кончика ветки на сервере.
# Убирает правила LFS, если они остались, и кладёт в индекс сами файлы вместо указателей.
drop_bitbucket_lfs() {
    if [ -f .gitattributes ] && grep -q 'filter=lfs' .gitattributes; then
        sed -e '/filter=lfs/d' -e '/^# Mirror policy: binaries live in Git LFS/d' \
            -e '/^# old binary blobs\. These remotes stay single-commit/d' \
            -e '/^# `git lfs prune` keep only current LFS objects/d' .gitattributes > "$work/attrs"
        cat "$work/attrs" > .gitattributes
    fi
    if git grep -q --cached -a -e '^version https://git-lfs.github.com/spec/v1$'; then
        git add --renormalize .
    fi
}

# Сайт Bitbucket (mtkravchenko.bitbucket.io). Публикация — один текущий коммит без родителей:
# старые бинарники сайта не остаются в истории. Force-with-lease только для этого Pages-репозитория.
# Ожидаемый кончик — refs/remotes/origin/main до выборки. Если сервер ушёл вперёд, ничего не отправляется
# и не перезаписывается: печатаются оба хеша, а ожидание в refs/remotes/origin/main сохраняется.
publish_site() {
    message=$1
    expected=$(git rev-parse --verify -q refs/remotes/origin/main || true)
    if ! git fetch --quiet origin main 2>"$work/site-fetch.log"; then
        sed -E 's#(https?|ssh|git)://[^[:space:]]*#<адрес>#g' "$work/site-fetch.log" >&2
        printf '%s: не удалось выбрать origin/main, ничего не отправлено.\n' "$PWD" >&2
        return 1
    fi
    server=$(git rev-parse --verify -q FETCH_HEAD)
    if [ -z "$expected" ] || [ "$expected" != "$server" ]; then
        printf '%s: кончик ветки на сервере %s, ожидался %s. Ничего не отправлено и не перезаписано.\n' \
            "$PWD" "$server" "${expected:-нет}" >&2
        if [ -n "$expected" ]; then
            git update-ref refs/remotes/origin/main "$expected"
        else
            git update-ref -d refs/remotes/origin/main 2>/dev/null || true
        fi
        return 1
    fi
    tree=$(git write-tree)
    parent_count=$(git rev-list --count "$server")
    if [ "$tree" = "$(git rev-parse "$server^{tree}")" ] && [ "$parent_count" -eq 1 ]; then
        printf '%s: дерево совпадает с единственным коммитом на сервере, ничего не отправлено.\n' "$PWD"
        return 0
    fi
    identity=$(git var GIT_AUTHOR_IDENT)
    author=${identity%% <*}
    commit=$(git commit-tree "$tree" -m "[$author] $message")
    if [ -n "$dry" ]; then
        files=$(git diff-tree -r --name-only "$server" "$commit" | wc -l | tr -d ' ')
        bytes=$(git pack-objects --revs --thin --stdout <<EOF | wc -c | tr -d ' '
$commit
EOF
)
        mb=$(awk -v b="$bytes" 'BEGIN { printf "%.2f", b / 1048576 }')
        printf '%s: --dry-run: один коммит сайта, изменённых файлов %s, пакет %s МБ (%s байт). Ничего не отправлено, main не сдвинут.\n' \
            "$PWD" "$files" "$mb" "$bytes"
        return 0
    fi
    if ! git push --quiet --force-with-lease="refs/heads/main:$server" origin "$commit:refs/heads/main" 2>"$work/site-push.log"; then
        sed -E 's#(https?|ssh|git)://[^[:space:]]*#<адрес>#g' "$work/site-push.log" >&2
        printf '%s: сайт не отправлен.\n' "$PWD" >&2
        return 1
    fi
    git update-ref refs/heads/main "$commit"
    git update-ref refs/remotes/origin/main "$commit"
    printf '%s: сайт отправлен одним коммитом вместо истории %s.\n' "$PWD" "$server"
}

# Списки файлов для зеркал. Правила игнорирования проверяем и в источнике, и в зеркале.
add_new_files() {
    python3 - "$1" "$2" "$3" <<'PY'
import os
from pathlib import Path
import subprocess
import sys

source, prefix, manifest = sys.argv[1:]
scope = prefix or "."
prefix = os.fsencode(prefix)

def files(repo, *options):
    data = subprocess.check_output(["git", "-C", repo, "ls-files", "-z", *options])
    return set(data.split(b"\0")[:-1])

copied = {p.removeprefix(b"./") for p in Path(manifest).read_bytes().split(b"\0") if p}
new = {p.removeprefix(prefix) for p in files(".", "--others", "--", scope)} & copied
if new:
    visible = files(".", "--others", "--exclude-standard", "--", scope)
    if os.path.exists(os.path.join(source, ".git")):
        tracked = files(source, "--cached")
        untracked = files(source, "--others", "--exclude-standard")
    else:
        # выгрузка main: всё, что в ней есть, отслеживается
        tracked, untracked = new, set()
    paths = sorted(prefix + p for p in new if p in tracked or (p in untracked and prefix + p in visible))
    if paths:
        subprocess.run(["git", "--literal-pathspecs", "add", "-f", "--pathspec-from-file=-",
                        "--pathspec-file-nul"], input=b"\0".join(paths) + b"\0", check=True)
PY
}

# Старый адрес репозитория Bitbucket не должен попасть на сайт: ни в текст, ни внутри сжатых файлов .gz
# (индекс поиска). Возвращает ошибку, если адрес найден; аргумент — папка сайта.
old_address_check() {
    python3 - "$1" <<'PY'
import gzip
import re
import sys
from pathlib import Path

pattern = re.compile(rb"bitbucket\.org/mtkravchenko/lmx", re.IGNORECASE)
root = Path(sys.argv[1])
hits = []
for path in sorted(root.rglob("*")):
    if not path.is_file() or path.is_symlink():
        continue
    data = path.read_bytes()
    found = pattern.search(data) is not None
    if not found and path.name.endswith(".gz"):
        try:
            found = pattern.search(gzip.decompress(data)) is not None
        except (OSError, EOFError):
            found = False
    if found:
        hits.append(path.relative_to(root).as_posix())
if hits:
    sample = ", ".join(hits[:8])
    more = f" (+{len(hits) - 8} more)" if len(hits) > 8 else ""
    print(f"на сайте остался старый адрес Bitbucket: {sample}{more}", file=sys.stderr)
    sys.exit(1)
print("старый адрес Bitbucket на сайте не найден.")
PY
}

# Guardrails so a later sync fails loudly instead of publishing a broken tree.
verify_mirrors() {
    SYNC_SKIP_BB="${only:+1}" python3 - "$public_repo/lmx" "$bb_mirror" "$gitlab" "$source_dir" <<'PY'
import os
import re
import sys
from pathlib import Path

pages, bitbucket, gitlab, source = map(Path, sys.argv[1:])
errors = []
skip_bb = os.environ.get("SYNC_SKIP_BB") == "1"

# lmx-dev holds the reader highlighter modules published beside html/.
allowed = {"404.html", "docs", "html", "index.html", "lmx-dev", "robots.txt", "sitemap.xml"}
top = {p.name for p in pages.iterdir() if p.name != ".DS_Store"} if pages.is_dir() else set()
extra = sorted(top - allowed)
missing = sorted(allowed - top)
if extra:
    errors.append("Pages lmx/ has non-site paths: " + ", ".join(extra))
if missing:
    errors.append("Pages lmx/ missing site paths: " + ", ".join(missing))

# Only LMX-owned hosts that localize_mirror rewrites. Third-party github.com
# citations in operator pages (upstream source links) are intentional content.
# Ссылки на коммит (blob/tree и 40 знаков) остаются на GitHub по правилу: их не считаем ошибкой.
site_needle = "https://michael0xf.github.io/"
# Адрес опубликованного сайта GitHub в строке const publishedSite (html/reader.js) оставлен намеренно: это не забытый адрес.
published_line = re.compile(r"^[ \t]*const publishedSite = new URL\(\"https://michael0xf\.github\.io/LMX/\"\);[^\n]*$", re.M)
github_link = re.compile(r"https://github\.com/michael0xf/[^\s\"'<>)\]\\`]*")
commit_path = re.compile(r"/(?:blob|tree)/[0-9a-f]{40}(?![0-9a-f])")
src_html = source / "html"
for label, root in (("bitbucket mirror", bitbucket), ("gitlab/lmx", gitlab), ("pages", pages)):
    if skip_bb and label == "bitbucket mirror":
        continue
    html = root / "html"
    hits = []
    extras = []
    if html.is_dir():
        for path in html.rglob("*"):
            if not path.is_file():
                continue
            rel = path.relative_to(root)
            # Mirrors rebuild html/search-index after host localization; those
            # content-addressed shards differ from LMX source by design.
            if rel.parts[:2] != ("html", "search-index") and not (
                    src_html / rel.relative_to("html")).is_file():
                extras.append(rel.as_posix())
            if label == "pages":
                continue
            try:
                text = path.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                continue
            checked = published_line.sub("", text)
            if site_needle in checked or any(not commit_path.search(link) for link in github_link.findall(checked)):
                hits.append(rel.as_posix())
    if extras:
        sample = ", ".join(extras[:8])
        more = f" (+{len(extras) - 8} more)" if len(extras) > 8 else ""
        errors.append(f"{label} html/ has files deleted from LMX source: {sample}{more}")
    if hits:
        sample = ", ".join(hits[:8])
        more = f" (+{len(hits) - 8} more)" if len(hits) > 8 else ""
        errors.append(f"{label} html/ still has LMX GitHub host links: {sample}{more}")

for label, robots, expect in (
    ("bitbucket mirror", bitbucket / "robots.txt", "mtkravchenko.bitbucket.io/lmx"),
    ("gitlab/lmx", gitlab / "robots.txt", "michael0xf.gitlab.io/lmx"),
):
    if skip_bb and label == "bitbucket mirror":
        continue
    text = robots.read_text(encoding="utf-8") if robots.is_file() else ""
    if expect not in text:
        errors.append(f"{label} robots.txt missing localized Sitemap host {expect}")

if errors:
    print("sync verify failed:", file=sys.stderr)
    for item in errors:
        print("  - " + item, file=sys.stderr)
    sys.exit(1)
print("sync verify: Pages site-only; mirror html hosts localized.")
PY
}

# Зеркала: Bitbucket — только в $bb_mirror, для сборки сайта (папка bb/lmx не используется); GitLab — как раньше.
for mirror in "$bb_mirror" "$gitlab"; do
    # --gitlab: the Bitbucket site is not built, so its mirror is not built either
    if [ -n "$only" ] && [ "$mirror" = "$bb_mirror" ]; then continue; fi
    if [ "$mirror" = "$bb_mirror" ]; then
        name=bb
        host=bitbucket
        mkdir "$bb_mirror"
        git init --quiet "$bb_mirror"
    else
        name=gitlab
        host=gitlab
    fi
    list=$work/$name.files
    # Чёрный список: не переносим VCS и локальные настройки хоста публикации.
    # Корневые build (результаты прогонов) и .venv (Python сервера MCP) тоже не переносим:
    # rsync падал, когда файл в build удаляли во время копирования. Вложенные build копируются как раньше.
    # Остальные пути выгрузки копируются все.
    find . \( -name .git -o -path './.github' -o -path './.gitlab' \
        -o -path './.gitlab-ci.yml' -o -path './bitbucket-pipelines.yml' \
        -o -path './.nojekyll' -o -path './CNAME' -o -path './build' -o -path './.venv' \) -prune -o \
        ! -path . -print0 > "$list"
    # GitLab остаётся копией репозитория, кроме загрузок, которых нет на сайте GitHub Pages.
    if [ "$mirror" = "$gitlab" ]; then
        python3 - "$list" "$work/keep-downloads" <<'PY'
import sys
from pathlib import Path
listing, keep_file = map(Path, sys.argv[1:])
keep = {line.strip() for line in keep_file.read_text(encoding="utf-8").splitlines() if line.strip()}
site_files = {line.strip() for line in (keep_file.parent / "keep-site-files").read_text(encoding="utf-8").splitlines() if line.strip()}
raw = listing.read_bytes().split(b"\0")
kept = []
dropped = 0
for item in raw:
    if not item:
        continue
    path = item[2:].decode() if item.startswith(b"./") else item.decode()
    if path == "html/downloads" or path.startswith("html/downloads/"):
        if path not in keep and not any(entry.startswith(path.rstrip("/") + "/") for entry in keep):
            dropped += 1
            continue
    elif path.lower().endswith((".zip", ".apk")) and path not in site_files:
        dropped += 1
        continue
    kept.append(item)
listing.write_bytes(b"\0".join(kept) + (b"\0" if kept else b""))
print(f"gitlab copy skips {dropped} unpublished download paths")
PY
    fi

    printf 'LMX → %s\n' "$mirror"
    # Директории копируются без рекурсивного обхода rsync: каждый путь уже в списке.
    # The case guard: the mirror index must hold no staged path before the copy, and a case-only rename of the copy
    # list is made in two steps first: on a case-insensitive disk the copy alone writes into the old name.
    python3 -B "$guard" start "$mirror" || exit 1
    python3 -B "$guard" rename "$mirror" "$list" || exit 1
    rsync -dltpc -0 --files-from="$list" -- "$source_dir/" "$mirror/"
    # files-from without --delete leaves removed source files on the mirror; prune them
    # (except host-only publish paths the copy blacklist never manages).
    python3 - "$source_dir" "$mirror" <<'PY'
import os, sys
from pathlib import Path
src, mirror = map(Path, sys.argv[1:])
skip_roots = {".git", ".github", ".gitlab"}
skip_files = {".gitlab-ci.yml", "bitbucket-pipelines.yml", ".nojekyll", "CNAME"}
removed = 0
for dirpath, dirnames, filenames in os.walk(mirror, topdown=True):
    rel_dir = Path(dirpath).relative_to(mirror)
    parts = rel_dir.parts
    if parts and parts[0] in skip_roots:
        dirnames.clear()
        continue
    # Корневые build и .venv зеркала не обходим: их там быть не должно, и rsync их не переносит.
    dirnames[:] = [d for d in dirnames if d not in skip_roots and not (rel_dir == Path(".") and d in ("build", ".venv"))]
    for name in filenames:
        if name in skip_files and rel_dir == Path("."):
            continue
        rel = rel_dir / name if rel_dir != Path(".") else Path(name)
        if not (src / rel).exists():
            (mirror / rel).unlink(missing_ok=True)
            removed += 1
print(f"pruned {removed} stale mirror files not in source")
PY
    if [ "$mirror" = "$gitlab" ]; then
        python3 - "$mirror" "$work/keep-downloads" <<'PY'
import sys
from pathlib import Path
mirror, keep_file = map(Path, sys.argv[1:])
keep = {line.strip() for line in keep_file.read_text(encoding="utf-8").splitlines() if line.strip()}
root = mirror / "html" / "downloads"
removed = 0
if root.is_dir():
    for path in sorted(root.rglob("*"), reverse=True):
        rel = path.relative_to(mirror).as_posix()
        if path.is_file() and rel not in keep:
            path.unlink()
            removed += 1
        elif path.is_dir():
            try:
                path.rmdir()
            except OSError:
                pass
print(f"gitlab mirror dropped {removed} download files that are not on the GitHub Pages site")
site_files = {line.strip() for line in (keep_file.parent / "keep-site-files").read_text(encoding="utf-8").splitlines() if line.strip()}
archives = 0
for path in mirror.rglob("*"):
    if not path.is_file():
        continue
    rel = path.relative_to(mirror).as_posix()
    if rel.startswith(".git/") or path.suffix.lower() not in {".zip", ".apk"}:
        continue
    if rel not in site_files:
        path.unlink()
        archives += 1
print(f"gitlab mirror dropped {archives} zip/apk files that are not on the GitHub Pages site")
PY
    fi
    localize_mirror "$mirror" "$host" "$source_dir"
    # Строка const publishedSite в html/reader.js должна остаться с адресом опубликованного сайта GitHub на каждом зеркале:
    # иначе читатель искал бы недостающий файл у самого зеркала. Проверка до сборки и отправки: при ошибке выход.
    if ! grep -Fq 'const publishedSite = new URL("https://michael0xf.github.io/LMX/");' "$mirror/html/reader.js"; then
        printf '%s: в html/reader.js пропал адрес опубликованного сайта GitHub (const publishedSite). Ничего не отправлено.\n' "$mirror" >&2
        exit 1
    fi
    # Sitemap берёт базовый адрес из локализованного robots.txt зеркала.
    # Зеркало Bitbucket не пересчитывает свой индекс: сайт собирается из закоммитированного (--publish-committed ниже).
    # GitLab Pages CI also stages --publish-committed. A full search rebuild
    # here currently fails: "Published text has no reader route:
    # lmx-dev/libraries/api/bindings/dotnet/CSharp/CSharp.csproj".
    [ "$mirror" = "$bb_mirror" ] || true
done

printf 'LMX → %s/lmx/\n' "$public_repo"
# --gitlab: the Bitbucket site is not built or copied into its folder.
if [ -z "$only" ]; then
    # Сборщик берёт документы и адреса сайта из зеркала Bitbucket в рабочей папке.
    # Сайт Bitbucket собирается из закоммитированного индекса (--publish-committed): поиск и провенанс исходников
    # по истории не пересчитываются (решение Opus, 25 декабря 2026).
    build_index "$bb_mirror" --publish-committed --publish-to "$work/site"
    python3 - "$work/site" "$work/keep-downloads" <<'PY'
import sys
from pathlib import Path
site, keep_file = map(Path, sys.argv[1:])
keep = {line.strip() for line in keep_file.read_text(encoding="utf-8").splitlines() if line.strip()}
downloads = site / "html" / "downloads"
staged = {p.relative_to(site).as_posix() for p in downloads.rglob("*") if p.is_file()} if downloads.is_dir() else set()
if staged != keep:
    missing = sorted(keep - staged)
    extra = sorted(staged - keep)
    raise SystemExit(
        "Bitbucket site downloads differ from the GitHub Pages download set: "
        f"missing {missing[:8]} extra {extra[:8]}"
    )
print(f"Bitbucket site downloads match GitHub Pages: {len(staged)} files")
PY
    # stage_site writes .nojekyll for GitHub Actions Pages; Bitbucket Pages publish
    # allowlist is site-only and rejects that host marker.
    rm -f "$work/site/.nojekyll"
    # Индекс зеркала Bitbucket готовится только в рабочей папке, без коммита: как раньше, но без папки bb/lmx.
    (
        cd "$bb_mirror"
        drop_bitbucket_lfs
        add_new_files "$source_dir" "" "$work/bb.files"
        git add -A
        # build_site_index regenerates content-addressed search shards; ensure
        # renamed shards are picked up even if an ignore rule would drop them.
        git add -A -- html/search-index
    )
    # Старый адрес репозитория Bitbucket не должен попасть на сайт: при его наличии сайт не публикуется.
    if ! old_address_check "$work/site"; then
        site_blocked=1
        result=1
    fi
    if [ -z "$site_blocked" ]; then
        # Только файлы сайта; --delete убирает прежний полный слепок проекта.
        rsync -rltpc --delete --delay-updates -- "$work/site/" "$public_repo/lmx/"
    fi
    (cd "$work/site" && find . \( -type f -o -type l \) -print0) > "$work/site.files"
fi

for repo in "$gitlab" "$public_repo"; do
    if [ -n "$only" ] && [ "$repo" != "$only" ]; then
        printf '%s: не отправляется (--gitlab).\n' "$repo"
        continue
    fi
    cd "$repo"
    if [ "$repo" = "$public_repo" ]; then
        if [ -n "$site_blocked" ]; then
            printf '%s: не отправляется: в сайте остался старый адрес Bitbucket.\n' "$repo" >&2
            continue
        fi
        scope=lmx/
        message='Update the public LMX site'
        drop_bitbucket_lfs
        add_new_files "$bb_mirror" "$scope" "$work/site.files"
        # Полное дерево: коммит сайта строится из всего Pages-репозитория.
        git add -A
        if ! publish_site "$message"; then
            result=1
        fi
        continue
    fi
    if [ -n "$dry" ]; then
        printf '%s: --dry-run: не коммитится и не отправляется.\n' "$repo"
        continue
    fi

    # GitLab: keep incremental history (safe default; not under BB free-plan quota).
    # Pages CI runs on the project Mac shell runner (tag mac-lmx); shared runners
    # are disabled on michael0xf/lmx, so sync pushes do not burn shared minutes.
    # Mirror .gitlab-ci.yml is blacklisted from copy and owned by the GitLab tree.
    scope=.
    message='Sync the LMX mirror'
    add_new_files "$source_dir" "" "$work/gitlab.files"
    git add -u -- "$scope"
    git add -u -- html index.html 404.html robots.txt LICENSE sitemap.xml _config.yml \
        tools/sync_lmx_mirrors.sh tools/build_site_index.py 2>/dev/null || true
    git add -A -- html/search-index
    # The case guard: only in-scope paths and case-only renames may be staged; a plain commit then takes exactly those.
    python3 -B "$guard" check "$repo" "$scope" || { result=1; continue; }
    if git diff --cached --quiet -- "$scope"; then
        printf '%s: нет изменений для коммита.\n' "$repo"
    else
        status=$?
        [ "$status" -eq 1 ] || exit "$status"
        identity=$(git var GIT_AUTHOR_IDENT)
        author=${identity%% <*}
        git commit -m "[$author] $message"
    fi

    # После неудачного push коммит уже есть локально. Следующий запуск отправит его.
    pending=$(git rev-list --count refs/remotes/origin/main..HEAD)
    if [ "$pending" -gt 0 ]; then
        if git push --quiet origin refs/heads/main:refs/heads/main 2>"$work/push.log"; then
            printf '%s: изменения отправлены в origin/main (Pages via mac-lmx runner).\n' "$repo"
        else
            printf '%s: не удалось отправить изменения в origin/main.\n' "$repo" >&2
            sed -E 's#(https?://)[^/@[:space:]]+@#\1#g' "$work/push.log" >&2
            result=1
        fi
    fi
done

verify_mirrors || result=1
old_address_check "$public_repo/lmx" || result=1
exit "$result"
