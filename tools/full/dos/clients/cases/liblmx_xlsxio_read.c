#include "common.h"
extern int XML_Char_icmp_ins(const char *, const char *);

int main(void)
{
    printf("%d %d", XML_Char_icmp_ins("Cell", "cell"), XML_Char_icmp_ins("Cell", "other") != 0);
    return 0;
}
