# WASM workers и дочерние процессы

Из корня распакованного ZIP выполните `node abi/full/workers/check.mjs`.
В Node.js 24 подключите модуль в своём файле `.mjs`.

```js
import {parallel, runProcess} from './abi/full/workers/index.mjs';

console.log(await parallel([-2, 3, 0.5])); // [4, 9, 0.25]

const programs = new Map([
  ['uppercase', {file: '/usr/bin/tr', args: ['a-z', 'A-Z']}]
]);
const result = await runProcess(programs, {name: 'uppercase', stdin: 'lmx\n'});
console.log(result.stdout); // LMX
```

Вызов `parallel(values)` вычисляет квадраты до 65 536 конечных чисел. У каждого
вызова своя общая память. До четырёх потоков Node.js исполняют один модуль
`batch.wasm`, получают порции данных через атомарный счётчик и записывают
результаты в исходном порядке. Проверяется число обработанных элементов
и завершение каждого потока. Ядро Tool и основной модуль библиотек сохраняют
свои отдельные области памяти. Для обычного кода C с pthreads нужна сборка
с соответствующей поддержкой потоков.

Путь и аргументы каждой программы задаёт владелец процесса Node.js.
Приложению LMX можно передать только выбранные операции.

```js
const services = {
  parallel,
  process: request => runProcess(programs, request)
};
```

В запросе допустимы только поля `name`, `stdin` и `timeoutMs`. Доступны
стандартные потоки UTF-8, код завершения и сигнал. По умолчанию таймаут
равен 5 секундам, максимум 30 секунд. Ввод ограничен 64 КиБ, общий объём
вывода и диагностики — 256 КиБ. Запуск идёт без оболочки, с пустым
окружением и правами пользователя Node.js. Включайте в список только
доверенные программы, которые трактуют ввод как данные. Этот интерфейс
не изолирует процесс от файловой системы. На POSIX при таймауте
завершается группа процесса, на Windows — непосредственный потомок.

## Host API

From the extracted ZIP, run `node abi/full/workers/check.mjs` with Node.js 24.
The first example uses the system `tr` executable on Linux. Each batch accepts
up to 65,536 finite numbers and returns their squares in order. A separate
shared memory is created for each invocation. The host can provide a trusted
`WebAssembly.Module` following the protocol in `batch.c` to
`runBatch(module, values)`. Its only import is shared `env.memory`, ten pages
with a fixed maximum. Reserve the first page for the linker. The next page
starts with three 32-bit atomic counters for the cursor, completed items
and finished worker mask. The Float64 array starts 64 bytes after the counters'
base address. Each instance calls `run(count, rank, workers)` once and returns
the number of elements it processed. Concurrent instances must use disjoint
stack and data areas or a stackless kernel. This does not enable pthreads
in the existing single-threaded translator.

Expose `runProcess` only through a host-owned registry with absolute executable
paths and fixed argument arrays. Guest requests select a name and optionally
supply `stdin` and `timeoutMs`. Maximum input is 64 KiB, combined UTF-8
output 256 KiB, timeout 30 seconds (default 5). The service returns
`{code, signal, stdout, stderr}`. Programs run without a shell and with an
empty environment but retain the Node user's filesystem permissions. Only
register trusted programs that interpret stdin as data. On timeout, POSIX
terminates the process group and Windows terminates the direct child.
