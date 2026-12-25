#!/bin/sh
# Копирование и публикация LMX в зеркалах Bitbucket, GitLab и на сайте Bitbucket.
set -eu

base=/Users/mtk0xf/nyahska_planet/git
source_dir=$base/LMX
bitbucket=$base/bb/lmx
gitlab=$base/gitlab/lmx
public_repo=$base/bb/mtkravchenko.bitbucket.io

# --gitlab: отправить только GitLab. Папки Bitbucket на диске обновляются как обычно, но ни коммита, ни отправки в них нет:
# 24 декабря 2026 года Bitbucket отказал, пространство больше 1 ГБ.
only=
if [ "$#" -eq 1 ] && [ "$1" = --gitlab ]; then
    only=$gitlab
elif [ "$#" -ne 0 ]; then
    echo "Запустите скрипт без аргументов или с --gitlab." >&2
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

# Публикуется только то, что уже закоммичено и отправлено в main (24 декабря 2026 года): в рабочей папке лежат
# незаконченные файлы других агентов, и раньше они попадали в зеркала. Источник — чистая выгрузка origin/main.
git -C "$source_dir" fetch --quiet origin main
revision=$(git -C "$source_dir" rev-parse refs/remotes/origin/main)
mkdir "$work/source"
git -C "$source_dir" archive --format=tar "$revision" > "$work/source.tar"
tar -xf "$work/source.tar" -C "$work/source"
rm -f "$work/source.tar"
source_dir=$work/source
printf 'Источник: main %s\n' "$revision"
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

# Файлы на Bitbucket хранятся в git обычным способом, без Git LFS (решение владельца, 23 декабря 2026 года).
# Bitbucket Pages отдаёт вместо файлов LFS их указатели по 130 байт: не работали поиск, картинки и документы.
# История не копится и без LFS: каждая публикация — один orphan-коммит с force-push.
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

# Bitbucket destinations always publish as one orphan commit on main (force-push).
# History never accumulates, so delete+recreate is not needed for quota.
# Skip only when main is already a single commit with the same tree.
publish_bitbucket_orphan() {
    message=$1
    identity=$(git var GIT_AUTHOR_IDENT)
    author=${identity%% <*}
    tree=$(git write-tree)
    if [ "$(git rev-list --count HEAD)" -eq 1 ] \
        && [ "$tree" = "$(git rev-parse 'HEAD^{tree}')" ]; then
        printf '%s: уже один orphan-коммит, дерево без изменений.\n' "$PWD"
        return 0
    fi
    commit=$(git commit-tree "$tree" -m "[$author] $message")
    git update-ref refs/heads/main "$commit"
    git reset --hard "$commit"
    if git push --force --quiet origin refs/heads/main:refs/heads/main 2>"$work/push.log"; then
        printf '%s: orphan main отправлен (force) в origin/main.\n' "$PWD"
        return 0
    fi
    printf '%s: не удалось force-push orphan main в origin/main.\n' "$PWD" >&2
    sed -E 's#(https?://)[^/@[:space:]]+@#\1#g' "$work/push.log" >&2
    return 1
}

for mirror in "$bitbucket" "$gitlab"; do
    list=$work/$(basename "$(dirname "$mirror")").files
    # Чёрный список: не переносим VCS и локальные настройки хоста публикации.
    # Корневые build (результаты прогонов) и .venv (Python сервера MCP) тоже не переносим:
    # rsync падал, когда файл в build удаляли во время копирования. Вложенные build копируются как раньше.
    # Остальные пути выгрузки копируются все.
    find . \( -name .git -o -path './.github' -o -path './.gitlab' \
        -o -path './.gitlab-ci.yml' -o -path './bitbucket-pipelines.yml' \
        -o -path './.nojekyll' -o -path './CNAME' -o -path './build' -o -path './.venv' \) -prune -o \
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
# stage_site writes .nojekyll for GitHub Actions Pages; Bitbucket Pages publish
# allowlist is site-only and rejects that host marker.
rm -f "$work/site/.nojekyll"
# Только файлы сайта; --delete убирает прежний полный слепок проекта.
rsync -rltpc --delete --delay-updates -- "$work/site/" "$public_repo/lmx/"

printf '%s/lmx/ → %s\n' "$public_repo" "$bitbucket"
# Опубликованный сайт перекрывает те же пути в проектном зеркале Bitbucket.
rsync -rltpc --delay-updates -- "$public_repo/lmx/" "$bitbucket/"
# Do not leave the GitHub-only marker on the Bitbucket project mirror either.
rm -f "$bitbucket/.nojekyll"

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

# Guardrails so a later sync fails loudly instead of publishing a broken tree.
verify_mirrors() {
    python3 - "$public_repo/lmx" "$bitbucket" "$gitlab" "$source_dir" <<'PY'
import sys
from pathlib import Path

pages, bitbucket, gitlab, source = map(Path, sys.argv[1:])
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
src_html = source / "html"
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
    if [ -n "$only" ] && [ "$repo" != "$only" ]; then
        printf '%s: не отправляется (--gitlab).\n' "$repo"
        continue
    fi
    cd "$repo"
    if [ "$repo" = "$public_repo" ]; then
        scope=lmx/
        message='Update the public LMX site'
        drop_bitbucket_lfs
        add_new_files "$bitbucket" "$scope" "$work/site.files"
        # Full-tree stage: orphan commit must snapshot the whole Pages repo.
        git add -A
        if ! publish_bitbucket_orphan "$message"; then
            result=1
        fi
        continue
    fi
    if [ "$repo" = "$bitbucket" ]; then
        message='Sync the LMX mirror'
        drop_bitbucket_lfs
        add_new_files "$source_dir" "" "$work/bb.files"
        # Full-tree stage so orphan main always matches the working mirror.
        git add -A
        # build_site_index regenerates content-addressed search shards; ensure
        # renamed shards are picked up even if an ignore rule would drop them.
        git add -A -- html/search-index
        if ! publish_bitbucket_orphan "$message"; then
            result=1
        fi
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
            printf '%s: изменения отправлены в origin/main (Pages via mac-lmx runner).\n' "$repo"
        else
            printf '%s: не удалось отправить изменения в origin/main.\n' "$repo" >&2
            sed -E 's#(https?://)[^/@[:space:]]+@#\1#g' "$work/push.log" >&2
            result=1
        fi
    fi
done

verify_mirrors || result=1
exit "$result"
