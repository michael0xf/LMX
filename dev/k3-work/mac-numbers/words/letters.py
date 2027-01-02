"""The letters of rows233 and rows234 as 234 runs them, and what they must say (opus, 2 January: a row is green only when the kernel has
said the right thing).

A program with the old launch is carried over by Astra's migrate.pl (lmx-dev/review/astra/mail/base233). A letter refused when it is sent
ends 126 and prints why: its run.out stands beside the program as <row>.out, which the acceptance compares byte for byte. A letter whose
method fails at run time stops its Thread, ends 0 and says only that much on run.err: the note asks it (`whole: says=…;`, read by own_judge).
The words were taken from the run of words/build.sh (mac-haiku/words234) and read against the book in rows-basis.
"""

import pathlib
import subprocess

here = pathlib.Path(__file__).resolve().parent
migrate = here.parents[3] / "lmx-dev/review/astra/mail/base233/migrate.pl"


def finish(rows, tests):
    """The rows with their notes, the programs of tests/ carried over and the outputs beside them."""
    stops = set((here / "stops.txt").read_text().split())
    done = []
    for line in rows:
        name, file, entry, expected, note = line.split("\t")[:5]
        program = tests / file
        if program.is_file() and "BookDriver\\start()" in program.read_text():
            moved = subprocess.run(["perl", str(migrate)], input=program.read_text(), capture_output=True, text=True, check=True)
            program.write_text(moved.stdout)
        said = here / "out" / (name + ".out")
        if said.is_file():
            (tests / (name + ".out")).write_bytes(said.read_bytes())
        if name in stops:
            note = "whole: says=called by a letter, failed; " + note
        done.append("\t".join([name, file, entry, expected, note]))
    return done
