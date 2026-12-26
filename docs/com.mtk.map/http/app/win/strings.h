/* The win32 build of the http package has no <strings.h>: the application includes it before <dyad.h>, so it also brings in winsock2.h, which declares the SOCKET
   that dyad.h names and the win32 <windows.h> does not; the two comparisons without case are msvcrt's. */
#ifndef LMX_HTTP_WIN_STRINGS_H
#define LMX_HTTP_WIN_STRINGS_H
#include <winsock2.h>
#include <string.h>
#include <stdlib.h>
/* The Windows CRT removes a variable when the value after '=' is empty.
   Clear it before the listener can start any child process. */
static int lmx_http_unsetenv(const char *name) {
    size_t n = strlen(name);
    char *line = (char *)malloc(n + 2);
    int status;
    if (!line) return -1;
    memcpy(line, name, n);
    line[n] = '=';
    line[n + 1] = 0;
    status = _putenv(line);
    free(line);
    return status;
}
#define unsetenv lmx_http_unsetenv
#define strcasecmp _stricmp
#define strncasecmp _strnicmp
#endif
