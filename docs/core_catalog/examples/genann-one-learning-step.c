#include <assert.h>
#include <math.h>
#include <stdio.h>
#include "genann.h"

int main(void) {
    genann *network = genann_init(1,0,0,1);
    assert(network);
    network->activation_output = genann_act_linear;
    network->weight[0] = 0.0;
    network->weight[1] = 0.0;
    double input[1] = {2.0}, desired[1] = {4.0};
    double before = genann_run(network, input)[0];
    genann_train(network, input, desired, 0.1);
    double after = genann_run(network, input)[0];
    assert(before == 0.0 && fabs(after - 2.0) < 1e-12);
    assert(fabs(desired[0] - after) < fabs(desired[0] - before));
    genann_free(network);
    puts("prediction: 0 -> 2; absolute error: 4 -> 2");
    return 0;
}
