"""Assemble private nt32 headers without changing the desktop or vendor trees."""
import sys
from pathlib import Path
native, vendor, out = map(Path, sys.argv[1:])
win = native / 'win'
def replace(text, pattern, new):
    if pattern not in text:
        raise SystemExit('Unexpected Commander source: ' + pattern[:75])
    return text.replace(pattern, new)

sql = (vendor / 'sqlite3/lmx_sqlite3.c').read_text()
sql = replace(sql, '#if defined(_WIN32) && defined(__TINYC__)', '#if defined(_WIN32)')
sql = replace(sql, '#include "sqlite3.c"', '''#define SetFilePointerEx nt_seek
#include <sqlite3.c>
#undef SetFilePointerEx''')
(out / 'lmx_sqlite3.c').write_text(sql)
p = (win / 'port_sessions.h').read_text()
p = replace(p,'HANDLE process, job, input, output, console;', 'HANDLE process, job, input, output, console;\n    DWORD pid;')
p = replace(p,'GetProcessId(nc_processes[slot].process)', 'nc_processes[slot].pid')
p = replace(p,'p->process = pi.hProcess;', 'p->process = pi.hProcess;\n    p->pid = pi.dwProcessId;')
p = replace(p, 'static int nc_win_create(', '#include "child.h"\n#include "terminal.h"\nstatic int nc_win_create(')
# nc_conpty_available is also the upstream capability query for the cmd menu.
p = replace(p, 'static int nc_conpty_available(void) {', '''static int nc_conpty_available(void) {
    if (nt4_system()) return 1; /* local console host */''')
p = replace(p, '    if (p->process || !init', '''    if (nt4_system()) {
        if (kind || p->process) return -1;
        if (!tty) return nt_child(slot,exe,line,cwd);
        WCHAR *private_env=nc_win_environment(0);
        if (!private_env) return -1;
        int result=nt_tty_open(slot,cwd,private_env,rows,cols,&p->process,&p->pid);
        free(private_env);
        return result;
    }
    if (p->process || !init''')
# Only local cmd sessions use the NT host. Do not start a different program
# in place of an installed application which requires an actual ConPTY.
i=p.index('{', p.index('static int nc_win_application('))+1
p=p[:i]+'\n    if (nt4_system()) return -1;'+p[i:]
p = replace(p, '    if (slot < 1 || slot > 17 || !nc_processes[slot].console)',
            '''    if (nt_tty_active(slot)) return nt_tty_size(slot,rows,cols);
    if (slot < 1 || slot > 17 || !nc_processes[slot].console)''')
for op, args in [('read','char *data'),('write','const char *data')]:
    header = f'static int nc_win_{op}(int slot, {args}, int count) {{'
    p = replace(p, header, header + f'\n    if (nt_tty_active(slot)) return nt_tty_{op}(slot,data,count);')
p = replace(p, '    if (cancel) {', '''    if (cancel) {
        if (nt_tty_active(slot)) nt_tty_stop(slot);
        else if (nt4_system() && WaitForSingleObject(p->process,0)==WAIT_TIMEOUT)
            TerminateProcess(p->process,255);''')
p = replace(p, '    nc_win_dispose(p);\n    return (int)status;',
            '    nt_tty_drop(slot);\n    nc_win_dispose(p);\n    return (int)status;')
p = replace(p, 'static int nc_win_random16(void *bytes) {', '''BOOLEAN WINAPI nt_random(void *,ULONG) __asm__("_SystemFunction036@8");
static int nc_win_random16(void *bytes) {
    if (nt4_system()) return nt_random(bytes,16);''')
(out / 'port_sessions.h').write_text(p)

api = (native / 'gui/port_sdl.h').read_text()
(out / 'nt_paint_api.h').write_text(api[api.index('int nc_paint_active('):api.index('int nc_math_begin(')])

p = (win / 'port_console.h').read_text()
p = p[:p.index('static HANDLE nc_in, nc_out;')] + '#include "display.h"\n' + p[p.index('static int nc_key('):]
p = p[:p.index('    if (nc_stopped)')] + '''    int status=nt_input(timeout,&rec);
    if (status!=1) return status;
    if (rec.EventType==WINDOW_BUFFER_SIZE_EVENT) return 1201;
''' + p[p.index('    if (rec.EventType == MOUSE_EVENT)'):]
p = p[:p.index('            CONSOLE_SCREEN_BUFFER_INFO info;')] + '''            *x = m->dwMousePosition.X;
            *y = m->dwMousePosition.Y;
''' + p[p.index('            if (m->dwEventFlags==MOUSE_MOVED)'):]
p = replace(p, 'LOCALE_INVARIANT','LOCALE_USER_DEFAULT')
p = replace(p, 'WCHAR w = (WCHAR)ch, result;', '''WCHAR w = (WCHAR)ch, result;
    if (ch==0x401 || ch==0x451) return flag==LCMAP_UPPERCASE ? 0x401 : 0x451;
    if (ch>=0x410 && ch<=0x44f)
        return ((ch-0x410)%32)+(flag==LCMAP_UPPERCASE ? 0x410 : 0x430);''')
(out / 'port_console.h').write_text(p)

# Use the same libvterm cell renderer as the desktop GUI, without SDL.
p = (native / 'port_machine_term.h').read_text()
p = replace(p, '#ifdef NC_GUI\n#include "port_frame.h"', '#ifdef NC_PORT_FRAME_H\n#include "port_frame.h"')
(out / 'port_machine_term.h').write_text(p)

p = (native / 'port_frame.h').read_text()
p = replace(p, '    unsigned fg,bg;\n#endif\n    int trail;', '#endif\n    unsigned fg,bg;\n    int trail;')
p = p[:p.index('#ifdef NC_COMPARE')] + '#include "present.h"' + p[p.index('\n#endif\nstatic void nc_frame_finish('):]
p = replace(p, '    NcFrame *f=&nc_frame;\n    f->failed=1;', '    NcFrame *f=&nc_frame;\n    nc_picture_rect(0,0,0,0);\n    f->failed=1;')
(out / 'port_frame.h').write_text('#include "nt_picture.h"\n#include "nt_paint_api.h"\n' + p)
(out / 'port_images.h').write_text('#include "nt_picture.h"\n')

p = (win / 'port_files.h').read_text()
p = replace(p,'kind|0x200020','kind|(nt4_system()?0x20:0x200020)')
p = replace(p,'|FILE_FLAG_OPEN_REPARSE_POINT','|(nt4_system()?0:FILE_FLAG_OPEN_REPARSE_POINT)')
p = replace(p,'info.flags=3;', 'info.flags=nt4_system()?1:3;')
p = replace(p,'replace?NC_FILE_RENAME_EX','replace && !nt4_system()?NC_FILE_RENAME_EX')
p = replace(p,'static HANDLE nc_parent(', '#include "parent.h"\nstatic HANDLE nc_parent(')
p = replace(p,'if (!final) { errno=ENOSYS;', 'if (!final && nt4_system()) final=nt_final;\n    if (!final) { errno=ENOSYS;')
p = replace(p,'if (!out->st_ino) return nc_fail(ENOTSUP);','''/* FAT on NT 4 has no directory entry for the volume root. */
    if (!out->st_ino && nt4_system() && (b.dwFileAttributes&FILE_ATTRIBUTE_DIRECTORY)
        && nt_root(h)) out->st_ino=~0ULL;
    if (!out->st_ino) return nc_fail(ENOTSUP);''')
(out / 'port_files.h').write_text(p)

# Use the upstream short captions for fonts missing page arrows/search symbols.
p = (native / 'port_navigation.h').read_text()
p = replace(p, 'static int basic=-1;', 'static int basic=1;')
p = replace(p, '#define nc_nav_picture() 0', '#define nc_nav_picture() nc_picture_active()')
(out / 'port_navigation.h').write_text(p)
