#!/bin/sh
# Проверки sync_lmx_mirrors.sh из dev/k3-work/mac-haiku/tools (путь можно передать в SYNC_SCRIPT): только локальные репозитории, без сети.
# Рабочие копии и результаты: build/mac-haiku/mirror-try/<случай>/ (пересоздаются при каждом запуске).
# Сохранить вывод с масками адресов:
#   sh check_mirror_publish.sh 2>&1 | sed -E 's#(https?|ssh|git)://[^[:space:]]*#<address>#g' > check-output.txt
set -u

here=$(cd "$(dirname "$0")" && pwd)
repo=$(cd "$here/../../../.." && pwd)
scratch=$repo/build/mac-haiku/mirror-try
script=${SYNC_SCRIPT:-$here/../tools/sync_lmx_mirrors.sh}
mkdir -p "$scratch"

GIT_AUTHOR_NAME=mirror-try
GIT_AUTHOR_EMAIL=mirror-try@example.invalid
GIT_COMMITTER_NAME=mirror-try
GIT_COMMITTER_EMAIL=mirror-try@example.invalid
export GIT_AUTHOR_NAME GIT_AUTHOR_EMAIL GIT_COMMITTER_NAME GIT_COMMITTER_EMAIL

passed=0
failed=0
verdict() {   # $1 = case, $2 = 0 when the case holds, $3 = what was seen
    if [ "$2" -eq 0 ]; then
        passed=$((passed + 1))
        echo "PASS $1: $3"
    else
        failed=$((failed + 1))
        echo "FAIL $1: $3"
    fi
}

# Исходный LMX: сайт, пример ссылок и заглушка сборщика (настоящий сборщик в проверках не запускается).
write_source() {   # $1 = folder of the LMX source
    s=$1
    mkdir -p "$s/tools" "$s/html" "$s/docs" "$s/lmx-dev"
    printf '%s\n' '<!doctype html>' '<title>LMX</title>' \
        '<a href="https://michael0xf.github.io/LMX/">site</a>' > "$s/index.html"
    printf '%s\n' '<!doctype html>' '<meta http-equiv="refresh" content="0; url=/LMX/">' \
        '<a href="/LMX/">home</a>' > "$s/404.html"
    printf '%s\n' 'User-agent: *' 'Sitemap: https://michael0xf.github.io/LMX/sitemap.xml' > "$s/robots.txt"
    printf '%s\n' 'test license' > "$s/LICENSE"
    printf '%s\n' '# docs' > "$s/docs/readme.md"
    printf '%s\n' '// highlighter' > "$s/lmx-dev/hl.js"
    printf '%s\n' '// reader' '  const publishedSite = new URL("https://michael0xf.github.io/LMX/");' \
        '  // link: https://michael0xf.github.io/LMX/html/x.html' > "$s/html/reader.js"
    cat > "$s/html/links.html" <<'HTML'
<!doctype html>
<a href="https://github.com/michael0xf/LMX">root upper</a>
<a href="https://github.com/michael0xf/lmx">root lower</a>
<a href="https://github.com/michael0xf/LMX/blob/main/html/links.html">file blob</a>
<a href="https://github.com/michael0xf/LMX/tree/main/html/links.html">file tree-word</a>
<a href="https://github.com/michael0xf/LMX/tree/main/html">folder tree</a>
<a href="https://github.com/michael0xf/LMX/blob/main/html">folder blob-word</a>
<a href="https://github.com/michael0xf/lmx/blob/main/index.html">lower file</a>
<a href="https://github.com/michael0xf/LMX/blob/0123456789abcdef0123456789abcdef01234567/html/links.html">commit</a>
<a href="https://bitbucket.org/mtkravchenko/lmx/src/0123456789abcdef0123456789abcdef01234567/html/links.html">bitbucket commit</a>
<a href="https://bitbucket.org/mtkravchenko/lmx/src/main/html/links.html">bitbucket main</a>
<a href="https://mtkravchenko.bitbucket.io/lmx/html/x.html">site bitbucket</a>
<a href="https://michael0xf.github.io/LMX/html/x.html">site lmx</a>
HTML
    cat > "$s/tools/build_site_index.py" <<'PYSTUB'
#!/usr/bin/env python3
# Заглушка сборщика для проверок: копирует сайт в --publish-to и пишет индекс поиска (текст из MIRROR_TRY_SHARD_TEXT).
import gzip
import os
import shutil
import sys
from pathlib import Path

mirror = Path(__file__).resolve().parent.parent
text = os.environ.get("MIRROR_TRY_SHARD_TEXT", "plain index")
shard = mirror / "html" / "search-index" / "shard-0001.json.gz"
shard.parent.mkdir(parents=True, exist_ok=True)
shard.write_bytes(gzip.compress(text.encode("utf-8"), mtime=0))
(mirror / "sitemap.xml").write_text("<urlset/>\n", encoding="utf-8")
if "--publish-to" in sys.argv:
    out = Path(sys.argv[sys.argv.index("--publish-to") + 1])
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    for name in ("index.html", "404.html", "robots.txt", "sitemap.xml"):
        shutil.copy2(mirror / name, out / name)
    for name in ("docs", "html", "lmx-dev"):
        shutil.copytree(mirror / name, out / name)
PYSTUB
}

seed_repo() {   # $1 = bare remote path, $2 = folder for the first commit, $3 = text of README.md
    mkdir -p "$2"
    git -C "$2" init -q
    git -C "$2" symbolic-ref HEAD refs/heads/main
    printf '%s\n' "$3" > "$2/README.md"
    git -C "$2" add -A
    git -C "$2" commit -qm "first commit"
    git -C "$2" push -q "$1" main
}

# Случай: bare-репозитории (LMX, GitLab, сайт, bb), рабочие копии, локальный main сайта — неотправленный коммит
# без общей истории. Папка bb/lmx создаётся только для проверки, что скрипт её не трогает.
# В sh нет локальных переменных: helpers сохраняют и возвращают переменную c вызывающего кода.
fixture() {   # $1 = case folder
    keep_c=$c
    c=$1
    chmod -R u+w "$c" 2>/dev/null
    rm -rf "$c"
    mkdir -p "$c/tmp" "$c/remote" "$c/seed" "$c/gitlab" "$c/base/bb"
    for r in lmx gitlab site bb; do
        git init -q --bare "$c/remote/$r.git"
        git -C "$c/remote/$r.git" symbolic-ref HEAD refs/heads/main
    done
    mkdir -p "$c/seed/lmx"
    write_source "$c/seed/lmx"
    git -C "$c/seed/lmx" init -q
    git -C "$c/seed/lmx" symbolic-ref HEAD refs/heads/main
    git -C "$c/seed/lmx" add -A
    git -C "$c/seed/lmx" commit -qm "LMX source"
    git -C "$c/seed/lmx" push -q "$c/remote/lmx.git" main
    git clone -q "$c/remote/lmx.git" "$c/LMX"
    seed_repo "$c/remote/gitlab.git" "$c/seed/gitlab" "gitlab mirror, first commit"
    git clone -q "$c/remote/gitlab.git" "$c/gitlab/lmx"
    seed_repo "$c/remote/bb.git" "$c/seed/bb" "bitbucket folder, first commit"
    git clone -q "$c/remote/bb.git" "$c/base/bb/lmx"
    seed_repo "$c/remote/site.git" "$c/seed/site" "old site root"
    git clone -q "$c/remote/site.git" "$c/site"
    git -C "$c/remote/site.git" rev-parse main > "$c/T"
    git -C "$c/remote/gitlab.git" rev-parse main > "$c/G0"
    git -C "$c/site" checkout -q --orphan unsent
    git -C "$c/site" rm -rq --cached .
    rm -f "$c/site/README.md"
    printf '%s\n' "unsent local commit" > "$c/site/unsent.txt"
    git -C "$c/site" add unsent.txt
    git -C "$c/site" commit -qm "unsent local commit"
    git -C "$c/site" branch -M main
    git -C "$c/site" rev-parse main > "$c/orphan"
    c=$keep_c
}

# Полный запуск скрипта (или с аргументами). SHARD — текст индекса поиска заглушки; вывод в run.log.
run_sync() {   # $1 = case folder, other arguments go to the script
    keep_c=$c
    c=$1
    shift
    env LMX_SYNC_TEST_BASE="$c/base" LMX_SYNC_TEST_SOURCE="$c/LMX" \
        LMX_SYNC_TEST_GITLAB="$c/gitlab/lmx" LMX_SYNC_TEST_SITE="$c/site" \
        TMPDIR="$c/tmp" MIRROR_TRY_SHARD_TEXT="${SHARD:-plain index}" \
        sh "$script" "$@" > "$c/run.log" 2>&1
    status=$?
    c=$keep_c
    return "$status"
}

# Каждая строка списка должна быть отдельной строкой файла; возвращает число пропавших строк.
lines_missing() {   # $1 = file, $2 = list of expected whole lines
    missing=0
    while IFS= read -r line; do
        grep -F -x -q -- "$line" "$1" || missing=$((missing + 1))
    done < "$2"
    return "$missing"
}

# (a) Сайт: новый коммит строится поверх тира сервера, локальный main не родитель.
c=$scratch/a-site-parent
fixture "$c"
run_sync "$c"; rc=$?
new=$(git -C "$c/remote/site.git" rev-parse main)
parent=$(git -C "$c/remote/site.git" rev-parse "main^" 2>/dev/null || echo none)
local_main=$(git -C "$c/site" rev-parse main)
if [ "$rc" -eq 0 ] && [ "$parent" = "$(cat "$c/T")" ] && [ "$new" != "$(cat "$c/orphan")" ] \
    && [ "$local_main" = "$new" ]; then
    verdict "(a) site parent" 0 "rc=0; new commit has the server tip as parent, not the unsent local main; local main moved to it after the push"
else
    verdict "(a) site parent" 1 "rc=$rc; parent=$parent, server tip=$(cat "$c/T"), local main=$local_main"
fi

# (b) Без изменений: второй запуск с тем же содержимым ничего не отправляет.
c=$scratch/b-no-change
fixture "$c"
run_sync "$c"; rc1=$?
first=$(git -C "$c/remote/site.git" rev-parse main)
run_sync "$c"; rc2=$?
second=$(git -C "$c/remote/site.git" rev-parse main)
if [ "$rc1" -eq 0 ] && [ "$rc2" -eq 0 ] && [ "$first" = "$second" ] \
    && grep -q 'ничего не отправлено' "$c/run.log"; then
    verdict "(b) no change sends nothing" 0 "second run rc=0, server main unchanged, log says nothing was sent"
else
    verdict "(b) no change sends nothing" 1 "rc1=$rc1 rc2=$rc2; main before=$first after=$second"
fi

# (c) Чужой тир на сервере: отказ, ничего не перезаписано, оба хеша напечатаны.
c=$scratch/c-foreign-tip
fixture "$c"
git -C "$c/seed/site" commit -q --allow-empty -m "foreign commit"
git -C "$c/seed/site" push -q "$c/remote/site.git" main
foreign=$(git -C "$c/remote/site.git" rev-parse main)
run_sync "$c"; rc=$?
after=$(git -C "$c/remote/site.git" rev-parse main)
tracking=$(git -C "$c/site" rev-parse refs/remotes/origin/main)
local_main=$(git -C "$c/site" rev-parse main)
if [ "$rc" -ne 0 ] && [ "$after" = "$foreign" ] && [ "$tracking" = "$(cat "$c/T")" ] \
    && [ "$local_main" = "$(cat "$c/orphan")" ] && grep -q "$foreign" "$c/run.log" \
    && grep -q "$(cat "$c/T")" "$c/run.log"; then
    verdict "(c) foreign server tip" 0 "rc=$rc; server main kept the foreign commit; local main and expectation unchanged; log prints both hashes"
else
    verdict "(c) foreign server tip" 1 "rc=$rc; server=$after foreign=$foreign tracking=$tracking"
fi

# (d) --dry-run: ни один ref не изменился, число файлов и размер пакета напечатаны.
c=$scratch/d-dry-run
fixture "$c"
dry_refs() {
    for r in "$c/remote/site.git" "$c/site" "$c/remote/gitlab.git" "$c/gitlab/lmx"; do
        git -C "$r" for-each-ref
    done
}
dry_refs > "$c/refs-before.txt"
run_sync "$c" --dry-run; rc=$?
dry_refs > "$c/refs-after.txt"
dry_line=$(grep -- '--dry-run: изменённых' "$c/run.log" | sed -E 's/^.*--dry-run: //')
if [ "$rc" -eq 0 ] && cmp -s "$c/refs-before.txt" "$c/refs-after.txt" \
    && grep -q -- '--dry-run: изменённых файлов [1-9]' "$c/run.log" && grep -q 'МБ' "$c/run.log"; then
    verdict "(d) dry-run" 0 "rc=0; no remote or local ref changed; printed: $dry_line"
else
    verdict "(d) dry-run" 1 "rc=$rc; refs changed or no count printed; line: $dry_line"
fi

# (e) Папка bb/lmx не меняется и её remote тот же; в скрипте нет --with-repository и обращений к bb/lmx.
c=$scratch/e-bb-folder-untouched
fixture "$c"
bbdir=$c/base/bb/lmx
bb_state() {
    ( cd "$bbdir" && find . -print0 | sort -z | xargs -0 stat -f '%N %m %z %Lp' )
    git -C "$bbdir" rev-parse HEAD
    git -C "$bbdir" remote -v
}
bb_state > "$c/bb-before.txt"
# Права файлов сохраняются точно (git-объекты лежат как 444) и возвращаются из списка.
( cd "$bbdir" && find . -exec stat -f '%Lp %N' {} + ) > "$c/bb-modes.txt"
chmod -R a-w "$bbdir"
run_sync "$c"; rc=$?
( cd "$bbdir" && while read -r mode path; do chmod "$mode" "$path"; done < "$c/bb-modes.txt" )
bb_state > "$c/bb-after.txt"
with_flag=$(grep -c -e '--with-repository' "$script")
bb_refs=$(grep -v '^[[:space:]]*#' "$script" | grep -c 'bb/lmx')
if [ "$rc" -eq 0 ] && cmp -s "$c/bb-before.txt" "$c/bb-after.txt" \
    && [ "$with_flag" -eq 0 ] && [ "$bb_refs" -eq 0 ]; then
    verdict "(e) bb/lmx untouched" 0 "rc=0 with the folder read-only; its files, HEAD and remote unchanged; --with-repository=$with_flag, bb/lmx code references=$bb_refs"
else
    verdict "(e) bb/lmx untouched" 1 "rc=$rc; with-repository=$with_flag; bb/lmx references=$bb_refs; snapshot equal: $(cmp -s "$c/bb-before.txt" "$c/bb-after.txt" && echo yes || echo no)"
fi

# (f) Ссылки: корень, файл, папка, коммит (без изменений), регистр LMX/lmx, адрес сайта не меняется.
c=$scratch/f-links
fixture "$c"
run_sync "$c"; rc=$?
git -C "$c/remote/site.git" show main:lmx/html/links.html > "$c/site-links.html" 2>/dev/null
cp "$c/gitlab/lmx/html/links.html" "$c/gitlab-links.html" 2>/dev/null
cat > "$c/expect-common.txt" <<'EOF'
<a href="https://github.com/michael0xf/LMX/blob/0123456789abcdef0123456789abcdef01234567/html/links.html">commit</a>
<a href="https://github.com/michael0xf/LMX/blob/0123456789abcdef0123456789abcdef01234567/html/links.html">bitbucket commit</a>
<a href="https://gitlab.com/michael0xf/lmx">root upper</a>
<a href="https://gitlab.com/michael0xf/lmx">root lower</a>
<a href="https://gitlab.com/michael0xf/lmx/-/blob/main/html/links.html">file blob</a>
<a href="https://gitlab.com/michael0xf/lmx/-/blob/main/html/links.html">file tree-word</a>
<a href="https://gitlab.com/michael0xf/lmx/-/tree/main/html">folder tree</a>
<a href="https://gitlab.com/michael0xf/lmx/-/tree/main/html">folder blob-word</a>
<a href="https://gitlab.com/michael0xf/lmx/-/blob/main/index.html">lower file</a>
<a href="https://gitlab.com/michael0xf/lmx/-/blob/main/html/links.html">bitbucket main</a>
<a href="https://mtkravchenko.bitbucket.io/lmx/html/x.html">site bitbucket</a>
EOF
{ cat "$c/expect-common.txt"; echo '<a href="https://mtkravchenko.bitbucket.io/lmx/html/x.html">site lmx</a>'; } > "$c/expect-bb.txt"
{ cat "$c/expect-common.txt"; echo '<a href="https://michael0xf.gitlab.io/lmx/html/x.html">site lmx</a>'; } > "$c/expect-gl.txt"
if [ "$rc" -eq 0 ] && lines_missing "$c/site-links.html" "$c/expect-bb.txt" \
    && lines_missing "$c/gitlab-links.html" "$c/expect-gl.txt" \
    && ! grep -q 'bitbucket\.org' "$c/site-links.html" && ! grep -q 'bitbucket\.org' "$c/gitlab-links.html" \
    && ! grep -q 'github\.com/michael0xf/LMX/blob/main' "$c/site-links.html" \
    && ! grep -q 'github\.com/michael0xf/LMX/blob/main' "$c/gitlab-links.html"; then
    verdict "(f) link cases" 0 "rc=0; both copies (Bitbucket site and GitLab) have the expected root, file, folder, commit and site links"
else
    verdict "(f) link cases" 1 "rc=$rc; missing lines bitbucket=$(lines_missing "$c/site-links.html" "$c/expect-bb.txt"; echo $?) gitlab=$(lines_missing "$c/gitlab-links.html" "$c/expect-gl.txt"; echo $?)"
fi

# (g) Индекс поиска: gzip со старым адресом останавливает публикацию сайта; тот же файл без адреса проходит.
c=$scratch/g-shard-with-address
fixture "$c"
SHARD='<a href="https://bitbucket.org/mtkravchenko/lmx/src/main/x">x</a>'
run_sync "$c"; rc1=$?
after1=$(git -C "$c/remote/site.git" rev-parse main)
c2=$scratch/g-shard-without-address
fixture "$c2"
SHARD='<a href="https://gitlab.com/michael0xf/lmx/-/blob/main/x">x</a>'
run_sync "$c2"; rc2=$?
after2=$(git -C "$c2/remote/site.git" rev-parse main)
SHARD=
if [ "$rc1" -ne 0 ] && [ "$after1" = "$(cat "$c/T")" ] && grep -q 'старый адрес' "$c/run.log" \
    && [ "$rc2" -eq 0 ] && [ "$after2" != "$(cat "$c2/T")" ]; then
    verdict "(g) search-index check" 0 "gzip with the old address: rc=$rc1, site not sent; same file without it: rc=$rc2, site sent"
else
    verdict "(g) search-index check" 1 "with address rc=$rc1 site-unchanged=$([ "$after1" = "$(cat "$c/T")" ] && echo yes || echo no); without rc=$rc2"
fi

# (h) Дополнительно: --gitlab отправляет только GitLab.
c=$scratch/h-gitlab-only
fixture "$c"
run_sync "$c" --gitlab; rc=$?
site_now=$(git -C "$c/remote/site.git" rev-parse main)
gitlab_now=$(git -C "$c/remote/gitlab.git" rev-parse main)
if [ "$rc" -eq 0 ] && [ "$site_now" = "$(cat "$c/T")" ] && [ "$gitlab_now" != "$(cat "$c/G0")" ]; then
    verdict "(h) --gitlab sends only GitLab" 0 "rc=0; site not sent; GitLab main moved"
else
    verdict "(h) --gitlab sends only GitLab" 1 "rc=$rc; site unchanged=$([ "$site_now" = "$(cat "$c/T")" ] && echo yes || echo no)"
fi

# (i) Читатель: строка const publishedSite остаётся на сайте и на зеркале GitLab; соседний адрес GitHub заменяется как раньше.
c=$scratch/i-reader-published-site
fixture "$c"
run_sync "$c"; rc=$?
line='  const publishedSite = new URL("https://michael0xf.github.io/LMX/");'
site_reader=$(git -C "$c/remote/site.git" show main:lmx/html/reader.js 2>/dev/null || true)
gitlab_reader=$(cat "$c/gitlab/lmx/html/reader.js" 2>/dev/null || true)
if [ "$rc" -eq 0 ] && printf '%s\n' "$site_reader" | grep -F -x -q -- "$line" \
    && printf '%s\n' "$gitlab_reader" | grep -F -x -q -- "$line" \
    && printf '%s\n' "$site_reader" | grep -q 'https://mtkravchenko.bitbucket.io/lmx/html/x.html' \
    && printf '%s\n' "$gitlab_reader" | grep -q 'https://michael0xf.gitlab.io/lmx/html/x.html'; then
    verdict "(i) reader keeps the published GitHub site" 0 "rc=0; const publishedSite kept on the site and on the GitLab mirror; the other GitHub site link localized"
else
    verdict "(i) reader keeps the published GitHub site" 1 "rc=$rc; site line=$(printf '%s\n' "$site_reader" | grep -c -F -x -- "$line"); gitlab line=$(printf '%s\n' "$gitlab_reader" | grep -c -F -x -- "$line")"
fi

# (j) Без строки const publishedSite запуск останавливается до отправки: сайт и GitLab не двигаются.
c=$scratch/j-no-published-line
fixture "$c"
grep -v 'const publishedSite' "$c/seed/lmx/html/reader.js" > "$c/reader.tmp" && mv "$c/reader.tmp" "$c/seed/lmx/html/reader.js"
git -C "$c/seed/lmx" commit -qam "reader without the published copy"
git -C "$c/seed/lmx" push -q "$c/remote/lmx.git" main
run_sync "$c"; rc=$?
site_now=$(git -C "$c/remote/site.git" rev-parse main)
gitlab_now=$(git -C "$c/remote/gitlab.git" rev-parse main)
if [ "$rc" -ne 0 ] && [ "$site_now" = "$(cat "$c/T")" ] && [ "$gitlab_now" = "$(cat "$c/G0")" ] \
    && grep -q 'const publishedSite' "$c/run.log"; then
    verdict "(j) missing published copy stops the run" 0 "rc=$rc; nothing sent: site and GitLab main unchanged; the log names const publishedSite"
else
    verdict "(j) missing published copy stops the run" 1 "rc=$rc; site unchanged=$([ "$site_now" = "$(cat "$c/T")" ] && echo yes || echo no); gitlab unchanged=$([ "$gitlab_now" = "$(cat "$c/G0")" ] && echo yes || echo no)"
fi


# (k) Переименование по регистру: в зеркале GitLab закоммичено имя с заглавной буквой, в источнике строчное.
# После запуска GitLab и диск несут строчное имя; коммит содержит переименование.
c=$scratch/k-case-rename
fixture "$c"
E=docs/core_catalog/bindings/extensions
mkdir -p "$c/seed/lmx/$E"
printf '%s\n' 'include: "../audio.lm2"' > "$c/seed/lmx/$E/media_tinysoundfont.lm2"
git -C "$c/seed/lmx" add -A
git -C "$c/seed/lmx" commit -qm "lowercase name in the source"
git -C "$c/seed/lmx" push -q "$c/remote/lmx.git" main
git -C "$c/LMX" pull -q --ff-only origin main
mkdir -p "$c/gitlab/lmx/$E"
printf '%s\n' 'include: "../audio.lm2"' > "$c/gitlab/lmx/$E/media_TinySoundFont.lm2"
git -C "$c/gitlab/lmx" add -A
git -C "$c/gitlab/lmx" commit -qm "uppercase name in the mirror"
git -C "$c/gitlab/lmx" push -q origin main
run_sync "$c" --gitlab; rc=$?
remote_names=$(git -C "$c/remote/gitlab.git" ls-tree -r --name-only main | grep -i 'tinysoundfont' | tr '\n' ' ')
disk_names=$(ls "$c/gitlab/lmx/$E" | grep -i tinysound | tr '\n' ' ')
pushed=$(grep -c "изменения отправлены в origin/main" "$c/run.log")
if [ "$pushed" -ge 1 ] && [ "$remote_names" = "$E/media_tinysoundfont.lm2 " ] && [ "$disk_names" = "media_tinysoundfont.lm2 " ]; then
    verdict "(k) case-only rename reaches GitLab" 0 "pushed; GitLab main and the disk hold the lowercase name only (rc=$rc: the site verify has no site folder in this trial)"
else
    verdict "(k) case-only rename reaches GitLab" 1 "rc=$rc; GitLab names [$remote_names]; disk [$disk_names]"
fi

# (l) Посторонняя запись в индексе зеркала GitLab: запуск останавливается до отправки.
c=$scratch/l-stray-staged
fixture "$c"
printf '%s\n' 'stray' > "$c/gitlab/lmx/stray.txt"
git -C "$c/gitlab/lmx" add stray.txt
run_sync "$c" --gitlab; rc=$?
gitlab_now=$(git -C "$c/remote/gitlab.git" rev-parse main)
if [ "$rc" -ne 0 ] && [ "$gitlab_now" = "$(cat "$c/G0")" ] && grep -q 'stray.txt' "$c/run.log"; then
    verdict "(l) stray staged path stops the run" 0 "rc=$rc; GitLab main unchanged; the log names stray.txt"
else
    verdict "(l) stray staged path stops the run" 1 "rc=$rc; GitLab main unchanged=$([ "$gitlab_now" = "$(cat "$c/G0")" ] && echo yes || echo no)"
fi

echo "RESULT: $passed passed, $failed failed"
[ "$failed" -eq 0 ]
