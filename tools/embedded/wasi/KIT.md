
## Вызовы системных функций из LMX

В примере `programs/services` программа LMX обращается к SQLite и вычисляет
квадраты чисел в потоках WASM. Ключ `--host` дополнительно подключает
библиотеки Linux x86-64. Для проверки всех библиотек нужны Open MPI
с `libmpi.so.40` и `mpirun`, а также `libOpenGL.so.0`, libuuid и libcrypt.
В Ubuntu 24.04 установите пакеты `openmpi-bin libopenmpi3t64 libopengl0 libuuid1 libcrypt1`.
Запускайте проверки от обычного пользователя.

```sh
node abi/full/run.mjs programs/services
node abi/full/run.mjs --host programs/services
node abi/full/check-all.mjs
node abi/full/check-all.mjs --host
```

В `abi/full/providers.json` перечислены библиотеки обоих режимов. Часть из них
проверяется в обоих, в общем числе каждая учтена один раз. Примеры подключения,
ограничения и описание проверок приведены в `abi/full/README.md`.

## System services for LMX

Run the commands above with Node.js 24 from the extracted directory.
The portable example queries SQLite and runs parallel WASM tasks.
The optional Linux x86-64 host adds native libraries. Full tests require
Open MPI (`mpirun` and `libmpi.so.40`), libOpenGL, libuuid and libcrypt.
Run as an ordinary user. See `abi/full/README.md` for details.
