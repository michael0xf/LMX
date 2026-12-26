# Every other file of a package folder is told under its own name too, as the tool roots an included file by its stem (mac, 26 December 2026; opus: what the
# program sees and what the catalogue tells are the same; the author, 25 December: the file name is the Structure's name). A package folder is one that holds
# `<folder>.lm2`. apply_files.py KERNELFOLDER, after apply.py
import os, sys
folder = sys.argv[1]
def edit(rel, old, new):
    p = os.path.join(folder, rel)
    s = open(p, encoding='utf-8', newline='').read()
    assert s.count(old) == 1, (rel, s.count(old), old[:120])
    open(p, 'w', encoding='utf-8', newline='').write(s.replace(old, new))

edit('catalogue.lm2', '''            packaged:
                named@ := 0U
''', '''            # where path is `.../NAME/STEM.lm2`, STEM another name, and the folder holds `NAME.lm2`: the place where STEM stands, its length in named@; else 0
            member:
                named@ := 0U
                end :size_t Memory\\text\\measure(path)
                slash :size_t end
                while: slash > 0U && path[slash - 1U] != '/' && path[slash - 1U] != '\\\\'
                    slash := slash - 1U
                if: slash < 2U || end - slash < 5U || Memory\\left_right_count\\compare(path + end - 4U ".lm2" 4U) != 0
                    return: 0U
                from :size_t slash - 1U
                while: from > 0U && path[from - 1U] != '/' && path[from - 1U] != '\\\\'
                    from := from - 1U
                main :@LowerText LowerOut\\to_ref_text\\new()
                if: main = 0 || LowerOut\\text_bytes_count_to_int\\add(main path slash) != 0 || LowerOut\\text_bytes_count_to_int\\add(main path + from slash - 1U - from) != 0 || LowerOut\\text_word_to_int\\add(main ".lm2") != 0
                    return: 0U
                length_read :size_t 0U
                there :@char Platform\\path_out_count\\read(main\\bytes @length_read)
                LowerOut\\text_to_int\\release(main)
                if: there = 0
                    return: 0U
                Memory\\address\\free(there)
                named@ := end - slash - 4U
                return: slash
            packaged:
                named@ := 0U
''')
edit('catalogue.lm2', '''                        if: named != 0U && Tool\\path_to_int_leads\\leads(path) = 0
                            named := 0U
''', '''                        if: named != 0U && Tool\\path_to_int_leads\\leads(path) = 0
                            named := 0U
                        if: named = 0U
                            at := Catalogue\\path_out_to_int\\member(path @named)
''')
p = os.path.join(os.path.dirname(os.path.abspath(folder)), 'tests', 'package_rows.lm2')
s = open(p, encoding='utf-8', newline='').read()
old = '''        LowerOut\\text_to_int\\release(sink)
        return: 0
'''
new = '''        sink\\used := 0U
        # another file of the folder is the Structure of its own name
        if: Catalogue\\number_path_text\\told(4U "lmx-dev/libraries/wwm/branch.lm2" sink 0) != 0 || LowerOut\\text_char_to_int\\put(sink '\\0') != 0
            return: 12
        branch :size_t PackageRows\\found\\row(sink\\bytes 0U "branch")
        if: branch = 0U || PackageRows\\found\\row(sink\\bytes branch "MixBranch") = 0U
            return: 13
        LowerOut\\text_to_int\\release(sink)
        return: 0
'''
assert s.count(old) == 1, s.count(old)
open(p, 'w', encoding='utf-8', newline='').write(s.replace(old, new))
print('a file of a package folder is told under its own name')
