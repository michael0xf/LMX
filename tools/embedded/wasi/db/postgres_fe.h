/* Small frontend environment for the standalone libpq parser and bytea codec. */
#pragma once
#include <assert.h>
#include <ctype.h>
#include <errno.h>
#include <stdbool.h>
#include <stdarg.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/types.h>

typedef int8_t int8;
#define pg_attribute_printf(a,b) __attribute__((format(printf,a,b)))
#define MemSet memset
#define Assert assert
#define unlikely(x) __builtin_expect(!!(x), 0)
#define unconstify(type,v) ((type)(v))
#define pg_add_size_overflow __builtin_add_overflow
#define libpq_gettext(s) (s)
#define DEF_PGPORT_STR "5432"
#define PG_KRB_SRVNAM "postgres"

#include "libpq-fe.h"
#include "pqexpbuffer.h"
#define SCRAM_MAX_KEY_LEN 32 /* display width in libpq's connection options table */
