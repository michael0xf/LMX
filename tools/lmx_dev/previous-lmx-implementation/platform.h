#ifndef LMX_DEV_PLATFORM_H
#define LMX_DEV_PLATFORM_H

#include <stddef.h>

#ifdef __cplusplus
extern "C" {
#endif

int devp_mkdir(const char *path);
int devp_makedirs(const char *path);
int devp_rmdir(const char *path);
int devp_unlink(const char *path);
int devp_is_link(const char *path);
int devp_is_absolute(const char *path);
char *devp_path_key(const char *path);
int devp_copy_file(const char *source, const char *destination);
int devp_copy_tree(const char *source, const char *destination);
int devp_file_state(const char *path, size_t *bytes, size_t *mtime_ns);
int devp_write_atomic(const char *path, const char *text, size_t count);
double devp_epoch(void);
double devp_clock(void);
int devp_pid(void);
char *devp_run_suffix(void);
char **devp_environment(void);
void devp_free_environment(char **environment);
int devp_regex(const char *pattern, const char *line);
int devp_memory_mb(void);
void devp_sort_strings(char **strings, size_t count);

/* Run without a shell. The only inherited handles are the child's stdio.
   Returns completed/cancelled/timeout/resourceLimit/failed as 0/1/2/3/4. */
int devp_run(char **argv, const char *command, char **environment, const char *cwd,
             const char *log, double timeout, int floor_mb, void *ticket, char *exit_text);
int devp_start(const char *id, const char *record, size_t count, const char *repo, const char *config);
void devp_cancel(const char *id);
int devp_cancelled(void *ticket);
void devp_drain(void);
void devp_output_lock(void);
void devp_output_unlock(void);
void devp_log_error(const char *path, const char *line, size_t count);

#ifdef __cplusplus
}
#endif
#endif
