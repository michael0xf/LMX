# relink.py: ссылки main на SHA очищенной истории

Скрипт переводит ссылки `github.com/michael0xf/LMX/(blob|tree|commit|raw)/<sha>/…` и
`raw.githubusercontent.com/michael0xf/LMX/<sha>/…` в файлах main. Правила 1–6, пропуски, пины
и проверка байтов описаны в начале `relink.py`.

- Правило 1: старый main (43981fc2) → N, после побайтной проверки файла.
- Правило 2: SHA из карты GitHub (`REPORT.json`, ключ `commits`) → новый SHA на GitHub.
- Правило 4: SHA из карты полной истории GitLab (`--gitlab-map`) → адрес GitLab с полным SHA.
- Правило 6: коммит, которого не знает ни одна карта, → GitLab-коммит из `--extra-map`
  (его строит `resolve_unmapped.py`: по API GitHub — дата, автор, e-mail и полное сообщение, единственное
  совпадение в `--gitlab-repo`); ссылка меняется только если файл по её пути тот же объект в обоих коммитах.

Тесты (каждый строит маленькие репозитории во временной папке):
`python3 -B test_relink.py`, `test_relink_rule1_pins.py`, `test_relink_maps.py`, `test_relink_parsing.py`, `test_relink_rule6.py`.

Прогон без записи (N берётся из ключа `N` карты; содержимое N — из папки, которую распаковал `git archive N`):
```
python3 -B relink.py REPORT.json --new-repo РЕПО_НОВОГО_MAIN --scan-dir ПАПКА_С_N \
  --old-repo РЕПО_СО_СТАРЫМ_MAIN --gitlab-map REPORT2.json --gitlab-repo РЕПО_ПОЛНОЙ_ИСТОРИИ \
  --extra-map EXTRA.json --report-tsv решения.tsv
```
Запись: то же без `--scan-dir`, с `--write`, только в чистом чекауте (грязный файл или файл, изменившийся
после скана, останавливают запись, код 3). `--scan-dir` с записью не принимается (код 2).

`resolve_unmapped.py OLD_REPO GITLAB_REPO OUT.json SHORT_SHA…` — карта для правила 6 (нужен `gh`).

Общий путь `dev/history_rewrite/texts/relink.py` переносит Опус сам: `k3_share` берёт только папку агента.
Скрипт ничего не коммитит и не публикует.
