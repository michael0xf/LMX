#include <errno.h>
#include <stdint.h>
#include <time.h>

/* Gregorian days since 1 January, AD 1. */
static int64_t days_before(int64_t year)
{
    --year;
    return 365 * year + year / 4 - year / 100 + year / 400;
}

time_t timegm(struct tm *value)
{
    static const int start[] = {0,31,59,90,120,151,181,212,243,273,304,334};
    int64_t year = 1900LL + value->tm_year + value->tm_mon / 12;
    int month = value->tm_mon % 12;
    if (month < 0) {
        month += 12;
        --year;
    }
    /* 1970..2106, with room to normalize near-boundary dates. */
    if (year >= 1969 && year <= 2107) {
        int leap = !(year % 4) && (year % 100 || !(year % 400));
        int64_t days = days_before(year) - days_before(1970) + start[month]
                     + (leap && month > 1) + value->tm_mday - 1;
        int64_t seconds = ((days * 24 + value->tm_hour) * 60 + value->tm_min) * 60
                        + value->tm_sec;
        if (seconds >= 0 && seconds <= UINT32_MAX) {
            time_t t = (time_t)seconds;
            if (gmtime_r(&t, value)) return t;
        }
    }
    errno = ERANGE;
    return (time_t)-1;
}
