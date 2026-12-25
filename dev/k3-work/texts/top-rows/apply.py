# apply.py KERNELFOLDER: the row of a method that stands in a Structure of the top level itself is bound to it. native_rows.lm2, by words
import sys,os
p=os.path.join(sys.argv[1],'native_rows.lm2'); t=open(p,encoding='utf-8').read()
o='''                            each := each + 1U
                        if: failed = 0 && met = 1U
'''; assert t.count(o)==1
t=t.replace(o,'''                            each := each + 1U
                        # the group of a method that stands in the module itself is the module, and its path says the name twice, `Done\\\\Done\\\\go`: the C name is made so
                        twice :size_t cut - lead
                        if: failed = 0 && met = 0U && cut + 1U + twice < count && path[cut + 1U + twice] = '\\\\' && Memory\\left_right_count\\compare(start path + cut + 1U twice) = 0
                            each := first_module
                            while: failed = 0 && each < past_module
                                if: names[each] = first
                                    direct :size_t cut + twice + 2U
                                    if: NativeRows\\arena_base_bytes_count_from_to_found_met\\reached(arena modules[each] path + direct count - direct 0U length(modules[each]) @method @met) != 0
                                        failed := 1
                                    ---
                                each := each + 1U
                            ---
                        if: failed = 0 && met = 1U
''')
open(p,'w',encoding='utf-8').write(t); print('native_rows.lm2 1')
