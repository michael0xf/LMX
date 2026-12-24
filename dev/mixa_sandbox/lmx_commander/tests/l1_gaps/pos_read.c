/* MUST COMPILE: reading is unaffected. */
#include "lmx_commander/tests/l1_gaps/vt.h"
int pos_read(void) { const VT *const *t = reg_tables(0); return t[0]->x; }
