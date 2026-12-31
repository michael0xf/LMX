# Проверка Compact ABI 1 на Linux x86-64

Распакуйте архив SDK, затем из корня репозитория выполните

```sh
bash tools/embedded/test-compact/check.sh /path/to/LMX-Embedded c cpp python fortran
```

Без списка запускается 21 проверка. Допустимые имена

```
c cpp pascal fortran python ruby php luajit javascript typescript julia
zig go rust java kotlin csharp vb powershell dart swift
```

Сценарий копирует библиотеку, заголовки и исходники адаптеров во временный
каталог, сверяет объявления ABI и запускает штатный `check`. Каждый клиент
читает документ `pages: 41`, увеличивает поле и должен вернуть `pages: 42`.
Тест Fortran читает обновлённое поле через ABI. Для C, Free Pascal и Fortran входной
документ меняется в копии соответствующего примера из SDK.
Вызовы прикладных обработчиков MCP в эту проверку не входят.

Для выбранных проверок установите соответствующие компиляторы или среды
исполнения, как указано в `bindings/`. Отдельные зависимости

- Для Java и Kotlin укажите абсолютный путь к JNA 5.17.0 в `JNA_JAR`.
  Нужен JDK. Если нет команды `kotlin`, задайте путь к `kotlin-stdlib.jar`
  в `KOTLIN_STDLIB`.
- Для JavaScript и TypeScript установите зависимости `bindings/node`.
  Можно указать готовый каталог `node_modules` в `LMX_NODE_MODULES`.
- Для Dart можно задать путь к распакованному пакету ffi через
  `DART_FFI_PATH` для автономной сборки. По умолчанию используется Dart Pub.
- Для .NET нужен SDK 8, для PowerShell также нужен `pwsh` 7.4 или новее.
- Для Go нужен cgo. В PHP включите расширение FFI. Имена команд интерпретаторов
  можно задать через `PHP` и `RUBY`.

## Самостоятельные клиенты Compact для Windows x64 и macOS

В [clients](clients/) собраны примеры работы с библиотекой без запущенного приложения.
Каждый клиент меняет значение `pages` с 41 на 42. Затем он проверяет, что
вызов `tools/list` без обработчика приложения возвращает `LMX_UNAVAILABLE`
(код 12). Примеры в `bindings`, которые ожидают список методов в ответе,
предназначены для библиотеки с обработчиком сообщений.

Для запуска из корня репозитория создайте копию SDK в новом каталоге.

```sh
python3 -B tools/embedded/test-compact/stage.py /path/to/LMX-Embedded SDK
```

В Windows можно использовать `python` вместо `python3`. Исходный SDK останется
без изменений. Команды сборки и запуска для каждого языка приведены в заданиях
[Windows](../../../.github/workflows/embedded-clients.yml) и
[macOS](../../../.github/workflows/embedded-macos-clients.yml).
