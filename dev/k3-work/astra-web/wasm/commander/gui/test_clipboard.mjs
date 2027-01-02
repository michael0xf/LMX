// Run on an isolated X server against the extracted ZIP. Tk and the bundled
// X11 client must interoperate even when a clipboard exceeds one X request.
import assert from 'node:assert/strict';
import {resolve} from 'node:path';
import {pathToFileURL} from 'node:url';

const gui = pathToFileURL(resolve(process.argv[2], 'commander/gui') + '/');
const drivers = [];
try {
    for (const name of ['x11', 'tk']) {
        const {connect} = await import(new URL(name + '.mjs', gui));
        const driver = await connect(() => {});
        drivers.push(driver);
        await driver.open('LMX clipboard ' + name, 320, 240);
    }
    const [x11, tk] = drivers;
    const line = 'Копия 😀 中文\nsecond line\n';
    for (const text of [line, line.repeat(10000), line + 'done']) {
        for (const [owner, reader, direction] of [[x11, tk, 'X11 → Tk'], [tk, x11, 'Tk → X11']]) {
            const data = Buffer.from(direction + text);
            assert(await owner.copy(false, data), direction + ' copy');
            assert(await reader.paste() === direction + text, direction + ' paste of ' + data.length + ' UTF-8 bytes');
        }
    }
    console.log('X11 ↔ Tk: UTF-8, multi-request clipboard and subsequent replacement passed');
} finally {
    await Promise.all(drivers.map(driver => driver.close()));
}
