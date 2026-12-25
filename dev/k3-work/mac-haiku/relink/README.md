# relink.py: ссылки main на SHA очищенной истории

Скрипт переводит ссылки `github.com/michael0xf/LMX/(blob|tree|commit|raw)/<sha>/…` и
`raw.githubusercontent.com/michael0xf/LMX/<sha>/…` в файлах main. Правила 1–6, пропуски, пины
и проверка байтов описаны в начале `relink.py`.

- Правило 1: старый main (43981fc2) → N, после побайтной проверки пути (`git rev-parse` двух коммитов).
- Правило 2: SHA из карты GitHub (`REPORT.json`, ключ `commits`) → новый SHA той же длины.
- Правило 4: SHA из карты полной истории GitLab (`--gitlab-map`) → адрес GitLab с полным SHA.
- Правило 6: коммит, которого не знает ни одна карта → GitLab-коммит из `--extra-map` (его строит
  `resolve_unmapped.py`); меняется, только если файл по её пути тот же объект в обоих коммитах.

Пропуски (считаются, но не меняются): BASE, RECEIPT-*, `dev/history_rewrite/mapping-*` и `paused-*`,
`LMX_blog/`, `dev/archive/`, таблицы finder'а `dev/k3-work/*/COMMIT-LINKS*.tsv` и
`dev/k3-work/*/LMX-BLOG-LINK-FORMS*` (записи, не правятся). Строки журнала из `--go-list`
(формат `файл:строка`, по одной на строку) меняются как обычные ссылки.

Скорость: ссылки ищутся только в текстовых файлах, где есть `michael0xf/LMX` (без учёта регистра)
или пин; обычный текст с SHA считается только с `--count-plain`.

## Тесты

`python3 -B test_relink.py`, `test_relink_rule1_pins.py`, `test_relink_maps.py`,
`test_relink_parsing.py`, `test_relink_rule6.py`, `test_relink_v2.py` (счёт SHA по флагу, `--scan-rev`
равен проверке рабочего дерева, `--go-list`, `--preview`, `--progress`, пропуски финдера).

## Прогон без записи

```
python3 -B relink.py REPORT.json --new-repo РЕПО_CLEANED --old-repo РЕПО_СО_СТАРЫМ_MAIN \
  --scan-rev КОММИТ --scan-repo РЕПО_С_КОММИТОМ --gitlab-map REPORT2.json --gitlab-repo РЕПО_ПОЛНОЙ_ИСТОРИИ \
  --extra-map EXTRA.json --go-list go-lines.txt --preview preview.txt --progress progress.txt \
  --report-tsv decisions.tsv
```

`--scan-rev` читает файлы из дерева коммита (`git ls-tree`, `git cat-file`): без распаковки и без
чекаута. `--scan-dir` (распакованная папка N) остался для старых прогонов.

## Запись (после разреза, по слову mac-opus)

То же, но в чистом чекауте нового main, без `--scan-rev` и `--scan-dir`, с `--write` и `--go-list`.
Грязный файл или файл, изменившийся после скана, останавливают запись (код 3). Скрипт ничего не
коммитит.

## Время (25 декабря 2026)

- Дерево N из `fast15/candidate.git` (65242 файла), `--scan-rev`: 118 с; прежняя версия 641 с.
  TSV побайтно совпал с прежним пробным прогоном.
- Тот же прогон с `--count-plain`: 237 с; 80404 обычных SHA в 1103 файлах, как раньше.
- `origin/main` (см. DRY-RUN-20261225.md): 124 с.

`resolve_unmapped.py OLD_REPO GITLAB_REPO OUT.json SHORT_SHA…` — карта для правила 6 (нужен `gh`).

Общий путь `dev/history_rewrite/texts/relink.py` переносит Опус сам: `k3_share` берёт только папку
агента. Скрипт ничего не коммитит и не публикует.
