# apply_keys.py KERNELFOLDER (over 230, or 231 before eight): every C call written in a product has its row, whichever module holds it (opus, 28 December): a method
# that compiled code never calls, as the target of a `post`, runs by the interpreter, which calls C through these rows alone. The wide walk of the keys, that ran only
# for a product carrying SLJIT, runs for every product. BUT A METHOD NOBODY CALLS COMPILED MUST NOT BREAK THE BUILD: a key that only the wide walk met (marked `%`)
# keeps its row only where its C is sure to compile, every name declared by a header the unit includes and every actual and value a pointer or a number as that header
# has it; elsewhere it has no row and the interpreter refuses the call by words, as before
import io, sys

def mend(name, pairs):
    path = sys.argv[1] + "/" + name
    raw = io.open(path, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    text = raw.replace("\r\n", "\n")
    for old, new in pairs:
        assert text.count(old) == 1, (name, text.count(old), old)
        text = text.replace(old, new)
    io.open(path, "w", encoding="utf-8", newline="").write(text.replace("\n", nl))

mend("unit.lm2", [
    ('''                if: (state\\code_root = 0 || state\\code_root\\parent = 0) && Unit\\arena_root_to_int\\machine(arena root) != 0
                    state\\keys_wide := 1
                    at_module :size_t 0U
''', '''                # every product gives each C call written in it a row, whichever module holds it: a method that compiled code never calls, as the target of a `post`,
                # runs by the interpreter, which calls C through these rows alone (3: only where the row's C is sure to compile; kernel/native_thunks.lm2)
                if: state\\code_root = 0 || state\\code_root\\parent = 0
                    state\\keys_wide := 3
                if: (state\\code_root = 0 || state\\code_root\\parent = 0) && Unit\\arena_root_to_int\\machine(arena root) != 0
                    state\\keys_wide := 1
                    at_module :size_t 0U
'''),
    ('''                done :size_t state\\reach_count
                state\\keys_wide := 2
''', '''                done :size_t state\\reach_count
                narrow :int (cast: (int) (state\\keys_wide = 3))
                state\\keys_wide := 2
                before :size_t 0U
                if: state\\c_keys != 0
                    before := state\\c_keys\\used
'''),
    ('''                state\\target := 0
                state\\method := 0
                state\\group := 0
                state\\callee := 0
                state\\refused := refused
''', '''                # what this walk alone met is marked: its rows are judged by the headers (a product that carries SLJIT keeps them all, as before)
                if: narrow != 0 && state\\c_keys != 0
                    begins :size_t before
                    while: begins < state\\c_keys\\used
                        if: state\\c_keys\\bytes[begins] = '!'
                            state\\c_keys\\bytes[begins] := '%'
                        while: begins < state\\c_keys\\used && state\\c_keys\\bytes[begins] != '\\n'
                            begins := begins + 1U
                        begins := begins + 1U
                state\\target := 0
                state\\method := 0
                state\\group := 0
                state\\callee := 0
                state\\refused := refused
'''),
])

stdio = "|printf n p+|fprintf n pp+|sprintf n pp+|snprintf n pnp+|puts n p|fputs n pp|putchar n n|getchar n -|fflush n p|fopen p pp|fclose n p|fread n pnnp|fwrite n pnnp|fgets p pnp|fputc n np|fgetc n p|remove n p|rename n pp|fseek n pnn|ftell n p|rewind v p|perror v p|stdin p|stdout p|stderr p|EOF n|"
stdlib = "|malloc p n|calloc p nn|realloc p pn|free v p|exit v n|abort v -|abs n n|labs n n|llabs n n|atoi n p|atol n p|atoll n p|atof n p|strtol n ppn|strtoul n ppn|strtoll n ppn|strtoull n ppn|strtod n pp|getenv p p|rand n -|srand v n|system n p|NULL p|"
string = "|memcpy p ppn|memmove p ppn|memset p pnn|memcmp n ppn|memchr p pnn|strlen n p|strcpy p pp|strncpy p ppn|strcat p pp|strncat p ppn|strcmp n pp|strncmp n ppn|strchr p pn|strrchr p pn|strstr p pp|strspn n pp|strcspn n pp|strpbrk p pp|strtok p pp|strerror p n|NULL p|"
math = "|sqrt n n|sqrtf n n|cbrt n n|cbrtf n n|pow n nn|powf n nn|exp n n|expf n n|log n n|logf n n|log10 n n|log2 n n|sin n n|sinf n n|cos n n|cosf n n|tan n n|tanf n n|asin n n|acos n n|atan n n|atan2 n nn|fabs n n|fabsf n n|floor n n|floorf n n|ceil n n|ceilf n n|round n n|roundf n n|trunc n n|fmod n nn|hypot n nn|"
ctype = "|isalpha n n|isdigit n n|isalnum n n|isspace n n|isupper n n|islower n n|ispunct n n|isxdigit n n|isprint n n|iscntrl n n|toupper n n|tolower n n|"
words = " int uint size_t ssize_t long ulong llong ullong double float char uchar schar short ushort bool int8_t uint8_t int16_t uint16_t int32_t uint32_t int64_t uint64_t intptr_t uintptr_t ptrdiff_t "

headers = [("<stdio.h>", stdio), ("<stdlib.h>", stdlib), ("<string.h>", string), ("<math.h>", math), ("<ctype.h>", ctype)]
pick = "".join('''                    if: at = %d
                        header := "%s"
                        names := "%s"
''' % (n, h, t) for n, (h, t) in enumerate(headers))

groups = '''        # THE ROWS OF THE CALLS OF C THAT NO COMPILED METHOD MAKES (unit.lm2 marks their keys `%%`). Which names the standard headers declare, with the value each gives
        # and the actuals it takes (p a pointer, n a number, v nothing, + any more, - none; a name alone with one letter is a constant): facts of C99
        text_ref_char_to_int:
            declarations :@LowerText
            header :@char
            return: int
            included:
                length :size_t Memory\\text\\measure(header)
                at :size_t 0U
                while: at + length <= declarations\\used
                    if: Memory\\left_right_count\\compare(declarations\\bytes + at header length) = 0
                        return: 1
                    at := at + 1U
                return: 0
        ---
        # what stands behind the name in the table of a header the unit includes, 0 where no such header declares it
        text_ref_char_size_to_ref_char:
            declarations :@LowerText
            name :@char
            length :size_t
            return: @char
            declared:
                at :int 0
                while: at < %(count)d
                    header :@char ""
                    names :@char ""
%(pick)s                    if: NativeThunks\\text_ref_char_to_int\\included(declarations header) != 0
                        whole :size_t Memory\\text\\measure(names)
                        i :size_t 0U
                        while: i + length + 2U < whole
                            if: names[i] = '|' && names[i + 1U + length] = ' ' && Memory\\left_right_count\\compare(names + i + 1U name length) = 0
                                return: names + i + 2U + length
                            i := i + 1U
                    at := at + 1
                return: 0
        ---
        # what one word of a key passes: p a pointer, n a number, z the written 0 (either), 0 where it cannot be told
        text_ref_char_size_to_char:
            declarations :@LowerText
            word :@char
            length :size_t
            return: char
            kind:
                from :size_t 0U
                if: length > 2U && word[0] = '0' && word[1] = ':'
                    from := 2U
                at :size_t from
                while: at < length
                    if: word[at] = '@'
                        return: 'p'
                    at := at + 1U
                if: length - from = 1U && word[from] = '0'
                    return: 'z'
                if: word[from] >= '0' && word[from] <= '9'
                    return: 'n'
                if: length - from > 2U && word[from] = 'c' && word[from + 1U] = '.'
                    held :@char NativeThunks\\text_ref_char_size_to_ref_char\\declared(declarations word + from + 2U length - from - 2U)
                    if: held != 0 && held[1] = '|'
                        return: held[0]
                    return: 0
                known :@char "%(words)s"
                whole :size_t Memory\\text\\measure(known)
                i :size_t 0U
                while: i + length - from + 2U <= whole
                    if: known[i] = ' ' && known[i + 1U + length - from] = ' ' && Memory\\left_right_count\\compare(known + i + 1U word + from length - from) = 0
                        return: 'n'
                    i := i + 1U
                return: 0
        ---
        # 1 where the key on the line, `%%`, the mask, the name, the value taken and the actuals, is one whose C compiles
        text_ref_char_size_to_int:
            declarations :@LowerText
            line :@char
            size :size_t
            return: int
            compiles:
                if: size < 4U
                    return: 0
                end :size_t size - 1U
                past :size_t 2U
                while: past < end && line[past] != ' '
                    past := past + 1U
                at :size_t past + 1U
                next :size_t at
                while: next < end && line[next] != ' '
                    next := next + 1U
                if: at >= end
                    return: 0
                if: (next - at = 5U && Memory\\left_right_count\\compare(line + at "value" 5U) = 0) || (next - at = 6U && Memory\\left_right_count\\compare(line + at "sizeof" 6U) = 0)
                    if: next - at != 5U || past < 5U || line[2] != 'c' || line[3] != '.'
                        return: 0
                    constant :@char NativeThunks\\text_ref_char_size_to_ref_char\\declared(declarations line + 4U past - 4U)
                    return: (cast: (int) (constant != 0 && constant[1] = '|'))
                told :@char NativeThunks\\text_ref_char_size_to_ref_char\\declared(declarations line + 2U past - 2U)
                if: told = 0 || told[1] != ' '
                    return: 0
                # the value taken: `void` and `*` take nothing of it to check, a cast is read for its TYPE
                opened :size_t at
                shut :size_t next
                if: line[opened] = '(' && shut > opened + 2U && line[shut - 1U] = ')'
                    opened := opened + 1U
                    shut := shut - 1U
                nothing :int (cast: (int) ((shut - opened = 4U && Memory\\left_right_count\\compare(line + opened "void" 4U) = 0) || (shut - opened = 1U && line[opened] = '*')))
                if: nothing = 0 && NativeThunks\\text_ref_char_size_to_char\\kind(declarations line + opened shut - opened) != told[0]
                    return: 0
                taken :size_t 2U
                at := next + 1U
                while: at < end
                    next := at
                    while: next < end && line[next] != ' '
                        next := next + 1U
                    if: line[at] = '=' || line[at] = '!' || line[at] = '<' || line[at] = '>'
                        at := end
                        continue
                    given :char NativeThunks\\text_ref_char_size_to_char\\kind(declarations line + at next - at)
                    if: given = 0 || told[taken] = '|' || told[taken] = '-'
                        return: 0
                    if: told[taken] != '+'
                        if: given != told[taken] && given != 'z'
                            return: 0
                        taken := taken + 1U
                    at := next + 1U
                return: (cast: (int) (told[taken] = '|' || told[taken] = '+' || told[taken] = '-'))
        ---
''' % {"count": len(headers), "pick": pick, "words": words}

mend("native_thunks.lm2", [
    ('''                if: line[0] = '!'
                    if: LowerOut\\text_bytes_count_to_int\\add(keys line + 1U size - 1U) != 0
                        return: 1
                    continue
''', '''                if: line[0] = '!'
                    if: LowerOut\\text_bytes_count_to_int\\add(keys line + 1U size - 1U) != 0
                        return: 1
                    continue
                # a call that no compiled method makes: its row only where the unit's headers make sure of its C
                if: line[0] = '%'
                    if: NativeThunks\\text_ref_char_size_to_int\\compiles(declarations_text line size) != 0
                        if: LowerOut\\text_bytes_count_to_int\\add(keys line + 1U size - 1U) != 0
                            return: 1
                    continue
'''),
    ('''        text_text_to_int:
            lines :@LowerText
''', groups + '''        text_text_to_int:
            lines :@LowerText
'''),
])
print("ok every product has a row for each C call its headers make sure of")
