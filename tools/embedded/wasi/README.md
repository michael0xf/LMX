# Библиотеки WASI для Node.js

Из корня распакованного комплекта запустите Node.js 24.

```sh
node abi/full/libraries.mjs --info
node abi/full/libraries.mjs --sql "SELECT sqlite_version() AS version, 6*7 AS answer"
```

SQLite работает в памяти. Один вызов выполняет один запрос на чтение в новой базе. Значения возвращаются строками, чтобы сохранить точность целых чисел. Значение SQL NULL даёт JSON null. По умолчанию выводятся первые 100 строк. Поле `truncated` показывает, есть ли продолжение. Ошибка запроса возвращает код 1. В режиме `--info` перечислены ограничения отдельных библиотек.

Для использования в собственном модуле Node.js импортируйте `openLibraries`, как в примере ниже. Экземпляр WASI получает отдельную линейную память без доступа к каталогам хоста. Модуль `libraries.wasm` загружается из этой же папки. Выполняется сверка SHA-256 с `reactor.json`.

# WASI libraries for Node.js

Run the commands above from the extracted kit root with Node.js 24. For a program in that directory use the following ES module.

```js
import { openLibraries } from './abi/full/libraries.mjs';

const libs = await openLibraries();
console.log(libs.sqliteVersion(), libs.zlibVersion(), libs.functions);
console.log(libs.sql('SELECT 6*7 AS answer').rows);
const original = new TextEncoder().encode('LMX');
const packed = libs.compress(original);
const bytes = libs.decompress(packed, original.length);
console.log(libs.crc32(bytes).toString(16), libs.validXML('<document/>'));
```

Each `sql(statement, maxRows = 100)` call opens a new in-memory database. Use one read-only statement with at most 64 KiB of UTF-8 SQL. Choose a row limit from 1 to 1000. The result contains `columns`, `rows` and `truncated`. Cells are strings to preserve 64-bit integers, null for SQL NULL, and hex literals for blobs. The query has a VM instruction budget, a limit of 128 columns and a 1 MiB cell data budget.

The `exports` object exposes the C symbols, including `malloc` and `free`. Pointers are wasm32 offsets into `exports.memory.buffer`. Reacquire views whenever memory grows. The wrapper provides the functions shown above. Other C entry points require their original declarations and data layouts.

- `contents.json` lists the available static archives and missing targets. See `report.json` for the final inventory. The final linker also builds Expat using WASI libc.
- `reactor.json` describes only the main module and records its linked archives and symbol counts. `partial` describes omitted components and `unlinked` lists static archives whose remaining dependencies need another host. The reactor uses WASI Preview 1 alone. No host directory is preopened.
- `--info` lists runtime versions and coverage. The integration test exercises SQL, zlib, CRC32, Expat, lwIP, cJSON, QR and PNG. It does not exercise every exported symbol.

## Как запустить программу LMX с системными функциями

WASI Preview 1 даёт программе собственную память и ограниченный набор вызовов.
Например, библиотека умеет обработать звуковые отсчёты в этой памяти, но передать
их звуковой карте должен процесс с доступом к устройству. Таким процессом здесь
служит Node.js. Вызов из LMX передаёт ему имя операции и текст UTF-8. Хост
выполняет разрешённую операцию и возвращает ответ в память программы.

Из корня ZIP запустите пример и проверки.

```sh
node abi/full/run.mjs programs/services
node abi/full/check-all.mjs
```

Пример вернёт 42 из SQLite, массив `[4,9,16]` из параллельной задачи и две
оценки ошибки модели KANN. Первая вычислена последовательно, вторая в потоках.
Для всех проверок достаточно Node.js 24. Код и зависимости уже в ZIP.

Все 198 библиотек поставляются в виде отдельных архивов для wasm32-wasi
и доступны через загружаемые модули. К примеру, так из файла в корне ZIP
можно запросить версию SQLite.

```js
import {openFull} from './abi/full/full.mjs';
const full = await openFull();
const sqlite = await full.resolve('liblmx_sqlite3.a', 'sqlite3_libversion_number');
console.log(sqlite.fn());
console.log((await full.pnetcdf([6, 7, 42])).values);
```

`full.names` перечисляет библиотеки. Вызов `full.symbols(name)` возвращает их
функции из `link.json`. Указатели относятся к памяти конкретного модуля
(`sqlite.memory` в примере). Не передавайте их между модулями. Для PnetCDF
используйте `full.pnetcdf(values)`, для HTTP(S) через libcurl и KURL —
`full.get(url)` и `full.get(url, {klib: true})`,
для параллельных вычислений — `threads/index.mjs`. Эти модули управляют
потоками и обменом данными. В `providers.json` приведены их контрольные суммы.
OpenSSL работает в WebAssembly. В `check/l2` находятся пример с пятью методами
LMX и его версии со статической и динамической линковкой.

Полнота интерфейсов C
зависит от библиотеки. Например, tinyfiledialogs проверяет имена и цвета,
SDL рисует на программной поверхности и обрабатывает события. Микшер передаёт приложению стереозвук PCM с частотой 48 кГц. См. `system/README.md`.
Показ окна и вывод на устройство выполняет приложение, которое запускает LMX.

Чтобы пересобрать пример, установите Zig 0.17.1 и выберите пустой каталог результата.

```sh
node LMX-Tool/lmx.mjs programs/services/recipe.lm2 programs/services programs/services/program.lm2 output
node LMX-Tool/compile.mjs output
node abi/full/run.mjs output
```

В `programs/services/modules/services.lm2` подключён `<lmx_services.h>`.
Вызов `c.lmx_has("parallel")` проверяет наличие операции. Вызов
`c.lmx_call("parallel" "[2,3,4]")` возвращает длину ответа в байтах,
при ошибке сервиса возвращает −1, при нехватке места −2.
Ответ доступен через `c.lmx_result()` до следующего вызова, включая `lmx_has`.
Размер ответа должен быть меньше 1 МиБ. Обмен идёт через импорт `lmx.call`.
Основной поток Node.js может ждать сеть или запускать другие задачи, пока
программа LMX ждёт ответа в своём рабочем потоке. Переводчик остаётся однопоточным.

## Using the host from an LMX program

Run the example and checks from the ZIP root with Node.js 24. The first command
queries SQLite, squares an array in parallel and compares two KANN costs.
The last three commands rebuild the example using Zig 0.17.1.

In the LMX source, include `<lmx_services.h>`. Use `c.lmx_has` to check the
service and `c.lmx_call` to send its name and a UTF-8 argument. The call
returns a byte count, −1 for a service error or −2 for insufficient space.
Read `c.lmx_result()` before the next call. The guest waits in its own
worker. Replies must be shorter than 1 MiB and contain no NUL. See
`programs/services/modules/services.lm2` for the full example.

A trusted Node application can grant specific operations to LMX. Save the
following module beside `commander.mjs`. Adjust the registry for the application.
The default CLI grants no process, database server, audio device or remote access.

```js
import {services, runProgram} from './abi/full/run.mjs';
import {database, redis} from './abi/full/clients/index.mjs';

const processes = new Map([
  ['version', {file: process.execPath, args: ['--version']}]
]);
const ops = await services({processes, science:true});
ops.set('redisPing', () => redis(['PING'], '127.0.0.1', 6379));
ops.set('version', () => database('postgresql',
  {uri:'dbname=demo connect_timeout=3'}, 'SELECT version()'));
process.exitCode = await runProgram('programs/services', ops);
```

Пример даёт программе доступ к двум заранее заданным запросам. Из LMX вызывайте
их через `c.lmx_call("redisPing" "")` и `c.lmx_call("version" "")`. Для работы
запросов нужны ваши серверы. Адреса, ключи, пути и параметры подключения
задаёт приложение на стороне Node.js. Запускайте только доверенный код.

| Service | UTF-8 argument | Result |
| --- | --- | --- |
| `sqlite` | `SELECT 42 AS n` | Columns and rows |
| `parallel` | `[2,3,4]` | Squares from shared-memory WASM workers |
| `process` | `{"name":"version"}` | Exit code, signal, stdout and stderr |
| `parallelCost` | `[[1,2,3,4],[2,4,6,8]]` | Serial and threaded KANN costs |
| `scalePCM` | `[[0,-2000,2000],0.5]` | Scaled signed 16-bit samples |
| `playPCM` | `[[0,0,0,0],16000]` | Mono playback sample count |
| `vector` | `["hdf5",[17,42]]` | Values read back and file bytes in Base64 |
| `jit` | `["*",6,7]` | Widened integer result from SLJIT and WASM |

The translator is single-threaded. Parallel work uses Node workers and a
shared-memory WASM kernel. See `workers/README.md` for custom kernels, child
process limits and the fixed program registry. To enable playback, pass an
`audio(samples, rate)` callback to `services`. The callback gets an Int16Array
and a sample rate in Hz. Return the number of samples accepted by the device.
The default checks verify the callback with an in-memory sink.

Use `services({science:true})` or import `vector` from `scientific.mjs`.
Formats include hdf5, mat, mat73, netcdf, netcdf4, cdf5 and pnetcdf.
PnetCDF uses two local Node workers and implements the MPI calls needed for
reading and writing a vector of 2 to 65,536 int32 values. No MPI installation
is required. Distributed computation across machines is outside this API.
The JIT operation supports +, − and * on int32 operands. The SLJIT RV32
backend emits the arithmetic instruction, which is translated to i64 WASM.

The portable `openHost()` wrapper in `host/index.mjs` exposes system, network,
science and SFTP operations. Network I/O and worker-based calls are asynchronous.
Use `await`. Native C binding by arbitrary declaration is excluded from this ZIP.
See `clients/README.md`, `db/README.md` and `sftp/README.md` for the database and
file transfer APIs. Grant access to fixed requests through the operation map.
Credentials stay in the embedding application. The HTTP client in `network.mjs`
accepts an optional CA file, checks TLS and limits responses to 1 MiB.

The 198 wasm32 static archives also have dynamically loadable WebAssembly
implementations. Use `openFull()` as shown above, `full.names` for the archive
names and `full.symbols(name)` for each module’s exported functions. Pass
pointers only within one module’s memory. The low-level `full.module(name)`
loads verified code for a custom host. Use `full.get(url)` with a trusted URL for HTTP(S) and
`full.pnetcdf(values)` for a two-worker vector round-trip. The bundled drivers in `mpi/`,
`transfer/` and `threads/` supply the corresponding host services.
`check-all.mjs` exercises selected calls for all 198 libraries including
OpenSSL in WebAssembly. Coverage of the C API depends on the library.
For example, libevent implements buffers, deferred callbacks, URI parsing and shared locks,
tinyfiledialogs handles names and colors, SDL draws to software surfaces, processes events and mixes audio into stereo PCM,
and the private lwIP network exercises TCP and UDP inside the reactor.
See `ports/README.md` for individual restrictions.

Additional tests with `LMX_WASI_TEST_TLS=1` and `LMX_WASI_TEST_SSH=1` use
disposable loopback HTTPS and SFTP servers. These integration tests require
the openssl executable and OpenSSH client and server. No external executables
are needed for the default checks.

Для проверки с настоящими PostgreSQL и Redis установите серверы и клиент
PostgreSQL. Запустите `node abi/full/host/db-check.mjs`. Проверка создаёт
временные базы и сама удаляет их. Переменная `LMX_PG_BINDIR` указывает на
каталог с initdb, postgres и createdb. Для TCP на локальном интерфейсе задайте
`LMX_TEST_PG_TCP=1`.

Run `node abi/full/host/db-check.mjs` for disposable PostgreSQL and Redis
servers. Set `LMX_PG_BINDIR` to the directory with initdb, postgres and
createdb. Use `LMX_TEST_PG_TCP=1` for PostgreSQL over loopback TCP.
