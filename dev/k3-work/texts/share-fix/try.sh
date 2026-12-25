# try.sh SCRIPT: seven cases of tools/k3_share.sh on repositories of their own in a new folder of the system's temporary one; the script given is put in as tools/k3_share.sh
S=$(cd "$(dirname "$1")" && pwd)/$(basename "$1"); B=$(mktemp -d) || exit 2; cd "$B" || exit 2
g() { git -c user.name=t -c user.email=t@t -c init.defaultBranch=main "$@"; }
export GIT_AUTHOR_EMAIL=t@t GIT_COMMITTER_EMAIL=t@t GIT_COMMITTER_NAME=t
g init -q --bare hub.git; g clone -q hub.git a 2>/dev/null; cd a; mkdir -p tools dev/k3-work/x dev/k3-work/y; cp "$S" tools/k3_share.sh
for f in one two three four; do echo "$f" > dev/k3-work/x/$f; done; echo y > dev/k3-work/y/y; g add -A; g commit -qm start; g push -q origin HEAD:main; cd ..; g clone -q hub.git b 2>/dev/null
other() { (cd b; g pull -q --ff-only; "$@"; g add -A; g commit -qm other; g push -q origin HEAD:main); }
main() { git -C hub.git show "main:dev/k3-work/$1" 2>/dev/null || echo GONE; }
say() { [ "$2" = "$3" ] && echo "ok    $1" || echo "WRONG $1: got '$2', wanted '$3'"; }
other sh -c 'echo author > dev/k3-work/x/one'; cd a; echo mine > dev/k3-work/x/two; sh tools/k3_share.sh x m > ../o 2>&1; cd ..
say "their change of an untouched file stays" "$(main x/one)" author; say "mine goes" "$(main x/two)" mine; say "and theirs comes to the disk" "$(cat a/dev/k3-work/x/one)" author
other sh -c 'rm dev/k3-work/x/three; echo new > dev/k3-work/x/five'; cd a; echo mine2 > dev/k3-work/x/two; sh tools/k3_share.sh x m > ../o 2>&1; cd ..
say "a file they removed stays removed" "$(main x/three)" GONE; say "a file they added stays" "$(main x/five)" new
other sh -c 'echo theirs > dev/k3-work/x/four'; cd a; echo ours > dev/k3-work/x/four; sh tools/k3_share.sh x m > ../o 2>&1; r=$?; cd ..
say "changed on both sides: stop, nothing pushed" "$r $(main x/four)" "8 theirs"
cd a; rm -f dev/k3-work/x/four; git checkout -q HEAD -- dev/k3-work/x/four; rm dev/k3-work/x/two; sh tools/k3_share.sh x m > ../o 2>&1; cd ..; say "my own removal goes" "$(main x/two) $(main x/four)" "GONE theirs"
echo "in $B"
