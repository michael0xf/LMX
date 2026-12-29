# apply.py KERNEL: an element of `xs :[2]Model` with no source is a reference without a target (the author, 29 December 2026: «Это пример не двух Model, а массива указателей на совместимые с Model
# структуры»). The kernels up to 232 make hidden incomplete copies of the Model instead (work_plan 64, for 233). Until then the one case that is silently wrong stops the program by words: a Model that
# holds a Structure of data or an Array, whose storage every copy would share with the Model (texts)
import sys,os
K=sys.argv[1]
def ed(f,prs):
    p=os.path.join(K,f); s=open(p,encoding='utf-8',newline='').read()
    for a,c in prs:
        if s.count(a)!=1: sys.exit('%s: %d places of %r'%(f,s.count(a),a[:90]))
        s=s.replace(a,c)
    open(p,'w',encoding='utf-8',newline='').write(s)
ed('arrays.lm2',[('''        instance_owner_to_ref_lmx:
            arena :@KernelArena
''','''        arena_model_to_int:
            arena :@KernelArena
            structure :@KernelLmx
            return: int
            # 1 where a field of the Model holds storage of its own that a copy of the field's header would share with the Model: an Array, or a Structure of data. A method is none
            shares:
                fields :@@ (cast: (@@) structure\\storage)
                index :size_t 0U
                while: index < length(structure)
                    child :@byte (cast: (@byte) fields[index])
                    if: child != 0
                        kind :@KernelLmx Records\\value\\type_of(child)
                        size_t: product := 0U, unknown := 0U
                        if: Arrays\\arena_description_product_unknown\\read(arena kind @product @unknown) = 0 && length((cast: (@KernelLmx) child)) != 0U
                            return: 1
                        if: kind = Types\\arena_to_ref_lmx\\structure(arena) && length((cast: (@KernelLmx) child)) != 0U && Arrays\\arena_model_to_int\\code(arena (cast: (@KernelLmx) child)) = 0
                            return: 1
                    index := index + 1U
                return: 0
            # 1 where the Structure is a piece of code, or the declaration of a field whose value is computed: a word stands in it, or a `return:`. Data holds records and Structures of data alone
            code:
                fields :@@ (cast: (@@) structure\\storage)
                index :size_t 0U
                while: index < length(structure)
                    child :@byte (cast: (@byte) fields[index])
                    if: child != 0
                        kind :@KernelLmx Records\\value\\type_of(child)
                        if: kind = Types\\arena_to_ref_lmx\\name(arena)
                            return: 1
                        name :@KernelLmx Names\\arena_slot\\lookup(arena fields + index)
                        if: name != 0 && length(name) = 6U && Memory\\left_right_count\\compare(name\\storage "return" 6U) = 0
                            return: 1
                        if: kind = Types\\arena_to_ref_lmx\\structure(arena) && Arrays\\arena_model_to_int\\code(arena (cast: (@KernelLmx) child)) != 0
                            return: 1
                    index := index + 1U
                return: 0
        ---
        instance_owner_to_ref_lmx:
            arena :@KernelArena
'''),
('''                if: arena = 0 || structure = 0 || owner = 0
                    return: 0
                fields :@@ (cast: (@@) structure\\storage)
                instance :@KernelLmx''','''                if: arena = 0 || structure = 0 || owner = 0
                    return: 0
                if: Arrays\\arena_model_to_int\\shares(arena structure) != 0
                    Platform\\text\\abort("lmx: an element of `[n]Model` is a reference to a Structure, and this one has no target: the Model holds a Structure or an Array of its own, and no copy is made of it. Write the Structures: `xs[0] := merge(@Model, ())`\\n")
                fields :@@ (cast: (@@) structure\\storage)
                instance :@KernelLmx''')])
print('instance-own lies')
