// Only a surface and event source. Node's packaged x11 client handles
// connection, authentication and requests. All glyphs arrive as WASM pixels.
import x11 from './host/x11/lib/index.js';
import {input} from './screen.mjs';

export async function open(send) {
    const display = await new Promise((resolve, reject) =>
        x11.createClient((error, d) => error ? reject(error) : resolve(d)));
    const X = display.client, root = display.screen[0];
    if (root.root_depth !== 24 || display.image_byte_order !== 0 || display.format[24].bits_per_pixel !== 32) {
        X.terminate();
        throw Error('Expected X11 depth 24, little-endian BGRX. Try LMX_WASI_WINDOW=tk');
    }
    const atom = name => new Promise((resolve, reject) => X.InternAtom(false, name,
        (error, id) => error ? reject(error) : resolve(id)));
    const [protocols, wmClose, wmName, utf8] = await Promise.all(
        ['WM_PROTOCOLS', 'WM_DELETE_WINDOW', '_NET_WM_NAME', 'UTF8_STRING'].map(atom));
    const mapping = new Map();
    for (const [name, {code}] of Object.entries(x11.keySyms)) {
        mapping.set(code, name.slice(3).toLowerCase());
    }
    let codes = [];
    function keyboard() {
        X.GetKeyboardMapping(display.min_keycode, display.max_keycode - display.min_keycode + 1,
            (error, list) => {
                if (error) throw error;
                codes = list;
            });
    }
    keyboard();
    const w = X.AllocID(), gc = X.AllocID(), mask = x11.eventMask;
    let width = 1000, height = 616, last, prior;
    X.CreateWindow(w, root.root, 0, 0, width, height, 0, 0, 1, 0, {backgroundPixel: 0x071a69,
        eventMask: mask.Exposure | mask.ButtonPress | mask.KeyPress | mask.StructureNotify});
    X.CreateGC(gc, w, {});
    const close = Buffer.alloc(4);
    close.writeUInt32LE(wmClose);
    X.ChangeProperty(0, w, protocols, X.atoms.ATOM, 32, close);
    function repaint() {
        if (!last) return;
        const {width, height, pixels} = last;
        const step = Math.max(1, Math.floor((display.max_request_length - 7) / width));
        const data = Buffer.from(pixels.buffer);
        for (let y = 0; y < height; y += step) {
            const n = Math.min(step, height - y);
            X.PutImage(2, w, gc, width, n, 0, y, 0, 24, data.subarray(y * width * 4, (y + n) * width * 4));
        }
    }
    function draw(frame) {
        if (frame.title !== last?.title) {
            const title = Buffer.from(frame.title);
            X.ChangeProperty(0, w, X.atoms.WM_NAME, X.atoms.STRING, 8, title);
            X.ChangeProperty(0, w, wmName, utf8, 8, title);
        }
        if (frame.width !== last?.width || frame.height !== last?.height) X.ClearArea(w, 0, 0, 0, 0, false);
        last = frame;
        repaint();
    }
    X.on('event', e => {
        if (e.name === 'Expose' && !e.count) repaint();
        if (e.name === 'MappingNotify') keyboard();
        if (e.name === 'ConfigureNotify' && (e.width !== width || e.height !== height)) {
            width = e.width;
            height = e.height;
            send({key: 0, width, height});
        }
        if (e.name === 'KeyPress') {
            const row = codes[e.keycode - display.min_keycode];
            if (!row) return;
            const state = e.buttons ?? e.state ?? 0;
            const shift = Boolean(state & 1), group = ((state >> 13) & 3) * 2;
            const symbol = row[group + Number(shift)] || row[group] || row[0];
            const code = (symbol & 0xff000000) === 0x01000000 ? symbol & 0xffffff : symbol;
            let text = (code >= 32 && code <= 126) || (code >= 160 && code <= 255) ||
                (symbol >= 0x01000100 && code <= 0x10ffff) ? String.fromCodePoint(code) : '';
            // The original X11 Cyrillic keysyms predate Unicode.
            if (code >= 0x6c0 && code <= 0x6ff) {
                text = 'юабцдефгхийклмнопярстужвьызшэщчъ'[code & 31];
                if (code >= 0x6e0) text = text.toUpperCase();
            }
            if (code === 0x6a3 || code === 0x6b3) text = code === 0x6a3 ? 'ё' : 'Ё';
            if (state & 2) text = text === text.toLowerCase() ? text.toUpperCase() : text.toLowerCase();
            send(input(mapping.get(row[0]), text, shift, Boolean(state & 4)));
        }
        if (e.name === 'ButtonPress') {
            const {x, y, time, keycode} = e;
            if (keycode === 1) {
                const twice = prior && time - prior.time < 400 && Math.abs(prior.x - x) < 5 && Math.abs(prior.y - y) < 5;
                send({key: twice ? 16 : 15, x, y});
                prior = twice ? null : {x, y, time};
            }
            if (keycode === 4 || keycode === 5) send({key: keycode === 4 ? 7 : 8, x, y});
        }
        if (e.name === 'ClientMessage' && e.message_type === protocols && e.data[0] === wmClose) send({key: 'stop'});
        if (e.name === 'DestroyNotify') send({key: 'stop'});
    });
    X.MapWindow(w);
    return {draw, start: () => send({key: 0, width, height}), close: () => X.terminate()};
}
