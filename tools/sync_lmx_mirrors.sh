#!/bin/sh
# Копирование рабочего дерева LMX в локальные зеркала Bitbucket и GitLab.
set -eu

base=/Users/mtk0xf/nyahska_planet/git
source_dir=$base/LMX
bitbucket=$base/bb/lmx
gitlab=$base/gitlab/lmx

if [ "$#" -ne 0 ]; then
    echo "Запустите скрипт без аргументов." >&2
    exit 2
fi
for repo in "$source_dir" "$bitbucket" "$gitlab"; do
    if [ ! -d "$repo" ] || [ ! -e "$repo/.git" ]; then
        echo "Не найден репозиторий: $repo" >&2
        exit 1
    fi
done

# Проверяются только ресурсы сайта и скрипты. Ссылки в документации — часть текста.
site_url='michael0xf\.github\.io|michael0xf\.gitlab\.io|lmx-ff21e8\.gitlab\.io|mtkravchenko\.bitbucket\.io|(github\.com/michael0xf|gitlab\.com/michael0xf|bitbucket\.org/mtkravchenko)/(lmx|lastcontact)([^[:alnum:]_-]|$)'
list=$(mktemp "${TMPDIR:-/tmp}/sync-lmx.XXXXXXXX")
trap 'rm -f "$list"' EXIT
trap 'exit 1' HUP INT TERM
cd "$source_dir"

for mirror in "$bitbucket" "$gitlab"; do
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
