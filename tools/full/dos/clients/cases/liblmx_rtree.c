#include "common.h"
#include "rtree/rtree.h"

int main(void)
{
    struct rtree *r = rtree_new();
    double lo[] = {0, 0}, hi[] = {1, 1};
    CHECK(r && rtree_insert(r, lo, hi, "item"));
    printf("%d", (int)rtree_count(r));
    rtree_free(r);
    return 0;
}
