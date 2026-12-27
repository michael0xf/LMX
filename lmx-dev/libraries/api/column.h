/* A temporary ABI view for the row operations in table.lm2. The caller
   lends it only to the current synchronous turn on this OS thread. */
#include <stddef.h>
#include <limits.h>
#include <math.h>
typedef struct {
    void *source, *key;
    size_t count, width, index, used;
    size_t *rows, *work;
    int mode, op, kind;
    long total;
    double sum;
} li_column;

static __thread li_column *li_active;
static void *li_job(void) { return li_active; }
static size_t li_count(li_column *q) { return q->count; }
static size_t li_width(li_column *q) { return q->width; }
static int li_mode(li_column *q) { return q->mode; }
static int li_op(li_column *q) { return q->op; }
static size_t *li_rows(li_column *q) { return q->rows; }
static size_t *li_work(li_column *q) { return q->work; }
static size_t *li_used(li_column *q) { return &q->used; }
static int *li_sum_kind(li_column *q) { return &q->kind; }
static long *li_total(li_column *q) { return &q->total; }
static double *li_sum(li_column *q) { return &q->sum; }
static int li_number(li_column *q, size_t row, long *integer, double *real);
static int li_compare(li_column *q, size_t a, size_t b);
