#ifndef LMX_EXTRAS_H
#define LMX_EXTRAS_H
#include "whereami.h"
#include "re.h"
#include "qrcodegen.h"
#include "quirc.h"
#if !defined(LMX_NO_GRAPHICS) || !LMX_NO_GRAPHICS
#include "tinyfiledialogs.h"
#endif
/* cglm's public vecN typedefs overlap linmath.h: include <cglm/call.h>,
 * <cglm/cglm.h> or <cglm/struct.h> explicitly in a separate translation unit.
 * tray upstream sources are retained but excluded from this build because
 * its Linux implementation requires GTK/AppIndicator SDKs. */
#endif
