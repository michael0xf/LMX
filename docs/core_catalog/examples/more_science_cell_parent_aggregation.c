#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "h3api.h"

int main(void)
{
    H3Index cell,parent;
    char text[17];
    assert(stringToH3("8928308280fffff",&cell)==E_SUCCESS);
    assert(isValidCell(cell) && getResolution(cell)==9);
    assert(cellToParent(cell,7,&parent)==E_SUCCESS);
    assert(isValidCell(parent) && getResolution(parent)==7);
    assert(h3ToString(parent,text,sizeof text)==E_SUCCESS);
    assert(strcmp(text,"872830828ffffff")==0);
    puts("H3 resolution 9 -> 7: 8928308280fffff -> 872830828ffffff");
    return 0;
}
