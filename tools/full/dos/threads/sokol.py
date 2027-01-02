"""Insert a separate software backend into the pinned Sokol dispatch table."""
from pathlib import Path
import re
import sys

pkg = Path(sys.argv[1])
vendor = pkg / 'vendor/sokol'
gfx = pkg / 'extensions/graphics'
out = Path('sokol')
out.mkdir(exist_ok=True)


def patch(text, old, new):
    if text.count(old) != 1:
        raise ValueError(f'Unexpected Sokol source around {old}')
    return text.replace(old, new)


text = (vendor / 'sokol_gfx.h').read_text()
text = patch(text, '    SG_BACKEND_DUMMY,', '    SG_BACKEND_DUMMY,\n    SG_BACKEND_DOS,')
text = patch(text, '||defined(SOKOL_DUMMY_BACKEND))',
             '||defined(SOKOL_DUMMY_BACKEND)||defined(SOKOL_DOS))')
fields = {'buffer': 'uint8_t *data;', 'image': 'uint8_t *data; int bpp;',
          'sampler': '', 'shader': 'int program;', 'pipeline': '', 'view': ''}
types = []
for name, extra in fields.items():
    types.append('typedef struct _sg_%s_s { _sg_slot_t slot; _sg_%s_common_t cmn; %s } _sg_%s_t;'
                 % (name, name, extra, name))
start = '#if defined(SOKOL_DUMMY_BACKEND)\ntypedef struct _sg_buffer_s'
text = patch(text, start, '#if defined(SOKOL_DOS)\n' + '\n'.join(types) +
             '\n#elif defined(SOKOL_DUMMY_BACKEND)\ntypedef struct _sg_buffer_s')
start = '// >>dummy backend\n#if defined(SOKOL_DUMMY_BACKEND)'
text = patch(text, start, '''#if defined(SOKOL_DOS)
#include "sokol_dos.h"
#elif defined(SOKOL_DUMMY_BACKEND)''')
# Retain existing backends. Only the new branch will be compiled.
text, count = re.subn(r'^    #elif defined\(SOKOL_DUMMY_BACKEND\)\n    ((?:return )?_sg_dummy_\w+\(.*\);)$',
                      lambda m: '    #elif defined(SOKOL_DOS)\n    ' +
                      m[1].replace('_sg_dummy_', '_sg_dos_') + '\n' + m[0], text, flags=re.M)
if count != 36:
    raise ValueError(f'Unexpected Sokol dispatch table size {count}')
(out / 'sokol_gfx.h').write_text('/* FreeDOS port of the vendored Sokol header. */\n' + text)

text = (gfx / 'include/lmx_sokol_backend.h').read_text()
text = patch(text, 'sg_backend lmx_sokol_compiled_backend(void);',
             '''sg_backend lmx_sokol_compiled_backend(void);
struct SDL_Surface;
/* Retained RGBA32 software swapchain, owned until next resize or shutdown. */
struct SDL_Surface *lmx_sokol_dos_surface(void);''')
(out / 'lmx_sokol_backend.h').write_text(text)
text = (gfx / 'src/sokol_renderer.c').read_text()
text = patch(text, '#if defined(SOKOL_GLCORE)',
             '#if defined(SOKOL_DOS)\n    return SG_BACKEND_DOS;\n#elif defined(SOKOL_GLCORE)')
(out / 'sokol_renderer.c').write_text(text)
# These library-specific programs are executed directly in C. They are
# selected by the shader source strings, never by optional debug labels.
for name, programs in {'gl': ['sgl_shd'], 'debugtext': ['sdtx_shd'],
                       'framebuffer': ['sfb_palette8', 'sfb_rgba8', 'sfb_render']}.items():
    text = (vendor / 'util' / f'sokol_{name}.h').read_text()
    for program in programs:
        for stage in ('vs', 'fs'):
            key = f'_{program}_{stage}_source_dummy'
            text = patch(text, f'static const char* {key} = "";', '')
            text = patch(text, key, f'"dos:{program}:{stage}"')
    text = text.replace('#elif defined(SOKOL_DUMMY_BACKEND)', '#elif defined(SOKOL_DOS)')
    (out / f'sokol_{name}.h').write_text('/* DOS CPU shader bindings for Sokol. */\n' + text)

# DOS has stderr, no syslog service.
text = (vendor / 'sokol_log.h').read_text()
text = patch(text, '#elif defined(__linux__) || defined(__unix__)',
             '#elif defined(__DJGPP__)\n    #define _SLOG_DOS 1\n#elif defined(__linux__) || defined(__unix__)')
text = patch(text, '#if defined(_SLOG_LINUX) || defined(_SLOG_WINDOWS)',
             '#if defined(_SLOG_DOS) || defined(_SLOG_LINUX) || defined(_SLOG_WINDOWS)')
(out / 'sokol_log.h').write_text('/* FreeDOS logging to stderr. */\n' + text)

# DJGPP uses long for int32_t. The command decoder writes to int fields.
text = (vendor / 'util/sokol_cmdbuf.h').read_text()
text = patch(text, '_scb_dec_i32(const uint8_t* ptr, int32_t* out_val)',
             '_scb_dec_i32(const uint8_t* ptr, int* out_val)')
(out / 'sokol_cmdbuf.h').write_text('/* FreeDOS int32 command decoding. */\n' + text)
