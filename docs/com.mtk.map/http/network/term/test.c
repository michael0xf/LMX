/* With one argument this exercises the owner port. With no arguments this
   same binary is the owner's fixed interactive application. */
#include "port_term.h"
#include <sodium/core.h>
#include <stdio.h>
#include <assert.h>
#ifdef NDEBUG
#error Tests require assertions
#endif
#ifdef _WIN32
#define nt_delay() Sleep(10)
#else
#define nt_delay() usleep(10000)
#endif

static int program(void) {
    char line[64];
    int number = 0;
    if (getenv("LMX_TEST_PARENT") || getenv("LMX_SHARE_PROGRAM")) return 12;
    puts("READY");
    fflush(stdout);
    while (fgets(line, sizeof line, stdin)) {
        int x,y;
        if (*line == 'q') break;
#ifdef _WIN32
        CONSOLE_SCREEN_BUFFER_INFO info;
        if (!GetConsoleScreenBufferInfo(GetStdHandle(STD_OUTPUT_HANDLE), &info)) return 13;
        x = info.srWindow.Right - info.srWindow.Left + 1;
        y = info.srWindow.Bottom - info.srWindow.Top + 1;
#else
        struct winsize shape;
        if (ioctl(0, TIOCGWINSZ, &shape)) return 14;
        x = shape.ws_col;
        y = shape.ws_row;
        if (*line == 'z') {
            for (int i=0; i<NT_LOG; ++i) putchar('Z');
            puts("WRAPPED");
        }
#endif
        printf("ECHO%d_%c_%dx%d\n", ++number, *line, x,y);
        fflush(stdout);
    }
    puts("DONE");
    return 0;
}

static char root[4096], instance[33], transcript[2 * NT_LOG];
static int pos;
static cJSON *ask(const char *op, int actor, const char *name, const char *id,
                  int offset, int input, const char *hex, int ok) {
    cJSON *req = cJSON_CreateObject();
    cJSON_AddStringToObject(req, "name", name);
    if (id) cJSON_AddStringToObject(req, "instance", id);
    cJSON_AddNumberToObject(req, "offset", offset);
    if (hex) {
        cJSON_AddNumberToObject(req, "input", input);
        cJSON_AddStringToObject(req, "data", hex);
        cJSON_AddNumberToObject(req, "rows", 27);
        cJSON_AddNumberToObject(req, "cols", 93);
    }
    NtPrograms rules = {0};
    nc_share_term_refresh(root, actor, &rules);
    cJSON *out = nc_share_term(root, actor, op, req, &rules);
    cJSON_Delete(req);
    if (!out || !!cJSON_IsTrue(nt_field(out, "ok")) != ok) {
        fprintf(stderr, "Unexpected %s answer for %s (%d) at %d: %s\n",
                op,name,actor,offset,out ? cJSON_PrintUnformatted(out) : "NULL");
        exit(4);
    }
    return out;
}
static void poll_until(const char *value) {
    for (int i=0; i<500; ++i) {
        cJSON *out = ask("termPoll",2,"edit",instance,pos,0,NULL,1);
        assert(!cJSON_IsTrue(nt_field(out,"gap")));
        assert(cJSON_GetNumberValue(nt_field(out,"offset")) == pos);
        const char *hex = cJSON_GetStringValue(nt_field(out,"data"));
        size_t len;
        assert(!sodium_hex2bin((unsigned char *)transcript+pos,sizeof transcript-pos-1,
                               hex,strlen(hex),NULL,&len,NULL));
        pos += len;
        transcript[pos] = 0;
        assert(cJSON_GetNumberValue(nt_field(out,"next")) == pos);
        int done = value ? strstr(transcript,value) != NULL :
            !cJSON_IsTrue(nt_field(out,"alive")) && !cJSON_IsTrue(nt_field(out,"more"));
        cJSON_Delete(out);
        if (done) return;
        if (!len) nt_delay();
    }
    fprintf(stderr, "Missing %s at %d\n",value ? value : "exit",pos);
    exit(5);
}
/* Exercise the real executable path and PTY on Windows as well as POSIX.
   The network test additionally checks the LMX policy parser. */
static void listed_program(void) {
    NtPrograms rules = {0};
    rules.listed = 1;
    const char *exe = nt_program();
    assert(exe && *exe);
    assert(nt_program_add(&rules,"echo",exe,strlen(exe),"slot2 slot4",11));
    assert(nt_program_add(&rules,"other",exe,strlen(exe),"slot3",5));
    cJSON *places = nt_ok();
    nt_program_names(places,&rules,2);
    cJSON *names = nt_field(places,"programs");
    assert(cJSON_GetArraySize(names)==1);
    assert(!strcmp(cJSON_GetStringValue(cJSON_GetArrayItem(names,0)),"echo"));
    cJSON_Delete(places);
    cJSON *req = cJSON_CreateObject();
    cJSON_AddStringToObject(req,"name","work");
    cJSON_AddStringToObject(req,"program","echo");
    cJSON *reply = nc_share_term(root,3,"termOpen",req,&rules);
    assert(cJSON_IsFalse(nt_field(reply,"ok")));
    cJSON_Delete(reply);
    reply = nc_share_term(root,2,"termOpen",req,&rules);
    assert(cJSON_IsTrue(nt_field(reply,"alive")));
    cJSON_AddStringToObject(req,"instance",cJSON_GetStringValue(nt_field(reply,"instance")));
    cJSON_Delete(reply);
    rules.apps[0].members = 1u << 3;
    nc_share_term_refresh(root,2,&rules);
    rules.apps[0].members |= 1u << 1;
    reply = nc_share_term(root,2,"termOpen",req,&rules);
    assert(cJSON_IsFalse(nt_field(reply,"ok")));
    cJSON_Delete(reply);
    cJSON_Delete(req);
    puts("PASS listed program, filtered names, membership and revoked instance");
}
int main(int argc, char **argv) {
    if (argc == 1) return program();
    assert(sodium_init() >= 0);
#ifdef _WIN32
    WCHAR exe[MAX_PATH], dir[MAX_PATH];
    assert(GetCurrentDirectoryW(MAX_PATH, dir) && GetModuleFileNameW(NULL, exe, MAX_PATH));
    assert(WideCharToMultiByte(CP_UTF8,0,dir,-1,root,sizeof root,NULL,NULL));
    SetEnvironmentVariableW(L"LMX_SHARE_PROGRAM", NULL);
#else
    assert(getcwd(root, sizeof root));
    char *exe = realpath(argv[0],NULL);
    assert(exe && !unsetenv("LMX_SHARE_PROGRAM"));
#endif
    cJSON_Delete(ask("termOpen",2,"edit",NULL,0,0,NULL,0));
#ifdef _WIN32
    assert(SetEnvironmentVariableW(L"LMX_SHARE_PROGRAM",exe));
    assert(SetEnvironmentVariableW(L"LMX_TEST_PARENT",L"private"));
#else
    assert(!setenv("LMX_SHARE_PROGRAM",exe,1));
    assert(!setenv("LMX_TEST_PARENT","private",1));
    free(exe);
#endif
    /* The fixture executable lives in the working directory. It cannot
       run while its own directory is the export. Use a distinct child. */
    cJSON_Delete(ask("termOpen",2,"edit",NULL,0,0,NULL,0));
#ifdef _WIN32
    WCHAR share[MAX_PATH];
    assert(wcslen(dir)+12 < MAX_PATH);
    wcscpy(share,dir);
    wcscat(share,L"\\term-share");
    assert(CreateDirectoryW(share,NULL));
    assert(WideCharToMultiByte(CP_UTF8,0,share,-1,root,sizeof root,NULL,NULL));
#else
    assert(strlen(root)+20 < sizeof root);
    strcat(root,"/term-share-XXXXXX");
    assert(mkdtemp(root));
#endif
    cJSON_Delete(ask("termOpen",0,"edit",NULL,0,0,NULL,0));
    cJSON_Delete(ask("termOpen",2,"bad/path",NULL,0,0,NULL,0));
    cJSON_Delete(ask("termOpen",2,"edit",NULL,0,0,"610d",0));
    cJSON *out = ask("termOpen",2,"edit",NULL,0,0,NULL,1);
#ifdef _WIN32
    assert(cJSON_IsNumber(nt_field(out,"initialCode")));
    printf("ConPTY start %lu\n",(unsigned long)cJSON_GetNumberValue(nt_field(out,"initialCode")));
#endif
    strcpy(instance,cJSON_GetStringValue(nt_field(out,"instance")));
    cJSON_Delete(out);
    poll_until("READY");
    cJSON_Delete(ask("termPoll",2,"edit",NULL,0,0,NULL,0));
    cJSON_Delete(ask("termPoll",2,"edit",instance,0,1,"610d",0));
    cJSON_Delete(ask("termPoll",2,"edit",instance,0,0,"invalid",0));
    cJSON_Delete(ask("termPoll",2,"edit",instance,pos,0,"610d",1));
    /* Lose the reply and reconnect by name. Retry once without retyping. */
    out = ask("termOpen",2,"edit",NULL,0,0,NULL,1);
    assert(!strcmp(cJSON_GetStringValue(nt_field(out,"instance")),instance));
    assert(cJSON_GetNumberValue(nt_field(out,"input"))==2);
    cJSON_Delete(out);
    cJSON_Delete(ask("termPoll",2,"edit",instance,pos,0,"610d",1));
    poll_until("ECHO1_a_93x27");
    cJSON_Delete(ask("termPoll",2,"edit",instance,pos,2,"620d",1));
    poll_until("ECHO2_b_93x27");
    out = ask("termOpen",3,"edit",NULL,0,0,NULL,1);
    assert(strcmp(cJSON_GetStringValue(nt_field(out,"instance")),instance));
    cJSON_Delete(out);
    cJSON_Delete(ask("termPoll",3,"edit",instance,0,0,NULL,0));
    cJSON_Delete(ask("termClose",3,"edit",instance,0,0,NULL,0));
    nc_share_term_revoke(3);
    int sent = 4;
#ifndef _WIN32
    cJSON_Delete(ask("termPoll",2,"edit",instance,pos,sent,"7a0d",1));
    sent += 2;
    poll_until("WRAPPED");
    out = ask("termOpen",2,"edit",instance,0,0,NULL,1);
    assert(cJSON_IsTrue(nt_field(out,"gap")) && cJSON_IsTrue(nt_field(out,"more")));
    cJSON_Delete(out);
    puts("PASS retained output window and gap on old offset");
#endif
    cJSON_Delete(ask("termPoll",2,"edit",instance,pos,sent,"710d",1));
    poll_until(NULL);
    assert(strstr(transcript,"DONE"));
    out = ask("termOpen",2,"edit",NULL,pos,0,NULL,1);
    assert(!cJSON_IsTrue(nt_field(out,"alive")));
#ifdef _WIN32
    assert(cJSON_IsNumber(nt_field(out,"processCode")));
    assert(cJSON_IsNumber(nt_field(out,"win32")));
    assert(cJSON_IsString(nt_field(out,"endReason")));
    printf("ConPTY end %s\n",cJSON_GetStringValue(nt_field(out,"endReason")));
    cJSON_Delete(out);
    /* The input was already closed. Its original diagnostic must
       survive disposal of both process and pseudoconsole handles. */
    out = ask("termPoll",2,"edit",instance,pos,sent+2,"610d",0);
    assert(cJSON_IsNumber(nt_field(out,"processCode")));
    assert(cJSON_IsNumber(nt_field(out,"win32")));
    assert(!strcmp(cJSON_GetStringValue(nt_field(out,"error")),
                   cJSON_GetStringValue(nt_field(out,"endReason"))));
#endif
    cJSON_Delete(out);
    cJSON_Delete(ask("termClose",2,"edit",instance,0,0,NULL,1));
    cJSON_Delete(ask("termClose",2,"edit",instance,0,0,NULL,1));
    cJSON_Delete(ask("termOpen",2,"edit",instance,0,0,NULL,0));
    cJSON_Delete(ask("termOpen",2,"edit",NULL,0,0,NULL,1));
    cJSON_Delete(ask("termClose",2,"edit",instance,0,0,NULL,0));
    cJSON_Delete(ask("termOpen",2,"other",NULL,0,0,NULL,1));
    cJSON_Delete(ask("termOpen",2,"third",NULL,0,0,NULL,0));
    nc_share_term_shutdown();
    listed_program();
#ifdef _WIN32
    assert(RemoveDirectoryW(share));
#else
    assert(!rmdir(root));
    assert(waitpid(-1,NULL,WNOHANG) == -1 && errno == ECHILD);
#endif
    puts("PASS owner program, actor isolation, retry, restore, resize, exit and close");
    return 0;
}
