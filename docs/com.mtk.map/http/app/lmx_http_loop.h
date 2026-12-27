#ifndef LMX_HTTP_LOOP_H
#define LMX_HTTP_LOOP_H

#include <dyad.h>

/* One object per owner. No dependence on thread-local storage: the next
   turn of an LMX actor can run on another OS thread. */
typedef struct lmx_http_loop lmx_http_loop;
lmx_http_loop *lmx_http_open(void);
dyad_Stream *lmx_http_stream(lmx_http_loop *loop);
void lmx_http_poll(lmx_http_loop *loop, double timeout, double tick);
int lmx_http_count(lmx_http_loop *loop);
void lmx_http_close(lmx_http_loop *loop);

#endif
