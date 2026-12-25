# html/search-index: кто читает и пишет, и что сломается без закоммиченных файлов

Поиск по чтению кода. Ничего не запускалось и не менялось. HEAD для поиска: 2992f83c6 (Mac).

Вердикт в конце строки: «ломается» — без закоммиченных shards/manifest падает проверка или работа; «не ломается» — ни читает, ни требует закоммиченных файлов (сам пересобирает или работает на временных данных); «меняется» — поведение меняется, но без падения; «неясно» — не проверено запуском.

Контекст: в Pages-сборке (`pages.yml:34`, `--publish-to _site --publish-committed`) индекс строится в staging заново (`rebuild_staged_search_index`, `build_site_index.py:1407–1426`), поэтому сама публикация Pages не читает закоммиченные shards.

## Скрипты Python и Node

| файл:строка | читает или пишет | что сломается без закоммиченных файлов | вердикт |
| --- | --- | --- | --- |
| tools/build_site_index.py:55 | `SEARCH_INDEX = Path("html/search-index")` — путь, константа | ничего само по себе | не ломается |
| tools/build_site_index.py:428–446 `run_site_search` | пишет `ROOT/html/search-index` через `build_site_search.mjs --output`; с `check=True` добавляет `--check` (сверка с тем, что на диске) | `--check` сверяет диск: без файлов проверка падает, refresh пересоздаёт | ломается (check) / не ломается (refresh) |
| tools/build_site_index.py:1553–1556 (`--refresh-search-index`, `--check-search-index`) | вызывает `run_site_search`, пишет или сверяет | `--check-search-index` падает без файлов; refresh создаёт заново | ломается (check) |
| tools/build_site_index.py:1613 (`--check`) | `run_site_search(check=True)` внутри общей проверки | общая проверка `--check` падает | ломается |
| tools/build_site_index.py:1629 (обычный путь без `--publish-*`) | пишет индекс в ROOT | не читает; восстанавливает файлы | меняется (пишет в рабочую копию) |
| tools/build_site_index.py:1407–1426 `rebuild_staged_search_index` | удаляет и пишет staging-индекс (`rmtree` сначала) | не читает закоммиченные файлы | не ломается |
| tools/build_site_index.py:1498–1501 staging copytree с `ignore=…"search-index"` | пропускает закоммиченный индекс при копировании | не читает | не ломается |
| tools/build_site_index.py:1534–1546 `--publish-committed` | `stage_site` → `search_publication_inputs()` | не читает shards; список берётся из `git ls-files --cached --others` (`:269–283`) | не ломается |
| tools/build_site_index.py:315 и :1388 | пропускает `SEARCH_INDEX` при индексации и в staging | ничего | не ломается |
| tools/build_site_search.mjs:157 | при обходе входов пропускает `html/search-index` | ничего | не ломается |
| tools/build_site_search.mjs:223 | пишет shards (`packed('shard', …)`) | пишет, не читает | не ломается |
| tools/build_site_search.mjs:287–289 | выход по умолчанию `html/search-index`; `--check` вызывает `checkIndex` (`:289`). Единственный вызывающий CLI с `--check` в репозитории — `build_site_index.py` `run_site_search(check=True)` (:428–446, аргумент добавляется там). Тесты импортируют функции `buildIndex`/`checkIndex` (`tests/viewer/site_search.test.mjs:12`), CLI не вызывают | сверка с диском; без файлов — падает, как у build_site_index.py | ломается (через build_site_index.py --check) |
| tools/sync_lmx_mirrors.sh:344–350 | пропускает `html/search-index` при сравнении зеркала | ничего | не ломается |
| tools/sync_lmx_mirrors.sh:466–470 и :509–512 | `git add -A -- html/search-index` для зеркала: коммитит сгенерированные shards | если файлы не закоммичены, зеркало будет добавлять их снова | меняется (решение для плана удаления) |

## Браузерный код

| файл:строка | читает или пишет | что сломается без закоммиченных файлов | вердикт |
| --- | --- | --- | --- |
| html/site-search.mjs:106 | читает `search-index/manifest.json` относительно htmlDir в браузере | в локальной `html/` (не Pages) поиск покажет ошибку 404 | ломается (локально), на Pages — нет |
| html/site-search-worker.mjs | читает shards по манифесту | то же, что `site-search.mjs:106` | ломается (локально) |
| html/reader.js:236, :964 | импортирует `site-search.mjs`; сам файлы индекса не читает | ничего | не ломается |
| html/site-search.README.md:127–130 | команды `--refresh-search-index`, `--check-search-index`, тесты | `--check-search-index` падает | ломается (check) |

## Тесты

| файл:строка | читает или пишет | что сломается без закоммиченных файлов | вердикт |
| --- | --- | --- | --- |
| tests/viewer/site_search.test.mjs:118–124 | пишет в временный каталог `root/html/search-index` | ничего | не ломается |
| tests/viewer/navigation_trail_browser.mjs:42, :47 | подставляет фикстуры в память (`fixtureFiles`) | ничего | не ломается |
| tests/viewer/site_search_browser.mjs:71, :104–108, :149–163 | следит за запросами `search-index/`; ждёт 404 при отсутствии manifest; ожидает результат `media_miniaudio.ru.md` (:100). Сервер: `createServer` на `127.0.0.1` (:28–42) отдаёт файлы из рабочей копии проекта по пути `/LMX/…` (`:30–36`), не из Pages и не из git; запросы идут с диска | тест смотрит на файлы на диске, а не в git: удаление из индекса git само по себе не ломает, пока файлы лежат на диске; если их нет на диске — manifest даёт 404 и тест с результатами падает | не ломается при наличии файлов на диске; без файлов на диске — ломается |
| tests/viewer/test_site_search_publication.py:30 | фикстура `html/search-index/generated.json` во временном каталоге; проверяет, что индекс не индексирует сам себя | ничего | не ломается |

## Конфигурация и workflow

| файл:строка | читает или пишет | что сломается без закоммиченных файлов | вердикт |
| --- | --- | --- | --- |
| .github/workflows/pages.yml:34 | `build_site_index.py --publish-to _site --publish-committed` | ничего (индекс строится заново); комментарий `:3–4` описывает именно это | не ломается |
| .gitattributes:26 `*.gz -text` | атрибут для всех `.gz` | ничего | не ломается |
| .gitignore | нет правила для `html/search-index` | после удаления из индекса git `add -A` снова подберёт файлы: правило нужно добавить | меняется (решение для плана) |
| AGENTS.md:77 | текст правила: версии индексов публикуются обычными коммитами | документ устарел, если индекс вынесен из git | меняется (документ) |
| HISTORY_REWRITE_PLAN_2026-12.md:49 | упоминает `html/search-index/**/*.json.gz` для очистки истории | ничего | не ломается |

## Вне репозитория (dev/, для полноты)

| файл:строка | читает или пишет | что сломается без закоммиченных файлов | вердикт |
| --- | --- | --- | --- |
| dev/k3-work/mac-haiku/tools/site_check.py:26, :116 | читает `manifest.json` и shards по путям | проверка падает | ломается |
| dev/k3-work/mac-haiku/mirror-try/check_mirror_publish.sh:72, :296–298 | читает shard в зеркале, проверка (g) | проверка падает | ломается |
| dev/k3-work/mac-haiku/sync/draft-*.sh, sync-gitlab-only.patch, sync_lmx_mirrors.sh:348–350, :469, :520 | дубликаты строк `tools/sync_lmx_mirrors.sh` | как у `tools/sync_lmx_mirrors.sh` | меняется |
| dev/history_rewrite/texts/public_check.sh:9, :14 | запрашивает манифест на опубликованном сайте | проверка опубликованного сайта, не репозитория | неясно |
| dev/history_rewrite/texts/resum.py:8 | исключает `html/search-index` из списка данных | ничего | не ломается |
| dev/k3-work/mac-finder/SITES-TO-CHECK.tsv (строки 11, 26, 41) | адреса манифеста на трёх сайтах | проверка сайтов | неясно |

## Что не найдено

- `tools/lmx_dev/` в текущем дереве: ссылок на `html/search-index` нет (в `previous-lmx-implementation/` есть только заметки финдера о файлах, которые пишут другие скрипты).
- `lmx-dev/kernel-3/`: ссылок нет.
- `html/reader.js` файлы индекса напрямую не читает.
- Мест, где код падает именно из-за отсутствия файлов в git, кроме перечисленных check-путей, не найдено по чтению; запуск не делался.
