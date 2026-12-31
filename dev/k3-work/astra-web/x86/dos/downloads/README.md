# Четыре архива FreeDOS

В каждой папке `LMX` есть один запускаемый файл `LMX.EXE`. В полной
сборке рядом с ним лежат граф `LMX.LMX` и каталог `LMX.DB`. В компактной
граф загрузчика встроен в программу. Аргументы командной строки передаются
самому загрузчику. Интерактивный запуск открывает меню. Перед установкой,
удалением или обращением к сети загрузчик показывает план и ждёт согласия.

Для сборки всех четырёх ZIP из корня репозитория выполните
`bash tools/platforms/packages.sh freedos ../out-freedos`. Оба режима Full
и Compact включают CWSDPMI. Источник и условия распространения указаны
в `NOTICES.TXT` каждого архива.

Для ручной сборки сначала соберите [полный Commander](../full/README.md) с комплектом
корневых сертификатов в `INSTALL_CA_FILE`. Пусть `FULL` указывает на папку
результата, а `DEPS` на подготовленные библиотеки из этой сборки.
Из папки `downloads` выполните

```sh
sh ../compact/build.sh "$TOOL" "$DEPS" "$COMPACT"
sh build.sh "$DEPS" "$COMPACT"
DOS_STANDALONE=1 sh ../compact/check.sh "$COMPACT/terminal/LMX.EXE"
sh ../compact/test-tags.sh "$DEPS" "$COMPACT"
python3 package.py 233-r18 "$FULL" "$COMPACT" "$DEST" > "$DEST.sha256"
(cd "$DEST" && sha256sum -c "$DEST.sha256")
```

Используйте абсолютные пути. Каждый ZIP содержит
[описание приложения](../../../../../../lmx-dev/libraries/install/RELEASE.md)
и только короткие имена FAT 8.3. Для испытаний с локальной копией архива
см. [описание установщика](../compact/README.md).
