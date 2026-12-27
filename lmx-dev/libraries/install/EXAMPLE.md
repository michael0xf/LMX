# Три исходника в одном модуле

В [ringpack](../ringpack/ringpack.lm2) файлы включают друг друга. Если
обновить один из них отдельно, в одном пакете могут оказаться разные
версии. Установщик сверяет и распаковывает весь ZIP за один приём.

Это местный пример. Выпуск `ringpack-1` не опубликован. Адреса ниже
показывают, куда положить один и тот же архив на двух серверах.
В [штатном списке](modules.lmx) этих адресов нет.

```lmx
    module:
        name: "ringpack"
        version: "1"
        kind: "lmx"
        platform: "any"
        needs: "-"
        bytes: 2062
        path: "ringpack-1.zip"
        primary: "https://github.com/michael0xf/LMX/releases/download/ringpack-1/ringpack-1.zip"
        mirror: "https://gitlab.com/michael0xf/lmx/-/releases/ringpack-1/downloads/ringpack-1.zip"
        sha256: "7602cc3bed44b4b4028708324c3d5e1baa88a314d5e7791a9263c80c62330f61"
        license: "MIT"
        lmx: 225
        archive: "zip"
        entry: "ringpack/ringpack.lm2"
```

На GitHub файл прилагается к выпуску с меткой `ringpack-1`.
На GitLab у выпуска с той же меткой нужно задать
[постоянный путь файла](https://docs.gitlab.com/user/project/releases/release_fields/)
`/ringpack-1.zip`. В папку для установки без сети кладут тот же
`ringpack-1.zip`. Изменение `main` не меняет ни одного из трёх адресов.
Если файл заменят под старым именем, установщик отклонит его по размеру
или сумме. Для обновления нужны новый номер, новый архив и новый
подписанный список.

## Как повторить

Из корня репозитория, в котором есть исходники
[этой редакции](https://github.com/michael0xf/LMX/tree/ee2b924f41d9d508acedf1a3aa3aed4e9b4c3740/lmx-dev/libraries/ringpack),
укажите новое имя файла за пределами дерева.

```sh
out=$(mktemp -d)
python3 lmx-dev/libraries/install/tests/ringpack.py "$out/ringpack-1.zip"
```

[Программа](tests/ringpack.py) читает четыре объекта Git по их
идентификаторам. В ZIP попадают `ringpack/LICENSE`,
`ringpack/left.lm2`, `ringpack/right.lm2` и `ringpack/ringpack.lm2`.
Записи идут в указанном порядке, без сжатия, с датой 1 января 1980 года
и правами `0644`. Поэтому ни время сборки, ни перевод строк при извлечении
рабочей копии не меняют 2062 байта архива.

[Проверка](tests/archives.sh) собирает архив заново, подписывает
временный список пробным ключом, устанавливает модуль из папки,
сравнивает содержимое всех четырёх файлов и удаляет модуль.

```sh
sh lmx-dev/libraries/install/tests/archives.sh "$TOOL"
```
