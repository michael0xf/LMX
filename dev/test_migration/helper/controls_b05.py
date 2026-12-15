import io, os
BS = chr(92)
D = r'C:\Nyasha_Planet\LMX\dev\test_migration\helper\batches\05\selfbuild\tests\graph'
controls = {
 'bind_place_const.lm3': (
   '# CONTROL: the caller x is not const - the transparent write passes (per the acceptance: fixed construction gives exit 0 + value).',
   '@: Observed (int: seen 0)',
   '@: CalleeArea (',
   '    return: int',
   '    callee(',
   '        x := 6',
   '        return: x',
   '    )',
   ')',
   '@: CallerArea (',
   '    return: int',
   '    caller(',
   '        int: x 5',
   '        int: r CalleeArea' + BS + 'callee()',
   '        return: x * 100 + r',
   '    )',
   ')',
   '',
   '@: MainArea (',
   '    main(',
   '        Observed' + BS + 'seen := CallerArea' + BS + 'caller()',
   '    )',
   ')',
   'MainArea' + BS + 'main()'),
}
t = (BS + 'n').join(controls['bind_place_const.lm3']) + BS + 'n'
io.open(os.path.join(D, 'bind_place_const.lm3.control'), 'wb').write(t.encode('utf-8'))
print('bind_place_const control written')
