#!/usr/bin/env python3
# THE THIRD LAYOUT OF ldouble: IEEE binary128 (Linux on AArch64 and RISC-V 64, WebAssembly), 113 bits of mantissa. usage: python3 -I apply_wide.py TREE
# kernel/numbers.lm2 read every ldouble of more than 8 bytes as the x87 format, and a program's 2.5 was written 0.0 into its C and its text. Now the layout is told by the measured digits of
# the mantissa (Memory ldouble_format, «measured and not read»), and the mantissa stands in two words: the 64 bits below and `over`, the bits above them (0 in the x87 format and in a double).
# Where the mantissa has 64 bits or fewer the text of every number is what it was.
import sys, pathlib
p = pathlib.Path(sys.argv[1]) / 'lmx-dev/kernel-3/kernel/numbers.lm2'
b = p.read_bytes(); nl = '\r\n' if b'\r\n' in b else '\n'; s = b.decode('utf-8').replace('\r\n', '\n')
def put(old, new, times=1):
    global s
    assert s.count(old) == times, (s.count(old), old)
    s = s.replace(old, new)
# the parts of a number
put('''        value_mantissa_power_to_int:
            value :ldouble
            mantissa :@ulonglong
            power :@int
            return: int
            # value = sign * mantissa * 2^power: 0 written and positive, 1 written and negative, 2 an infinity, 3 no number
            taken:
''', '''        value_mantissa_over_power_to_int:
            value :ldouble
            mantissa :@ulonglong
            over :@ulonglong
            power :@int
            return: int
            # value = sign * (over * 2^64 + mantissa) * 2^power: 0 written and positive, 1 written and negative, 2 an infinity, 3 no number
            taken:
                over@ := 0ULL
''')
put('''                if: sizeof(ldouble) > 8U
                    # the x87 extended format''', '''                wide :int Memory\\ldouble_format\\digits()
                if: sizeof(ldouble) = 16U && wide = 113
                    # IEEE binary128: 112 bits of fraction whose first bit is not written, 15 bits of exponent and the sign
                    high :ulonglong 0ULL
                    i := 16U
                    while: i != 8U
                        i := i - 1U
                        high := (high << 8U) | (cast: (ulonglong) bytes[i])
                    field_wide :int (cast: (int) ((high >> 48U) & 32767ULL))
                    sign_wide :int (cast: (int) (high >> 63U))
                    high := high & 281474976710655ULL
                    if: field_wide = 32767
                        if: high != 0ULL || low != 0ULL
                            return: 3
                        mantissa@ := 0ULL
                        return: 2 + 2 * sign_wide
                    if: field_wide = 0
                        field_wide := 1
                    else:
                        high := high | 281474976710656ULL
                    mantissa@ := low
                    over@ := high
                    power@ := field_wide - 16495
                    return: sign_wide
                if: sizeof(ldouble) > 8U
                    # the x87 extended format''')
# the limbs of a mantissa of two words
put('''            # limbs plus value (below 1000000000); the new count
            add:
''', '''            # limbs plus value (below 1000000000); the new count
            add:
''')
put('''        value_mantissa_over_power_to_int:
''', '''        limbs_over_mantissa_to_size_t:
            limbs :@uint
            over :ulonglong
            mantissa :ulonglong
            return: size_t
            # the limbs of over * 2^64 + mantissa; the count
            take:
                if: over = 0ULL
                    return: Numbers\\limbs_count_value_to_size_t\\take(limbs 0U mantissa)
                length :size_t Numbers\\limbs_count_value_to_size_t\\take(limbs 0U over)
                shift :uint 64U
                while: shift != 0U
                    shift := shift - 16U
                    length := Numbers\\limbs_count_factor_to_size_t\\multiply(limbs length 65536ULL)
                    length := Numbers\\limbs_count_value_to_size_t\\add(limbs length (mantissa >> shift) & 65535ULL)
                return: length
        ---
        value_mantissa_over_power_to_int:
''')
# the fewest digits
put('at a mantissa of `bits` bits (24, 53 or 64), in the form', 'at a mantissa of `bits` bits (24, 53, 64 or 113), in the form')
put('''                mantissa :ulonglong 0ULL
                power :int 0
                kind :int Numbers\\value_mantissa_power_to_int\\taken(value @mantissa @power)
                if: count < 48U
''', '''                mantissa :ulonglong 0ULL
                over :ulonglong 0ULL
                power :int 0
                kind :int Numbers\\value_mantissa_over_power_to_int\\taken(value @mantissa @over @power)
                if: count < 48U
''')
put('''                if: mantissa = 0ULL
                    buffer[out] := '0'
''', '''                if: mantissa = 0ULL && over = 0ULL
                    buffer[out] := '0'
''')
put('''                    lowest := -1074
                # the mantissa at its width: the step to the neighbour is then one unit of the last place
                first :ulonglong 1ULL << (cast: (uint) (bits - 1))
''', '''                    lowest := -1074
                if: bits > 64
                    lowest := -16494
                # the mantissa at its width: the step to the neighbour is then one unit of the last place
                first :ulonglong 0ULL
                first_over :ulonglong 0ULL
                if: bits > 64
                    first_over := 1ULL << (cast: (uint) (bits - 65))
                else:
                    first := 1ULL << (cast: (uint) (bits - 1))
''')
put('''                while: (power < lowest || (mantissa >> (cast: (uint) (bits - 1))) > 1ULL) && (mantissa & 1ULL) = 0ULL
                    mantissa := mantissa >> 1U
                    power := power + 1
                while: mantissa < first && power > lowest
                    mantissa := mantissa << 1U
                    power := power - 1
''', '''                while: (power < lowest || (bits <= 64 && (over != 0ULL || (mantissa >> (cast: (uint) (bits - 1))) > 1ULL))) && (mantissa & 1ULL) = 0ULL
                    mantissa := (mantissa >> 1U) | (over << 63U)
                    over := over >> 1U
                    power := power + 1
                # a value that has more bits than the width asked for is not told by its digits
                if: bits <= 64 && over != 0ULL
                    return: 0
                while: (over < first_over || (over = first_over && mantissa < first)) && power > lowest
                    over := (over << 1U) | (mantissa >> 63U)
                    mantissa := mantissa << 1U
                    power := power - 1
''')
put('near_below :int (mantissa = first && power > lowest)', 'near_below :int (over = first_over && mantissa = first && power > lowest)')
put('at most 20 figures of the mantissa and', 'at most 37 figures of the mantissa and')
put('Numbers\\limbs_count_value_to_size_t\\take(whole 0U mantissa), below_count', 'Numbers\\limbs_over_mantissa_to_size_t\\take(whole over mantissa), below_count')
put('Numbers\\limbs_count_value_to_size_t\\take(below 0U mantissa)', 'Numbers\\limbs_over_mantissa_to_size_t\\take(below over mantissa)')
put('Numbers\\limbs_count_value_to_size_t\\take(above 0U mantissa)', 'Numbers\\limbs_over_mantissa_to_size_t\\take(above over mantissa)')
# the hexadecimal form
put('''as C's %La writes it for the x87 format: the four highest bits of 64, a point, the rest
            # without trailing zeros, and the power of two of the first digit's last bit; at least 40 bytes of buffer
''', '''as C's %La writes it for the x87 format: the four highest bits of the mantissa, a point, the rest
            # without trailing zeros, and the power of two of the first digit's last bit; at least 48 bytes of buffer
''')
put('''                mantissa :ulonglong 0ULL
                power :int 0
                kind :int Numbers\\value_mantissa_power_to_int\\taken(value @mantissa @power)
                if: kind >= 2
                    return: Numbers\\buffer_count_bits_value_to_int\\shortest(buffer 64U 64 value)
''', '''                mantissa :ulonglong 0ULL
                over :ulonglong 0ULL
                power :int 0
                kind :int Numbers\\value_mantissa_over_power_to_int\\taken(value @mantissa @over @power)
                if: kind >= 2
                    return: Numbers\\buffer_count_bits_value_to_int\\shortest(buffer 64U 64 value)
                # the mantissa at the top of two words: `mantissa` is the upper one from here, `under` the lower; power is that of the upper one's last bit
                under :ulonglong 0ULL
                if: over != 0ULL
                    under := mantissa
                    mantissa := over
                    power := power + 64
''')
put('''                    while: (mantissa >> 63U) = 0ULL && power > -16445
                        mantissa := mantissa << 1U
                        power := power - 1
''', '''                    while: (mantissa >> 63U) = 0ULL && power > -16445
                        mantissa := (mantissa << 1U) | (under >> 63U)
                        under := under << 1U
                        power := power - 1
''')
put('''                rest :ulonglong mantissa << 4U
                if: rest != 0ULL
                    buffer[out] := '.'
                    out := out + 1U
                    while: rest != 0ULL
                        buffer[out] := hex[(cast: (size_t) (rest >> 60U))]
                        out := out + 1U
                        rest := rest << 4U
''', '''                rest :ulonglong (mantissa << 4U) | (under >> 60U)
                under := under << 4U
                if: rest != 0ULL || under != 0ULL
                    buffer[out] := '.'
                    out := out + 1U
                    while: rest != 0ULL || under != 0ULL
                        buffer[out] := hex[(cast: (size_t) (rest >> 60U))]
                        out := out + 1U
                        rest := (rest << 4U) | (under >> 60U)
                        under := under << 4U
''')
p.write_bytes(s.replace('\n', nl).encode('utf-8')); print('applied wide')
