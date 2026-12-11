#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "mpdecimal.h"

int main(void)
{
    mpd_context_t context;
    uint32_t status=0;
    mpd_defaultcontext(&context);
    context.prec=28;context.round=MPD_ROUND_HALF_EVEN;context.traps=0;
    mpd_t *amount=mpd_qnew(),*quantum=mpd_qnew(),*rounded=mpd_qnew();
    assert(amount && quantum && rounded);
    mpd_qset_string(amount,"1.005",&context,&status);
    mpd_qset_string(quantum,"0.01",&context,&status);
    assert(status==0);
    mpd_qquantize(rounded,amount,quantum,&context,&status);
    assert(status==(MPD_Rounded|MPD_Inexact));
    char *text=mpd_to_sci(rounded,1);assert(text!=NULL);
    assert(strcmp(text,"1.00")==0);
    mpd_free(text);mpd_del(rounded);mpd_del(quantum);mpd_del(amount);
    puts("HALF_EVEN: 1.005 -> 1.00; Rounded + Inexact");
    return 0;
}
