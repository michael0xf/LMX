#ifndef LMX_NT_TERMINAL_H
#define LMX_NT_TERMINAL_H
#include <windows.h>

/* Local NT console sessions use the same slot numbers as NcSessions. */
int nt_tty_open(int slot,const WCHAR *cwd,WCHAR *env,int rows,int cols,HANDLE *process,DWORD *pid);
int nt_tty_active(int slot);
int nt_tty_size(int slot,int rows,int cols);
int nt_tty_read(int slot,char *data,int count);
int nt_tty_write(int slot,const char *data,int count);
void nt_tty_stop(int slot);
void nt_tty_drop(int slot);
#endif
