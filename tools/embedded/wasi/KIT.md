## Вызовы системных функций из LMX

Распакуйте ZIP и запустите из его корня с Node.js 24.

```sh
node abi/full/run.mjs programs/services
node abi/full/check-all.mjs
```

Пример запрашивает значение 42 у SQLite, вычисляет квадраты чисел в потоках WASM
и сравнивает последовательный и параллельный расчёты KANN. Устанавливать Open MPI,
системные библиотеки Linux или пакеты npm не нужно.

Из 198 библиотек каталога у 196 проверены отдельные функции в WebAssembly.
Для двух остальных используются встроенные в Node.js компоненты OpenSSL.
В `abi/full/providers.json` перечислены модули и проверки. О подключении СУБД,
SFTP, звука и научных форматов читайте в `abi/full/README.md`.

## System services for LMX

Run both commands above from the extracted directory with Node.js 24.
The demo queries SQLite, squares an array in parallel and compares serial
and parallel KANN costs. No Linux libraries, Open MPI or npm install are needed.
The checks exercise selected functions of 196 libraries in WebAssembly and
two OpenSSL components built into Node.js. See `abi/full/README.md` for details.
