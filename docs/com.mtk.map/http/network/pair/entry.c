/* The seed gets the binary location from the OS. Only the native argument
   port handles UTF-16, and no verification answer is a command argument. */
#include "port_pair.h"
#define main pair_start_lmx
#include "lmx.c"
#undef main

static int pair_launch(int argc, char **argv) {
    /* Provision only our own identity. This branch never opens a socket
       and cannot pin a remote identity. */
    if (argc == 3 && !strcmp(argv[1],"local") && *argv[2]) {
        pair_owner = pair_local = 1;
        pair_path = argv[2];
    } else if ((argc != 5 && argc != 6) || !pair_configure(argc, argv)) {
        fputs("mix-pair offer KEYS IP PORT [2..5]\n"
              "mix-pair join  KEYS IP PORT\n", stderr);
        return 2;
    }
    if (!pair_local && !pair_interactive()) {
        fputs("Use a terminal for both input and output.\n", stderr);
        return 1;
    }
#ifdef _WIN32
    WSADATA data;
    if (WSAStartup(MAKEWORD(2,2), &data)) return 1;
#else
    signal(SIGPIPE, SIG_IGN);
    umask(077);
#endif
    int result=pair_start_lmx(1,argv);
    if (pair_socket!=LMX_WWM_INVALID) lmx_wwm_close(pair_socket);
#ifdef _WIN32
    WSACleanup();
#endif
    return result;
}
#ifdef _WIN32
int wmain(int argc, WCHAR **argv) {
    char converted[6][4*MAX_PATH], *args[7]={NULL};
    if (argc>6) return 2;
    for (int i=0; i<argc; ++i) {
        args[i]=converted[i];
        if (!WideCharToMultiByte(CP_UTF8,0,argv[i],-1,args[i],sizeof converted[i],NULL,NULL)) return 2;
    }
    return pair_launch(argc,args);
}
#else
int main(int argc, char **argv) { return pair_launch(argc,argv); }
#endif
