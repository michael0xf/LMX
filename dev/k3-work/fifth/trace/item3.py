# item 3 of the interpreter's order: the computing part of the fold becomes methods of the component expression (static.lm2)
import io,re
def rd(p): return io.open(p,encoding='utf-8',newline='').read()
def wr(p,s): io.open(p,'w',encoding='utf-8',newline='').write(s)
F='dev/k3-work/fifth/kernel-3/kernel/fold.lm2'; S='dev/k3-work/fifth/kernel-3/kernel/static.lm2'
f=rd(F); s=rd(S)

def group(text,name):
    a=text.index('\n    %s:\n'%name)+1
    b=text.index('\n    ---\n',a)+len('\n    ---\n')
    return a,b

# the groups that work on value records alone move
moved=''
for name in ['value_to_int','magnitude_count_to_int','code_left_right_result_to_int']:
    a,b=group(f,name)
    moved+=f[a:b]; f=f[:a]+f[b:]
# carrier leaves the fold's group of spellings
a=f.index('        # the TYPE that holds the value, as its digits give it in C (Static arena_negative_magnitude_to_ref_lmx holding)') if False else None
g,h=group(f,'arena_value_to_ref_lmx')
block=f[g:h]
i=block.index('        carrier:\n'); j=block.index('        # the canonical name of a finished integer',i)
carrier_method=block[i:j]
block=block[:i]+block[j:]
block=block.replace("        # the TYPE that holds the value, as its digits give it in C (Static arena_negative_magnitude_to_ref_lmx holding): the TYPE of the record of an open number; 0 where none does\n","")
f=f[:g]+block+f[h:]
carrier_group="""    arena_value_to_ref_lmx:
        arena :@KernelArena
        value :@StaticValue
        return: @KernelLmx
        # the TYPE that holds the value, as its digits give it in C (arena_negative_magnitude_to_ref_lmx holding): the TYPE of the record of an open number; 0 where none does
"""+carrier_method+"    ---\n"

compute="""    # THE RULES OF AN OPERATION ON VALUES (LMX_semantics :181: «The builder computes an expression with the same grouper and the same operation rules as the
    # interpreter»). A sign's row and the records of its operands in, the record of the result out, or no value with the reason. No list, no slot and no walk: the
    # builder's fold and the interpreter both call this. `right` is 0 for an operation of one operand
    outcomes:
        known :int 0
        undefined :int 1
        unheld :int 2
        open :int 3
    ---
    arena_sign_left_right_result_to_int:
        arena :@KernelArena
        sign :@ExpressionSign
        @StaticValue: left right result
        return: int
        # 0 and the value in result; undefined where C defines none (a division by zero, a shift by a count out of range); unheld where no TYPE holds an open
        # value; open where these rules do not say (a sign that computes nothing, a wchar_t, a floating number beside one of a TYPE, an operation that floating numbers lack)
        applied:
            result\\state := Static\\states\\none
            result\\negative := 0
            result\\magnitude := 0ULL
            result\\type := 0
            result\\floating := 0
            result\\exponent := 0
            if: sign = 0
                return: Static\\outcomes\\open
            code :int Static\\arena_name_to_int\\operator(arena sign\\name)
            wide :@KernelLmx Literal\\arena_spelled\\system(arena "wchar_t")
            if: code = Static\\operators\\none || left\\type = wide || (right != 0 && right\\type = wide)
                return: Static\\outcomes\\open
            if: left\\floating != 0 || (right != 0 && right\\floating != 0)
                return: floating(code)
            if: right = 0
                if: left\\type = 0
                    Static\\arena_code_operand_result_to_int\\exact(arena code left result)
                else:
                    result\\type := Static\\arena_type_to_ref_lmx\\promoted(arena left\\type)
                    if: code = Static\\operators\\negation
                        result\\type := Types\\arena_to_ref_lmx\\integer(arena)
                    Static\\arena_code_operand_result_to_int\\wrapped(arena code left result)
            else:
                if: left\\type = 0 && right\\type = 0
                    Static\\arena_code_left_right_result_to_int\\exact(arena code left right result)
                else:
                    # an open number beside a typed one is of the first TYPE that holds its value
                    if: left\\type = 0
                        left\\type := Static\\arena_value_to_ref_lmx\\carrier(arena left)
                    if: right\\type = 0
                        right\\type := Static\\arena_value_to_ref_lmx\\carrier(arena right)
                    if: left\\type = 0 || right\\type = 0
                        return: Static\\outcomes\\unheld
                    # a comparison and a logical sign are an int; a shift is the promoted left side; the others, the usual arithmetic conversions of the two sides
                    result\\type := Types\\arena_to_ref_lmx\\integer(arena)
                    if: code = Static\\operators\\shift_left || code = Static\\operators\\shift_right
                        result\\type := Static\\arena_type_to_ref_lmx\\promoted(arena left\\type)
                    if: code = Static\\operators\\add || code = Static\\operators\\subtract || code = Static\\operators\\multiply || code = Static\\operators\\divide || code = Static\\operators\\remainder || code = Static\\operators\\bit_and || code = Static\\operators\\bit_xor || code = Static\\operators\\bit_or
                        result\\type := Static\\arena_left_right_to_ref_lmx\\arithmetic(arena left\\type right\\type)
                    Static\\arena_code_left_right_result_to_int\\wrapped(arena code left right result)
            if: result\\state = Static\\states\\undefined
                return: Static\\outcomes\\undefined
            if: result\\state != Static\\states\\known
                return: Static\\outcomes\\open
            # an open value that no TYPE holds (a negative one below the least long long) has no record
            if: result\\type = 0 && Static\\arena_value_to_ref_lmx\\carrier(arena result) = 0
                return: Static\\outcomes\\unheld
            return: Static\\outcomes\\known
        # an operand is a floating number (FLOAT-FOLD-1217): every operand must be open, a floating one or an integer with no TYPE. + - * / and the prefix + -
        # give an open floating number, a comparison and ! && || an open integer, 0 or 1; the rest, and what has no exact value, the rules do not say
        floating:
            code :int
            result\\floating := 0
            if: left\\type != 0 || (right != 0 && right\\type != 0)
                return: Static\\outcomes\\open
            Static\\value_to_int\\decimal(left)
            if: right = 0
                if: code = Static\\operators\\negation
                    result\\magnitude := (cast: (ulonglong) (left\\magnitude = 0ULL))
                    result\\state := Static\\states\\known
                if: code = Static\\operators\\add
                    Memory\\destination_source_count\\copy(result left sizeof(StaticValue))
                if: code = Static\\operators\\subtract && left\\magnitude != 0ULL
                    Memory\\destination_source_count\\copy(result left sizeof(StaticValue))
                    result\\negative := 1 - left\\negative
            else:
                Static\\value_to_int\\decimal(right)
                Static\\code_left_right_result_to_int\\real(code left right result)
            if: result\\state != Static\\states\\known
                return: Static\\outcomes\\open
            return: Static\\outcomes\\known
    ---
"""

# the fold's computed and real become one call of the rules
a=f.index("        computed:\n"); a=f.rindex("        # the value of the operation at slot, whose operands were done",0,a)
b=f.index("        # a conditional of three positions whose condition",a)
newc="""        # the value of the operation at slot, whose operands were done: its operands read as records (Fold list_slot_value_to_int known), the rules of the operation
        # (Static arena_sign_left_right_result_to_int applied), and the finished record of the result put in the cell. 1 where it was, 0 where the operation stays, -1
        # where memory is short. The logical signs: the left side decides where it can, and then the right one is not read, as in C — unless the right side holds a
        # call: the record would take the call out of the program, and the fold does not take a call out
        computed:
            arena :@KernelArena list\\arena
            holder :@KernelLmx (cast: (@KernelLmx) slot@)
            name :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) holder))
            sign :@ExpressionSign Operations\\list_name_to_ref_sign\\row(list name)
            code :int Static\\arena_name_to_int\\operator(arena name)
            cells :@@ (cast: (@@) holder\\storage)
            first :@StaticValue values
            second :@StaticValue values + 1U
            result :@StaticValue values + 2U
            result\\state := Static\\states\\none
            if: Fold\\list_slot_value_to_int\\known(list cells first) != Static\\states\\known
                return: 0
            outcome :int 0
            if: length(holder) = 1U
                outcome := Static\\arena_sign_left_right_result_to_int\\applied(arena sign first 0 result)
            else:
                shortcut :int 0
                if: (code = Static\\operators\\logical_and || code = Static\\operators\\logical_or) && first\\floating = 0 && first\\type != Literal\\arena_spelled\\system(arena "wchar_t")
                    nocall :int Fold\\list_slot_to_int\\callfree(list cells + 1U)
                    said :int (cast: (int) (first\\magnitude != 0ULL))
                    if: nocall != 0 && ((code = Static\\operators\\logical_and && said = 0) || (code = Static\\operators\\logical_or && said != 0))
                        shortcut := 1
                        result\\state := Static\\states\\known
                        result\\negative := 0
                        result\\magnitude := (cast: (ulonglong) said)
                        result\\type := 0
                        result\\floating := 0
                        result\\exponent := 0
                if: shortcut = 0
                    if: Fold\\list_slot_value_to_int\\known(list cells + 1U second) != Static\\states\\known
                        return: 0
                    outcome := Static\\arena_sign_left_right_result_to_int\\applied(arena sign first second result)
            if: outcome != Static\\outcomes\\known
                return: 0
            made :@byte Fold\\arena_value_to_ref_byte\\finished(arena result)
            if: made = 0
                if: result\\floating != 0
                    return: 0
                return: -1
            slot@ := made
            return: 1
"""
f=f[:a]+newc+f[b:]
f=f.replace('Fold\\value_to_int\\','Static\\value_to_int\\').replace('Fold\\arena_value_to_ref_lmx\\carrier','Static\\arena_value_to_ref_lmx\\carrier')
moved=moved.replace('Fold\\magnitude_count_to_int\\','Static\\magnitude_count_to_int\\').replace('Fold\\value_to_int\\','Static\\value_to_int\\')
assert 'Fold\\' not in moved, [m for m in re.findall(r'Fold\\\S+',moved)]
# into static.lm2, before its end
tail=s.rindex('\nend: Static') if '\nend: Static' in s else len(s)
body=s[:tail].rstrip('\n')+'\n'
if not body.endswith('    ---\n'): body+='    ---\n'
s=body+compute+carrier_group+moved.rstrip('\n')+'\n'+s[tail:]
wr(F,f); wr(S,s)
