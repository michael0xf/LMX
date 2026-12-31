#ifndef LMX_DOS_CONSOLE_H
#define LMX_DOS_CONSOLE_H
#include <stdint.h>
#include <wchar.h>
#include <wctype.h>
#include <pthread.h>
#include <port_frame.h>
#include <port_wheel.h>
#include "canvas.h"
#include "audio/api.h"

/* Every L2 program still reads and edits UTF-8. The OEM page is only
   consulted when moving data to and from the physical DOS device. */
typedef uint32_t NcRune;
size_t nc_decode(NcRune *ch,const char *s,size_t available,mbstate_t *state);
size_t nc_encode(char *s,NcRune ch,mbstate_t *state);
int nc_width(NcRune ch);
NcRune nc_lower(NcRune ch);
NcRune nc_upper(NcRune ch);
int wcwidth(wchar_t ch);
size_t mbrtowc(wchar_t *ch,const char *s,size_t available,mbstate_t *state);
int iswalnum(wint_t ch);

extern int nc_raw;
#define nc_drives 1
#define nc_conpty_available() (getenv("COMSPEC")!=NULL)
int nc_capture(void);
void nc_restore(void);
int nc_geometry(int *width,int *height);
void nc_dos_present(const NcFrame *frame);
int nc_dos_event(int wait,char *text,int *x,int *y);

#ifndef LMX_DOS_BACKEND
#include <assets.h>
#include "port_table_input.h"
static inline void nc_dos_finish(int y,int x) {
    NcFrame *f=&nc_frame;
    if (f->failed || !f->cells) return;
    if (y>=0 && y<f->rows && x>=0 && x<f->cols) { f->y=y; f->x=x; }
    nc_dos_present(f);
}
static inline int nc_event(int wait,char *text,int *x,int *y) {
    int k=nc_dos_event(wait,text,x,y);
    if (k==1533 && nc_table_active) return 1814;
    if (k==1813 && !nc_table_active) return 13;
    if (k==22 && nc_dos_clip) return nc_table_clipboard(nc_dos_clip);
    return k;
}
#endif
#endif
