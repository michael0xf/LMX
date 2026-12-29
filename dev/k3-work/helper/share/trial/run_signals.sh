#!/bin/sh
# helper, 26 December 2026: the signal tests of the share (CATALOGUE.md section 8). The script tools/k3_share_paths.sh and the paths
# share of the program (share.lm2 as a product, K3S_KIND=paths) are started by a launcher (launch.py, written below) that gives each
# process the defaults of a foreground job; five seconds after its start a TERM or an INT goes to the pid of that process only.
# The bare origin of each case has a pre-receive hook that sleeps 25 seconds and accepts, so the signal arrives while the push child
# runs. Two controls without a signal come first. Each case is a fresh bare origin under $W/NAME with the clone a of agent testa;
# the tools are read from origin/main with git show. Nothing is written in the shared checkout and its remote is not used.
# Usage (in WSL, through room_wsl.sh):  sh run_signals.sh [PROGRAM]
set -u
PROG=${1:-/tmp/share-trial-helper/cases/sig6/product/lmx}
MAIN=${K3_MAIN:-/mnt/c/Nyasha_Planet/LMX}
W=${K3_TRIAL_DIR:-/tmp/share-trial-helper/trial6}
[ -x "$PROG" ] || { echo "no program at $PROG"; exit 2; }
rm -rf "$W" && mkdir -p "$W/scripts" || exit 2
git -C "$MAIN" show origin/main:tools/k3_share_paths.sh > "$W/scripts/k3_share_paths.sh" || exit 2
git -C "$MAIN" show origin/main:tools/k3_take.sh > "$W/scripts/k3_take.sh" || exit 2
echo "program: $PROG (sha256 $(sha256sum "$PROG" | cut -c1-16))"
echo "script: tools/k3_share_paths.sh of origin/main (sha256 $(sha256sum "$W/scripts/k3_share_paths.sh" | cut -c1-16))"
echo "shell: $(readlink -f /bin/sh) | git $(git --version | cut -d' ' -f3) | python3 $(python3 --version | cut -d' ' -f2)"

# the launcher: starts argv in cwd with stdout and stderr in files; sig none waits for the end, else waits 5 s, sends SIG to its pid
cat > "$W/launch.py" <<'PYEOF'
import os, signal, subprocess, sys, time
cwd, out, err, sig = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
argv = sys.argv[5:]
def dispositions():
    # a background job of a shell has SIGINT ignored, and a trap cannot take an ignored signal; a foreground job has these defaults
    for s in (signal.SIGHUP, signal.SIGINT, signal.SIGQUIT, signal.SIGTERM):
        signal.signal(s, signal.SIG_DFL)
with open(out, 'wb') as fo, open(err, 'wb') as fe:
    p = subprocess.Popen(argv, cwd=cwd, stdin=subprocess.DEVNULL, stdout=fo, stderr=fe, preexec_fn=dispositions)
    alive = 'n/a'
    t = 0.0
    if sig != 'none':
        time.sleep(5)
        alive = 'yes' if p.poll() is None else 'no'
        t0 = time.monotonic()
        p.send_signal(getattr(signal, 'SIG' + sig))
    rc = p.wait()
    if sig != 'none':
        t = time.monotonic() - t0
print('pid=%d alive_at_signal=%s exit=%d lived_after_signal=%.2f' % (p.pid, alive, rc, t))
PYEOF

# a fresh base under $W/NAME: a bare origin, the clone a with the tools and own.txt, the message file, then the hook (after the base push)
base() {
    bd=$W/$1
    mkdir -p "$bd" && git init -q --bare -b main "$bd/remote.git" || exit 2
    git clone -q "$bd/remote.git" "$bd/a" 2>/dev/null || exit 2
    cd "$bd/a" || exit 2
    git symbolic-ref HEAD refs/heads/main
    git config user.name tester-a && git config user.email a@test.invalid && git config core.quotePath false
    mkdir -p dev/k3-work/testa tools
    cp "$W/scripts/k3_share_paths.sh" "$W/scripts/k3_take.sh" tools/
    printf '* text=auto eol=lf\n' > .gitattributes
    printf 'keep one\n' > keep.txt; printf 'change one\n' > change.txt
    printf 'own\n' > dev/k3-work/testa/own.txt
    git add -A && git commit -q -m base && git push -q origin main 2>/dev/null || exit 2
    printf 'signal test %s\n' "$1" > "$bd/msg.txt"
    printf '#!/bin/sh\nsleep 25\nexit 0\n' > "$bd/remote.git/hooks/pre-receive" && chmod +x "$bd/remote.git/hooks/pre-receive" || exit 2
    printf 'own change %s\n' "$1" >> dev/k3-work/testa/own.txt
    cd "$W" || exit 2
}

# one case: NAME, KIND (script | program), SIG (none | TERM | INT); one line for the table
run() {
    id=$1; kind=$2; sig=$3
    base "$id"; bd=$W/$id; a=$bd/a; r=$bd/remote.git; m=$bd/msg.txt
    b0=$(git --git-dir="$r" rev-parse main); h0=$(git -C "$a" rev-parse --short HEAD)
    if [ "$kind" = script ]; then
        K3S_KIND=paths K3S_MESSAGE="$m" K3S_PATHS=dev/k3-work/testa/own.txt K3_WHO=testa \
            python3 "$W/launch.py" "$a" "$bd/out.txt" "$bd/err.txt" "$sig" sh tools/k3_share_paths.sh "$m" dev/k3-work/testa/own.txt > "$bd/launch.txt" 2>&1
    else
        K3S_KIND=paths K3S_MESSAGE="$m" K3S_PATHS=dev/k3-work/testa/own.txt K3_WHO=testa \
            python3 "$W/launch.py" "$a" "$bd/out.txt" "$bd/err.txt" "$sig" "$PROG" > "$bd/launch.txt" 2>&1
    fi
    b1=$(git --git-dir="$r" rev-parse main)
    mc=no; [ "$b0" = "$b1" ] || mc=yes
    lock=no; [ -d "$a/.git/k3-share.lock" ] && lock=yes
    tmp=$(ls -A "$a/.git" | grep '^k3-share\.' | grep -v '^k3-share\.lock$' | tr '\n' ' ')
    [ -n "$tmp" ] || tmp=none
    h1=$(git -C "$a" rev-parse --short HEAD)
    printf '%-12s %-5s | %s | lock left: %s | temp left: %s | main has commit: %s (%s) | checkout HEAD %s -> %s\n' \
        "$id" "$sig" "$(head -n 1 "$bd/launch.txt")" "$lock" "$tmp" "$mc" "$(git --git-dir="$r" log -1 --format=%s main)" "$h0" "$h1"
    echo "    stdout: $(head -n 1 "$bd/out.txt" | cut -c1-120) | stderr: $(head -n 1 "$bd/err.txt" | cut -c1-120)"
}

run ctl-script script none
run ctl-program program none
run term-script script TERM
run term-program program TERM
run int-script script INT
run int-program program INT
echo "done: $W"
