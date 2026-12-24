/* The win32 build of the http package has no <strings.h>: the application includes it before <dyad.h>, so it also brings in winsock2.h, which declares the SOCKET
   that dyad.h names and the win32 <windows.h> does not; the two comparisons without case are msvcrt's. */
#ifndef LMX_HTTP_WIN_STRINGS_H
#define LMX_HTTP_WIN_STRINGS_H
#include <winsock2.h>
#include <string.h>
#define strcasecmp _stricmp
#define strncasecmp _strnicmp
#endif
