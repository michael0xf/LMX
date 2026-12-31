/* XP lacks STARTUPINFOEX. NT 4 also lacks job objects. Local, redirected commands
   and --run use this path. Never request a PTY or a connector via pipes.
   On cancellation the direct child is the only process we can wait for. */
static int nt_child(int slot,const WCHAR *exe,WCHAR *line,const WCHAR *cwd){
    NcWinProcess *p=&nc_processes[slot];
    if(p->process) return -1;
    WCHAR *env=nc_win_environment(0);
    if(!env) return -1;
    HANDLE in=NULL,out=NULL;
    STARTUPINFOW si={0};
    PROCESS_INFORMATION pi={0};
    DWORD mode=PIPE_NOWAIT;
    int ok=0;
    if(!CreatePipe(&in,&p->input,NULL,65536) ||
       !CreatePipe(&p->output,&out,NULL,65536) ||
       !SetNamedPipeHandleState(p->input,&mode,NULL,NULL)) goto done;
    si.cb=sizeof si;
    si.dwFlags=STARTF_USESTDHANDLES|STARTF_USESHOWWINDOW;
    si.wShowWindow=SW_HIDE;
    si.hStdInput=in;
    si.hStdOutput=si.hStdError=out;
    if(!SetHandleInformation(in,HANDLE_FLAG_INHERIT,HANDLE_FLAG_INHERIT) ||
       !SetHandleInformation(out,HANDLE_FLAG_INHERIT,HANDLE_FLAG_INHERIT)) goto done;
    ok=CreateProcessW(exe,line,NULL,NULL,TRUE,CREATE_UNICODE_ENVIRONMENT|CREATE_NO_WINDOW,
                      env,cwd,&si,&pi);
    if(ok){
        p->process=pi.hProcess;
        p->pid=pi.dwProcessId;
        p->redirected=1;
        p->io_call=NULL;
        p->io_error=0;
        CloseHandle(pi.hThread);
    }
done:
    nc_win_drop(&in);
    nc_win_drop(&out);
    free(env);
    if(!ok) nc_win_dispose(p);
    return ok?slot:-1;
}
