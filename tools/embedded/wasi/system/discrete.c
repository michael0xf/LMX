#include "klib/khmm.h"
#include <math.h>

// Log-likelihood for a binary sequence under a one-state HMM.
double likelihood(const char *symbols, int n, double p) {
    if (n < 1 || n > 65536 || !(p > 0 && p < 1)) return NAN;
    for (int i=0; i<n; i++) if ((unsigned char)symbols[i] > 1) return NAN;
    hmm_par_t *model = hmm_new_par(2,1);
    model->a0[0] = model->a[0][0] = 1.0;
    model->e[0][0] = 1.0-p;
    model->e[1][0] = p;
    hmm_data_t *obs = hmm_new_data(n,symbols,model);
    hmm_forward(model,obs);
    double result = hmm_lk(obs);
    hmm_delete_data(obs);
    hmm_delete_par(model);
    return result;
}
