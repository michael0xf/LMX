"""Reviewed bilingual roles for exact macro-expanded cglm declarations.

The adjacent table is keyed by source comment text and pins both struct wrappers
and their raw implementations. Curated corrections cover known upstream comment
errors; by-value struct arguments are not described as caller-owned out buffers.
"""
from __future__ import annotations
import argparse,gzip,hashlib,json,re
from pathlib import Path
from argument_help import enrich_argument_meanings,load_argument_help
from argument_preprocessed_documentation import collect_preprocessed_arguments

CONTRACTS=Path(__file__).with_name('argument_cglm_contracts.json')


def curated_argument(symbol, argument, item, contracts):
    source_description=item['description'];brief=item.get('operation_summary','')
    if source_description not in contracts['descriptions_ru'] or brief not in contracts['operations']:
        return None
    operation=contracts['operations'][brief]
    en=source_description[:1].upper()+source_description[1:]
    if not en.endswith('.'):en+='.'
    ru=contracts['descriptions_ru'][source_description]
    name=argument['c_name'];typ=argument['c_type'];direction=item.get('direction','')
    # These reviewed wrappers receive C structs by value. Even a source @param
    # marked [out] cannot mutate the caller's struct. Array/pointer outputs keep
    # their separately documented direction.
    by_value=bool(re.fullmatch(r'(?:i?vec[234]|mat[234](?:x[234])?|versor)s',typ.strip()))
    if by_value:direction='in'
    pack=re.fullmatch(r'glms_(i?vec[234])_(pack|unpack)',symbol)
    if pack:
        kind,mode=pack.groups();struct=kind+'s'
        if name=='dst':
            target=struct if mode=='pack' else kind
            en=f'Destination array of {target} elements; capacity must cover len elements.'
            ru=f'Целевой массив элементов {target}; вместимости должно хватать для len элементов.'
            direction='out'
        elif name=='src':
            source=kind if mode=='pack' else struct
            en=f'Source array containing len {source} elements to copy.'
            ru=f'Исходный массив из len элементов {source} для копирования.'
            direction='in'
        elif name=='len':
            en='Number of vector elements to copy, not the number of scalar components.'
            ru='Число копируемых векторов, а не число отдельных скалярных компонент.'
    if name=='dest' and by_value:
        if symbol in {'glms_vec2_complex_mul','glms_vec2_complex_div','glms_vec2_complex_conjugate'}:
            en='By-value destination parameter retained by this C API. Its incoming components are overwritten; the computed complex value is returned by the function.'
            ru='Сохранённый в этом C API параметр назначения, передаваемый по значению. Его входные компоненты перезаписываются; вычисленное комплексное число возвращается функцией.'
        elif symbol=='glms_mat4_ins3':
            en='Initial 4×4 matrix. Its upper-left 3×3 block is replaced by mat in the returned copy; the other entries retain their supplied values.'
            ru='Исходная матрица 4×4. В возвращаемой копии верхний левый блок 3×3 заменяется на mat, остальные элементы сохраняют переданные значения.'
        elif re.fullmatch(r'glms_i?vec[234]_(?:add|sub|mul|max|min)(?:add|sub)s?',symbol):
            en='Initial accumulator vector. Its components take part in the returned result; the caller\'s by-value argument is not modified.'
            ru='Начальный вектор-накопитель. Его компоненты участвуют в возвращаемом результате; переданный по значению аргумент вызывающего кода не изменяется.'
    if symbol=='glms_vec2_abs':
        operation={'en':'Return the absolute value of each component.','ru':'Возвращение модуля каждой компоненты.'}
    if symbol in {'glms_vec2_complex_mul','glms_vec2_complex_div','glms_vec2_complex_conjugate'} and name in {'a','b'}:
        if name=='a':
            en='First complex-number operand, represented by real and imaginary vector components.'
            ru='Первый комплексный операнд, представленный действительной и мнимой компонентами вектора.'
        else:
            en='Second complex-number operand, represented by real and imaginary vector components.'
            ru='Второй комплексный операнд, представленный действительной и мнимой компонентами вектора.'
        if symbol=='glms_vec2_complex_div':
            en=('Complex dividend (numerator)' if name=='a' else 'Complex divisor (denominator)')+', represented by real and imaginary vector components.'
            ru=('Комплексное делимое (числитель)' if name=='a' else 'Комплексный делитель (знаменатель)')+'. Компоненты вектора задают действительную и мнимую части.'
    if symbol=='glms_mat2_rmc' and name in {'r','c'}:
        if name=='r':en='Left row vector with shape 1×2.';ru='Левый вектор-строка размером 1×2.'
        else:en='Right column vector with shape 2×1.';ru='Правый вектор-столбец размером 2×1.'
    if symbol=='glms_vec4_cubic' and name=='s':
        en='Scalar polynomial parameter used to form [s³, s², s, 1].'
        ru='Скалярный параметр полинома для формирования [s³, s², s, 1].'
    if source_description=='amount':
        en='Interpolation parameter controlling progress from the first quaternion toward the second.'
        ru='Параметр интерполяции, задающий продвижение от первого кватерниона ко второму.'
    if symbol=='glms_quat_init' and name in {'x','y','z'}:
        en=f'{name} component of the quaternion imaginary vector.'
    if source_description in {'first','first vector','vector 1','vector1'}:en='First vector operand.'
    if source_description in {'second vector','vector 2','vector2'}:en='Second vector operand.'
    if source_description=='vector':en='Input vector for the operation.'
    if source_description in {'col1','col2','row1','row2'}:
        axis='column' if source_description.startswith('col') else 'row'
        ordinal='first' if source_description[-1]=='1' else 'second'
        en=f'Index of the {ordinal} {axis} to exchange.'
    result={**item,'description':en+' Operation: '+operation['en'],
            'description_ru':ru+' Операция: '+operation['ru'],
            'meaning_kind':'reviewed_preprocessed_operation_role',
            'source_description':source_description,'source_operation_summary':brief}
    result.pop('operation_summary',None)
    if direction:result['direction']=direction
    else:result.pop('direction',None)
    return result


def curate_proposal(project_root, records, proposal, contracts=None):
    project=Path(project_root).resolve()
    contracts=json.loads(CONTRACTS.read_text()) if contracts is None else contracts
    for relative,digest in contracts['reviewed_source_sha256'].items():
        if hashlib.sha256((project/relative).read_bytes()).hexdigest()!=digest:
            raise ValueError('Reviewed cglm implementation changed: '+relative)
    byid=records if isinstance(records,dict) else {r['id']:r for r in records}
    result={}
    for eid,items in proposal.items():
        row=byid[eid]
        if row['component']!='extras:cglm':continue
        args={a['c_name']:a for a in row['arguments']}
        for name,item in items.items():
            argument=args.get(name)
            if argument is None or argument.get('description'):continue
            for source in [item['source'],*item.get('related_sources',[])]:
                if contracts['reviewed_source_sha256'].get(source['path'])!=source['sha256']:
                    raise ValueError('Unreviewed cglm source proof: '+source['path'])
            meaning=curated_argument(row['symbol'],argument,item,contracts)
            if meaning is None:continue
            raw=item['source']['path'].replace('/cglm/struct/','/cglm/')
            if raw!=item['source']['path'] and raw in contracts['reviewed_source_sha256']:
                meaning['related_sources']=[*meaning.get('related_sources',[]),{'path':raw,'line':1,
                    'sha256':contracts['reviewed_source_sha256'][raw],'role':'reviewed_raw_operation_implementation'}]
            result.setdefault(eid,{})[name]=meaning
    return result


def collect_cglm_roles(project_root,records,source_revision):
    proposal=collect_preprocessed_arguments(project_root,records,source_revision,['extras:cglm'])
    return curate_proposal(project_root,records,proposal)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project-root',type=Path,default=Path(__file__).resolve().parents[3])
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args();root=args.project_root.resolve()
    records=json.loads(gzip.decompress((root/'docs/core_catalog/bindings/help/index.json.gz').read_bytes()))['entries']
    records=enrich_argument_meanings(records,load_argument_help(root/'docs/core_catalog'))
    revision=json.loads((root/'docs/core_catalog/bindings/method_help_sources.json').read_text())['source_revision']
    proposal=collect_cglm_roles(root,records,revision)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(proposal,ensure_ascii=False,indent=2,sort_keys=True)+'\n')
    print(json.dumps({'methods':len(proposal),'arguments':sum(map(len,proposal.values()))}))


if __name__=='__main__':main()
