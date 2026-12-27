#!/bin/sh
# check3.sh (helper, 27 December 2026): the check sonnet asked for, three cases of the census table: t_array_assign, t_doc_examples, t_double_control
# (expected right, right, refused). Run through the room: env ROOM_WHO=helper bash tools/lmx_dev/room_wsl.sh bash <this file>
exec sh /mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/census/census.sh /home/mtk/k3-tool/lmx /mnt/c/Nyasha_Planet/LMX /tmp/k3-coder-census-check t_array_assign t_doc_examples t_double_control
