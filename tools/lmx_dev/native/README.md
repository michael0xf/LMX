# Отдельный lmx-dev на L2

Бинарник обслуживает `get_spec_rule` и `service_status` через MCP stdio.
Те же операции доступны из CLI как `spec` и `status`. Приложение читает
`tools/lmx_dev/catalogue.json`, рабочие документы, `build2/lmx_dev/config.json`
и указанные в конфиге манифесты, permit и lock.

## Сборка

Из корня репозитория вызовите скрипт с путями к уже принятому frontend,
backend и их стадии. Пример для текущей связки под PowerShell.

```powershell
$stage = "build2/coder-grammar-20261127/stage-p0a2-fu-02"
$fe = "$stage/coder-p0a2f02-feh01"
build2/lmx_dev/venv/Scripts/python.exe -B tools/lmx_dev/native/build.py --stage $stage --frontend "$fe/l2trans.exe" --backend "$fe/l1trans.exe" --cc gcc
```

Скрипт собирает L2 через L1 и C, используя общие модули самосборки.
Python нужен на этапе сборки для запуска инструментов и генерации таблиц
Unicode из той же версии, которой пользуется эталон. В готовом бинарнике
таблицы встроены. Приложение запускается без Python и FastMCP.

Результат по умолчанию — `build2/lmx_dev/native/lmx-dev.exe`.

```powershell
build2/lmx_dev/native/lmx-dev.exe spec syntax.names
build2/lmx_dev/native/lmx-dev.exe status
build2/lmx_dev/native/lmx-dev.exe --root C:/Nyasha_Planet/LMX serve
```

При запуске из другого каталога укажите `--root`. Дополнительный
`--config FILE` перед подкомандой переопределяет путь к конфигурации.

## Сверка

Запустите из окружения Python действующего сервиса.

```powershell
build2/lmx_dev/venv/Scripts/python.exe -B tools/lmx_dev/native/verify.py build2/lmx_dev/native/lmx-dev.exe
```

Проверка вызывает оба процесса по MCP stdio и сравнивает полные результаты
двух инструментов. Временные состояния permit и lock проверяются на отдельной
копии конфигурации. Действующий сервер продолжает обслуживать `check_file` и
`bootstrap`, пока эти операции остаются в очереди переноса.
