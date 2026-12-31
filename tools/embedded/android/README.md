# LMX Embedded для Android

Для Android 11 (API 30) и новее в `jniLibs/arm64-v8a` и `jniLibs/x86_64`
лежит `liblmx.so`. Каждая библиотека предоставляет 32 функции C ABI 1 из
`lmx.h` и две функции загрузчика из `lmx_loader.h`. Список экспортов
находится в `exports.txt`, описание интерфейса модулей в `lmx_module.h`.
Если в комплект входит APK Compact, его можно установить отдельно.
Для встраивания библиотеки устанавливать APK не требуется.

## Подключение

В CMake задайте `LMX_SDK` как абсолютный путь к распакованному каталогу
`LMX-Embedded`. Замените `myapp` именем своей библиотеки.

```cmake
add_library(lmx SHARED IMPORTED)
set_target_properties(lmx PROPERTIES
    IMPORTED_LOCATION "${LMX_SDK}/jniLibs/${ANDROID_ABI}/liblmx.so"
    INTERFACE_INCLUDE_DIRECTORIES "${LMX_SDK}")
target_link_libraries(myapp PRIVATE lmx)
```

Пример работы с документом и проверки встроенного каталога на C есть
в `check.c`, на C++ в `bindings/cpp/check.cpp`. Для чтения документов
и проверки каталога доступ к сети и файлам не требуется. Чтобы устанавливать
модули, один раз при запуске приложения до создания рабочих потоков задайте
`LMX_APP_DIR` через `setenv`. Передайте абсолютный путь к каталогу
`Context.getFilesDir()`. Загрузчик использует в нём `data/modules`.

[Исходники адаптеров и примеры](bindings/README.md) подобраны для Android. В каталоге jniLibs лежит библиотека Compact. Примеры сообщений MCP требуют прикладного обработчика.
Сборка проверяет имена функций и компилирует клиенты C и C++ для обеих
архитектур. Выполнение адаптеров на Android требует отдельной проверки
с нужной средой языка. Например, Java и Kotlin используют JNA для Android
и конструктор `new Lmx(absolutePath)`, которому нужен путь к извлечённой
библиотеке. Во Flutter Native можно вызвать `Context("liblmx.so")` через
`dart:ffi`, если библиотека включена в приложение для выбранной ABI.

## Проверка на устройстве

Выполните из распакованного каталога на машине с `adb`. Временный каталог
создаётся на подключённом устройстве. Код возврата 0 означает, что клиент
прочёл документ и проверил подпись встроенного каталога.

```sh
set -eu
abi=$(adb shell getprop ro.product.cpu.abi | tr -d '\r')
test -f "jniLibs/$abi/liblmx.so"
dir=$(adb shell mktemp -d /data/local/tmp/lmx.XXXXXXXX | tr -d '\r')
case "$dir" in /data/local/tmp/lmx.????????) ;; *) exit 1 ;; esac
adb push "jniLibs/$abi/liblmx.so" "tests/$abi/check" "$dir/"
adb shell "cd '$dir' && chmod 755 check && LD_LIBRARY_PATH=. ./check"
adb shell "cd '$dir' && rm check liblmx.so && rmdir '$dir'"
```

## Сборка из исходников

Из корня LMX на Ubuntu x86-64 с GCC, binutils, Python 3 и Android NDK r28c
выполните следующую команду. Каталог результата должен быть новым.

```sh
ANDROID_NDK="$ANDROID_HOME/ndk/28.2.13676358" \
  bash tools/embedded/android/build.sh "$PWD/LMX-Embedded"
```

Сценарий создаёт SDK с лицензиями и проверочными программами. Упаковку
APK и публикацию выполняет отдельный этап выпуска.
