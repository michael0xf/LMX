W=/tmp/k3-speed-wltcc; R0=/home/mtk/.local/opt/lmx-tcc-jammy/root; mkdir -p $W; printf "#!/bin/sh\nexec $R0/usr/bin/tcc -B$R0/usr/lib/x86_64-linux-gnu/tcc \"\$@\"\n" > $W/tcc; chmod +x $W/tcc
export PATH=$W:$PATH ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
bash /mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/waiting/judge.sh
rm -rf $W
