# relink.py: ссылки main на SHA очищенной истории

Скрипт переводит ссылки `github.com/michael0xf/LMX/(blob|tree|commit|raw)/<sha>/…` и
`raw.githubusercontent.com/michael0xf/LMX/<sha>/…` в файлах main. Правила 1–5, пропуски, пины
и проверка байтов описаны в начале `relink.py`.

- Тесты (каждый строит маленький репозиторий во временной папке): `python3 -B test_relink*.py`
  (четыре файла: `test_relink.py`, `test_relink_rule1_pins.py`, `test_relink_maps.py`, `test_relink_parsing.py`).
- Прогон без записи, N берётся из ключа `N` карты:
  `python3 -B relink.py REPORT.json --new-repo РЕПО_НОВОГО_MAIN --scan-dir ПАПКА_С_N --old-repo РЕПО_СО_СТАРЫМ_MAIN --report-tsv решения.tsv`
  (`--scan-dir` читает содержимое N из папки, которую распаковал `git archive N`; список файлов — дерево N.)
- Запись: `python3 -B relink.py REPORT.json --write --old-repo … --gitlab-map REPORT2.json --prev-map RECEIVED.json`
  только в чистом чекауте: грязный файл или файл, изменившийся после скана, останавливают запись (код 3).
  `--scan-dir` с записью не принимается (код 2).

Общий путь `dev/history_rewrite/texts/relink.py` переносит Опус сам: `k3_share` берёт только папку агента.
Скрипт ничего не коммитит и не публикует.
