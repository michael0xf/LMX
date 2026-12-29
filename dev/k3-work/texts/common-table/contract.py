# contract.py ROOT: the author's words «the common `address -> name` table» back in docs/spec and provenance: common is one for all kinds of names. c93a1137f (26 December) had put «the arena's» in their place;
# that the table lies in the arena of its graph is true too, and stands in kernel-implementation 5.1 (opus and fable_pc, 29 December 2026). The sentence on `bool` of the same commit stays.
# Then: python3 tools/build_semantics.py, tools/docs_spec_manifest.py . fix, the checks
import sys,os,json
R=sys.argv[1]
def ed(f,L):
    p=os.path.join(R,f); s=open(p,encoding='utf-8',newline='').read()
    for a,b,n in L:
        if s.count(a)!=n: sys.exit('%s: %d places of %r'%(f,s.count(a),a))
        s=s.replace(a,b)
    open(p,'w',encoding='utf-8',newline='').write(s)
EN=[("through the value-address-to-name table of the arena that holds the value.","through the common value-address-to-name table.",1),
    ("The name `x` is in the arena's `address → name` table.","The name `x` is in the common `address → name` table.",1),
    ("element names come from the same table. The paths are","element names come from the same common table. The paths are",1),
    ("The arena's name table binds a value address","The common name table binds a value address",1)]
RU=[("из таблицы «адрес значения → имя» той арены, где лежит значение.","из общей таблицы «адрес значения → имя».",1),
    ("Имя `x` находится в таблице `address → name` арены.","Имя `x` находится в общей таблице `address → name`.",1),
    ("имена элементов получаются из той же таблицы. Пути","имена элементов получаются из той же общей таблицы. Пути",1),
    ("Таблица имён арены связывает адрес","Общая таблица имён связывает адрес",1)]
ed('provenance/semantics-book.md',EN+RU)
G=[("The arena's `address → name` table holds `value`","The common `address → name` table holds `value`",1),("have names in the arena's `address → name` table","have names in the common `address → name` table",1)]
H=[("находится в таблице `address → name` арены, а","находится в общей таблице `address → name`, а",1),("доступны через таблицу `address → name` арены.","доступны через общую таблицу `address → name`.",1)]
ed('docs/spec/LMX_grammar.en.md',G); ed('docs/spec/LMX_grammar.ru.md',H); ed('provenance/grammar.json',G+H)
json.load(open(os.path.join(R,'provenance/grammar.json'),encoding='utf-8'))
ed('docs/spec/LMX_semantics_guide.en.md',[("The arena's name table associates `7`","The common name table associates `7`",1),("come from the arena's `address → name` table","come from the common `address → name` table",1)])
ed('docs/spec/LMX_semantics_guide.ru.md',[("В таблице имён арены первому","В общей таблице имён первому",1),("через таблицу `address → name` арены.","через общую таблицу `address → name`.",1),("имеют имена в таблице address → name арены;","имеют имена в общей таблице address → name;",1)])
ed('docs/spec/TYPE_DECLARATION_FORMS.md',[("names in the arena's `address → name` table","names in the common `address → name` table",1),("The arena's `address → name` table associates","The common `address → name` table associates",1)])
ed('docs/spec/L1_spec_en.md',[("through the arena's name table","through the common name table",1)])
ed('docs/spec/reference/field-name-keys.md',[("Таблица `address → name` арены связывает","Общая таблица `address → name` связывает",1)])
ed('docs/spec/kernel-implementation.en.md',[("The arena's value-address-to-name table holds all names","The common value-address-to-name table holds all names",1),
   ("The arena's `{address, name}` table associates value addresses with canonical name strings. It is common to every kind of name and lies in the arena of its graph. Common means one for all names, those of numeric atoms included:","The common `{address, name}` table associates value addresses with canonical name strings. Common means one for every kind of name, those of numeric atoms included:",1),
   ("It does not mean one for all arenas: each graph has its table beside it.","The table lies in the arena of its graph: common does not mean one for all arenas.",1)])
ed('docs/spec/kernel-implementation.ru.md',[("в таблице «адрес значения → имя» арены.","в общей таблице «адрес значения → имя».",1),
   ("Таблица `{address, name}` арены связывает адреса значений с каноническими строками имён. Она общая для всех видов имён и лежит в арене своего графа. Общая значит одна на все имена, и на имена числовых атомов тоже:","Общая таблица `{address, name}` связывает адреса значений с каноническими строками имён. Общая значит одна на все виды имён, и на имена числовых атомов тоже:",1),
   ("Это не значит одна на все арены: у каждого графа своя таблица рядом с ним.","Таблица лежит в арене своего графа: общая не значит одна на все арены.",1)])
print('the common table of names')
