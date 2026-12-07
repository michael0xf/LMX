"""Reviewed operand roles for the pinned mpdecimal implementation.

Only enumerated operations and complete source parameter vectors are accepted.
A function-name prefix or a decimal pointer by itself is never a role proof.
"""
from __future__ import annotations
from collections import Counter, defaultdict
from pathlib import Path
import argparse, gzip, hashlib, json, re

from argument_documentation import _declarations, _pinned_files, _same_signature, _source_text, _verified_source
from argument_help import enrich_argument_meanings, load_argument_help

PREFIX='third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/'
REVIEWED={
 'mpdecimal.c':'04f7291a2f132e6faa562f67ed7d59625584ec10e23bcad79c5f7412ac1eab39',
 'mpsignal.c':'24e44a725fa2084ef303cbe739fa01efb57c7d9f6a6d6be30d50f7673fe51878',
 'context.c':'035890c0af53a7f6918d1408fb70f91920db480ddf12f9b578bde7fe3e822dc1',
 'mpdecimal.h.in':'1e315cb8c3823639ddc275febe5ba8270b0f2abb4113b6d21501e6362bda1ad5',
 'io.c':'ed1dc2a80fbf33b67bc4b08618e7285a3559a883f8fa40a32e23fd4f70ca04d7',
 'mpalloc.c':'9d3b9ee5481022bdfef4e6a9e5c460d493c750032d0e42a2f3337eef01320d55',
}

# Operation result; role of first and second operands. Integer-suffix entry
# points use the same arithmetic after explicitly constructing a decimal b.
BINARY={
 'add':('a + b','a + b','First addend.','Первое слагаемое.','Second addend.','Второе слагаемое.'),
 'sub':('a - b','a - b','Minuend: value from which b is subtracted.','Уменьшаемое: число, из которого вычитается b.','Subtrahend: value subtracted from a.','Вычитаемое: число, которое вычитается из a.'),
 'mul':('a * b','a * b','First factor.','Первый множитель.','Second factor.','Второй множитель.'),
 'div':('a / b','a / b','Dividend (numerator).','Делимое (числитель).','Divisor (denominator).','Делитель (знаменатель).'),
 'divint':('the integer quotient of a / b','целой части частного a / b','Dividend.','Делимое.','Divisor.','Делитель.'),
 'rem':('the remainder of a divided by b','остатка от деления a на b','Dividend whose remainder is computed.','Делимое, остаток которого вычисляется.','Divisor used to compute the remainder.','Делитель, по которому вычисляется остаток.'),
 'rem_near':('the remainder using the nearest integer quotient, with ties to an even quotient','остатка для ближайшего целого частного; при равенстве выбирается чётное частное','Dividend.','Делимое.','Divisor.','Делитель.'),
 'quantize':('a rounded to the exponent specified by b','a, округлённого к показателю степени, заданному b','Decimal value to round to the requested quantum.','Десятичное число, которое округляется к заданному кванту.','Decimal value whose exponent specifies the result quantum; its coefficient does not supply the result value.','Десятичное число, показатель которого задаёт квант результата; коэффициент b не задаёт числовое значение результата.'),
 'scaleb':('a multiplied by 10 to the power b','a, умноженного на 10 в степени b','Decimal value whose exponent is adjusted.','Десятичное число, показатель которого изменяется.','Integer exponent increment, represented with decimal exponent zero; the implementation checks the context-dependent allowed range.','Целое приращение показателя, представленное с нулевым десятичным показателем; реализация проверяет допустимый диапазон, зависящий от контекста.'),
 'rotate':('the coefficient of a rotated by b decimal digits within the context precision','коэффициента a, циклически сдвинутого на b десятичных цифр в пределах точности контекста','Decimal value whose coefficient digits are rotated.','Десятичное число, цифры коэффициента которого циклически сдвигаются.','Signed digit count, represented as an integer with exponent zero; positive rotates left and negative rotates right.','Знаковое число цифр, представленное как целое с нулевым показателем; положительное означает сдвиг влево, отрицательное — вправо.'),
 'shift':('the coefficient of a shifted by b decimal digits','коэффициента a, сдвинутого на b десятичных цифр','Decimal value whose coefficient is shifted.','Десятичное число, коэффициент которого сдвигается.','Signed decimal-digit shift count, represented as an integer with exponent zero; positive shifts left and negative shifts right.','Знаковое число десятичных цифр сдвига, представленное как целое с нулевым показателем; положительное задаёт сдвиг влево, отрицательное — вправо.'),
 'max':('the greater of a and b','большего из a и b','First candidate decimal value.','Первое сравниваемое десятичное число.','Second candidate decimal value.','Второе сравниваемое десятичное число.'),
 'min':('the lesser of a and b','меньшего из a и b','First candidate decimal value.','Первое сравниваемое десятичное число.','Second candidate decimal value.','Второе сравниваемое десятичное число.'),
 'max_mag':('the selected value with greater magnitude','выбранного значения с большей абсолютной величиной','First candidate compared by magnitude.','Первое число, сравниваемое по абсолютной величине.','Second candidate compared by magnitude.','Второе число, сравниваемое по абсолютной величине.'),
 'min_mag':('the selected value with lesser magnitude','выбранного значения с меньшей абсолютной величиной','First candidate compared by magnitude.','Первое число, сравниваемое по абсолютной величине.','Second candidate compared by magnitude.','Второе число, сравниваемое по абсолютной величине.'),
 'next_toward':('the next representable decimal from a in the direction of b','следующего представимого десятичного числа от a в направлении b','Starting decimal value.','Исходное десятичное число.','Target value that determines the direction of the representable-number step.','Целевое число, задающее направление шага среди представимых чисел.'),
}
UNARY={
 'abs':('the absolute value of a','модуля a'), 'plus':('a under the context rounding rules','a с округлением по контексту'),
 'minus':('the negation of a','числа с противоположным знаком к a'),
 'sqrt':('the square root of a','квадратного корня из a'), 'invroot':('the reciprocal square root of a','величины 1/sqrt(a)'),
 'exp':('the natural exponential of a','натуральной экспоненты a'), 'ln':('the natural logarithm of a','натурального логарифма a'),
 'log10':('the base-10 logarithm of a','десятичного логарифма a'),
 'logb':('the adjusted decimal exponent of a as a decimal value','скорректированного десятичного показателя a в виде десятичного числа'),
 'reduce':('a with unnecessary trailing coefficient zeros removed','a с удалёнными незначащими завершающими нулями коэффициента'),
 'floor':('the greatest integral value not greater than a','наибольшего целого значения, не превышающего a'),
 'ceil':('the least integral value not less than a','наименьшего целого значения, не меньшего a'),
 'trunc':('the integral part of a truncated toward zero','целой части a, усечённой к нулю'),
 'round_to_int':('a rounded to an integral value with the context rounding mode','a, округлённого до целого по режиму контекста'),
 'round_to_intx':('a rounded to an integral value, reporting inexact/rounded conditions','a, округлённого до целого с сообщением о неточности и округлении'),
 'next_minus':('the largest representable decimal smaller than a','наибольшего представимого десятичного числа, меньшего a'),
 'next_plus':('the smallest representable decimal larger than a','наименьшего представимого десятичного числа, большего a'),
 'invert':('the digitwise logical complement of a','поцифрового логического дополнения a'),
}


def meaning(en,ru,direction='in'):
    return {'description':en,'description_ru':ru,**({'direction':direction} if direction else {})}


def arithmetic_roles(symbol, arguments):
    """Pure reviewed role rules; the collector separately proves the source vector."""
    if not symbol.startswith('mpd_'):
        return None
    stem=symbol[4:]
    if stem.startswith('q'):
        stem=stem[1:]
    integer=re.fullmatch(r'(add|sub|mul|div)_(i32|i64|ssize|u32|u64|uint)',stem)
    op=integer[1] if integer else stem
    by={a['c_name']:re.sub(r'\s+','',a['c_type']) for a in arguments}
    roles={}; result_text=None
    if op in BINARY:
        if not {'a','b'} <= by.keys():return None
        result_text=BINARY[op][:2]
        roles['a']=meaning(*BINARY[op][2:4]);roles['b']=meaning(*BINARY[op][4:6])
        if integer:
            en,ru=roles['b']['description'],roles['b']['description_ru']
            roles['b']=meaning(en+' This entry point receives b as a native integer and converts it to decimal for the arithmetic.',
                               ru+' Этот вариант принимает b как нативное целое и преобразует его в десятичное число для вычисления.')
    elif op in UNARY:
        if 'a' not in by:return None
        result_text=UNARY[op]
        if op=='invert':
            roles['a']=meaning('Logical decimal operand: a nonnegative integer with exponent zero and coefficient digits restricted to 0 or 1.',
                               'Логический десятичный операнд: неотрицательное целое с нулевым показателем и цифрами коэффициента только 0 или 1.')
        else:
            roles['a']=meaning('Decimal input used to compute '+result_text[0]+'.','Десятичный аргумент для вычисления '+result_text[1]+'.')
    elif op in {'pow','powmod'}:
        if not {'base','exp'} <= by.keys():return None
        result_text=('base raised to exp'+(' modulo mod' if op=='powmod' else ''),'base в степени exp'+(' по модулю mod' if op=='powmod' else ''))
        roles['base']=meaning('Decimal base of the power.','Десятичное основание степени.')
        roles['exp']=meaning('Decimal exponent of the power.','Десятичный показатель степени.')
        if op=='powmod':roles['mod']=meaning('Modulus used to reduce the power result; the modular-power operands must be integral values.',
                                          'Модуль, по которому сокращается результат степени; операнды модульной степени должны иметь целые значения.')
    elif op=='fma':
        if not {'a','b','c'} <= by.keys():return None
        result_text=('a * b + c with one final rounding','a * b + c с одним окончательным округлением')
        roles.update(a=meaning('First multiplicative operand.','Первый множитель.'),b=meaning('Second multiplicative operand.','Второй множитель.'),c=meaning('Value added to the exact product before the final rounding.','Число, прибавляемое к точному произведению до окончательного округления.'))
    elif op=='divmod':
        if not {'q','r','a','b'} <= by.keys():return None
        roles.update(a=meaning('Dividend used for both quotient and remainder.','Делимое для вычисления частного и остатка.'),b=meaning('Divisor used for both quotient and remainder.','Делитель для вычисления частного и остатка.'),
                     q=meaning('Initialized decimal destination for the integer quotient.','Подготовленный десятичный объект для целой части частного.','out'),r=meaning('Initialized decimal destination for the remainder.','Подготовленный десятичный объект для остатка.','out'))
    elif op in {'and','or','xor'}:
        if not {'a','b'} <= by.keys():return None
        result_text=('the digitwise logical '+op.upper()+' of a and b','поцифрового логического '+op.upper()+' над a и b')
        for n,label,ru in [('a','First','Первый'),('b','Second','Второй')]:
            roles[n]=meaning(label+' logical decimal operand: nonnegative, exponent zero, and coefficient digits 0 or 1.',ru+' логический десятичный операнд: неотрицательный, с нулевым показателем и цифрами коэффициента 0 или 1.')
    elif op in {'rescale','rescale_fmt'}:
        if not {'a','exp'} <= by.keys():return None
        result_text=('a rescaled to decimal exponent exp','a, приведённого к десятичному показателю exp')
        roles['a']=meaning('Decimal value whose quantum is changed.','Десятичное число, квант которого изменяется.')
        roles['exp']=meaning('Requested decimal exponent of the result, determining the position of its least significant coefficient digit.','Требуемый десятичный показатель результата, задающий позицию младшей цифры коэффициента.')
    elif op in {'copy','copy_abs','copy_negate','copy_sign'}:
        if 'a' not in by:return None
        actions={'copy':('a','a'),'copy_abs':('the absolute value of a','модуля a'),'copy_negate':('a with its sign reversed','a с изменённым знаком'),'copy_sign':('the value of a with the sign of b','значения a со знаком b')}
        result_text=actions[op]
        roles['a']=meaning('Source decimal value to copy.','Исходное десятичное число для копирования.')
        if op=='copy_sign':roles['b']=meaning('Decimal value supplying only the sign of the copied result.','Десятичное число, от которого берётся только знак результата копирования.')
    elif re.fullmatch(r's?set_(i32|i64|ssize|u32|u64|uint)',op):
        source_name=next((n for n in ('a','b') if n in by),None)
        if source_name is None:return None
        result_text=('the supplied native integer as a decimal value','переданного нативного целого в виде десятичного числа')
        roles[source_name]=meaning('Native integer value to store in the decimal destination.','Нативное целое, которое записывается в десятичный объект.')
    elif op in {'set_string','set_string_exact'}:
        if 's' not in by:return None
        result_text=('the decimal value parsed from s','десятичного значения, разобранного из s')
        roles['s']=meaning('Zero-terminated decimal text to parse, including its sign, coefficient and optional exponent or supported special-value spelling.','Завершённый нулём текст десятичного числа: знак, коэффициент, необязательный показатель либо поддерживаемая запись специального значения.')
    elif re.fullmatch(r'get_(i32|i64|ssize|u32|u64|uint)',op) or op=='abs_uint':
        source_name=next((n for n in ('dec','a') if n in by),None)
        if source_name is None:return None
        if op=='abs_uint':
            roles[source_name]=meaning('Decimal value whose absolute magnitude is converted to the returned unsigned native integer; the sign is ignored. Nonintegral, special or out-of-range values report an invalid-operation condition.', 'Десятичное число, модуль которого преобразуется в возвращаемое нативное беззнаковое целое; знак игнорируется. Нецелые, специальные и выходящие за диапазон значения сообщают состояние недопустимой операции.')
        else:
            roles[source_name]=meaning('Decimal value to convert to the native integer returned by this entry point. Conversion conditions are reported through status or ctx.','Десятичное число для преобразования в нативное целое, возвращаемое этим вариантом. Состояния преобразования сообщаются через status либо ctx.')
    elif op=='finalize':
        if 'result' not in by:return None
        roles['result']=meaning('Existing decimal result to round and adjust to the context precision, exponent limits and clamping rules.','Уже вычисленный десятичный результат, который требуется округлить и привести к точности, границам показателя и правилам clamp контекста.','in,out')
    else:return None
    if result_text:
        destinations=[n for n in ('result','dec','q','r') if by.get(n)=='mpd_t*' and n not in roles]
        if len(destinations)!=1:return None
        roles[destinations[0]]=meaning('Initialized decimal destination receiving '+result_text[0]+'. The stored numeric value is replaced by the result.',
                                      'Подготовленный десятичный объект для записи '+result_text[1]+'. Хранимое числовое значение заменяется результатом.','out')
        if op.startswith('sset_'):
            roles[destinations[0]]=meaning('Static decimal destination with existing coefficient storage for at least two mpd_uint_t words, receiving '+result_text[0]+'. This setter uses the supplied storage directly.',
                'Статический десятичный объект с уже подготовленным буфером коэффициента минимум на два слова mpd_uint_t для записи '+result_text[1]+'. Этот вариант непосредственно использует переданный буфер.','out')
    if 'ctx' in by:
        readonly=by['ctx']=='constmpd_context_t*'
        roles['ctx']=meaning('Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode.'+(' New conditions are reported separately through status.' if readonly else ' This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps.'),
                             'Арифметический контекст с десятичной точностью, границами показателя, режимами округления и clamp.'+(' Новые состояния сообщаются отдельно через status.' if readonly else ' Этот вариант также накапливает состояния в ctx.status и вызывает включённые обработчики trap.'),
                             'in' if readonly else 'in,out')
    if 'status' in by:
        roles['status']=meaning('Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call.',
                                'Накопитель битовых флагов состояний арифметики/преобразования этого вызова. Новые биты добавляются к существующему значению побитовым OR; начальное значение 0 выделяет состояния только этого вызова.','in,out')
    if set(roles)!=set(by):return None
    # Types are checked independently of names. Reject newly added overloads
    # whose semantic role cannot be represented by this reviewed operation set.
    allowed_scalars={'int32_t','int64_t','mpd_ssize_t','uint32_t','uint64_t','mpd_uint_t'}
    for name,typ in by.items():
        if name=='ctx' and typ not in {'mpd_context_t*','constmpd_context_t*'}:return None
        if name=='status' and typ!='uint32_t*':return None
        if name not in {'ctx','status'} and typ not in {'mpd_t*','constmpd_t*','constchar*',*allowed_scalars}:return None
    return roles


def collect_decimal_roles(project_root, records, source_revision):
    root=Path(project_root).resolve();pinned=_pinned_files(root,source_revision)
    rows=records.values() if isinstance(records,dict) else records
    selected={r['id']:r for r in rows if r['component']=='base:mpdecimal' and any(not a.get('description') for a in r['arguments'])}
    targets=defaultdict(list)
    for row in selected.values():
        roles=arithmetic_roles(row['symbol'],row['arguments'])
        if roles:targets[row['symbol']].append((row,roles))
    sources={}
    for name,digest in REVIEWED.items():
        path=root/PREFIX/name
        if hashlib.sha256(path.read_bytes()).hexdigest()!=digest:raise ValueError('Reviewed decimal source changed: '+str(path))
        sources[name]=_verified_source(root,path,pinned,source_revision,'reviewed_decimal_operand_semantics')
    result={}
    for name in ('mpdecimal.c','mpsignal.c','context.c','io.c','mpalloc.c'):
        source=_source_text(root/PREFIX/name)
        for declaration in _declarations(source,targets):
            if declaration['body'] is None:continue
            for row,roles in targets[declaration['symbol']]:
                shapes=_same_signature(declaration['parts'],row['arguments'])
                if shapes is None or [shape[0] for shape in shapes] != [arg['c_name'] for arg in row['arguments']]:continue
                evidence={**sources[name],'line':declaration['line']}
                for arg in row['arguments']:
                    if arg.get('description'):continue
                    item={**roles[arg['c_name']],'meaning_kind':'reviewed_operation_role','source':evidence,
                          'related_sources':[sources['mpdecimal.h.in']]}
                    result.setdefault(row['id'],{}).setdefault(arg['c_name'],item)
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project-root',type=Path,default=Path(__file__).resolve().parents[3]);parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args();root=args.project_root.resolve()
    records=json.loads(gzip.decompress((root/'docs/core_catalog/bindings/help/index.json.gz').read_bytes()))['entries']
    records=enrich_argument_meanings(records,load_argument_help(root/'docs/core_catalog'))
    revision=json.loads((root/'docs/core_catalog/bindings/method_help_sources.json').read_text())['source_revision']
    proposal=collect_decimal_roles(root,records,revision)
    args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(json.dumps(proposal,ensure_ascii=False,indent=2,sort_keys=True)+'\n')
    print(json.dumps({'methods':len(proposal),'arguments':sum(map(len,proposal.values()))}))


if __name__=='__main__':main()
