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

# Проверяются только ресурсы сайта и скрипты. Ссылки в документации — часть текста.
site_url='michael0xf\.github\.io|michael0xf\.gitlab\.io|lmx-ff21e8\.gitlab\.io|mtkravchenko\.bitbucket\.io|(github\.com/michael0xf|gitlab\.com/michael0xf|bitbucket\.org/mtkravchenko)/(lmx|lastcontact)([^[:alnum:]_-]|$)'
work=$(mktemp -d "${TMPDIR:-/tmp}/sync-lmx.XXXXXXXX")
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
cd "$source_dir"

for mirror in "$bitbucket" "$gitlab"; do
    list=$work/$(basename "$(dirname "$mirror")").files
    # В список входят также скрытые, новые и игнорируемые Git файлы.
    # Каталог и грамматика содержат ссылки зеркала в обеих языковых версиях.
    # Настройки публикации и служебные данные Git также остаются локальными.
    find . \( -name .git -o -path './.github' -o -path './.gitlab' \
        -o -path './.gitlab-ci.yml' -o -path './bitbucket-pipelines.yml' \
        -o -path './_config.yml' -o -path './.nojekyll' -o -path './CNAME' \
        -o -path './robots.txt' -o -path './sitemap.xml' -o -path './LICENSE' \
        -o -path './html/catalog.en.md' -o -path './html/catalog.ru.md' \
        -o -path './html/LMX_grammar.en.md' -o -path './html/LMX_grammar.ru.md' \
        -o -path './index.html' -o -path './404.html' \) -prune -o \
        \( -type f ! -iname '*.md' \( -path './html/*' -o -name '*.js' \
            -o -name '*.html' -o -path './tools/build_site_index.py' \) \) \
        -exec sh -c '
            mirror=$1
            pattern=$2
            shift 2
            for file do
                for version in "$file" "$mirror/${file#./}"; do
                    [ -f "$version" ] || continue
                    if LC_ALL=C grep -Eiq "$pattern" "$version"; then
                        continue 2
                    else
                        status=$?
                        [ "$status" -eq 1 ] || exit "$status"
                    fi
                done
                printf "%s\0" "$file"
            done
        ' sh "$mirror" "$site_url" {} + -o ! -path . -print0 > "$list"

    printf 'LMX → %s\n' "$mirror"
    # Директории копируются без рекурсивного обхода rsync: каждый путь уже в списке.
    rsync -dltpc -0 --files-from="$list" -- "$source_dir/" "$mirror/"
done

printf '%s → %s/lmx/\n' "$bitbucket" "$public_repo"
# Сборщик берёт документы и адреса сайта из зеркала Bitbucket.
python3 "$bitbucket/tools/build_site_index.py" --publish-to "$work/site"
rsync -rltpc --delay-updates -- "$work/site/" "$public_repo/lmx/"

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

result=0
for repo in "$bitbucket" "$gitlab" "$public_repo"; do
    cd "$repo"
    if [ "$repo" = "$public_repo" ]; then
        scope=lmx/
        message='Update the public LMX site'
        add_new_files "$bitbucket" "$scope" "$work/site.files"
    else
        scope=.
        message='Sync the LMX mirror'
        add_new_files "$source_dir" "" "$work/$(basename "$(dirname "$repo")").files"
    fi
    git add -u -- "$scope"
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
exit "$result"
