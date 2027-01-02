## Вызовы системных функций из LMX

Распакуйте ZIP и запустите из его корня с Node.js 24.

```sh
node abi/full/run.mjs programs/services
node abi/full/check-all.mjs
```

Пример запрашивает значение 42 у SQLite, вычисляет квадраты чисел в потоках WASM
и сравнивает последовательный и параллельный расчёты KANN. Устанавливать Open MPI,
системные библиотеки Linux или пакеты npm не нужно.

Все 198 библиотек есть в виде отдельных файлов `.a` и в загружаемых
модулях WebAssembly. В `abi/full/full.mjs` находится общий загрузчик,
в `abi/full/link.json` перечислены доступные функции по библиотекам.
Проверка запускает одну программу LMX с обоими способами линковки.
О подключении СУБД, SFTP, звука и научных форматов читайте в `abi/full/README.md`.

## System services for LMX

Run both commands above from the extracted directory with Node.js 24.
The demo queries SQLite, squares an array in parallel and compares serial
and parallel KANN costs. No Linux libraries, Open MPI or npm install are needed.
All 198 libraries are available as static wasm32 archives and in dynamically
loaded WebAssembly modules. The checks exercise selected functions of each
library and run the same L2 client with both types of linkage.
See `abi/full/README.md` for the resolver, host permissions and limits.
