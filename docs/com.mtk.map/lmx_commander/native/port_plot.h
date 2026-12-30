#ifndef NC_PORT_PLOT_H
#define NC_PORT_PLOT_H

#ifdef NC_GUI
#include "gui/plot_view.h"
#else
static int nc_plt_token(const char *path) { (void)path; return 0; }
static int nc_plt_worker_finish(int status) { return status; }
static int nc_plt_return(int status) { return status; }
#endif
#endif
