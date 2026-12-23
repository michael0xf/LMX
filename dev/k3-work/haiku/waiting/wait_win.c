/* wait_win.c: wait.c for Windows, by the calls that TinyCC's headers have: Sleep(1) against an event with a limit. NOT RUN by its writer (written on a Mac).
   wait_win pair 0|1 N: a letter there and back; wait_win idle 0|1 N: N Threads with nothing to do. 0 looks and sleeps 1 ms, 1 is woken */
#include <windows.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static double now(void){LARGE_INTEGER a,b;QueryPerformanceCounter(&a);QueryPerformanceFrequency(&b);return (double)a.QuadPart/(double)b.QuadPart;}
static double cpu(void){FILETIME c,e,k,u;ULARGE_INTEGER x,y;GetProcessTimes(GetCurrentProcess(),&c,&e,&k,&u);x.LowPart=k.dwLowDateTime;x.HighPart=k.dwHighDateTime;y.LowPart=u.dwLowDateTime;y.HighPart=u.dwHighDateTime;return ((double)x.QuadPart+(double)y.QuadPart)/1e7;}
static int N,how; static volatile LONG box[2],stop; static HANDLE bell[2];
static void put(int i){InterlockedExchange((LONG*)&box[i],1);if(how)SetEvent(bell[i]);}
static void take(int i){while(!InterlockedExchange((LONG*)&box[i],0)){if(how)WaitForSingleObject(bell[i],1000);else Sleep(1);}}
static DWORD WINAPI other(LPVOID a){int k;(void)a;for(k=0;k<N;k++){take(1);put(0);}return 0;}
static DWORD WINAPI idle(LPVOID a){(void)a;while(!stop){if(how)WaitForSingleObject(bell[0],1000);else Sleep(1);}return 0;}
int main(int ac,char**av){double t,u,d,e;int k;
 if(ac<4)return 2; how=atoi(av[2]);N=atoi(av[3]);bell[0]=CreateEventA(0,FALSE,FALSE,0);bell[1]=CreateEventA(0,FALSE,FALSE,0);
 if(!strcmp(av[1],"pair")){HANDLE h;t=now();u=cpu();h=CreateThread(0,0,other,0,0,0);for(k=0;k<N;k++){put(1);take(0);}WaitForSingleObject(h,INFINITE);
  printf("%s: a letter there and back %.1f us, processor %.0f ms for %d\n",how?"woken ":"1 ms  ",(now()-t)/N*1e6,(cpu()-u)*1e3,N);return 0;}
 for(k=0;k<N;k++)CloseHandle(CreateThread(0,65536,idle,0,0,0));
 Sleep(500);t=now();u=cpu();Sleep(4500);d=now()-t;e=cpu()-u;printf("%s: %d Threads with nothing to do: %.1f %% of one core\n",how?"woken ":"1 ms  ",N,e/d*100);
 fflush(stdout);ExitProcess(0);return 0;}
