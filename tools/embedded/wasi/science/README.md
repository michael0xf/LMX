# Научные форматы в WebAssembly

Из корня ZIP запустите `node abi/full/science/check.mjs`. В Node.js 24 можно
записать вектор в файл и тут же проверить содержимое.

```js
import {vector} from './abi/full/science/index.mjs';
import {writeFileSync} from 'node:fs';
const result = vector('netcdf4', [-7, 42, 12]);
writeFileSync('numbers.nc', result.bytes);
console.log(result.values);
```

`vector` принимает от 1 до 65 536 целых чисел со знаком в диапазоне int32.
Поддерживаются HDF5 (`hdf5`), MATLAB 5 (`mat`), MATLAB 7.3 (`mat73`),
NetCDF classic (`netcdf`), CDF-5 (`cdf5`) и NetCDF-4 (`netcdf4`).
Каждый вызов создаёт отдельный временный каталог, записывает файл, закрывает,
снова открывает и читает его, после чего удаляет каталог. Имя массива в файле
— `values`. В `result.bytes` остаются байты файла.

Модуль работает с последовательным вводом и выводом в WASI Preview 1.
Open MPI, нативные библиотеки и Linux для этого не нужны.
Динамические плагины, удалённые файлы и параллельный доступ MPI-IO в этом
модуле отсутствуют. Четыре библиотеки используют общую память внутри
`science.wasm`. У `libraries.wasm` другая память.

# Scientific files in WebAssembly

Run `node abi/full/science/check.mjs` from the extracted ZIP with Node.js 24.
The example above writes a NetCDF-4 file. The other formats are HDF5
(`hdf5`), MATLAB 5 (`mat`), MATLAB 7.3 (`mat73`), NetCDF classic (`netcdf`)
and CDF-5 (`cdf5`). The `values` array holds 1 to 65,536 int32 numbers.
Each invocation writes, closes, reopens and reads a file inside a private
temporary directory. `result.bytes` contains the file after cleanup.

The C functions are also available through `openScience({preopens}).exports`.
Pass a WASI directory mapping explicitly to access files. No directory is
visible by default. The module uses its own linear memory and supports serial
WASI Preview 1 I/O, including built-in zlib filters. Dynamic plugins, remote
access and MPI-IO are outside this module. No native libraries, Open MPI or
Linux installation is required.
