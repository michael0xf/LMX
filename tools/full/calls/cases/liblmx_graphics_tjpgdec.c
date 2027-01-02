/* TJpgDec's legacy Win32 typedefs predate stdint.h. The bit widths and
   JDEC layout are identical in the C99 branch. */
#include "common.h"
#pragma push_macro("_WIN32")
#undef _WIN32
#include "tjpgdec/src/tjpgd.h"
#pragma pop_macro("_WIN32")
#include "../../dos/clients/cases/liblmx_graphics_tjpgdec.c"
