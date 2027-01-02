#include <arpa/inet.h>
#include <ctype.h>
#include <assert.h>
#include <string.h>
#include <stdlib.h>
#include <errno.h>
#include "event2/http.h"
#include "mm-internal.h"
#define evutil_inet_pton inet_pton
#define EVUTIL_ASSERT assert
#define EVUTIL_ISALPHA_(c) isalpha((unsigned char)(c))
#define EVUTIL_ISALNUM_(c) isalnum((unsigned char)(c))
#define EVUTIL_ISXDIGIT_(c) isxdigit((unsigned char)(c))
#define EVUTIL_ISDIGIT_(c) isdigit((unsigned char)(c))
#include "log-internal.h"
