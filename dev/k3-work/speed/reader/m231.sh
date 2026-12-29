# how 231 spells the same methods: the Mix C by the shared tool
bash /mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/reader/mix.sh /home/mtk/k3-tool/lmx | tail -3
M=$(ls -td /tmp/k3-speed-mixq.* | head -1); grep -m3 "MapVectorCreate_MapVectorCre[a-z_0-9]*(" $M/out/lmx.c | cut -c1-200
