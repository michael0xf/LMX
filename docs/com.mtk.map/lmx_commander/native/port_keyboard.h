#ifndef NC_PORT_KEYBOARD_H
#define NC_PORT_KEYBOARD_H
/* Only the window target builds the keyboard and correction modules. */
void nc_keyboard_active(int on);
void nc_keyboard_begin(int x,int y,int w,int h);
void nc_keycap(int row,int col,int role,const char *label);
int nc_key_default(void);
char *nc_key_title(int layout);
int nc_key_letter(int layout,int ascii,int shift,int altgr,char *out);
int nc_key_symbol(int position,int page,char *out);
int nc_key_pages(void);
#endif
