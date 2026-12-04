#!/bin/bash
# Start wsl_compile_posix_seed.sh in WSL: bash run_wsl_compile.sh PROBE_NAME OUT_NAME   (OUT under /opt/apps/LMX/build2/wsl/)
export MSYS_NO_PATHCONV=1
wsl -d Ubuntu -- env SUF=${SUF:-01} bash /mnt/c/Nyasha_Planet/LMX/dev/linux_bootstrap/sonnet/wsl_compile_posix_seed.sh \
  /mnt/c/Nyasha_Planet/LMX/build2/linux-probe/$1/stage /opt/apps/LMX/build2/wsl/$2
