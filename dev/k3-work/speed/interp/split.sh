I=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/interp; M=/tmp/k3-speed-start; ulimit -s 524288; C=/tmp/k3-speed-others/static_rules/s
python3 -I $I/split.py 45 $M/b/lmx $C/recipe.lm2 $C $C/program.lm2 $M/o
