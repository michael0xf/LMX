#ifndef NC_PORT_KEYBOARD_H
#define NC_PORT_KEYBOARD_H
/* The host supplies a character for a physical key, or lets the layout
   handle it. A terminal receives characters, not the OS key map. */
#if defined(NC_GUI)
int nc_keyboard_key(int ascii, int shift, char *out, int capacity);
int nc_keyboard_locale(void);
void nc_keyboard_active(int on);
#else
#define NC_KEY_PIXELS 0
#define nc_keycap(x,y,w,h,label) ((void)0)
#include <stdlib.h>
#include <string.h>
static int nc_keyboard_locale(void) {
    const char *lang = getenv("LC_ALL");
    if (!lang || !*lang) lang = getenv("LC_CTYPE");
    if (!lang || !*lang) lang = getenv("LANG");
    if (!lang) return 0;
    if (!strncmp(lang, "ru", 2)) return 1;
    if (!strncmp(lang, "pt", 2)) return 2;
    return 0;
}
static int nc_keyboard_key(int ascii, int shift, char *out, int capacity) {
    (void)ascii; (void)shift; (void)out; (void)capacity;
    return 0;
}
static void nc_keyboard_active(int on) { (void)on; }
#endif
#endif
