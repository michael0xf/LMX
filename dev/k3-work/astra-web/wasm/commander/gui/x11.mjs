// X11 transport only. The guest paints the complete XRGB8888 framebuffer and
// handles keyboard layout, shortcut selection, hit testing and gestures in SDL.
import x11 from '../../host/x11/lib/index.js';

function words(...values) {
    const b = Buffer.alloc(values.length * 4);
    values.forEach((v, i) => b.writeUInt32LE(v >>> 0, i * 4));
    return b;
}
export async function connect(send, {selectionOnly = false} = {}) {
    const display = await new Promise((resolve, reject) =>
        x11.createClient((error, d) => error ? reject(error) : resolve(d)));
    const X = display.client, root = display.screen[0], mask = x11.eventMask;
    if (!selectionOnly && (root.root_depth !== 24 || display.image_byte_order !== 0 || display.format[24]?.bits_per_pixel !== 32)) {
        X.terminate();
        throw Error('X11 requires little-endian depth 24 BGRX. Try LMX_WASI_WINDOW=tk');
    }
    const request = (name, ...args) => new Promise((resolve, reject) => {
        X[name](...args, (error, result) => error ? reject(error) : resolve(result));
    });
    const [protocols, wmClose, wmName, utf8, clipboard, targets, png, selection, incr] = await Promise.all(
        ['WM_PROTOCOLS', 'WM_DELETE_WINDOW', '_NET_WM_NAME', 'UTF8_STRING', 'CLIPBOARD',
         'TARGETS', 'image/png', 'LMX_SELECTION', 'INCR'].map(name => request('InternAtom', false, name)));
    const w = X.AllocID(), gc = X.AllocID(), cursors = new Map();
    const pointer = mask.ButtonPress | mask.ButtonRelease | mask.PointerMotion;
    let opened = false, codes, clip, pending;
    const keyboard = async () => {
        codes = await request('GetKeyboardMapping', display.min_keycode, display.max_keycode - display.min_keycode + 1);
    };
    if (!selectionOnly) await keyboard();
    function key(e) {
        const row = codes[e.keycode - display.min_keycode];
        if (!row) return;
        const state = e.buttons, group = (state >> 13 & 3) * 2;
        let shift = Number(Boolean(state & 1));
        const normal = row[group] || row[0];
        if ((state & 2) && ((normal >= 97 && normal <= 122) ||
            (normal >= 0x6c0 && normal < 0x6e0) || normal === 0x6a3)) shift ^= 1;
        send([e.type === 2 ? 1 : 2, row[0], e.keycode, row[group + shift] || normal, state]);
    }
    function selectionRequest(e) {
        const property = e.property || e.target;
        let data, type = e.target;
        if (e.selection === clipboard && clip) {
            if (type === targets) data = words(targets, clip.type);
            if (type === clip.type) data = clip.data;
            if (type === X.atoms.STRING && clip.type === utf8) data = Buffer.from(clip.data.toString(), 'latin1');
        }
        if (data) {
            // ChangeProperty uses a 16-bit length (including its six-word header)
            // even when the client negotiated BIG-REQUESTS for PutImage.
            const step = (Math.min(display.max_request_length, 0xffff) - 6) * 4;
            for (let pos = 0; pos < data.length || !pos; pos += step)
                X.ChangeProperty(pos ? 2 : 0, e.requestor, property, type === targets ? X.atoms.ATOM : type,
                    type === targets ? 32 : 8, data.subarray(pos, pos + step));
        }
        const notify = words(31, e.time, e.requestor, e.selection, e.target, data ? property : 0, 0, 0);
        X.SendEvent(e.requestor, false, 0, notify);
    }
    async function paste() {
        // SelectionClear may still be queued after another app took ownership.
        if (await request('GetSelectionOwner', clipboard) === w && clip)
            return clip.type === utf8 ? clip.data.toString() : null;
        return new Promise(resolve => {
            const timer = setTimeout(() => done(null), 1500);
            function done(text) {
                clearTimeout(timer);
                pending = null;
                resolve(text);
            }
            pending = {done, timer, chunks: null, size: 0};
            X.ConvertSelection(w, clipboard, utf8, selection, 0);
        });
    }
    // ICCCM incremental transfers. Reading and deleting each property
    // acknowledges it to the owner, which then writes the next chunk.
    async function readSelection(job) {
        const limit = 0x1000000;
        try {
            const prop = await request('GetProperty', false, w, selection, 0, 0, limit);
            if (job !== pending) return;
            // Acknowledge explicitly so the next PropertyNotify cannot precede
            // processing of this reply, even if both fit in the same packet.
            X.DeleteProperty(w, selection);
            if (prop.bytesAfter) return job.done(null);
            if (prop.type === incr && !job.chunks) {
                job.chunks = [];
            } else if (prop.type !== utf8) {
                return job.done(null);
            } else if (!job.chunks) {
                return job.done(prop.data.toString());
            } else if (prop.data.length) {
                job.size += prop.data.length;
                if (job.size > limit * 4) return job.done(null);
                job.chunks.push(prop.data);
            } else {
                return job.done(Buffer.concat(job.chunks).toString());
            }
            job.timer.refresh();
        } catch {
            if (job === pending) job.done(null);
        }
    }
    X.on('event', e => {
        switch (e.type) {
        case 2: case 3: key(e); break;
        case 4: case 5:
            if (e.keycode >= 4 && e.keycode <= 7) {
                if (e.type === 4) send([6, e.x, e.y, e.keycode === 4 ? 1 : e.keycode === 5 ? -1 : 0,
                    e.buttons, e.keycode === 6 ? -1 : e.keycode === 7 ? 1 : 0]);
            } else send([e.type, e.x, e.y, e.keycode, e.buttons]);
            break;
        case 6: send([3, e.x, e.y, 0, e.buttons]); break;
        case 8: send([10]); break;
        case 9: send([8]); break;
        case 10: send([9]); break;
        case 12: if (!e.count) send([11]); break;
        case 17: send([12]); break;
        case 22: send([7, e.width, e.height]); break;
        case 28:
            if (pending?.chunks && e.wid === w && e.atom === selection && !e.state) readSelection(pending);
            break;
        case 29: if (e.selection === clipboard) clip = null; break;
        case 30: selectionRequest(e); break;
        case 31:
            if (pending && e.selection === clipboard) {
                if (e.property === selection) readSelection(pending);
                else pending.done(null);
            }
            break;
        case 33: if (e.message_type === protocols && e.data[0] === wmClose) send([12]); break;
        case 34: if (!selectionOnly) keyboard(); break;
        }
    });

    const selectionHost = {
        async copy(image, data) {
            X.SetSelectionOwner(w, clipboard, 0);
            if (await request('GetSelectionOwner', clipboard) !== w) return false;
            clip = {type: image ? png : utf8, data: Buffer.from(data)};
            return true;
        },
        paste,
        close() { X.terminate(); }
    };
    if (selectionOnly) {
        // Own CLIPBOARD without showing a second window or drawing any pixels.
        X.CreateWindow(w, root.root, 0, 0, 1, 1, 0, 0, 1, 0, {eventMask: mask.PropertyChange});
        return selectionHost;
    }

    // The bundled x11 client has no wrappers for OpenFont/CreateGlyphCursor.
    // Use the standard X cursor font, keeping its requests on the same stream.
    function raw(format, values) {
        X.seq_num = (X.seq_num + 1) & 65535;
        X.pack_stream.pack(format, values);
        X.pack_stream.flush();
    }
    function initCursors() {
        const font = X.AllocID();
        raw('CxSLSxxp', [45, 5, font, 6, 'cursor']);
        for (const [shape, glyph] of [[1, 152], [7, 108], [8, 116], [11, 60]]) {
            const id = X.AllocID();
            raw('CxSLLLSSSSSSSS', [94, 8, id, font, font, glyph, glyph + 1, 0, 0, 0, 65535, 65535, 65535]);
            cursors.set(shape, id);
        }
        raw('CxSL', [46, 2, font]);
    }
    return {
        screen() {
            const dpi = root.mm_width ? root.pixel_width * 25.4 / root.mm_width : 96;
            return {width: root.pixel_width, height: root.pixel_height, scale: Math.max(1, dpi / 96)};
        },
        async open(title, width, height) {
            X.CreateWindow(w, root.root, 0, 0, width, height, 0, 0, 1, 0, {
                backgroundPixel: 0x071a69, eventMask: mask.Exposure | mask.StructureNotify | mask.PropertyChange |
                mask.KeyPress | mask.KeyRelease | mask.FocusChange | mask.LeaveWindow | pointer});
            X.CreateGC(gc, w, {});
            X.ChangeProperty(0, w, protocols, X.atoms.ATOM, 32, words(wmClose));
            X.ChangeProperty(0, w, X.atoms.WM_NAME, X.atoms.STRING, 8, Buffer.from(title));
            X.ChangeProperty(0, w, wmName, utf8, 8, Buffer.from(title));
            initCursors();
            X.MapWindow(w);
            await request('GetInputFocus');
            opened = true;
            return true;
        },
        cursor(id) { if (opened) X.ChangeWindowAttributes(w, {cursor: cursors.get(id) || 0}); },
        async capture(on) {
            if (!on) { X.UngrabPointer(0); return true; }
            return (await request('GrabPointer', w, false, pointer, 1, 1, 0, 0, 0)) === 0;
        },
        resize(width, height) { X.ResizeWindow(w, width, height); },
        async present(pixels, width, height) {
            const step = Math.max(1, Math.floor((display.max_request_length - 7) / width));
            const data = Buffer.from(pixels.buffer, pixels.byteOffset, pixels.byteLength);
            for (let y = 0; y < height; y += step) {
                const n = Math.min(step, height - y);
                X.PutImage(2, w, gc, width, n, 0, y, 0, 24, data.subarray(y * width * 4, (y + n) * width * 4));
            }
            // Keep the number of outstanding frames bounded, including on a slow display.
            await request('GetInputFocus');
            return true;
        },
        ...selectionHost
    };
}
