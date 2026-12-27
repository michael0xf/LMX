#ifndef LMX_CURL_ABI_H
#define LMX_CURL_ABI_H
#ifndef CURL_STATICLIB
#define CURL_STATICLIB
#endif
#if defined(_WIN32) && defined(__TINYC__) && !defined(__MINGW32__)
/* Select curl's Win64 LLP64 public typedefs. TinyCC also uses the
   msvcrt printf specifiers supplied by its <inttypes.h>. */
#include <inttypes.h>
#define __MINGW32__ 1
#include <curl/system.h>
#undef __MINGW32__
#endif
#endif
