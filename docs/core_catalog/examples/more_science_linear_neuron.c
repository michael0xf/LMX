#include <assert.h>
#include <stdio.h>
#include "neural_network.h"

int main(void)
{
    const int sizes[2]={1,1};
    const double input[1]={3};
    NeuralNetwork *net=create_network(2,sizes,LINEAR,MSE);
    assert(net!=NULL);
    net->layers[1].neurons[0].weights[0]=2;
    net->layers[1].neurons[0].bias=1;
    forward_propagation(net,input);
    assert(net->layers[1].neurons[0].output==7);
    free_network(net);
    puts("linear neuron: 2 * 3 + 1 = 7");
    return 0;
}
