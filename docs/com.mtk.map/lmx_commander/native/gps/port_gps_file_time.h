#ifndef NC_GPS_FILE_TIME_H
#define NC_GPS_FILE_TIME_H
#include <math.h>
#include <stdlib.h>
#include <stdio.h>
#include <string.h>

/* These conversions do not read or change the host's local timezone.
 * Accept ISO dates or a clock on one shared nominal day, with optional
 * fractional seconds. A purely numeric field counts Unix seconds. */
static int nc_gps_digits(const char **p,int n) {
    int v=0;
    for (int i=0;i<n;i++) {
        int digit=**p-'0';
        if (digit<0 || digit>9) return -1;
        ++*p;
        v=v*10+digit;
    }
    return v;
}
static int nc_gps_offset(const char *z) {
    if (!z || !*z) return 2000;
    if (!strcmp(z,"Z") || !strcmp(z,"z") || !strcmp(z,"UTC")) return 0;
    if (*z!='+' && *z!='-') return 2001;
    int sign=*z++=='+'?1:-1;
    int h=nc_gps_digits(&z,2);
    if (*z==':') z++;
    int m=nc_gps_digits(&z,2);
    if (*z || h<0 || h>14 || m<0 || m>59 || (h==14 && m)) return 2001;
    return sign*(h*60+m);
}
static int nc_gps_year_start(int y) {
    --y;
    return 365*y+y/4-y/100+y/400-719162;
}
static int nc_gps_month(int y,int m) {
    const int days[12]={31,28,31,30,31,30,31,31,30,31,30,31};
    return days[m-1]+(m==2 && y%4==0 && (y%100!=0 || y%400==0));
}
static double nc_gps_utc(const char *p,int zone) {
    if (!p || !*p) return NAN;
    int days=0;
    if (!strchr(p,':') && !strchr(p,'T')) {
        char *last;
        double seconds=strtod(p,&last);
        return *last || last==p || !isfinite(seconds) || seconds < -62135596800.0 ||
            seconds >= 253402300800.0 ? NAN : seconds;
    }
    if (strlen(p)>=11 && p[4]=='-') {
        int year=nc_gps_digits(&p,4);
        if (year<1 || *p++!='-') return NAN;
        int month=nc_gps_digits(&p,2);
        if (month<1 || month>12 || *p++!='-') return NAN;
        int day=nc_gps_digits(&p,2);
        if (day<1 || day>nc_gps_month(year,month) ||
            (*p!='T' && *p!='t' && *p!=' ')) return NAN;
        p++;
        days=nc_gps_year_start(year)+day-1;
        for (int m=1;m<month;m++) days+=nc_gps_month(year,m);
    }
    int h=nc_gps_digits(&p,2);
    if (h<0 || h>23 || *p++!=':') return NAN;
    int m=nc_gps_digits(&p,2);
    if (m<0 || m>59 || *p++!=':') return NAN;
    int s=nc_gps_digits(&p,2);
    if (s<0 || s>59) return NAN;
    double fraction=0;
    if (*p=='.' || *p==',') {
        p++;
        if (*p<'0' || *p>'9') return NAN;
        double factor=.1;
        while (*p>='0' && *p<='9') {
            fraction+=(*p++-'0')*factor;
            factor*=.1;
        }
    }
    if (*p) zone=nc_gps_offset(p);
    if (zone < -840 || zone > 840) return NAN;
    return days*86400.0+(h*60+m-zone)*60+s+fraction;
}
static int nc_gps_local(const char *p) {
    return p && *p && !isfinite(nc_gps_utc(p,2000)) && isfinite(nc_gps_utc(p,0));
}
static int nc_gps_iso(char out[64],double sec) {
    if (!isfinite(sec) || sec < -62135596800.0 || sec >= 253402300800.0) return 0;
    int day=(int)floor(sec/86400.0);
    double t=sec-day*86400.0;
    int hms=(int)t, us=(int)floor((t-hms)*1000000+.5);
    if (us>=1000000) { us=0; hms++; }
    if (hms>=86400) { hms=0; day++; }
    int year=1,high=10001;
    while (high-year>1) {
        int mid=(year+high)/2;
        if (nc_gps_year_start(mid)<=day) year=mid;
        else high=mid;
    }
    if (year>9999) return 0;
    day-=nc_gps_year_start(year);
    int month=1;
    while (day>=nc_gps_month(year,month)) day-=nc_gps_month(year,month++);
    int n=snprintf(out,64,"%04d-%02d-%02dT%02d:%02d:%02d",year,month,day+1,hms/3600,hms/60%60,hms%60);
    if (us) {
        n+=snprintf(out+n,64-n,".%06d",us);
        while (out[n-1]=='0') n--;
    }
    out[n++]='Z';
    out[n]=0;
    return 1;
}
#endif
