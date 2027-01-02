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

- `contents.json` lists the available static archives and missing targets. The original `report.json` records the earlier object compilation pass. The final linker also builds Expat using WASI libc.
- `reactor.json` records the linked archives and symbol counts. `partial` describes omitted components and `unlinked` lists static archives whose remaining dependencies need another host. The reactor uses WASI Preview 1 alone. No host directory is preopened.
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
node abi/full/run.mjs --host programs/services
node abi/full/check-all.mjs --host
```

Пример вернёт 42 из SQLite и массив `[4,9,16]` из параллельной задачи.
С ключом `--host` он дополнительно вычислит ошибку одной и той же модели KANN
последовательно и параллельно. Этот ключ подключает библиотеки Linux x86-64.
Для их использования нужны glibc, libOpenGL, libcrypt и libuuid. Для научных
форматов установите Open MPI с `libmpi.so.40` и `mpirun`. Проверки выполняйте
от обычного пользователя. Koffi входит в поставку, запуск npm не требуется.

В файле `providers.json` каждый из 198 архивов учтён один раз в списке
`archives`. Список `wasm` содержит 164 библиотеки с отдельными проверками в WASM.
В `host` проверены 45 библиотек, в том числе 11 из первого списка.
Остальные 34 перечислены в `hostOnly`. Проверки охватывают выбранные функции.
В частности, запрос графической библиотеки о доступности диалога не проверяет
работу всех окон. Проверка звука использует программное устройство.
Ограничения прямых портов приведены в `ports/README.md`.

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

Run the four commands above from the ZIP root with Node.js 24. The first pair
uses portable WASM modules and Node workers. The second additionally requires
Linux x86-64 with glibc, libOpenGL, libuuid and libcrypt. The science tests
need Open MPI with libmpi.so.40 and mpirun. Run as an ordinary user.
Koffi is bundled. No npm install is necessary. The example queries SQLite,
squares an array in parallel and optionally compares two KANN results.
The next three commands rebuild it using Zig 0.17.1.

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
import {openHost} from './abi/full/host/index.mjs';

const processes = new Map([
  ['uppercase', {file: '/usr/bin/tr', args: ['a-z','A-Z']}]
]);
const ops = await services({host:true, processes, audio:true, science:true});
const host = openHost();
ops.set('redisPing', () => host.network.redis(['PING'], '127.0.0.1', 6379));
ops.set('version', () => host.network.database('postgresql',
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
| `process` | `{"name":"uppercase","stdin":"lmx"}` | Exit code, signal, stdout and stderr |
| `parallelCost` | `[[1,2,3,4],[2,4,6,8]]` | Serial and threaded KANN costs |
| `scalePCM` | `[[0,-2000,2000],0.5]` | Scaled signed 16-bit samples |
| `playPCM` | `[[0,0,0,0],16000]` | Mono playback sample count |
| `vector` | `["hdf5",[17,42]]` | Values read back and file bytes in Base64 |
| `jit` | `["*",6,7]` | Integer result from native SLJIT code |

The translator is single-threaded. Parallel work uses Node workers and a
shared-memory WASM kernel. See `workers/README.md` for custom kernels, child
process limits and the fixed program registry. The device path uses miniaudio
with PulseAudio, ALSA or JACK. Scientific formats are hdf5, mat, netcdf and
pnetcdf. PnetCDF uses two local MPI ranks, one integer per rank. The JIT service
supports integer addition, subtraction and multiplication on the Linux host.

For a trusted Node caller, `host.network.database(kind,options,query,limit)`
accepts postgresql with `{uri}`, mysql with `{host,port,user,password,database,ca}`
or mongodb with `{uri,database,collection}` and a JSON filter string. Additional
methods include `curlGet(url,caFile)`, `redis(args,host,port)` and
`host.sftp.read({host,port,username,identity,fingerprint,path,maxBytes})`.
SFTP downloads a single file using an explicit IPv4 address, a pinned OpenSSH
SHA256 fingerprint, a private key owned by the caller with a matching .pub
file, and an absolute remote path. There is no remote shell. Keep credentials
in the trusted host process. Register only specific requests for the guest.
`host.bind(archive,declaration)` exposes native C entry points to trusted
JavaScript with the Linux ABI. A wrong declaration can crash the process.
Never pass a WASM offset as a native pointer.

`check-all.mjs` checks representative operations, not every function.
The 164 WASM and 45 host checks overlap by 11, covering 198 distinct libraries.
Network tests use loopback protocol fixtures. Set `LMX_WASI_TEST_TLS=1` and
`LMX_WASI_TEST_SSH=1` to include HTTPS and OpenSSH SFTP using disposable test
keys and servers. These require openssl, openssh-client and openssh-server.
The audio checks use software devices.

Для проверки с настоящими PostgreSQL и Redis установите серверы и клиент
PostgreSQL. Запустите `node abi/full/host/db-check.mjs`. Проверка создаёт
временные базы и сама удаляет их. Переменная `LMX_PG_BINDIR` указывает на
каталог с initdb, postgres и createdb. Для TCP на локальном интерфейсе задайте
`LMX_TEST_PG_TCP=1`.

Run `node abi/full/host/db-check.mjs` for disposable PostgreSQL and Redis
servers. Set `LMX_PG_BINDIR` to the directory with initdb, postgres and
createdb. Use `LMX_TEST_PG_TCP=1` for PostgreSQL over loopback TCP.
