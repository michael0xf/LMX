# Сроки акторов для ядра 234

Готовые части для общей сборки и проверки на деревьях 234dm и 234cm. Дата измерений 29 декабря 2026 года, Linux x86-64. Время хода отсчитывается внутри программы. В таблицах отдельно указано, где измерялся обработчик или метод, а где весь ход.

## Порядок

1. Поверх дерева с методом чтения fifth из 0f9dbaeb6 применить [checks.patch](actors/checks.patch), затем [input.patch](kernel/input.patch). Оба затрагивают tool.lm2. Первый ограничивает ожидание проверок в интерпретаторе, второй заканчивает ходы и назначает срок по объёму. Изменений в Walk, reader, emit и builder нет.
2. Применить [services.patch](actors/services.patch) к библиотекам и [runtime.patch](actors/runtime.patch) к серверу. В Commander после [клиента отладчика](../debug/client.patch) и [правки элементов](../stack234/ide/elements-client.patch) применить [commander.patch](actors/commander.patch). Для разбора текста Commander использует новую функцию Schedule из первого шага.
3. Перевести новым инструментом. [Замеры разбора и перевода](kernel/README.md) и [опись остальных долгих ходов, клиентские команды и замеры](actors/README.md) содержат команды повтора.

Файл [sealed-marks.patch](kernel/sealed-marks.patch) остался для воспроизведения диагноза на раннем 234cm. В сборку с исправлением fifth его не включать.

## Повтор сборки 234dm

Запуск из корня репозитория в Linux с GCC. [prepare.sh](prepare.sh) разворачивает 233 из d17032612 и накладывает [стопку 234dm](../../../../dev/k3-work/opus/base234/README.md) из 0f3998fea. В ней уже есть исправленный Splice и переведённая start_asking. В конце он применяет две правки ядра из первого шага. Копии клиента, библиотек и сервера готовятся отдельно по инструкции из второго шага. Текущее рабочее дерево остаётся без изменений.

~~~bash
A=$PWD/lmx-dev/review/astra
WORK=$(mktemp -d)
bash "$A/deadlines/prepare.sh" "$WORK/source"
bash "$A/stack234/build.sh" "$WORK/source" "$WORK/out"
G2=$WORK/out/g2/lmx
TREE=$WORK/source/tree
LMX_INPUT_TRACE=1 bash "$A/deadlines/kernel/check.sh" "$G2" "$TREE/lmx-dev/kernel-3/kernel"
bash "$A/deadlines/actors/checks.sh" "$G2" short
bash "$A/deadlines/actors/service-turns.sh" "$G2"
~~~

На 234dm с обеими частями сроков G2 и G3 совпали по lmx.c, lmx.lmx, lmx.build и lmx. SHA-256 C равен eb4fc692f7c893ee560f0f46961901d83ded2d421dbcd2bb78da88e4a19e730b. В контрольной сборке первым инструментом служил ранее собранный Tool 234. Проверки интерпретатора дали ожидаемые коды 16, 0 и 3. ParserService прочитал 8 367 155 байтов за 3955 мс при пределе 41 836, записал большой граф за 2331 из 7304 мс, затем маленький за 13 из 1000 мс.

Для повтора предыдущих измерений передайте prepare.sh вторым аргументом cm. В этом режиме скрипт берёт 234cm из 38e734a18, переводит start_asking и заменяет прежний метод Splice целиком из 0f9dbaeb6. Обе версии подготовленных исходников сопоставлены с деревьями, использованными при замерах.
