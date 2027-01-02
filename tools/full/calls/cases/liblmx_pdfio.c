/* MinGW supplies ssize_t. Include PDFio only after the system headers,
   bypassing its local typedef for compilers without that POSIX type. */
#include "common.h"
#include <sys/types.h>
#include <time.h>
#pragma push_macro("_WIN32")
#undef _WIN32
#include <pdfio.h>
#pragma pop_macro("_WIN32")
#include "../../dos/clients/cases/liblmx_pdfio.c"
