# The catalogue reads a package file as the tool does (mac, 26 December 2026; opus, package_rows): `NAME/NAME.lm2` is the Structure NAME when it is alone in its
# folder OR takes its neighbours by `include:` (Tool path_to_int_leads; the author, 25 December: the file is the root by its own name), so the rows of
# wwm/wwm.lm2 stand under `wwm` as a program writes them (`wwm.start\run`). The test asks that. apply.py KERNELFOLDER
import os, sys
folder = sys.argv[1]
def edit(rel, old, new):
    p = os.path.join(folder, rel)
    s = open(p, encoding='utf-8', newline='').read()
    assert s.count(old) == 1, (rel, s.count(old), old[:120])
    open(p, 'w', encoding='utf-8', newline='').write(s.replace(old, new))

edit('catalogue.lm2', '''            packaged:
                named@ := 0U
''', '''            own_name:
                named@ := 0U
                end :size_t Memory\\text\\measure(path)
                slash :size_t end
                while: slash > 0U && path[slash - 1U] != '/' && path[slash - 1U] != '\\\\'
                    slash := slash - 1U
                if: slash < 2U || end - slash < 5U || Memory\\left_right_count\\compare(path + end - 4U ".lm2" 4U) != 0
                    return: 0U
                size :size_t end - slash - 4U
                from :size_t slash - 1U
                while: from > 0U && path[from - 1U] != '/' && path[from - 1U] != '\\\\'
                    from := from - 1U
                if: slash - 1U - from != size || Memory\\left_right_count\\compare(path + from path + slash size) != 0
                    return: 0U
                named@ := size
                return: from
            packaged:
                named@ := 0U
''')
edit('catalogue.lm2', '''                    at :size_t Catalogue\\path_out_to_int\\packaged(path @named)
''', '''                    at :size_t Catalogue\\path_out_to_int\\packaged(path @named)
                    # a package file that takes its neighbours by `include:` is the Structure of its name too, as the tool reads it
                    if: named = 0U
                        at := Catalogue\\path_out_to_int\\own_name(path @named)
                        if: named != 0U && Tool\\path_to_int_leads\\leads(path) = 0
                            named := 0U
''')
p = os.path.join(os.path.dirname(os.path.abspath(folder)), 'tests', 'package_rows.lm2')
s = open(p, encoding='utf-8', newline='').read()
old = '''        # a file of a folder with several is read as it stands
'''
new = '''        # a file of a folder with several that takes them by `include:` is the Structure of its name too, as the tool reads it
'''
assert s.count(old) == 1
s = s.replace(old, new)
old = '''        if: PackageRows\\found\\row(sink\\bytes 0U "wwm") = 0U || PackageRows\\found\\row(sink\\bytes 0U "MapDocumentMessage") = 0U
            return: 10
'''
new = '''        wwm :size_t PackageRows\\found\\row(sink\\bytes 0U "wwm")
        if: wwm = 0U || PackageRows\\found\\row(sink\\bytes wwm "MapDocumentMessage") = 0U || PackageRows\\found\\row(sink\\bytes wwm "start") = 0U
            return: 10
        if: PackageRows\\found\\row(sink\\bytes 0U "MapDocumentMessage") != 0U
            return: 11
'''
assert s.count(old) == 1, s.count(old)
open(p, 'w', encoding='utf-8', newline='').write(s.replace(old, new))
print('the catalogue frames NAME/NAME.lm2 that leads; package_rows asks it')
