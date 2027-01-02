/* Match extensions/graphics/CMakeLists.txt. The legacy autodetection in
   nuklear.h would otherwise choose a 32-bit pointer type on RISC-V 64. */
#define NK_INCLUDE_FIXED_TYPES
#include "../../dos/clients/cases/liblmx_graphics_nuklear.c"
