"""Share the Commander pixel tools, undo stack, codecs and animation controls."""
from pathlib import Path
import sys

gui, out = map(Path, sys.argv[1:])
picture = (gui / 'picture.h').read_text()
paint = (gui / 'paint.h').read_text()
# The input file, clock, event routing and canvas are owned by NT.
raster = picture[picture.index('typedef struct {'):picture.index('} NcRaster;') + len('} NcRaster;')]
formats = picture[picture.index('static const char *const nc_formats'):picture.index('int nc_picture_name(')]
for extension in ('.webp', '.pdf', '.svg'):
    formats = formats.replace(f'"{extension}",', '')
formats = formats.replace('SDL_strcasecmp', '_stricmp')
colour = picture[picture.index('static int nc_pan('):picture.index('static void nc_blit_picture(')]
tools = paint[:paint.index('static void nc_paint_view(')] + '\n#endif\n'
tools = tools.replace('    ui.press=ui.select=0;\n', '')
tools = tools.replace('photo.shown', 'pic').replace('Uint64', 'uint64_t')
tools = tools.replace('SDL_arraysize', 'NT_COUNT')
tools = tools.replace('   ▶', '   Play')
tools = tools.replace('if (!nc_strip_open(&pic)) return 0;',
                      'if (!nc_strip_open(&pic)) return 0;\n        nc_paint_seek(paint_start,0);')
frames = (gui / 'paint_frames.h').read_text()
frames = frames.replace('return nc_gif_write(', 'return nt_gif_write(')
frames = frames.replace('Uint64', 'uint64_t').replace('SDL_GetTicks()', 'nt_ticks()')
(out / 'paint_frames.h').write_text(frames)
(out / 'nt_brush.h').write_text(raster + '\nstatic NcRaster pic;\n' +
                               formats.replace('SDL_arraysize', 'NT_COUNT') +
                               colour + tools)
