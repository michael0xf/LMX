#ifndef LMX_WORKED_SCIENCE_SPATIAL_MATCH_H
#define LMX_WORKED_SCIENCE_SPATIAL_MATCH_H
#include <stdbool.h>
/* Return both the number of matches and their application IDs. */
static bool more_science_spatial_match(const double *min, const double *max,
                                      const void *item, void *data)
{
    (void)min; (void)max;
    int *result = data;
    result[0] += 1; result[1] += *(const int *)item;
    return true;
}
#endif
