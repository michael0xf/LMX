# Sourced by lw_build.sh, lw_selftests.sh and start_pf_s5.sh: what depends on the host, one rule per platform (sonnet, 4 Dec 2026, the author's
# order to build on Linux; dev/linux_bootstrap/sonnet/WSL-BUILD.md). It sets
#   R         the root of the checkout the scripts sit in (C:/... form on Windows, as the recipes always had it; /... on Linux)
#   LW_HOST   win | linux
#   PYBIN     the python of the host (python on Windows, python3 on Linux)
#   LW_GUARD  the memory watchdog around one tool step: guarded_build.ps1 on Windows, guarded_build.sh on Linux (the same -Tool -Dir -Log
#             -Out -FloorMB -ToolArgs)
# Nothing else of the scripts depends on the host: the tool, the frontend and the runtime object come from build2/ or from seed/ of the
# host's target (tools/build_from_seed.sh).
_lw_here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
R=$(cd "$_lw_here/../../../.." && { pwd -W 2>/dev/null || pwd; })
case "$(uname -s 2>/dev/null)" in
  MINGW*|MSYS*|CYGWIN*)
    LW_HOST=win
    PYBIN=python
    LW_GUARD="powershell -NoProfile -ExecutionPolicy Bypass -File $R/dev/acceptance/guarded_build.ps1" ;;
  *)
    LW_HOST=linux
    PYBIN=$(command -v python3 || command -v python)
    LW_GUARD="bash $R/dev/acceptance/guarded_build.sh" ;;
esac
unset _lw_here
