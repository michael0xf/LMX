"""In a throwaway tree: make LexerCheck print the hashes it computes for every file that differs from the reference, instead of stopping at the first."""
import io, sys
p = sys.argv[1] + '/lmx-dev/kernel-3/tests/lexer.lm2'
s = io.open(p, encoding='utf-8', newline='').read()
a = """                    if: file\\source_hash() != source_hash
                        outcome := 24
                    else:
                        if: file\\answers_hash() != answers_hash
                            outcome := 25
                        ---
"""
assert a in s
b = """                    now_source :uint file\\source_hash()
                    now_answers :uint file\\answers_hash()
                    if: now_source != source_hash || now_answers != answers_hash
                        Platform\\text\\line(file_path)
                        Platform\\text_code\\line("source" (cast: (int) now_source))
                        Platform\\text_code\\line("answers" (cast: (int) now_answers))
"""
s = s.replace(a, b)
io.open(p, 'w', encoding='utf-8', newline='').write(s)
