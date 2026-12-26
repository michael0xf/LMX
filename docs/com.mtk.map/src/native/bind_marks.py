"""Bind the metadata algorithms to native pages. No live graph is traversed at build time."""
from pathlib import Path
import re
import sys
from textwrap import indent

SRC = Path(__file__).resolve().parents[1]
OUT = Path(sys.argv[1])
groups = {
    'persistence_marks': ('MapSavedDocument MapSavedScope MapSavedAnchor MapSavedRange MapSavedPair MapSavedAnchorAt '
                          'MapSaveScope MapSaveAnchors MapRestoreScopes MapRestoreAnchors'),
    'io': ('MapSavedItem MapSavedItemKind MapSavedLinkStep MapSnapshotValue MapSnapshotItem MapSnapshotExport '
           'MapSnapshotValidate MapSnapshotImport'),
    'bunch_metadata': 'MapCutRow MapCutAdmission MapCutSide MapCutLink MapCutCoordinates MapCutCapture MapTagCutPrepare MapCutExport',
    'storage': 'MapTreeSnapshot',
    'cursor': 'MapCursorSamePosition MapCursorNext MapCursorAnnotationsAt',
    'anchors': ('MapActiveMarkModel MapMarkBucketModel MapMarkIndexModel MapMarkScanModel '
                'MapMarkBucket MapMarkOpen MapMarkFindOpen MapMarkUnlink MapMarkClose MapMarkOrder MapMarkScan'),
}
calls = {
    'MapVector': {'create': 'MixRows.new', 'size': 'MixRows.list', 'get': 'MixRows.at',
                  'push': 'MixRows.entry', 'insert': 'MixRows.slot', 'indexOf': 'MixRows.lookup'},
    'MapCursor': {'check': 'MapCursorCheck', 'position': 'MapCursorPosition',
                  'annotationsAt': 'MapCursorAnnotationsAt', 'create': 'MapLive.at:cursor',
                  'release': 'MapLive.drop', 'collectAt': 'MapLive.annotations:collect', 'next': 'MapCursorNext', 'samePosition': 'MapCursorSamePosition'},
    'MapTable': {'create': 'MapIds.table', 'putInt':'MapIds.add', 'getInt':'MapIds.get'},
    'MapSize': {'sum':'MapSizeSum'},
    'MapStorage': {'moveAnchor':'MapStorageMoveAnchor', 'locate':'MapStorageLocate'},
    'MapKeys': {'intern':'MapNames.key'},
    'MapTree': {'insert':'MapTreeInsert','itemAt':'MapPages.location:get', 'length': 'MapTreeLength', 'begin': 'MapTreeBegin', 'commit': 'MapTreeCommit'},
    'MapSpan': {'bounds': 'MapLive.bounds:check','create':'MapLive.scope'},
}
def method(m):
    target = calls[m[1]][m[2]]
    name, _, override = target.partition(':')
    return name + '\\' + (override or m[2]) + '('

def bind(group, text):
    text = text.replace('MapNil', '0').replace('@[]@', '@')
    for old, new in [('MapDocumentModel','Doc'), ('MapNodeModel','Page'),
                     ('MapSpanModel','MapBoundScope'), ('MapCursorModel','Anchor')]:
        text = text.replace('@' + old, '@' + new)
    text = text.replace('@MapItemModel', '@MapInk')
    # The page profile stores an interned text descriptor as a key.
    if group in ('MapSavedAnchor','MapSavedItem','MapSavedLinkStep'):
        text = text.replace(':[]char ""', ':@ 0')
    if group in ('MapSnapshotValue','MapSnapshotItem','MapSaveAnchors'):
        text = re.sub(r'^ +sys\.resize\((?:step\\name|row\\(?:name|head|close)), length\([^\n]+\)\)\n','',text,flags=re.M)
        text = text.replace(r'key\text', 'key').replace(r'Key\text', 'Key')
    if group in ('MapSnapshotExport','MapTagCutPrepare','MapSaveAnchors','MapRestoreAnchors',
                 'MapSnapshotItem','MapSnapshotValue','MapSnapshotImport'):
        text = re.sub(r'\b(item|mark|owner|tag) :@(?=\s)',r'\1 :@MapInk',text)
    if group == 'MapTreeSnapshot':
        text = text.replace('document :@\n', 'document :@Doc\n')
        text = text.replace('location :@ ', 'location :@Place ').replace('leaf :@ ', 'leaf :@Page ')
        text = text.replace(r'length(leaf\slots)',r'leaf\used')
        text = text.replace(r'leaf\slots[slot]\value',r'MapLive.cell\read(leaf slot)')
    if group == 'MapCutRow':
        text = text.replace('item :@ ', 'item :@MapInk ')
    if group == 'MapTagCutPrepare':
        text = text.replace('current :@ ', 'current :@Page ').replace('(cast: (@Page) current)', 'current')
        text = text.replace(r'MapVector\size(page\anchors)',r'MapLinks.lengthOf\count(page)')
        text = text.replace(r'row\item\value\cursor',r'MapLive.linked\cursor(row\item\value)')
    if group == 'MapSnapshotExport':
        text = text.replace(r'MapQuery\range(document, begin := begin, end := end)',r'document\tags')
    if group == 'MapSnapshotValue':
        text = text.replace(r'item\value\id',r'MapLive.reference\id(item\value)')
        text = text.replace(r'item\value\steps',r'MapLive.link\steps(item\value)')
        text = text.replace('original :@ ', 'original :@MapSavedLinkStep ').replace(r'original\key',r'original\name')
        text = text.replace('step :@ ', 'step :@MapSavedLinkStep ')
    if group == 'MapSnapshotValidate':
        text = text.replace(r'MapIntegerRecord\make',r'MapIds.number\make')
        text = re.sub(r'(kind|category) :@int',r'\1 :@MapId', text)
        text = re.sub(r'(kind|category)@',r'\1\\number', text)
    if group == 'MapSnapshotImport':
        text = text.replace(r'MapTree\begin(document, 1)',r'''if: MapPages.reserve\pages(2 + MixRows.list\size(snapshot\body) / 16) = 0
            throw: MapFailure("snapshot capacity")
        MapTree\begin(document, 1)''')
        text = text.replace('    import:\n','    load:\n')
        text = text.replace('key :@ ', 'key :@MapId ').replace('key@',r'key\number')
        text = text.replace(r'MapTag\create(',r'MapLive.interval\tag(')
        text = text.replace(r'beginBias := row\beginBias, endBias := row\endBias',r'0, row\beginBias, row\endBias')
        text = text.replace(r'MapItem\create(',r'MapLive.attribute\create(')
        text = text.replace('kind := row','row').replace('position := position','position').replace('local := row','row')
        text = text.replace(r'MapItem\setValue',r'MapLive.data\setValue')
        text = text.replace(r'value := MapSnapshotResolve\resolve(keys values row\targetId)',r'value := MapTable\getInt(mapping row\targetId)')
        text = re.sub(r'^                (keys|values) :@.*\n','',text,flags=re.M)
        text = text.replace('restoredLink :@ ','restoredLink :@MapLinkModel ').replace(r'value\steps',r'restoredLink\steps')
        text = text.replace('step :@ ','step :@MapSavedLinkStep ').replace('@MapLinkStepModel','@MapSavedLinkStep').replace(r'step\key',r'step\name')
    if group == 'MapRestoreAnchors':
        text = text.replace(r'MapAnchors\create(',r'MapLive.restore\create(')
        text = re.sub(r'^ +mark :@MapInk MapLive.*',lambda m: re.sub(r'\b\w+ := ', '',m[0]),text,flags=re.M)
    if group == 'MapCursorSamePosition':
        text = re.sub(r'(left|right) :@(?=\s)',r'\1 :@Anchor',text).replace('page :@ ', 'page :@Page ')
        text = re.sub(r'length\(([\w\\]+)\\slots\)', r'\1\\used', text)
    if group in ('MapCursorAnnotationsAt', 'MapCursorNext'):
        text = re.sub(r'(cursor|leaf|next|previous) :@(?=\s)', lambda m: m[1]+' :@'+('Anchor' if m[1]=='cursor' else 'Page'),text)
        text = re.sub(r'length\((\w+)\\slots\)', r'\1\\used', text)
    if group in ('MapMarkOrder', 'MapMarkScan', 'MapMarkClose'):
        text = re.sub(r'\b(mark|beginMark|previous|tag) :@(?=\s)', r'\1 :@MapInk', text)
    if group == 'MapMarkClose':
        text = text.replace(r'MapKeys\intern(state\document, "mark")', r'MapNames.defaultKey\get(state\document)')
        text = text.replace(r'MapTag\createAt(',r'MapLive.interval\tag(')
        text = text.replace(r'beginBias := 1, endBias := 1, origin := 2, beginCursor := beginMark\cursor, endCursor := mark\cursor', '1, 1')
    if group == 'MapMarkScan':
        text = text.replace(r'MapTag\remove(mark\span, 2)', r'MapLive.span\remove(mark\span)')
    text = re.sub(r'throw: MapFailure\((".*")\)', r'throw: MapFailure((cast: (@char) \1))', text)
    text = re.sub(r'('+'|'.join(calls)+r')\\(\w+)\(', method, text)
    text = re.sub(r'\(merge\(@(\w+),? \(\)\)\)',r'MixRows.model\\make(@(MapTypes\\\1))',text)
    return text.replace(':\n',':\n    import: @MapTypes\n',1)

# The optional layout adds document indexes and the parser binding on cursors.
pages = OUT/'pages.lm2'
text = pages.read_text()
for field in ('        collaboration :@ 0', '        attributes :@ 0'):
    if text.count(field) != 1:
        raise ValueError('expected one field in native pages: ' + field)
text = text.replace('        collaboration :@ 0', '        tags :@ 0\n        entries :@ 0\n        keys :@ 0\n        collaboration :@ 0')
text = text.replace('        attributes :@ 0','        parserNode :@ 0\n        attributes :@ 0')
# The scan opens a metadata transaction (origin 2).
text = text.replace('origin != 1','(origin != 1 && origin != 2)')
support = (SRC/'native/marks.lm2').read_text()
models = []
def nested(block):
    models.append(indent(block.replace('    import: @MapTypes\n',''),'    '))
    return ''
support = re.sub(r'^Map(?:BoundScope|Ink|TableModel|Id|LinkModel):\n(?:    [^\n]*\n|\n)+',lambda m: nested(m[0]),support,flags=re.M)
with (OUT/'metadata.lm2').open('w') as port:
    for module, names in groups.items():
        code = (SRC/(module + '.lmx')).read_text()
        for group in names.split():
            block, = re.findall(r'^'+group+r':\n(?:    [^\n]*\n|\n)+',code,re.M)
            result = bind(group, block)
            if group.endswith('Model') or group in ('MapCutRow','MapCutAdmission','MapSavedDocument','MapSavedItem','MapSavedLinkStep','MapSavedScope','MapSavedAnchor'):
                nested(result)
            else:
                print(result,file=port)
pages.write_text(text.replace('    ---\n',''.join(models).replace('\n\n','\n')+'    ---\n',1))
(OUT/'marks.lm2').write_text(support)
(OUT/'snapshot.lm2').write_bytes((SRC/'native/snapshot.lm2').read_bytes())
