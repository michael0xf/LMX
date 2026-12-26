# Commander на Windows и локальное дерево Mix

Клиент WinHTTP в открытом режиме принимает только явную настройку `LMX_WWM_LOCAL=1` и адрес `127.0.0.1`. Между машинами для обмена данными требуется [защищённый канал](../RELAY.md).

## Сборка

Из корня проекта на Linux с Tool 218 и кросс-компилятором TinyCC для Windows x64

```sh
CC=x86_64-win32-tcc sh docs/com.mtk.map/http/network/win/build.sh "$TOOL" /tmp/mix-win
```

Скопируйте lmx.exe и lmx.lmx рядом друг с другом, например в C:\lmx\mix-win.

## Проверка

Для проверки с уже запущенным на той же машине локальным стендом задайте в cmd его порт и токен редактора.

```bat
set LMX_TREE_CLIENT=/C:/lmx/mix-win/lmx.exe
set LMX_WWM_LOCAL=1
set LMX_TREE_IP=127.0.0.1
set LMX_TREE_PORT=8000
set LMX_TREE_TOKEN=ваш_ключ_редактора
set LMX_COMMANDER_TEST_MIX=1
check.cmd
```

Сценарий из [комплекта Commander](../../../lmx_commander/native/WINDOWS.md) открывает Alt+N, входит в ветвь Commander, затем в desk и проверяет, что в консоли видна строка Task zero. Код 31 означает, что в корне не появилась ссылка Commander, 32 — что в его ветви не видно desk, 33 — что не прочитана строка, 34 — что не вернулись панели.

Если хотите пройти тот же путь вручную, нажмите Alt+N, выберите четвёртую ячейку, откройте её клавишей Enter и ещё раз нажмите Enter, чтобы открыть desk. Backspace возвращает на уровень выше.
