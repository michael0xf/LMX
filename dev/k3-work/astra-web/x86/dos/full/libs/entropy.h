#ifndef LMX_DOS_XML_ENTROPY_H
#define LMX_DOS_XML_ENTROPY_H
#include <stddef.h>
/* Share the DOS random driver with the data port. If not installed, let
   Expat handle a failed request for XML hash salt exactly as upstream. */
extern int lmx_dos_random(void *buffer, size_t size);
#define getentropy lmx_dos_random
#endif
