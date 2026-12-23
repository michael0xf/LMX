# Старые рабочие деревья git: что в каждом, что только в нём

Составил finder (Windows), часть 3 поручения Opus. Ничего не удалено и не изменено: только `git worktree list`, `status`, поиск коммитов в ссылках. Размер — `du -sk` (KB); где не успел за 60 с, стоит `>60 с`. «В main» — коммит является предком `origin/main`. «Ссылки» — имена ссылок, содержащих коммит; «нет» значит, что коммит нигде не назван, кроме HEAD этого дерева.

Всего деревьев: 27 (основное `C:/Nyasha_Planet/LMX` и 26 других). Основное — не старое, в таблицу не входит. Деревья, у которых папка пропала, нет.

## Таблица

| дерево (путь) | размер | коммит | в main | ссылки | состояние (`git status`) | вывод |
|---|---|---|---|---|---|---|
| `C:/Nyasha_Planet/worktrees/join142` | 13110 KB | c34671d0f | да | main (предок) | 12 изменённых файлов `kernel-3` и `tests` (`M`), 1 новый `copy_scale.lm2` | **несохранённая работа**: все 12 файлов отличаются от версии на main |
| `.codex/worktrees/k3-frames-c-base/LMX` | 1856 KB | f5fec9c9e | да | `haiku-archive/*` | 64971 удалений в индексе (`D `), 1 неотслеживаемая папка `lmx-dev/` (209 файлов) | дерево почти пустое; папка `lmx-dev/` не закоммичена, её 209 blob есть в репозитории, достижимость не проверял |
| `.codex/worktrees/luna-doctools-accept/LMX` | >60 с | e31c20599 | да | `haiku-archive/*` | 5 изменённых (`M`) | изменения не сравнивал с main |
| `.codex/worktrees/luna-doctools/LMX` | >60 с | b2144c9db | да | `haiku-archive/*` | 5 изменённых (`M`) | то же |
| `.codex/worktrees/luna-k3-castdocs/LMX` | >60 с | 09835dbb2 | да | `haiku-archive/*` | 15 изменённых (`M`), в `docs/core_catalog` | то же |
| `.codex/worktrees/s4-0-probe/LMX` | >60 с | e2b6dad05 | да | `codex-keep/*` | 2 неотслеживаемых: `lmx-dev/bootstrap/s40_probe.py`, `lmx-dev/kernel-draft/tests/s4_probe.lm2` | неотслеживаемые файлы — только здесь |
| `.codex/worktrees/terra-d1-9b-wip/LMX` | 34424 KB | 7155556a2 | нет | нет | 1 неотслеживаемая папка `dev/k3-frames/terra/shape-preparation-gate-e2eb/` | **коммит нигде не назван**, папка не в main |
| `.codex/worktrees/terra-d1-collision-fix/LMX` | 42156 KB | 44a0e16ba | нет | нет | 5 неотслеживаемых папок `dev/k3-frames/terra/*gate*` | коммит и папки только здесь |
| `.codex/worktrees/terra-d1-connection/LMX` | >60 с | 123349f01 | нет | нет | 1 папка `data-contract-gate-123` | коммит и папка только здесь |
| `.codex/worktrees/terra-d1-dc2/LMX` | >60 с | 4a4b4bb6c | нет | нет | 1 папка `data-contract-gate-4a4` | коммит и папка только здесь |
| `.codex/worktrees/terra-d1-frames-647/LMX` | >60 с | e56911378 | нет | нет | 78 неотслеживаемых файлов в `dev/k3-frames/terra/shape-fcell-comma-31c/` и др. | коммит и файлы только здесь |
| `.codex/worktrees/terra-d1-g1i-scratch/LMX` | 18938 KB | 163a5be9c | нет | нет | 3 неотслеживаемых `.lm2` в `dev/k3-frames/terra/` | коммит и файлы только здесь |
| `.codex/worktrees/terra-d1-main-9553/LMX` | >60 с | 6474fb92a | нет | нет | 1 папка `shared-relation-gate-647` | коммит и папка только здесь |
| `.codex/worktrees/terra-d1-mask-gate/LMX` | >60 с | 9ebd5e484 | нет | нет | 1 папка `mask-writer-gate-9eb` | коммит и папка только здесь |
| `.codex/worktrees/terra-d1-probes-ecbb/LMX` | 3351 KB | ecbbfc5e6 | нет | нет | 1 папка `bootstrap-probes-ecbb` | коммит и папка только здесь |
| `.codex/worktrees/terra-d1-pub2/LMX` | 43866 KB | aaa533347 | да | `haiku-archive/*` | 3 неотслеживаемых папки `collision-assertions-gate-*` | папки только здесь |
| `.codex/worktrees/terra-d1-roundtrip-gate/LMX` | >60 с | aef514713 | нет | нет | 1 папка `shape-roundtrip-gate-aef` | коммит и папка только здесь |
| `.codex/worktrees/terra-d1-shapefacts-224e/LMX` | 1 KB | 224ea078b | нет | нет | 65477 удалений (`D `): дерево пустое | содержимое есть только в коммите 224ea078b, он нигде не назван |
| `.codex/worktrees/terra-d1-shapefacts-6c/LMX` | 18881 KB | 6c1d4e30b | нет | нет | 1 папка `shape-facts-gate-6c` | коммит и папка только здесь |
| `.codex/worktrees/terra-d1-shapefacts-a725/LMX` | 18873 KB | a725a0369 | нет | нет | 1 папка `shape-facts-gate-a725` | коммит и папка только здесь |
| `.codex/worktrees/terra-d1-typing-93f/LMX` | 18864 KB | 93fcae180 | нет | нет | 1 папка `typing-known-relation-gate-93f` | коммит и папка только здесь |
| `.codex/worktrees/terra-k2-grouped-reach/LMX` | 19311 KB | 37d80f966 | нет | нет | 2 изменённых (`lmx-dev/bootstrap/completion.py`, `model.py`), 2 неотслеживаемых теста | коммит и файлы только здесь |
| `.codex/worktrees/terra-k2-record-seam/LMX` | 19295 KB | 0ba737d60 | нет | нет | 1 изменённый `completion.py`, 1 неотслеживаемый тест | коммит и файлы только здесь |
| `.codex/worktrees/terra-k3-d1-ab/LMX` | 18836 KB | 8758a6a82 | нет | нет | 1 папка `definition-collision-gate-8758` | коммит и папка только здесь |
| `.codex/worktrees/terra-k3-d1-wip2/LMX` | 18948 KB | 3d8b4e9dc | нет | нет | 3 папки и 1 `.lm2` в `dev/k3-frames/terra/` | коммит и файлы только здесь |
| `.codex/worktrees/terra-k3-d1/LMX` | >60 с | 8e3529e47 | нет | нет | 8 проиндексированных изменений (`M `) в `dev/k3-frames/terra/` и `lmx-dev/kernel-3/kernel/lower_call.lm2` и др. | коммит и изменения только здесь |

## Что это значит

- **Несохранённая работа в дереве, которой нет ни в одном коммите:** `join142` (12 файлов `kernel-3` плюс новый файл), `k3-frames-c-base` (папка `lmx-dev/`), `s4-0-probe` (2 файла), `terra-d1-pub2`, `terra-k2-*`, `terra-k3-d1*`, `terra-d1-*` с неотслеживаемыми папками. Удалять дерево значит потерять эти файлы; удалять ничего не надо без решения автора.
- **Коммиты, которые нигде не названы:** 19 деревьев `terra-*` (пять из них с незакоммиченными папками): их HEAD не в `origin/main` и не в ссылках. Если дерево удалить, коммит станет недостижим и будет удалён сборщиком мусора.
- **Изменения, которые я не сравнивал с main:** `luna-doctools-accept`, `luna-doctools`, `luna-k3-castdocs` — по 5–15 изменённых файлов; коммиты в main, но изменения могут быть нигде.
- **Не проверено:** достижимость blob папки `lmx-dev/` в `k3-frames-c-base`; точные размеры деревьев там, где `>60 с`.
