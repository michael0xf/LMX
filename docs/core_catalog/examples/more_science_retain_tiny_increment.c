#include <assert.h>
#include <stdio.h>
#include "libbf.h"
#include "more_science_real_allocator.h"

int main(void)
{
    bf_context_t context;
    bf_t one,epsilon,sum,difference;
    bf_context_init(&context,more_science_real_allocator,NULL);
    bf_init(&context,&one);bf_init(&context,&epsilon);bf_init(&context,&sum);bf_init(&context,&difference);
    assert(bf_set_ui(&one,1)==0 && bf_set_ui(&epsilon,1)==0);
    assert(bf_mul_2exp(&epsilon,-100,256,BF_RNDN)==0);
    assert(bf_add(&sum,&one,&epsilon,256,BF_RNDN)==0);
    assert(bf_sub(&difference,&sum,&one,256,BF_RNDN)==0);
    assert(!bf_is_zero(&difference) && bf_cmp_eq(&difference,&epsilon));
    bf_delete(&difference);bf_delete(&sum);bf_delete(&epsilon);bf_delete(&one);
    bf_context_end(&context);
    puts("256-bit real: (1 + 2^-100) - 1 = 2^-100");
    return 0;
}
