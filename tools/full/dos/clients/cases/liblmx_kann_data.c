#include "common.h"
#include "kann/kann_extra/kann_data.h"

int main(void)
{
    char text[] = "one\t3\t4\ntwo\t5\t6\n";
    CHECK(save("data.tsv", text, sizeof text - 1));
    kann_data_t *d = kann_data_read("data.tsv");
    CHECK(d && d->n_row > 0 && d->n_col > 1);
    printf("%d %d %.0f", d->n_row, d->n_col, d->x[0][1]);
    kann_data_free(d);
    return 0;
}
