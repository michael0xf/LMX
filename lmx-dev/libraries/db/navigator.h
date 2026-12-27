#ifndef LMX_DB_NAVIGATOR_H
#define LMX_DB_NAVIGATOR_H

/* One cursor per panel. Read calls submit an immutable page request.
 * All parameters and returned strings, except the clipboard copy, are borrowed. */
void *lmnav_create(const char *directory, const char *file);
void lmnav_free(void *handle);
int lmnav_level(void *handle);
int lmnav_busy(void *handle);
int lmnav_tick(void *handle);
void lmnav_cancel(void *handle);
int lmnav_command(void *handle, const char *text);
int lmnav_readonly(void *handle, const char *text);
char *lmdb_dup(const char *text);
void lmdb_erase(char *text);
int lmnav_open(void *handle, const char *address);
int lmnav_enter(void *handle, int row);
void lmnav_up(void *handle);
void lmnav_page(void *handle, int direction);
void lmnav_refresh(void *handle, int row);
void lmnav_sort(void *handle, int col);
void lmnav_filter(void *handle, int row, int col, const char *input);
int lmnav_count(void *handle);
int lmnav_cols(void *handle);
int lmnav_offset(void *handle);
int lmnav_focus(void *handle);
void lmnav_position(void *handle, int row);
int lmnav_mark(void *handle, int row, int toggle);
int lmnav_marked(void *handle);
char *lmnav_title(void *handle);
char *lmnav_status(void *handle);
char *lmnav_header(void *handle, int col);
char *lmnav_text(void *handle, int row, int col);
char *lmnav_type(void *handle, int row, int col);
char *lmnav_copy(void *handle, int row, int col);
char *lmnav_input(void *handle);
void lmnav_clear(void *handle);
int lmnav_edit(void *handle, int row, int col);
int lmnav_prepare(void *handle, void *peer, int action, int row, int col, int as_null);
char *lmnav_question(void *handle);
int lmnav_apply(void *handle, int accept);
#endif
