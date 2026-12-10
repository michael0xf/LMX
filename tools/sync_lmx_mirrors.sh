#!/bin/sh
# Копирование и публикация LMX в зеркалах Bitbucket, GitLab и на сайте Bitbucket.
set -eu

base=/Users/mtk0xf/nyahska_planet/git
source_dir=$base/LMX
bitbucket=$base/bb/lmx
gitlab=$base/gitlab/lmx
public_repo=$base/bb/mtkravchenko.bitbucket.io

if [ "$#" -ne 0 ]; then
    echo "Запустите скрипт без аргументов." >&2
    exit 2
fi
for repo in "$source_dir" "$bitbucket" "$gitlab" "$public_repo"; do
    if [ ! -d "$repo" ] || [ ! -e "$repo/.git" ]; then
        echo "Не найден репозиторий: $repo" >&2
        exit 1
    fi
done
for repo in "$bitbucket" "$gitlab" "$public_repo"; do
    if [ "$(git -C "$repo" branch --show-current)" != main ]; then
        echo "Для публикации нужна ветка main в $repo." >&2
        exit 1
    fi
done

work=$(mktemp -d "${TMPDIR:-/tmp}/sync-lmx.XXXXXXXX")
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
cd "$source_dir"

# Локализует адрес сайта и репозитория в ресурсах html/ после копирования зеркала.
localize_mirror() {
    python3 - "$1" "$2" <<'PY'
import sys
from pathlib import Path

mirror, host = sys.argv[1], sys.argv[2]
root = Path(mirror)

if host == "gitlab":
    replacements = [
        ("https://michael0xf.github.io/LMX", "https://michael0xf.gitlab.io/lmx"),
        ("https://michael0xf.github.io/lastcontact", "https://michael0xf.gitlab.io/lastcontact"),
        ("https://github.com/michael0xf/LMX/blob/main/", "https://gitlab.com/michael0xf/lmx/-/blob/main/"),
        ("https://github.com/michael0xf/LMX/tree/main/", "https://gitlab.com/michael0xf/lmx/-/tree/main/"),
        ("https://github.com/michael0xf/LMX", "https://gitlab.com/michael0xf/lmx"),
        ("https://github.com/michael0xf/lmx/blob/main/", "https://gitlab.com/michael0xf/lmx/-/blob/main/"),
        ("https://github.com/michael0xf/lmx/tree/main/", "https://gitlab.com/michael0xf/lmx/-/tree/main/"),
        ("https://github.com/michael0xf/lmx", "https://gitlab.com/michael0xf/lmx"),
        ("https://lmx-ff21e8.gitlab.io", "https://michael0xf.gitlab.io/lmx"),
    ]
    not_found = ("/LMX/", "/lmx/")
elif host == "bitbucket":
    replacements = [
        ("https://michael0xf.github.io/LMX", "https://mtkravchenko.bitbucket.io/lmx"),
        ("https://michael0xf.github.io/lastcontact/michael0xf.html",
         "https://mtkravchenko.bitbucket.io/michael0xf.html"),
        ("https://michael0xf.github.io/lastcontact", "https://mtkravchenko.bitbucket.io"),
        ("https://github.com/michael0xf/LMX/blob/main/", "https://bitbucket.org/mtkravchenko/lmx/src/main/"),
        ("https://github.com/michael0xf/LMX/tree/main/", "https://bitbucket.org/mtkravchenko/lmx/src/main/"),
        ("https://github.com/michael0xf/LMX", "https://bitbucket.org/mtkravchenko/lmx"),
        ("https://github.com/michael0xf/lmx/blob/main/", "https://bitbucket.org/mtkravchenko/lmx/src/main/"),
        ("https://github.com/michael0xf/lmx/tree/main/", "https://bitbucket.org/mtkravchenko/lmx/src/main/"),
        ("https://github.com/michael0xf/lmx", "https://bitbucket.org/mtkravchenko/lmx"),
    ]
    not_found = ("/LMX/", "/lmx/")
else:
    raise SystemExit(f"unknown mirror host: {host}")

# Только ресурсы сайта: документация может упоминать GitHub как текст.
targets = [root / name for name in ("index.html", "404.html", "robots.txt", "LICENSE")]
html = root / "html"
if html.is_dir():
    targets.extend(path for path in html.rglob("*") if path.is_file())

for path in targets:
    try:
        text = path.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        continue
    updated = text
    for old, new in replacements:
        updated = updated.replace(old, new)
    if path.name == "404.html":
        updated = updated.replace(f'url={not_found[0]}', f'url={not_found[1]}')
        updated = updated.replace(f'href="{not_found[0]}"', f'href="{not_found[1]}"')
        updated = updated.replace(f"href='{not_found[0]}'", f"href='{not_found[1]}'")
    if updated != text:
        path.write_text(updated, encoding="utf-8")
PY
}

for mirror in "$bitbucket" "$gitlab"; do
    list=$work/$(basename "$(dirname "$mirror")").files
    # Чёрный список: не переносим VCS и локальные настройки хоста публикации.
    # Остальные пути, включая новые и игнорируемые Git файлы, копируются.
    find . \( -name .git -o -path './.github' -o -path './.gitlab' \
        -o -path './.gitlab-ci.yml' -o -path './bitbucket-pipelines.yml' \
        -o -path './.nojekyll' -o -path './CNAME' \) -prune -o \
        ! -path . -print0 > "$list"

    printf 'LMX → %s\n' "$mirror"
    # Директории копируются без рекурсивного обхода rsync: каждый путь уже в списке.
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
    dirnames[:] = [d for d in dirnames if d not in skip_roots]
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
        localize_mirror "$mirror" gitlab
    else
        localize_mirror "$mirror" bitbucket
    fi
    # Sitemap берёт базовый адрес из локализованного robots.txt зеркала.
    python3 "$mirror/tools/build_site_index.py"
done

printf '%s → %s/lmx/\n' "$bitbucket" "$public_repo"
# Сборщик берёт документы и адреса сайта из зеркала Bitbucket.
python3 "$bitbucket/tools/build_site_index.py" --publish-to "$work/site"
# Только файлы сайта; --delete убирает прежний полный слепок проекта.
rsync -rltpc --delete --delay-updates -- "$work/site/" "$public_repo/lmx/"

printf '%s/lmx/ → %s\n' "$public_repo" "$bitbucket"
# Опубликованный сайт перекрывает те же пути в проектном зеркале Bitbucket.
rsync -rltpc --delay-updates -- "$public_repo/lmx/" "$bitbucket/"

(cd "$work/site" && find . \( -type f -o -type l \) -print0) > "$work/site.files"

# Добавляем новые файлы из списка копирования. Правила игнорирования проверяем
# и в источнике, и в зеркале. Уже отслеживаемые в источнике файлы переносим как есть.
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
    tracked = files(source, "--cached")
    visible = files(".", "--others", "--exclude-standard", "--", scope)
    untracked = files(source, "--others", "--exclude-standard")
    paths = sorted(prefix + p for p in new if p in tracked or (p in untracked and prefix + p in visible))
    if paths:
        subprocess.run(["git", "--literal-pathspecs", "add", "-f", "--pathspec-from-file=-",
                        "--pathspec-file-nul"], input=b"\0".join(paths) + b"\0", check=True)
PY
}

# Guardrails so a later sync fails loudly instead of publishing a broken tree.
verify_mirrors() {
    python3 - "$public_repo/lmx" "$bitbucket" "$gitlab" <<'PY'
import sys
from pathlib import Path

pages, bitbucket, gitlab = map(Path, sys.argv[1:])
errors = []

# lmx-dev holds the reader highlighter modules published beside html/.
allowed = {"404.html", "docs", "html", "index.html", "lmx-dev", "robots.txt", "sitemap.xml"}
top = {p.name for p in pages.iterdir() if p.name != ".DS_Store"}
extra = sorted(top - allowed)
missing = sorted(allowed - top)
if extra:
    errors.append("Pages lmx/ has non-site paths: " + ", ".join(extra))
if missing:
    errors.append("Pages lmx/ missing site paths: " + ", ".join(missing))

# Only LMX-owned hosts that localize_mirror rewrites. Third-party github.com
# citations in operator pages (upstream source links) are intentional content.
needles = ("https://github.com/michael0xf/", "https://michael0xf.github.io/")
src_html = Path("/Users/mtk0xf/nyahska_planet/git/LMX/html")
for label, root in (("bb/lmx", bitbucket), ("gitlab/lmx", gitlab), ("pages", pages)):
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
            if any(n in text for n in needles):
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
    ("bb/lmx", bitbucket / "robots.txt", "mtkravchenko.bitbucket.io/lmx"),
    ("gitlab/lmx", gitlab / "robots.txt", "michael0xf.gitlab.io/lmx"),
):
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

result=0
for repo in "$bitbucket" "$gitlab" "$public_repo"; do
    cd "$repo"
    if [ "$repo" = "$public_repo" ]; then
        scope=lmx/
        message='Update the public LMX site'
        add_new_files "$bitbucket" "$scope" "$work/site.files"
        # Удаляем из индекса прежний не-сайтовый мусор под lmx/.
        git add -A -- "$scope"
    else
        scope=.
        message='Sync the LMX mirror'
        add_new_files "$source_dir" "" "$work/$(basename "$(dirname "$repo")").files"
        git add -u -- "$scope"
        # Локализованные и перекрытые сайтом пути тоже входят в коммит.
        git add -u -- html index.html 404.html robots.txt LICENSE sitemap.xml _config.yml \
            tools/sync_lmx_mirrors.sh tools/build_site_index.py 2>/dev/null || true
        # build_site_index regenerates content-addressed search shards; add -u
        # alone drops renamed shards without picking up the new names.
        git add -A -- html/search-index
    fi
    if git diff --cached --quiet -- "$scope"; then
        printf '%s: нет изменений для коммита.\n' "$repo"
    else
        status=$?
        [ "$status" -eq 1 ] || exit "$status"
        identity=$(git var GIT_AUTHOR_IDENT)
        author=${identity%% <*}
        git commit --only -m "[$author] $message" -- "$scope"
    fi

    # После неудачного push коммит уже есть локально. Следующий запуск отправит его.
    pending=$(git rev-list --count refs/remotes/origin/main..HEAD)
    if [ "$pending" -gt 0 ]; then
        if git push --quiet origin refs/heads/main:refs/heads/main 2>"$work/push.log"; then
            printf '%s: изменения отправлены в origin/main.\n' "$repo"
        else
            printf '%s: не удалось отправить изменения в origin/main.\n' "$repo" >&2
            sed -E 's#(https?://)[^/@[:space:]]+@#\1#g' "$work/push.log" >&2
            result=1
        fi
    fi
done

verify_mirrors || result=1
exit "$result"
