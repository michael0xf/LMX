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
