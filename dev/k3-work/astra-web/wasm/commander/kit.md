# LMX Commander · WASI · Node.js 24

Распакуйте архив целиком. Первая команда открывает Commander в терминале, вторая — в окне. Вместо точки и /tmp можно указать пути для левой и правой панелей.

Extract the whole archive. The first command opens a terminal session, the second opens a window. The optional paths select the left and right folders.

```sh
node commander.mjs --terminal . /tmp
node commander.mjs --gui . /tmp
```

На Linux для окна нужен X11 или XWayland. Клиент X11 входит в сборку. Для запуска через Tk задайте `LMX_WASI_WINDOW=tk` и установите Python 3 с Tk. Встроенной консоли и некоторым файловым операциям нужен Python 3. Звук воспроизводится через paplay, aplay или ffplay.

On Linux, the window uses X11 or XWayland via the included X11 client. To use Tk, set `LMX_WASI_WINDOW=tk` and install Python 3 with Tk. The embedded shell and some file operations require Python 3. Audio playback uses paplay, aplay or ffplay.

Commander работает с файлами и запускает программы с вашими правами. Используйте только проверенные модули.
Commander accesses files and runs commands with your permissions. Use trusted modules only.

Исходники и рецепты Commander находятся в `programs/commander`, ядро и Tool — в `core/src`. В `abi/full` находятся 198 библиотек в виде статических архивов и загружаемых модулей WebAssembly.

Commander sources and recipes are in `programs/commander`, the kernel and Tool sources in `core/src`. The `abi/full` directory contains 198 libraries as static archives and loadable WebAssembly modules.

```sh
node LMX-Tool/lmx.mjs --check
node abi/full/run.mjs programs/services
node --no-addons abi/full/check-all.mjs
```

[Tool](LMX-Tool/README.md) · [Библиотеки / Libraries](abi/full/README.md)
