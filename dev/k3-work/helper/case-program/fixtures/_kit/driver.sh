#!/bin/sh
# driver.sh (fixture kit): calls one function of packages.sh with the arguments given; the exit status is the function's
#   sh driver.sh <packages.sh> <function> [arguments]
. "$1" || exit 2
shift
"$@"
