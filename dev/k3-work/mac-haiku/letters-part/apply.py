#!/usr/bin/env python3
# apply.py (mac-haiku, 28 December 2026): the letter check of 231 on the clean 230 kernel, as exact-text insertions into five files of lmx-dev/kernel-3/kernel.
# Usage: python3 apply.py KERNEL_DIR   (KERNEL_DIR is the folder kernel of lmx-dev/kernel-3 at be5e0b91d; names.lm2, l1_emit_decl.lm2, interpreter.lm2, layout.lm2, unit.lm2).
# Each insertion goes between two runs of lines that occur once in the file; a run that is missing or repeated stops the run. A second run changes nothing.
import hashlib, pathlib, sys

HUNKS = [
    ('names', '                return: 0\n', '        ---\n        arena_bytes_count:\n', '        ---\n        to_ref_char:\n            return: @char\n            # the one text of the refusal for a bare name of executed code: the translator\'s rule, both refusals of the interpreter and the call in unit.lm2 take it from here\n            bare_letter:\n                return: "a bare name of executed code has a letter outside the Greek letters of grammar 1.2: write the name in backquotes"\n        ---\n        bytes_count_to_int:\n            # the check of a bare name of executed code, by its bytes and their count (grammar 1.2; docs/DECISIONS.md#greek-letters-in-code-names):\n            # 1 where it may stand bare, 0 where it is refused; the same answer on both roads. Method bare is the whole check, letters is the list.\n            bytes :@char\n            count :size_t\n            return: int\n            bare:\n                i :size_t 0U\n                if: count = 0U || bytes = 0\n                    return: 1\n                if: (cast: (int) bytes[0]) = 96\n                    return: 1\n                while: i < count\n                    if: ((cast: (int) bytes[i]) & 128) != 0\n                        return: Names\\bytes_count_to_int\\letters(bytes count)\n                    i += 1\n                return: 1\n            letters:\n                i :size_t 0U\n                lead :int 0\n                next :int 0\n                found :int 0\n                while: i < count\n                    lead := (cast: (int) bytes[i]) & 255\n                    if: lead < 128\n                        i += 1\n                    if: lead >= 128\n                        if: i + 1U >= count\n                            return: 0\n                        next := (cast: (int) bytes[i + 1U]) & 255\n                        found := 0\n                        if: lead = 206 && next >= 177 && next <= 190\n                            found := 1\n                        if: lead = 207 && next >= 128 && next <= 137\n                            found := 1\n                        if: lead = 206 && (next = 147 || next = 148 || next = 152 || next = 155 || next = 158 || next = 160 || next = 163 || next = 166 || next = 168 || next = 169)\n                            found := 1\n                        if: found = 0\n                            return: 0\n                        i += 2U\n                return: 1\n'),
    ('l1_emit_decl', '                return: "an identifier is a reserved word of C99"\n', '            ---\n', '            ---\n            bare_letter:\n                return: Names\\to_ref_char\\bare_letter()\n'),
    ('l1_emit_decl', '                        return: refusal\\refuse(0, owner\\of(arena current name))\n', '                # the name of a function (given as name) is written as it is spelt: an exported method keeps its written name\n', '                # a bare name of executed code (a local or an input of a method) takes only the letters of grammar 1.2: a letter outside the list is refused by words\n                if: Names\\bytes_count_to_int\\bare(printed printed_size) = 0\n                    return: refusal\\refuse(rule\\bare_letter(), owner\\of(arena current name))\n'),
    ('interpreter', '                frame :@InterpreterFrame state\\frame\n', '                if: state\\declare_into != 0 && frame = state\\declare_from\n', "                # a bare name of executed code (a local or an input) takes only the letters of grammar 1.2: a letter outside the list is refused by the words of the translator's rule\n                if: name != 0 && Printer\\arena_name\\composite(arena name) = 0 && Names\\bytes_count_to_int\\bare((cast: (@char) name\\storage) length(name)) = 0\n                    return: Interpreter\\state_rule_to_int\\refuse(state Names\\to_ref_char\\bare_letter())\n"),
    ('interpreter', '                    return: Interpreter\\flows\\memory\n', '                if: head\\open_count != 0U\n', "                # the name of the method is asked once for each header: a letter outside the list is refused by the words of the translator's rule; a method without a name is not refused\n                if: head\\name_checked = 0\n                    method_name :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) method))\n                    if: method_name != 0 && Printer\\arena_name\\composite(arena method_name) = 0 && Names\\bytes_count_to_int\\bare((cast: (@char) method_name\\storage) length(method_name)) = 0\n                        return: Interpreter\\state_rule_to_int\\refuse(state Names\\to_ref_char\\bare_letter())\n                    head\\name_checked := 1\n"),
    ('interpreter', '                head\\age := state\\age\n', "                # the names of the outer levels that the code bears are listed: a root has none above it, and its code is the whole graph of the program, the kernel's with it\n", '                head\\name_checked := 0\n'),
    ('layout', '            age :size_t\n', '        InitialPlace:\n', '            # 0 where the name of the method is not asked since the header was built, 1 where it stands (a letter of the rule is refused before)\n            name_checked :int\n'),
    ('unit', '                    node :@KernelLmx (cast: (@KernelLmx) state\\reach[number_now - 1U])\n', '                    # a method under `os:` is walked with the names of its own branch, and the methods of the same path under the other\n', '                    # a method whose name is a bare name of executed code with a letter outside grammar 1.2 is refused here, by the words of the rule\n                    method_name :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) node))\n                    if: method_name != 0 && Printer\\arena_name\\composite(arena method_name) = 0 && Names\\bytes_count_to_int\\bare((cast: (@char) method_name\\storage) length(method_name)) = 0\n                        Unit\\arena_refused_word_node_to_int\\note(state\\arena @(state\\refused) Names\\to_ref_char\\bare_letter() node)\n                        return: 1\n'),
]

def main():
    if len(sys.argv) != 2:
        sys.exit('usage: apply.py KERNEL_DIR')
    root = pathlib.Path(sys.argv[1])
    texts = {}
    for name, before, after, inserted in HUNKS:
        path = root / (name + '.lm2')
        if name not in texts:
            texts[name] = path.read_text(encoding='utf-8')
        text = texts[name]
        if before + inserted + after in text:
            continue  # this insertion is already there
        anchor = before + after
        if text.count(anchor) != 1:
            sys.exit(f'{path}: the anchor occurs {text.count(anchor)} times, expected 1: {before[:70]!r}')
        texts[name] = text.replace(anchor, before + inserted + after, 1)
    for name, text in texts.items():
        path = root / (name + '.lm2')
        path.write_text(text, encoding='utf-8', newline='')
        print(path, hashlib.sha256(text.encode('utf-8')).hexdigest()[:16])
    print('done:', len(HUNKS), 'insertions in', len(texts), 'files')

if __name__ == '__main__':
    main()
