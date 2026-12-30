#ifndef NC_TABLE_INPUT_H
#define NC_TABLE_INPUT_H
#include <stdlib.h>
#include <string.h>

/* FreeDOS has no desktop clipboard. The normal Commander Copy and Paste
   commands share the same UTF-8 bytes across tables, editors and panels. */
typedef struct { char text[8192]; } NcTableBuffer;
typedef struct { char text[1024]; } NcTableLine;
int nc_table_active;
int nc_panel_zoom;
static char *nc_table_paste, *nc_dos_clip;
static void nc_table_publish(const char *text) {
    if (!text) return;
    char *copy=strdup(text);
    if (!copy) return;
    free(nc_dos_clip);
    nc_dos_clip=copy;
}
int nc_table_clipboard(const char *text) {
    char *next=text?strdup(text):NULL;
    free(nc_table_paste);
    nc_table_paste=next;
    return next ? 1815 : 1816;
}
static void nc_table_focus(int on) { nc_table_active=on; }
static void nc_table_drop(void) { free(nc_table_paste); nc_table_paste=NULL; }
#endif
