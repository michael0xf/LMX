# Песочница переноса проверки покрытия com.mtk.map

Скрипт `check_coverage.py` сверяет, что две описи переноса вместе называют
каждое объявление из описи Java ровно один раз, и пишет
`coverage_summary.json`. Штатная команда пакета теперь запускает программу на
LMX: [исходник L2](../../../docs/com.mtk.map/validation/check_coverage.lm2) и
[исполняемый файл для Windows](../../../docs/com.mtk.map/validation/check_coverage.exe).
Уровень L2 промежуточный по
[порядку очереди](../../HAIKU_SCRIPT_MIGRATION.md). Перенос на L3 и приёмка на
L3 открыты и входят в этап 2 плана v3. Прежний `check_coverage.py` сохранён
как эталон сравнения.

- Эталон: ревизия `5fa4b387e1152c1849952a19c83b25d979872796`.
- Принятая связка: `bb5a088b669eeade42fbbdc86ceb5877d27edf5a`, закреплена в
  [toolchain.json](toolchain.json).
- `check_coverage.lm2`, SHA-256 `3eaa3e2507c01079f8e30ec0f08e34b24235d6b6e4eaa3907f610a3c26db54a1`.
- `check_coverage.exe`, SHA-256 `309400e849e699b6064bbb5961e0e77c3bc2d742e81495658410e577b46dc298`. Повторная сборка отличается
  несколькими байтами метки времени и контрольной суммы PE.
- Порт написал Haiku. Приёмку, сборку для публикации и подмену выполнил Sonnet.

## Сборка

Из PowerShell в корне репозитория на Windows, при наличии принятой стадии из
`toolchain.json`, GCC 13.1 из Qt и собранного `lmx-dev.exe`. Перед сборкой
сверьте SHA-256 файлов стадии с `toolchain.json`. Каждая команда занимает
прикладной слот.

```powershell
$root = (Get-Location).Path.Replace('\', '/')
$pin = Get-Content "$root/dev/application_sandboxes/check_coverage/toolchain.json" -Raw | ConvertFrom-Json
$stage = "$root/$($pin.stage)"
$app = "$root/build2/check-coverage-build"   # новый каталог
$dev = "$root/build2/lmx_dev/native/lmx-dev.exe"
function Get-Pin($path) { (Get-FileHash -Algorithm SHA256 $path).Hash.ToLower() }
$bad = @($pin.sha256.PSObject.Properties |
    Where-Object { (Get-Pin "$stage/$($_.Name)") -ne $_.Value } | ForEach-Object Name)
if ((Get-Pin "$root/$($pin.stageManifest)") -ne $pin.stageManifestSha256) {
    $bad += $pin.stageManifest
}
$listed = @(Get-Content "$root/$($pin.stageManifest)")
foreach ($line in $listed) {
    $sum, $name = $line -split '  ', 2
    if ((Get-Pin "$stage/$name") -ne $sum) { $bad += $name }
}
if (@(Get-ChildItem -Recurse -File "$stage/src").Count -ne $listed.Count) { $bad += 'src' }
if ($bad.Count) { throw "Стадия отличается от закреплённой: $($bad -join ', ')" }
New-Item -ItemType Directory "$app/build" | Out-Null
Copy-Item -Recurse "$stage/src" "$app/src"
Copy-Item "$root/docs/com.mtk.map/validation/check_coverage.lm2" $app
$parts = @($pin.parts | ForEach-Object { "$stage/$_" })
& $dev --root $root sandbox-build --cwd "$app/src" -- "$stage/$($pin.frontend)" `
    0 entry 0 -- --library --machine main --header "$app/build/check_coverage.h.lm1" `
    "$app/check_coverage.lm2" @parts l2src/convert.lm2 l2src/primitive.lm2 `
    "$app/build/check_coverage.lm1"
& $dev --root $root sandbox-build --cwd "$app/build" -- "$stage/$($pin.backend)" `
    --unit-root "$app/build" check_coverage.h.lm1 check_coverage.lm1.h
& $dev --root $root sandbox-build --cwd "$app/build" -- "$stage/$($pin.backend)" `
    --unit-root "$app/build" check_coverage.lm1 check_coverage.c
& $dev --root $root sandbox-build --cwd "$app/build" -- C:/Qt/Tools/mingw1310_64/bin/gcc.exe `
    -std=gnu11 -O2 -Werror=implicit-function-declaration `
    -Werror=incompatible-pointer-types "$app/build/check_coverage.c" `
    -o "$app/check_coverage.exe" -lshell32
```

## Договор запуска

```sh
docs/com.mtk.map/validation/check_coverage.exe
```

Программа берёт каталог своего файла, читает из него
`java_method_inventory.json`, `coverage_storage.json` и `coverage_tags.json`,
пишет туда же `coverage_summary.json` и печатает краткий отчёт. Аргументы
командной строки не используются. Код выхода 0 означает прохождение четырёх
проверок: `duplicate mapping`, `duplicate inventory item`,
`overlapping ownership` и совпадения объединения описей с описью Java. Любой
отказ даёт код 1. Возврат к прежней команде: в
[README проверок](../../../docs/com.mtk.map/validation/README.md) записать
`python -X utf8 -B docs/com.mtk.map/validation/check_coverage.py`.

## Сравнение с эталоном 29 ноября 2026 года

Эталон и программа запускались на независимых копиях одинаковых входов.
Сравнивались код выхода, байты stdout, байты `coverage_summary.json` после
запуска и для четырёх проверок последняя строка stderr.

Из 32 случаев 31 совпал, оставшийся описан в отличиях.

| Случаи | Совпавший результат |
| --- | --- |
| Штатный вход | код 0, stdout 319 байт, сводка |
| Отказы проверок: повтор записи в storage и в tags, повтор в описи Java, пересечение, пропуск в storage и в tags, лишняя запись, удалены все записи storage, сдвинуты номера строк, большой смешанный набор пропусков, имена с кавычками, управляющими байтами и не-ASCII, повторный маркер пути, отсутствие `status` вместе с повтором | код 1, пустой stdout, прежняя сводка, последняя строка stderr |
| Успехи: обратный порядок storage и tags, CRLF во входах, `status` с кириллицей, кавычкой, обратной косой чертой, управляющими байтами и пустой, апостроф в имени, повторный ключ объекта, пустой storage, все три массива пустые | код 0, stdout и сводка |
| Ошибки входа и записи: лишний байт после JSON, BOM, нет маркера пути, нет входного файла, сводка только для чтения | код 1, пустой stdout, прежняя сводка |

Отдельно проверен запуск из корня копии, по полному пути из другого каталога,
по имени без пути и из своего каталога без расширения, в каталоге с пробелом и
кириллицей и с лишними аргументами: код 0, сводка равна сводке эталона.

## Отличия от эталона

- На Windows обе стороны пишут CRLF. Закоммиченный `coverage_summary.json`
  остаётся LF по `.gitattributes`.
- При отказе проверки Python печатает полный traceback, программа — его
  заголовок и итоговую строку. Строки между ними не сравнивались.
- При ошибке входа или записи обе стороны дают код 1, текст сообщения у
  программы свой и называет файл.
- Одиночный суррогат в `status`: эталон до ошибки кодирования обрезает сводку,
  программа сохраняет прежнюю.
- `status` с NUL внутри, `status` числом или `null`, `line` с дробной частью
  (`12.0`): эталон завершается с кодом 0, программа — с кодом 1, называет файл
  и строку и сохраняет прежнюю сводку.
- Отрицательный `line`: обе стороны дают код 1. Эталон сообщает о расхождении
  множеств, программа отказывает при чтении строки.
- В `repr` сообщения о пропусках программа печатает непечатаемые символы
  Unicode (проверены U+0085 и U+00A0) как есть, эталон экранирует их. Код 1 у
  обеих сторон.
- NUL в пути, классе или методе не запускался.
- Сборка и запуск вне Windows не проверялись.
