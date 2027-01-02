#include <errno.h>
#include "event2/util.h"
#include "log-internal.h"

/* In the selected URI parser all warnings are allocation failures. Report
 * errno to the embedding JS caller so malformed input and OOM are distinct.
 * Each parse runs in a new instance. No log descriptor is required. */
static int warning;
void event_warn(const char *format, ...) {
    warning = errno ? errno : ENOMEM;
}
int last_warning(void) { return warning; }
