#include <assert.h>
#include <math.h>
#include <stdio.h>
#include "genann.h"

int main(void) {
    genann *original = genann_init(1,0,0,1);
    assert(original);
    original->activation_output = genann_act_linear;
    original->weight[0] = -1.0;
    original->weight[1] = 2.0;
    genann *copy = genann_copy(original);
    assert(copy && copy->weight != original->weight);
    copy->weight[1] = 3.0;
    double input[1] = {3.0};
    double first = genann_run(original, input)[0];
    double second = genann_run(copy, input)[0];
    assert(first == 7.0 && second == 10.0);
    assert(original->weight[1] == 2.0);
    genann_free(copy);
    genann_free(original);
    puts("original = 7; independent copy = 10");
    return 0;
}
