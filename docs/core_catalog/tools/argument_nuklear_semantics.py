"""Reviewed roles recovered from unnamed Nuklear C formals.

The common collector proves the complete declaration/definition type vector.
Context-only initialization prose is deliberately left to the concrete object
content descriptions instead of being counted as a new operation role.
"""
from __future__ import annotations
import argparse,gzip,hashlib,json
from pathlib import Path
from argument_documentation import collect_argument_documentation
from argument_help import enrich_argument_meanings,load_argument_help

TRANSLATIONS={
 'Value from the nk_tree_type section to visually mark a tree node header as either a collapseable UI section or tree node':
 ('Tree-header presentation: NK_TREE_TAB for a collapsible UI section or NK_TREE_NODE for a tree node.',
  'Вид заголовка дерева: NK_TREE_TAB для сворачиваемого раздела интерфейса либо NK_TREE_NODE для узла дерева.'),
 'Image to display inside the header on the left of the label':
 ('Image displayed in the tree header to the left of its text label.',
  'Изображение в заголовке дерева слева от текстовой подписи.'),
 'Must point to an previously either by `nk__draw_begin` or `nk__draw_next` returned vertex draw command':
 ('Current converted draw command previously obtained from nk__draw_begin or nk__draw_next; iteration continues from this command.',
  'Текущая преобразованная команда рисования, ранее полученная из nk__draw_begin либо nk__draw_next; обход продолжается с этой команды.'),
 'Must point to an previously a draw command either returned by `nk__begin` or `nk__next`':
 ('Current drawing command previously obtained from nk__begin or nk__next; iteration continues from this command.',
  'Текущая команда рисования, ранее полученная из nk__begin либо nk__next; обход продолжается с этой команды.'),
 'Window flags from nk_panel_flags section':
 ('Combination of nk_panel_flags controlling the group panel behavior.',
  'Комбинация флагов nk_panel_flags, управляющая поведением панели группы.'),
 'Window flags defined in the nk_panel_flags section with a number of different group behaviors':
 ('Combination of nk_panel_flags controlling the group panel behavior.',
  'Комбинация флагов nk_panel_flags, управляющая поведением панели группы.'),
 'Either `NK_DYNAMIC` for window ratio or `NK_STATIC` for fixed size columns':
 ('Column sizing convention: NK_DYNAMIC uses fractions of available width; NK_STATIC uses fixed pixel widths.',
  'Способ задания ширины столбцов: NK_DYNAMIC использует доли доступной ширины, NK_STATIC — фиксированную ширину в пикселях.'),
 'Must be any value specified in enum `nk_keys` that needs to be mirrored':
 ('Nuklear logical key whose pressed/released state is being copied from the application input event.',
  'Логическая клавиша Nuklear, состояние нажатия/отпускания которой переносится из события ввода приложения.'),
}


def curate_nuklear(records,proposal):
    rows=records if isinstance(records,dict) else {r['id']:r for r in records};result={}
    for eid,items in proposal.items():
        row=rows[eid]
        if row['component']!='graphics:nuklear':continue
        for name,item in items.items():
            if item['description'] not in TRANSLATIONS:continue
            en,ru=TRANSLATIONS[item['description']]
            if row['symbol']=='nk_layout_space_begin':
                en='Coordinate convention for freely placed widgets: NK_DYNAMIC uses relative ratios; NK_STATIC uses pixel coordinates and sizes.'
                ru='Система координат свободного размещения элементов: NK_DYNAMIC задаёт относительные доли, NK_STATIC — координаты и размеры в пикселях.'
            result.setdefault(eid,{})[name]={**item,'description':en,'description_ru':ru,
                'meaning_kind':'reviewed_unnamed_parameter_role'}
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project-root',type=Path,default=Path(__file__).resolve().parents[3]);parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args();root=args.project_root.resolve()
    records=json.loads(gzip.decompress((root/'docs/core_catalog/bindings/help/index.json.gz').read_bytes()))['entries']
    records=enrich_argument_meanings(records,load_argument_help(root/'docs/core_catalog'))
    records={k:v for k,v in records.items() if v['component']=='graphics:nuklear'}
    revision=json.loads((root/'docs/core_catalog/bindings/method_help_sources.json').read_text())['source_revision']
    proposal=curate_nuklear(records,collect_argument_documentation(root,records,revision))
    args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(json.dumps(proposal,ensure_ascii=False,indent=2,sort_keys=True)+'\n')
    print(json.dumps({'methods':len(proposal),'arguments':sum(map(len,proposal.values()))}))


if __name__=='__main__':main()
