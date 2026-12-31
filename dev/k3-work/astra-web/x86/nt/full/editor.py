"""Adapt only the private Full module copy, before generating C and the graph."""
from pathlib import Path
import sys

path = Path(sys.argv[1]) / 'text.lm2'
source = path.read_text()
original = r'''                if: c.renameat(p\dst f\work p\dst p\target) != 0
                    return: 0 - c.errno'''
replacement = r'''                # NT cannot replace a target while our reader holds it open.
                # Keep the staged file pinned and repeat the identity check.
                if: State\input >= 0
                    c.close(State\input)
                    State\input := -1
                rc := io\verify()
                if: rc = 0
                    if: c.renameat(p\dst f\work p\dst p\target) != 0
                        rc := 0 - c.errno
                if: rc < 0
                    # Restore the old reader only if it is still our document.
                    reader :@CmdFiles.Stream CmdFiles\streams\make()
                    if: reader != 0
                        if: CmdFiles\io\input(p reader) = 0 && io\verify() = 0
                            State\input := reader\input
                            reader\input := -1
                        CmdFiles\io\release(p reader)
                    return: rc'''
if source.count(original) != 1:
    raise SystemExit('Unexpected Commander editor publication path')
path.write_text(source.replace(original, replacement))
