// A single cell layout and hit test for both displays. WASM decides how
// many UTF-8 bytes fit and paints the same cells for graphical hosts.
const encode = new TextEncoder(), decode = new TextDecoder();
const colors = ['\x1b[0;37;44m', '\x1b[0;30;47m', '\x1b[0;30;46m'];
export const keys = {up: 1, down: 2, pageup: 3, pagedown: 4, home: 5, end: 6, tab: 9,
    return: 10, enter: 10, backspace: 11, r: 12, left: 13, right: 14, f2: 17,
    f1: 'help', f4: 'edit', f6: 'move', f7: 'mkdir', f8: 'remove', f9: 'info', delete: 'delete',
    q: 18, f10: 18, escape: 'esc', f3: 19, f5: 20, y: 'yes'};

export function input(name, text, shift, ctrl) {
    const key = ctrl && name === 'c' ? 'stop' : ctrl && name === 's' ? 'save'
        : shift && name === 'f9' ? 'sql' : shift && name === 'f4' ? 'new' : shift && name === 'f6' ? 'rename' : keys[name];
    if (ctrl || !text || /[\x00-\x1F\x7F-\x9F]/u.test(text)) text = '';
    return {key: key ?? 0, text};
}

export function screen(api, graphics) {
    const cw = api.cell_width(), ch = api.cell_height();
    const text = api.screen_text(), capacity = api.screen_capacity();
    let col = graphics ? 25 : 20, lines = 23;
    function resize(width, height) {
        const cols = graphics ? Math.floor(width / cw) : width;
        col = Math.min(205, Math.max(1, Math.floor(cols / 4)));
        lines = graphics ? Math.floor(height / ch) : height;
        return Math.min(200, Math.max(1, lines - 3));
    }
    function click({key, x, y}, panels, rows, viewer) {
        const column = Math.floor(x / (col * cw)), row = Math.floor(y / ch) - 1;
        if (column < 0 || column > 3) return {key: 0};
        const side = column >> 1, p = panels[side];
        if (key === 7 || key === 8) return {key, side};
        if (viewer || !p || row < 0 || row >= rows) return {key: 0};
        const index = p.top + row + (column % 2) * rows;
        return index < p.count ? {key, side, index} : {key: 0};
    }
    function draw({active, panels, rows, note, view}) {
        const width = 4 * col, height = rows + 3;
        const address = graphics && api.screen_begin(width, height);
        if (graphics && !address) throw Error('Cannot allocate WASM display');
        const ansi = [];
        function cell(x, y, span, value, style) {
            const bytes = new Uint8Array(api.memory.buffer, text, capacity);
            bytes[encode.encodeInto(value, bytes.subarray(0, -1)).written] = 0;
            const fit = api.screen_cell(x * col, y, span * col, style);
            if (!graphics && y < lines) {
                const part = decode.decode(bytes.subarray(0, fit & 65535));
                ansi[y] = (ansi[y] || '') + colors[style] + part + ' '.repeat(span * col - (fit >>> 16));
            }
        }
        if (view) {
            cell(0, 0, 4, view.title, 2);
            for (let n = 0; n < rows; n++) cell(0, n + 1, 4, view.lines[n] || '', 0);
            cell(0, rows + 1, 4, view.status || 'Line ' + (view.top + 1), 1);
            cell(0, rows + 2, 4, view.hint || 'Esc Close', 2);
        } else {
            for (const [side, p] of panels.entries()) {
                cell(side * 2, 0, 2, ' ' + p.dir, active === side ? 2 : 1);
                for (let i = 0; i < rows * 2; i++) {
                    const selected = active === side && p.focus === p.top + i;
                    cell(side * 2 + Number(i >= rows), 1 + i % rows, 1,
                        (i < rows ? '│' : '┊') + (p.visible[i] || ''), selected ? 2 : 0);
                }
            }
            cell(0, rows + 1, 4, note || panels.map(p =>
                ' ' + (p.focus + 1) + '/' + p.count + ' ' + (p.visible[p.focus - p.top] || '')).join('    '), 1);
            cell(0, rows + 2, 4, ' F1 Help F2 Root F3 View F4 Edit F5 Copy F6 Move F7 MkDir F8 Del F9 Info F10 Quit', 2);
        }
        if (!graphics) return {ansi: '\x1b[H' + ansi.map(line => line + '\x1b[0m\x1b[K').join('\r\n')};
        return {width: width * cw, height: height * ch, title: 'LMX Commander | ' + (view ? view.title : panels[active].dir),
            pixels: new Uint8Array(api.memory.buffer, address, width * cw * height * ch * 4).slice()};
    }
    return {resize, draw, click, get width() { return col * 4; }};
}
