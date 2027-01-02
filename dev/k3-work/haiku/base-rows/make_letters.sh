#!/bin/sh
# make_letters.sh (haiku, 2 January 2027): each base*_run.lm2 (compiled road) gets its letter twin base*_letter.lm2 (interpreted road): the same text with the first
# line's road named as the letter road, and the BookDriver of dev/k3-work/haiku/conv-rows (me\Probe\run() by post, ask and answer; the result is BookDriver\result).
HERE=$(cd "$(dirname "$0")" && pwd)
for f in "$HERE"/base*_run.lm2; do
    g="${f%_run.lm2}_letter.lm2"
    {
        sed '1s/compiled road/letter road (interpreted)/' "$f"
        cat <<'BD'
BookDriver:
    turns :int 0
    result :int 126
    receive:
        value :int
        put:
            BookDriver\result := value
    ---
    return: int
    start:
        BookDriver\turns += 1
        if: BookDriver\turns = 1
            me :@ Thread.ref_lmx\current()
            post:
                ask:
                    me\Probe\run()
                answer:
                    BookDriver\receive\put
        if: BookDriver\turns < 20 && BookDriver\result = 126
            sys.endturn()
        return: BookDriver\result
BookDriver\start()
BD
    } > "$g"
done
echo "letters: $(ls "$HERE"/base*_letter.lm2 | wc -l); runs: $(ls "$HERE"/base*_run.lm2 | wc -l)"
