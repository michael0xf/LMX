"""Recover HDF5 parameter roles from its versioned Doxygen aliases.

The optional refresh input is the exact HDF5 2.3.0 docs/doxygen/aliases file.
Ordinary help generation remains offline; no alias expansion runs in renderers.
Async inheritance requires an explicit async_variant_of directive and a complete
name/type match after the source-defined call-site/event arguments are removed.
"""
from __future__ import annotations
import argparse,gzip,hashlib,json,re
from collections import defaultdict
from copy import deepcopy
from pathlib import Path
from argument_documentation import (_clean_lines,_declarations,_parameters,_pinned_files,
    _same_signature,_source_text,_verified_source,_type,parse_argument_comment)
from argument_help import enrich_argument_meanings,load_argument_help

ALIAS_SHA256='80518f4db002fd5285dd62e7d7f0d92116e74d3e24a8ed42ccb9e784986574e9'
ALIAS_URL='https://raw.githubusercontent.com/HDFGroup/hdf5/2.3.0/docs/doxygen/aliases'
PREFIX='third_party/lmx_c99_compact/vendor/hdf5/src/'

# The key is the complete alias expansion, not the C formal's name/type.
RU={
 'Index type':'Вид индекса, по которому выполняется обход.',
 'Iteration order':'Порядок обхода элементов выбранного индекса.',
 'Callback function':'Функция обратного вызова для выполняемой операции.',
 'User-defined callback function context':'Пользовательские данные контекста, передаваемые функции обратного вызова.',
 'Attribute identifier':'Идентификатор атрибута — именованных метаданных, прикреплённых к объекту HDF5.',
 'Dataset identifier':'Идентификатор набора данных HDF5, к которому относится операция.',
 'Dataspace identifier':'Идентификатор пространства данных: размерности, размеры и выбранные элементы.',
 'Datatype identifier':'Идентификатор описания типа данных HDF5.',
 'Datatype (in-file) identifier':'Идентификатор типа, описывающего представление данных в файле.',
 'Datatype (in-memory) identifier':'Идентификатор типа, описывающего представление данных в памяти приложения.',
 'Error stack identifier':'Идентификатор стека диагностических записей об ошибках HDF5.',
 'File identifier':'Идентификатор открытого файла HDF5.',
 'Group identifier':'Идентификатор группы HDF5, содержащей ссылки на объекты.',
 'Location identifier':'Идентификатор объекта/местоположения для операции и разрешения относительных имён.',
 'Map identifier':'Идентификатор объекта HDF5 map, содержащего отображение ключей в значения.',
 'Object identifier':'Идентификатор объекта HDF5, к которому относится операция.',
 'Location identifier of object':'Идентификатор местоположения объекта HDF5.',
 'Event set identifier':'Идентификатор набора событий для отслеживания завершения и ошибок асинхронных операций.',
 'Property list identifier':'Идентификатор списка настроек HDF5, используемого данной операцией.',
 'Property list class identifier':'Идентификатор класса списков настроек HDF5.',
 'For internal use only, not a visible user parameter':'Внутренний параметр C API, обычно подставляемый макрообёрткой.',
 'Dataset identifier Identifier of the dataset to read from':'Идентификатор набора данных, из которого выполняется чтение.',
 "Datatype identifier Identifier of datatype to be committed and, upon function's return, identifier for the committed datatype":'Идентификатор типа, который требуется сохранить как именованный; после завершения он идентифицирует сохранённый тип.',
 'Datatype identifier, the element type of the datatype to create':'Идентификатор типа элемента создаваемого типа данных.',
 'Datatype identifier, datatype identifier for the base datatype of the complex number datatype. Must be a floating-point datatype.':'Идентификатор базового типа компонент комплексного числа. Требуется тип с плавающей точкой.',
 'Datatype identifier of an opaque datatype':'Идентификатор непрозрачного типа данных.',
 'Datatype identifier of source datatype':'Идентификатор исходного типа данных.',
 'Datatype identifier of destination datatype':'Идентификатор целевого типа данных.',
 'Dataset transfer property list identifier used to create the buffer':'Идентификатор списка настроек передачи данных, использованного при создании буфера.',
 'Object identifier or file identifier':'Идентификатор объекта либо файла HDF5.',
 'File identifier or #H5F_OBJ_ALL for all currently-open HDF5 files':'Идентификатор файла либо H5F_OBJ_ALL для всех открытых сейчас файлов HDF5.',
 'Error stack identifier. If the identifier is #H5E_DEFAULT, the error record will be pushed to the current stack.':'Идентификатор стека ошибок; при H5E_DEFAULT диагностическая запись помещается в текущий стек.',
}
for label,ru in {
 'File access':'доступа к файлу','File creation':'создания файла',
 'Attribute access':'доступа к атрибуту','Attribute creation':'создания атрибута',
 'Dataset access':'доступа к набору данных','Dataset creation':'создания набора данных',
 'Dataset transfer':'передачи данных между памятью и набором данных',
 'File, group, dataset, datatype, link, or attribute access':'доступа к файлу, группе, набору данных, типу, ссылке либо атрибуту',
 'Group access':'доступа к группе','Group creation':'создания группы',
 'Link access':'перехода по ссылкам','Link creation':'создания ссылки',
 'Map access':'доступа к отображению ключей в значения','Map creation':'создания отображения ключей в значения',
 'Object access':'доступа к объекту','Object creation':'создания объекта',
 'Reference access':'доступа по объектной ссылке','Datatype access':'доступа к типу данных',
 'Datatype creation':'создания типа данных','VOL initialization':'инициализации коннектора виртуального слоя объектов (VOL)',
}.items():RU[label+' property list identifier']='Идентификатор списка настроек '+ru+'.'
SUFFIXES={
 '. The identifier may be that of a file, group, dataset, or named datatype.':' Допустим идентификатор файла, группы, набора данных либо именованного типа.',
 '. The identifier may be that of a file, group, dataset, named datatype, or attribute.':' Допустим идентификатор файла, группы, набора данных, именованного типа либо атрибута.',
 '. The identifier may be that of a file or group.':' Допустим идентификатор файла либо группы.',
}
EN={
 'Dataset identifier Identifier of the dataset to read from':'Identifier of the dataset to read from.',
 "Datatype identifier Identifier of datatype to be committed and, upon function's return, identifier for the committed datatype":'Identifier of the datatype to commit; after the call, the identifier refers to the committed datatype.',
 'Datatype identifier, the element type of the datatype to create':'Identifier of the element type for the datatype being created.',
 'Datatype identifier, datatype identifier for the base datatype of the complex number datatype. Must be a floating-point datatype.':'Identifier of the base datatype for the complex-number components; it must be a floating-point datatype.',
}


def read_aliases(path):
    data=Path(path).read_bytes()
    if hashlib.sha256(data).hexdigest()!=ALIAS_SHA256:raise ValueError('HDF5 alias file differs from reviewed 2.3.0 source')
    definitions={}
    for line,text in enumerate(data.decode().splitlines(),1):
        match=re.fullmatch(r'ALIASES\s*\+=\s*(\w+)(?:\{(\d+)\})?="(.*)"',text)
        if not match:continue
        key=(match[1],int(match[2] or 0));value=match[3]
        if key in definitions and definitions[key][0]!=value:raise ValueError('Conflicting HDF5 alias: '+str(key))
        definitions[key]=(value,line)
    return definitions


def expand_aliases(value, definitions):
    used=[]
    pattern=re.compile(r'\\(\w+)(?:\{([^{}]*)\})?')
    for _ in range(12):
        changed=False
        def replace(match):
            nonlocal changed
            argc=1 if match[2] is not None else 0
            definition=definitions.get((match[1],argc))
            if not definition:return match.group()
            # Only parameter aliases and their nested location aliases belong
            # here. General documentation/URL aliases are not prose sources.
            text,line=definition
            if not (text.startswith(r'\param') or text.startswith((r'\loc_id',r'\obj_id',r'\loc_obj_id'))):return match.group()
            if argc:text=text.replace(r'\1',match[2])
            used.append(line);changed=True
            return text
        value=pattern.sub(replace,value)
        if not changed:return value,sorted(set(used))
    raise ValueError('Recursive HDF5 parameter alias')


def russian(text):
    if text in RU:return RU[text]
    for suffix,ru in SUFFIXES.items():
        if text.endswith(suffix) and text[:-len(suffix)] in RU:
            return RU[text[:-len(suffix)]]+ru
    return None


def alias_roles(lines,names,definitions):
    result={};expanded_lines=[];alias_proofs={}
    for line,value in lines:
        expanded,proof=expand_aliases(value,definitions)
        expanded_lines.append((line,expanded))
        if proof:
            for match in re.finditer(r'\\param(?:\[[^]]+\])?\s+(\w+)',expanded):
                alias_proofs[match[1]]=proof
    # Keep following physical lines: a custom alias is often followed by a
    # longer qualification, and truncating it would change the contract.
    for name,item in parse_argument_comment(expanded_lines,names).items():
        if name not in alias_proofs:continue
        translation=russian(item['description'])
        if translation:
            result[name]={**item,'description':EN.get(item['description'],item['description']),
                          'description_ru':translation,'alias_lines':alias_proofs[name]}
    # A source note explicitly identifies intentionally unused properties.
    for line,value in lines:
        for match in re.finditer(r'\\plist_unused\{(\w+)\}',value):
            if match[1] not in names:continue
            prior=result.get(match[1],{'line':line,'direction':'in','alias_lines':[]})
            result[match[1]]={**prior,'description':(prior.get('description','Property-list parameter')+'. This parameter is currently unused; pass H5P_DEFAULT.'),
                'description_ru':(prior.get('description_ru','Параметр списка настроек.')+' Этот параметр сейчас не используется; передайте H5P_DEFAULT.'),
                'alias_lines':sorted(set([*prior['alias_lines'],definitions[('plist_unused',1)][1]]))}
    return result


def source_alias(line):
    return {'path':'docs/doxygen/aliases','line':line,'sha256':ALIAS_SHA256,'revision':'2.3.0',
            'url':f'https://github.com/HDFGroup/hdf5/blob/2.3.0/docs/doxygen/aliases#L{line}',
            'role':'versioned_hdf5_doxygen_parameter_alias'}


def collect_hdf5_roles(project_root,records,source_revision,alias_file):
    root=Path(project_root).resolve();pinned=_pinned_files(root,source_revision);definitions=read_aliases(alias_file)
    rows=records.values() if isinstance(records,dict) else records
    selected={r['id']:r for r in rows if r['component']=='scientific_formats:hdf5'}
    symbols=defaultdict(list)
    for row in selected.values():symbols[row['symbol']].append(row)
    files={}
    # The public headers also hold the exact version/async macro bindings.
    for path in (root/PREFIX).glob('*public.h'):
        files[path]=_source_text(path)
    version=root/PREFIX/'H5version.h';version_text=version.read_text()
    version_source=_verified_source(root,version,pinned,source_revision,'hdf5_explicit_api_version_alias')
    alternatives=defaultdict(set)
    for match in re.finditer(r'^\s*#\s*define\s+(H5\w+)\s+(H5\w+)\s*$',version_text,re.M):alternatives[match[1]].add(match[2])
    result={};documented_aliases={};declarations={};async_links=[]
    for path,source in files.items():
        sourceproof=_verified_source(root,path,pinned,source_revision,'hdf5_native_parameter_contract')
        for decl in _declarations(source,symbols):
            for row in symbols[decl['symbol']]:
                shapes=_same_signature(decl['parts'],row['arguments'])
                if shapes is None or [x[0] for x in shapes]!=[a['c_name'] for a in row['arguments']]:continue
                names={a['c_name'] for a in row['arguments']};native={**sourceproof,'line':decl['line']}
                declarations.setdefault(row['id'],native)
                for begin,end,raw,role in decl['comments']:
                    line=source[1].count('\n',0,begin)+1;lines=_clean_lines(raw,line)
                    roles=alias_roles(lines,names,definitions)
                    for name,item in roles.items():
                        arg=next(a for a in row['arguments'] if a['c_name']==name)
                        proof={**sourceproof,'line':item.pop('line')};alias_lines=item.pop('alias_lines')
                        meaning={**item,'meaning_kind':'versioned_doxygen_alias_role',
                            'source':proof,'related_sources':[native,*[source_alias(n) for n in alias_lines]]}
                        documented_aliases.setdefault(row['id'],{}).setdefault(name,meaning)
                        if not arg.get('description'):
                            result.setdefault(row['id'],{}).setdefault(name,meaning)
                    match=re.search(r'\\async_variant_of\{(H5\w+)\}',raw)
                    if match:async_links.append((row,match[1],native,path,source[1],line))
    es=root/PREFIX/'H5ESpublic.h';es_text=es.read_text();es_line=es_text[:es_text.index('const char *app_file_name;')].count('\n')+1
    esproof=_verified_source(root,es,pinned,source_revision,'hdf5_async_callsite_and_event_information',es_line)
    for row,base,native,path,text,line in async_links:
        args=row['arguments'];by={a['c_name']:a for a in args}
        # The actual source wrapper must supply these three fields in order.
        prefix=[(a['c_name'],_type(a['c_type'])) for a in args[:3]]
        valid_prefix=prefix==[('app_file',_type('const char *')),('app_func',_type('const char *')),('app_line',_type('unsigned'))]
        if not valid_prefix or not args or args[-1]['c_name']!='es_id' or _type(args[-1]['c_type'])!=_type('hid_t'):continue
        macro=re.search(r'^\s*#\s*define\s+'+re.escape(row['symbol'])+r'\(\.\.\.\)\s+'+re.escape(row['symbol'])+r'\(__FILE__,\s*__func__,\s*__LINE__,\s*__VA_ARGS__\)',text,re.M)
        if macro is None:continue
        macproof={**native,'line':text.count('\n',0,macro.start())+1,'role':'hdf5_async_callsite_macro'}
        tail=args[3:-1]
        candidates=[]
        for name in {base,*alternatives.get(base,set())}:
            for target in symbols.get(name,[]):
                if [(a['c_name'],_type(a['c_type'])) for a in target['arguments']]==[(a['c_name'],_type(a['c_type'])) for a in tail]:candidates.append(target)
        # An explicit relationship plus exact full vector is required. No
        # removal of numeric suffixes or name-only family matching is used.
        if len(candidates)!=1:continue
        target=candidates[0]
        for arg in target['arguments']:
            dest=by[arg['c_name']]
            if dest.get('description'):continue
            meaning=documented_aliases.get(target['id'],{}).get(arg['c_name'])
            if meaning is None and arg.get('description') and arg.get('description_ru') and arg.get('meaning_sources'):
                meaning={'description':arg['description'],'description_ru':arg['description_ru'],
                         'source':arg['meaning_sources'][0],'related_sources':arg['meaning_sources'][1:],
                         **({'direction':arg['direction']} if arg.get('direction') else {})}
            if meaning:
                meaning=deepcopy(meaning);meaning['meaning_kind']='explicit_async_argument_role'
                meaning['related_sources']=[*meaning.get('related_sources',[]),native,macproof,version_source]
                result.setdefault(row['id'],{}).setdefault(arg['c_name'],meaning)
        callsite={
          'app_file':('Application source-file name recorded for this asynchronous call. The ordinary C macro supplies __FILE__.','Имя исходного файла приложения, записываемое для асинхронного вызова. Обычная C-макрообёртка подставляет __FILE__.'),
          'app_func':('Application function name recorded for this asynchronous call. The ordinary C macro supplies __func__.','Имя функции приложения, записываемое для асинхронного вызова. Обычная C-макрообёртка подставляет __func__.'),
          'app_line':('Application source-line number recorded for this asynchronous call. The ordinary C macro supplies __LINE__.','Номер строки исходного файла приложения, записываемый для асинхронного вызова. Обычная C-макрообёртка подставляет __LINE__.'),
          'es_id':('Event-set identifier used to track completion and errors of the asynchronous operation.','Идентификатор набора событий для отслеживания завершения и ошибок асинхронной операции.'),
        }
        for name,(en,ru) in callsite.items():
            if by[name].get('description'):continue
            result.setdefault(row['id'],{}).setdefault(name,{'description':en,'description_ru':ru,'direction':'in',
                'meaning_kind':'explicit_async_callsite_role','source':native,'related_sources':[macproof,esproof,source_alias(definitions[(name,0)][1])]})
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project-root',type=Path,default=Path(__file__).resolve().parents[3]);parser.add_argument('--alias-file',type=Path,required=True);parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args();root=args.project_root.resolve()
    records=json.loads(gzip.decompress((root/'docs/core_catalog/bindings/help/index.json.gz').read_bytes()))['entries']
    records=enrich_argument_meanings(records,load_argument_help(root/'docs/core_catalog'))
    revision=json.loads((root/'docs/core_catalog/bindings/method_help_sources.json').read_text())['source_revision']
    proposal=collect_hdf5_roles(root,records,revision,args.alias_file)
    args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(json.dumps(proposal,ensure_ascii=False,indent=2,sort_keys=True)+'\n')
    print(json.dumps({'methods':len(proposal),'arguments':sum(map(len,proposal.values()))}))


if __name__=='__main__':main()
