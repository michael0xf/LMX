
#ifndef sodium_version_H
#define sodium_version_H

#include "export.h"

/* mac-haiku, 24 December 2026: version.h.in of the vendor with the values of its configure (PACKAGE_VERSION 1.0.22, library 26.4, the full
   library: SODIUM_LIBRARY_MINIMAL_DEF empty). Every other line is the template's. The quoted include finds export.h through the -I of
   include/sodium of the vendor, as the upstream build does (libsodium_la_CPPFLAGS). */

#define SODIUM_VERSION_STRING "1.0.22"

#define SODIUM_LIBRARY_VERSION_MAJOR 26
#define SODIUM_LIBRARY_VERSION_MINOR 4

#ifdef __cplusplus
extern "C" {
#endif

SODIUM_EXPORT
const char *sodium_version_string(void);

SODIUM_EXPORT
int         sodium_library_version_major(void);

SODIUM_EXPORT
int         sodium_library_version_minor(void);

SODIUM_EXPORT
int         sodium_library_minimal(void);

#ifdef __cplusplus
}
#endif

#endif
