#ifndef NC_PORT_KEYBOARD_H
#define NC_PORT_KEYBOARD_H
#include "port_engineering.h"
int nc_key_text(const char *value,char *out);
void nc_key_grid(int engineering);
/* Logical rows and columns are independent of pixels or terminal cells. */
void nc_keyboard_active(int on);
void nc_keyboard_whole(int on);
int nc_key_touch(void);
int nc_keyboard_begin(int page,int *x,int *y,int *w,int *h,int flipped,int slot_y);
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
