#include "nt4-lock.h"
#include <io.h>
#define __finddata64_t _finddatai64_t
/* In isocline's term_update_dim, hcon is a HANDLE passed only to
 * GetConsoleScreenBufferInfo. That API needs the output buffer, not an HWND. */
#define GetConsoleWindow() GetStdHandle(STD_OUTPUT_HANDLE)

/* Use extended color information if the console supports it. Otherwise
 * let the existing failure branch preserve isocline's built-in palette. */
static inline BOOL lmx_nt4_colors(HANDLE console, CONSOLE_SCREEN_BUFFER_INFOEX *info)
{
    typedef BOOL (WINAPI *query_t)(HANDLE, CONSOLE_SCREEN_BUFFER_INFOEX *);
    query_t query = (query_t)GetProcAddress(GetModuleHandleA("kernel32.dll"),
                                              "GetConsoleScreenBufferInfoEx");
    if (query)
        return query(console, info);
    SetLastError(ERROR_CALL_NOT_IMPLEMENTED);
    return FALSE;
}
#define GetConsoleScreenBufferInfoEx lmx_nt4_colors
