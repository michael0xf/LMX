#ifndef NC_PORT_KEYBOARD_H
#define NC_PORT_KEYBOARD_H
#include "port_engineering.h"
int nc_key_text(const char *value,char *out);
/* Use the ordinary gaps inside the keyboard, regardless of window
   orientation. Spend a quarter of the extra vertical space on either
   side of the row axis, up to a tenth of a key. Even after rounding,
   opposing shifts fit in the gap between adjacent rows. */
static inline int nc_key_stagger(int size,double gap_x,double gap_y) {
    if (gap_y<=gap_x) return 0;
    int shift=(int)((gap_y-gap_x)/4+0.5);
    int limit=(size+5)/10;
    return shift<limit?shift:limit;
}
static inline int nc_key_offset(int column,int shift) {
    return (column&1)?shift:-shift;
}
/* Logical rows and columns are independent of pixels or terminal cells. */
void nc_keyboard_active(int on);
int nc_keyboard_begin(int page,int *x,int *y,int *w,int *h,int slot_y);
void nc_keycap(int row,int col,int role,const char *label);
int nc_key_default(void);
int nc_key_nav(int layout,int index,int shift,int altgr,char *label);
int nc_key_shortcut(int code,int ascii,int shift,int chord,char *out);
char *nc_key_title(int layout);
int nc_key_letter(int layout,int ascii,int shift,int altgr,char *out);
/* Dead key ID is its literal accent, or zero. In a buffer of >=5 bytes,
   compose a single UTF-8 scalar in place. Failure preserves the input. */
int nc_key_dead(int layout,int ascii,int shift,int altgr);
int nc_key_compose(int dead,char *text);
int nc_key_miss(int pending,const char *next,int dead,char *out);
int nc_key_symbol(int position,int page,char *out);
int nc_key_pages(void);
#ifdef NC_TERM_KEYBOARD
#include "port_keyboard_terminal.h"
#else
static inline int nc_key_available(void) { return 1; }
static inline void nc_key_commit(int table,int editing) { (void)table; (void)editing; }
#endif
#endif
