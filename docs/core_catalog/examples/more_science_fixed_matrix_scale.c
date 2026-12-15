#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "fixmatrix.h"

int main(void)
{
    mf16 a={0},b={0},out={0};
    a.rows=2;a.columns=2;b.rows=2;b.columns=1;
    a.data[0][0]=2*fix16_one;a.data[1][1]=3*fix16_one;
    b.data[0][0]=4*fix16_one;b.data[1][0]=5*fix16_one;
    mf16_mul(&out,&a,&b);
    assert(out.rows==2 && out.columns==1 && out.errors==0);
    assert(out.data[0][0]==8*fix16_one && out.data[1][0]==15*fix16_one);
    puts("Q16.16 matrix result = [8, 15]; shape = 2x1");
    return 0;
}
