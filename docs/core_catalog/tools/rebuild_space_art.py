#!/usr/bin/env python3
"""Author the small space-art bank from four original, locally saved CC0 ZIPs.

No network requests are made. The archives can be obtained from the author
links recorded in collection-links.json. Normal reading generation does not
need this authoring helper or Pillow; --rebuild in reading_art_assets rebuilds
the sprites from the already bundled originals.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
from pathlib import Path
import zipfile

from PIL import Image

import reading_art_assets as bank


ARCHIVES = {
    'monster-builder': ('kenney_monsterbuilderpack.zip', 'Monster Builder Pack',
                        'https://kenney-assets.itch.io/monster-builder-pack'),
    'jumper-pack': ('JumperPack_Kenney.zip', 'Jumper Pack',
                    'https://opengameart.org/content/jumper-pack'),
    'planets': ('kenney_planets.zip', 'Planets',
                'https://kenney-assets.itch.io/planets'),
    'splat-pack': ('kenney_splatpack.zip', 'Splat Pack',
                   'https://kenney-assets.itch.io/splat-pack'),
}
PALETTE = [
    ('#497faa', '#9cdec8'), ('#8873b7', '#b6a5dc'),
    ('#5b968b', '#d3bd7d'), ('#bc915a', '#7d606d'),
    ('#70577d', '#ca9dbd'), ('#477e90', '#b1c6df'),
    ('#799e72', '#d9d19b'), ('#a46d77', '#e4b9a1'),
]


def digest(data):
    return hashlib.sha256(data).hexdigest()


def build(archive_dir):
    art = bank.ART_ROOT
    old = json.loads((art / 'collection-links.json').read_text())
    zips = {key: zipfile.ZipFile(archive_dir / row[0])
            for key, row in ARCHIVES.items()}
    collections = []
    for key, (name, title, url) in ARCHIVES.items():
        licence = zips[key].read('License.txt')
        path = 'licenses/' + key + '.txt'
        (art / path).write_bytes(licence)
        collections.append({
            'id': key, 'name': title, 'author': 'Kenney (Kenney Vleugels)',
            'author_url': 'https://kenney.nl/', 'source_url': url,
            'download_url': 'https://opengameart.org/sites/default/files/' + name,
            'archive_filename': name,
            'archive_sha256': digest((archive_dir / name).read_bytes()),
            'license': 'CC0-1.0',
            'license_url': 'https://creativecommons.org/publicdomain/zero/1.0/',
            'license_file': path, 'license_archive_member': 'License.txt',
            'license_sha256': digest(licence),
        })

    sources = {}

    def source(collection, member):
        name = Path(member).stem
        ident = collection + '/' + name
        if ident not in sources:
            data = zips[collection].read(member)
            path = 'sources/' + collection + '/' + name + '.png'
            (art / path).parent.mkdir(parents=True, exist_ok=True)
            (art / path).write_bytes(data)
            im = Image.open(io.BytesIO(data))
            sources[ident] = {'id': ident, 'collection': collection,
                'path': path, 'archive_member': member, 'sha256': digest(data),
                'bytes': len(data), 'width': im.width, 'height': im.height}
        return ident

    def part(name):
        return source('monster-builder', 'PNG/Default/' + name + '.png')

    def layer(name, xy, **kw):
        return {'source': part(name), 'xy': list(xy), **kw}

    creatures = []

    def creature(ident, collection, kind, description, recipe, *, featured=False):
        used = sorted({recipe['source']} if recipe['type'] == 'image' else
                      {item['source'] for item in recipe['layers']})
        creatures.append({'id': ident, 'collection': collection, 'kind': kind,
            'animal': False, 'description': description,
            'path': 'creatures/' + ident + '.png', 'mime_type': 'image/png',
            'sources': used, 'recipe': recipe, 'featured': featured})

    # These are the two friendly designs shown in Kenney's original Sample.png
    # and in the approved LMX mockup: the parts remain the author's own artwork.
    blue = [
        layer('leg_blueA', (126, 234), scale=.8, mirror=True),
        layer('leg_blueA', (205, 234), scale=.8),
        layer('arm_blueA', (48, 105), scale=.78, rotate=148),
        layer('arm_blueD', (251, 158), scale=.68),
        layer('detail_blue_eye', (76, 81), scale=.9, mirror=True),
        layer('detail_blue_eye', (248, 81), scale=.9),
        layer('body_blueA', (108, 126)),
        layer('eye_yellow', (76, 80), scale=.57),
        layer('eye_yellow', (260, 80), scale=.57),
        layer('nose_brown', (165, 178), scale=.78),
        layer('mouth_closed_teeth', (159, 216), scale=.8),
    ]
    creature('monster-blue-greeter', 'monster-builder', 'alien',
             'Blue eye-stalk greeter reconstructed from the original Sample.png design.',
             {'type': 'parts', 'canvas': [380, 430], 'layers': blue}, featured=True)
    green = [
        layer('leg_greenC', (121, 282), scale=.72, mirror=True),
        layer('leg_greenC', (207, 282), scale=.72),
        layer('arm_greenD', (65, 166), scale=.73, mirror=True),
        layer('arm_greenD', (248, 166), scale=.73),
        layer('body_greenF', (105, 83)),
        layer('eye_human_red', (156, 134), scale=.94),
        layer('mouthB', (153, 231), scale=1),
    ]
    creature('monster-green-greeter', 'monster-builder', 'alien',
             'Green one-eyed smiling greeter reconstructed from the original Sample.png design.',
             {'type': 'parts', 'canvas': [380, 430], 'layers': green}, featured=True)

    eyes = ['eye_cute_light', 'eye_human_blue', 'eye_human_green', 'eye_closed_happy']
    mouths = ['mouthA', 'mouth_closed_teeth', 'mouth_closed_happy', 'mouthE']
    colors = ['blue', 'green', 'yellow', 'white', 'red', 'dark']
    for ci, color in enumerate(colors):
        for bi, body in enumerate('ABCDEF'):
            for look in range(4):
                body_id = part('body_' + color + body)
                info = sources[body_id]
                bw, bh = info['width'], info['height']
                bx, by = (380-bw)//2, 92
                arm = 'arm_' + color + 'ABCDE'[(bi+look)%5]
                leg = 'leg_' + color + 'ABCDE'[(bi*2+look)%5]
                detail = 'detail_' + color + '_' + ['antenna_small','eye','ear_round','antenna_large'][look]
                layers = [
                    layer(leg, (138, by+bh-25), scale=.68, mirror=True),
                    layer(leg, (206, by+bh-25), scale=.68),
                    layer(arm, (bx-48, by+bh//3), scale=.66, mirror=True),
                    layer(arm, (bx+bw-8, by+bh//3), scale=.66),
                    layer(detail, (bx+17, by-31), scale=.65, mirror=True),
                    layer(detail, (bx+bw-45, by-31), scale=.65),
                    {'source':body_id, 'xy':[bx,by]},
                ]
                eye_y = by+int(bh*.31)
                eye = eyes[(look+ci)%len(eyes)]
                number = [1,2,3,2][look]
                if number == 1:
                    layers += [layer(eye,(158,eye_y-7),scale=1)]
                elif number == 2:
                    layers += [layer(eye,(143,eye_y),scale=.60),layer(eye,(202,eye_y),scale=.60)]
                else:
                    layers += [layer(eye,(125,eye_y+11),scale=.51),layer(eye,(174,eye_y-10),scale=.51),layer(eye,(223,eye_y+11),scale=.51)]
                layers += [layer(mouths[look],(159,by+int(bh*.66)),scale=.85)]
                if color == 'dark':
                    for item in layers:
                        if item['source'].split('/')[-1] in ('eye_closed_happy','mouth_closed_happy','mouth_closed_teeth'):
                            item.update(tint='#ffe0a5',tint_mode='flat')
                creature(f'monster-{color}-{body.lower()}-{look+1}', 'monster-builder', 'alien',
                         f'Friendly {color} alien: body {body}, face {look+1}; assembled from original parts.',
                         {'type':'parts','canvas':[380,470],'layers':layers})

    # All finished planets and every original construction layer are retained.
    for member in zips['planets'].namelist():
        if member.startswith(('Parts/','Planets/')) and member.endswith('.png'):
            source('planets',member)
    for number in range(10):
        ident = f'planet{number:02d}'
        creature('planet-original-'+f'{number:02d}','planets','planet',
                 'Original complete Kenney planet, resized.',
                 {'type':'image','source':'planets/'+ident})
    for number in range(56):
        bg, land = PALETTE[number % len(PALETTE)]
        creature('planet-layer-'+f'{number:02d}','planets','planet',
                 'Small world composed from the original shaded sphere and surface layers; colours adjusted.',
                 {'type':'parts','canvas':[512,512],'layers':[
                     {'source':'planets/sphere'+str(number%3),'xy':[0,0],
                      'size':[512,512],'tint':bg,'tint_mode':'shaded'},
                     {'source':'planets/noise'+f'{number%28:02d}','xy':[0,0],
                      'size':[512,512],'tint':land,'tint_mode':'shaded','opacity':.88},
                 ]})

    # Small non-animal visitors. The pack's bunnies, spikes and hurt poses stay out.
    visitors = ['cloud','sun1','sun2'] + ['flyMan_'+suffix for suffix in
        ['fly','jump','stand','still_fly','still_jump','still_stand']] + \
        ['wingMan'+str(number) for number in range(1,6)]
    for name in visitors:
        src=source('jumper-pack','PNG/Enemies/'+name+'.png')
        creature('visitor-'+name.lower().replace('_','-'),'jumper-pack',
                 'cloud' if name=='cloud' else 'visitor',
                 'Original non-animal Jumper visitor, resized.',
                 {'type':'image','source':src})

    # Soft coloured slime visitors use all 36 original splat outlines, with
    # friendly facial parts from Monster Builder and no blood-red colouring.
    slime_colors=['#8ec9ad','#8dbcd6','#b5a3d7','#d8c788','#9ad6d2','#caa9c4']
    for number in range(36):
        src=source('splat-pack',f'PNG/Default (256px)/splat{number:02d}.png')
        creature(f'slime-{number:02d}','splat-pack','slime',
                 'Recoloured original Splat outline with a friendly face made from Monster Builder parts.',
                 {'type':'parts','canvas':[256,256],'layers':[
                     {'source':src,'xy':[0,0],'tint':slime_colors[number%6],'tint_mode':'flat'},
                     layer('eye_closed_happy',(85,100),scale=.44),
                     layer('eye_closed_happy',(143,100),scale=.44),
                     layer('mouth_closed_happy',(107,135),scale=.65),
                 ]})

    metadata={'schema_version':2,'license_text':old['license_text'],'collections':collections}
    manifest={'schema_version':2,
        'description':'Offline CC0 space-art bank: friendly aliens, every original planet, extra layered worlds, non-animal visitors and soft slime creatures.',
        'rendering':{'height':60,'palette_colors':64,'resampling':'LANCZOS',
                     'palette_method':'FASTOCTREE','dither':'NONE','pillow_version':'13.0.0'},
        'selection':{'strategy':'weighted-unique-deck-v3',
                     'minimum_collections':2,'minimum_characters':2,
                     'featured':['monster-blue-greeter','monster-green-greeter']},
        'sources':list(sources.values()),'creatures':creatures}
    for name, value in [('manifest.json',manifest),('collection-links.json',metadata)]:
        (art/name).write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

    # Only files owned by this bank are removed; licences no longer in use and
    # animal/bunny sprites cannot remain as accidental selection candidates.
    keep={item['path'] for item in sources.values()} | {c['path'] for c in creatures}
    keep |= {c['license_file'] for c in collections} | {old['license_text']['path']}
    for folder in ['sources','creatures','licenses']:
        for path in (art/folder).rglob('*'):
            if path.is_file() and path.relative_to(art).as_posix() not in keep:
                path.unlink()
    bank._manifest.cache_clear()
    bank._collection_metadata.cache_clear()
    bank._data_uri.cache_clear()
    return bank.rebuild_assets()


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archives',type=Path,required=True)
    print(json.dumps(build(parser.parse_args().archives),indent=2))
