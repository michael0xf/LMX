#include "SDL_internal.h"
/* The WASI library uses SDL's minimal config, which enables dummy video.
 * Only the verification build may include a non-visible video device. */
#ifndef NC_SDL_TEST
#undef SDL_VIDEO_DRIVER_DUMMY
#endif
