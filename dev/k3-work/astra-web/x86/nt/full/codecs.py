"""Stage the in-memory raster writers and the GIF timeline with NT's TIFF reader."""
from pathlib import Path
import sys

gui, out = map(Path, sys.argv[1:])
out.mkdir(exist_ok=True)
raster = (gui / 'image_raster.h').read_text()
# Include stb_image_write and msf_gif, keeping WebP out of the NT build.
raster = raster.replace('#ifndef NC_IMAGE_TERMINAL', '#ifdef NC_IMAGE_TERMINAL')
raster = raster.replace('#include <src/webp/encode.h>', '')
raster = raster[:raster.index('static int nc_webp_sink(')] + raster[raster.index('static int nc_raster_encode('):]
raster = ''.join(line for line in raster.splitlines(True) if 'nc_webp_write(' not in line)
(out / 'image_raster.h').write_text(raster)
source = (gui / 'image.c').read_text()
start = source.index('#ifdef NC_IMAGE_TERMINAL\n    return 0;')
end = source.index('    if (!strcmp(ext,".tiff")', start)
source = source[:start] + '#ifdef NC_IMAGE_TERMINAL\n' + source[end:]
source = source.replace('#ifndef NC_IMAGE_TERMINAL\n#include "image_gif.h"',
                        '#ifdef NC_IMAGE_TERMINAL\n#include "image_gif.h"')
if '#include "image_gif.h"' not in source:
    sys.exit('Missing GIF codec')
(out / 'image.c').write_text(source)
