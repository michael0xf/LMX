#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <sys/resource.h>
/* TinyCC has no stdatomic.h (haiku, 23 December 2026): the box and the stop flag are volatile ints; on x86-64 a volatile read and write are the
   ordering these polls need (TSO), and the wake path takes its mutex as before */
#define atomic_int volatile int
#define atomic_load(p) (*(p))
#define atomic_store(p,v) (*(p)=(v))
static double now(void){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec+t.tv_nsec/1e9;}
static double cpu(void){struct rusage r;getrusage(RUSAGE_SELF,&r);return r.ru_utime.tv_sec+r.ru_stime.tv_sec+(r.ru_utime.tv_usec+r.ru_stime.tv_usec)/1e6;}
static void ms(int n){struct timespec t={0,n*1000000L};nanosleep(&t,0);}
static int N; static atomic_int box[2], stop; static int how; /* 0 sleep 1 ms, 1 wake */
static pthread_mutex_t m[2]={PTHREAD_MUTEX_INITIALIZER,PTHREAD_MUTEX_INITIALIZER}; static pthread_cond_t c[2]={PTHREAD_COND_INITIALIZER,PTHREAD_COND_INITIALIZER};
static void put(int i){ if(how){pthread_mutex_lock(&m[i]);atomic_store(&box[i],1);pthread_cond_signal(&c[i]);pthread_mutex_unlock(&m[i]);} else atomic_store(&box[i],1);}
static void take(int i){ if(how){pthread_mutex_lock(&m[i]);while(!atomic_load(&box[i]))pthread_cond_wait(&c[i],&m[i]);atomic_store(&box[i],0);pthread_mutex_unlock(&m[i]);}
  else {while(!atomic_load(&box[i]))ms(1);atomic_store(&box[i],0);} }
static void*other(void*a){for(int k=0;k<N;k++){take(1);put(0);}return 0;}
static void*idle(void*a){ if(how){pthread_mutex_lock(&m[0]);while(!atomic_load(&stop))pthread_cond_wait(&c[0],&m[0]);pthread_mutex_unlock(&m[0]);} else while(!atomic_load(&stop))ms(1); return 0;}
int main(int ac,char**av){ how=atoi(av[2]); N=atoi(av[3]); double t=now(),u=cpu();
 if(!strcmp(av[1],"pair")){pthread_t p;pthread_create(&p,0,other,0);for(int k=0;k<N;k++){put(1);take(0);}pthread_join(p,0);
  printf("%s: a letter there and back %.1f us, processor %.0f ms for %d\n",how?"woken ":"1 ms  ",(now()-t)/N*1e6,(cpu()-u)*1e3,N);}
 else {pthread_t p[2000];for(int i=0;i<N;i++)pthread_create(p+i,0,idle,0);ms(300);double t0=now(),u0=cpu();for(int i=0;i<5;i++)ms(900);double d=now()-t0,e=cpu()-u0;atomic_store(&stop,1);
  printf("%s: %d Threads with nothing to do: %.1f %% of one core\n",how?"woken ":"1 ms  ",N,e/d*100);exit(0);}
 return 0;}
