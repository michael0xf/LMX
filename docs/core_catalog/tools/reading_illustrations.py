"""Portable teaching diagrams in the approved cartoon reading style.

Geometry remains code-native and semantically precise.  The shared layout
engine measures fixed-size Nunito Black letters, expands the canvas to the
content, and places separately licensed CC0 creatures in safe whitespace.
"""
from __future__ import annotations

import math

from reading_art_layout import Drawing, INK, PAPER, BLANK, COLORS, STROKES
from reading_art_typography import (
    DESIGN_BODY_SIZE as BODY_SIZE, LINE_HEIGHT, measure_text, wrap_text,
)


def _labels(figure, language):
    labels = figure['labels'][language]
    if not 2 <= len(labels) <= 8 or not all(isinstance(x, str) and x for x in labels):
        raise ValueError('A teaching diagram needs two to eight nonempty labels')
    return labels


def _card_size(label, preferred=190, minimum=130):
    """Allocate a card in authored units, before the shared compact layout."""
    longest = max(measure_text(word, BODY_SIZE) for word in label.split())
    width = math.ceil(max(minimum, longest+32,
                          min(preferred, measure_text(label, BODY_SIZE)+32)))
    lines = wrap_text(label, width-28, BODY_SIZE)
    height = math.ceil(max(56, len(lines)*BODY_SIZE*LINE_HEIGHT+22))
    return width, height


def _pipeline(d, labels):
    d.minimum_scale = 1
    sizes = [_card_size(label) for label in labels]
    count = len(labels)
    if count <= 3 and sum(w for w, _ in sizes)+44*(count-1) <= 650:
        height = max(h for _, h in sizes)
        x = 0
        for index, (label, (width, _)) in enumerate(zip(labels, sizes)):
            if index:
                d.line(x-36, height/2, x-9, height/2, arrow=True, width=5)
            d.label_box(x, 0, width, height, label, COLORS[index % len(COLORS)])
            d.text(x+width/2, height+38, str(index+1), width=60)
            x += width+44
        return
    if count <= 3:
        # A long unbroken technical word increases the card, not every gap.
        width = max(w for w, _ in sizes)
        y = 0
        for index, (label, (_, height)) in enumerate(zip(labels, sizes)):
            if index:
                d.line(width/2, y-40, width/2, y-9, arrow=True, width=5)
            d.label_box(0, y, width, height, label, COLORS[index % len(COLORS)])
            d.text(-30, y+height/2, str(index+1), width=50, middle=True)
            y += height+50
        return
    # A four-step chain continues on a second row; explicit return arrows
    # retain its order while keeping long labels within a reading column.
    width = max(w for w, _ in sizes)
    height = max(h for _, h in sizes)
    positions = []
    for index in range(count):
        row, col = divmod(index, 2)
        col = col if row % 2 == 0 else 1-col
        positions.append((col*(width+58), row*(height+95)))
    for index, ((x, y), (xx, yy)) in enumerate(zip(positions, positions[1:])):
        if y == yy:
            if xx > x:
                d.line(x+width+8, y+height/2, xx-9, yy+height/2, arrow=True, width=5)
            else:
                d.line(x-8, y+height/2, xx+width+9, yy+height/2, arrow=True, width=5)
        else:
            right = x > 0
            outside = x+width+34 if right else x-34
            edge = x+width+8 if right else x-8
            target = xx+width+9 if right else xx-9
            d.path([(edge, y+height/2), (outside, y+height/2),
                    (outside, yy+height/2)], width=5)
            d.line(outside, yy+height/2, target, yy+height/2, arrow=True, width=5)
    for index, ((x, y), label) in enumerate(zip(positions, labels)):
        d.label_box(x, y, width, height, label, COLORS[index % len(COLORS)])
        d.text(x+width/2, y+height+37, str(index+1), width=60)


def _sequence(d, labels):
    d.minimum_scale = 1
    left_w, left_h = _card_size(labels[0], 210)
    right_w, right_h = _card_size(labels[1], 210)
    head_h = max(left_h, right_h)
    messages = [labels[2] if len(labels) > 2 else 'request',
                labels[3] if len(labels) > 3 else 'reply']
    span = max(310, min(420, max(measure_text(t, BODY_SIZE) for t in messages)+32))
    left, right = left_w/2, left_w/2+span
    message_heights = [len(wrap_text(t, span-30, BODY_SIZE))*BODY_SIZE*LINE_HEIGHT
                       for t in messages]
    first = head_h+message_heights[0]+52
    second = first+message_heights[1]+62
    d.label_box(left-left_w/2, 0, left_w, head_h, labels[0], COLORS[0])
    d.label_box(right-right_w/2, 0, right_w, head_h, labels[1], COLORS[2])
    for center in (left, right):
        d.line(center, head_h+8, center, second+37, dash=True, width=3)
    for i, (y, label) in enumerate(zip((first, second), messages)):
        d.text((left+right)/2, y-message_heights[i]/2-15, label,
               width=span-30, middle=True)
        d.line(left+9 if not i else right-9, y,
               right-9 if not i else left+9, y, arrow=True, width=5)


def _tree(d, labels):
    d.minimum_scale = 1
    children = labels[1:]
    sizes = [_card_size(label, 192, 142) for label in children]
    child_h = max(h for _, h in sizes)
    total = sum(w for w, _ in sizes)+28*(len(sizes)-1)
    root_w, root_h = _card_size(labels[0], 240, 175)
    total = max(total, root_w)
    root_x = total/2
    child_y = root_h+82
    positions = []
    x = (total-sum(w for w, _ in sizes)-28*(len(sizes)-1))/2
    for width, _ in sizes:
        positions.append((x, width))
        d.line(root_x, root_h+5, x+width/2, child_y-9, arrow=True, width=5)
        x += width+28
    d.label_box(root_x-root_w/2, 0, root_w, root_h, labels[0], COLORS[0])
    for index, ((x, width), label) in enumerate(zip(positions, children)):
        d.label_box(x, child_y, width, child_h, label, COLORS[(index+1) % len(COLORS)])


def _graph(d, labels):
    count = min(len(labels), 6)
    if count <= 4:
        positions = [(210, 175), (710, 175), (710, 360), (210, 360)][:count]
    else:
        positions = [(155, 175), (460, 175), (765, 175),
                     (765, 365), (460, 365), (155, 365)][:count]
    _relationships(d, labels, positions, [(i, (i+1) % count) for i in range(count)])


def _memory(d, labels, variant):
    xs = [85 + i*63 for i in range(12)]
    fragmented = 'fragment' in variant or 'gap' in variant
    before = [True]*8+[False]*4 if not fragmented else [True,True,False,False]*3
    after = [False]*12 if not fragmented else before
    for row, flags in enumerate((before, after)):
        for i, used in enumerate(flags):
            d.rect(xs[i], 140+155*row, 57, 65, COLORS[3] if used else BLANK, radius=8)
    d.text(460, 120, labels[0], width=720, size=24)
    d.text(460, 255, labels[1], width=720, size=24)
    if fragmented:
        # Three disjoint two-cell holes cannot supply one four-cell block.
        d.rect(332, 386, 246, 42, COLORS[1], radius=8)
        for x in [394, 456, 518]:
            d.line(x, 388, x, 426, width=3)
    else:
        d.line(48, 175, 48, 325, arrow=True)
    d.text(460, 465, labels[-1], width=800, size=24)


def _grid(d, labels, variant):
    pixel = 'pixel' in variant or 'raster' in variant
    tile = 'tile' in variant or 'sprite' in variant
    x0, y0, s = 105, 135, 52
    for row in range(5):
        for col in range(7):
            if tile:
                color = COLORS[0] if col > 4 else COLORS[2]
                if (row, col) in {(1,1),(2,2),(3,1),(4,4)}:
                    color = COLORS[1]
            elif pixel:
                color = COLORS[(col+row) % len(COLORS)] if row == 2 or col == 3 else BLANK
            else:
                color = COLORS[row % len(COLORS)] if col in {1,4} else BLANK
            d.rect(x0+col*s, y0+row*s, s-3, s-3, color, radius=5, width=3)
    d.text(285, 440, labels[1] if tile or pixel else labels[0], width=390, size=24)
    if tile:
        for index, color in enumerate((COLORS[2],COLORS[0],COLORS[1])):
            d.rect(600+index*70, 186, 60, 60, color, radius=7)
        d.text(705, 300, labels[0], width=290, size=24)
    elif pixel:
        for x, color, letter in [(600,COLORS[1],'R'),(680,COLORS[2],'G'),(760,COLORS[0],'B')]:
            d.rect(x, 180, 62, 95, color)
            d.text(x+31, 238, letter, size=28)
        d.text(710, 330, labels[0], width=280, size=24)
    else:
        d.line(490, 250, 565, 250, arrow=True)
        d.label_box(600, 165, 250, 175, labels[1], COLORS[1])


def _axes(d, *, x=95, y=385, width=730, height=250):
    d.axis_count += 1
    d.line(x, y, x+width, y, arrow=True, width=4)
    d.line(x, y, x, y-height, arrow=True, width=4)


def _wave(d, labels, variant):
    _axes(d, y=260, height=135)
    if any(s in variant for s in ('spectrum','frequency_bins','fourier_bins')):
        for i, height in enumerate([0,115,0,0,60,0,0]):
            x=180+i*85
            d.rect(x, 300-height, 42, max(2,height), COLORS[0 if i==1 else 4], radius=4)
        d.text(470, 345, labels[-1], width=650, size=24)
    else:
        sampled = any(s in variant for s in ('sample','pcm','digital'))
        filtered = any(s in variant for s in ('filter','smooth','noise'))
        points=[]
        for i in range(241):
            x=100+i*3
            phase=i/240*4*math.pi
            y=260-85*math.sin(phase)
            if filtered:
                y-=20*math.sin(phase*9)
            points.append((x,y))
        d.path(points, color=COLORS[3] if filtered else INK, width=5)
        if filtered:
            d.path([(100+i*3,260-85*math.sin(i/240*4*math.pi)) for i in range(241)],
                   color='#225f95', width=7)
        if sampled:
            for i in range(0,241,20):
                x,y=points[i]
                d.line(x,260,x,y,color=COLORS[3],width=3)
                d.circle(x,y,8,COLORS[1],width=3)
        if filtered:
            d.line(110,415,175,415,color=COLORS[3],width=7)
            d.text(325,415,labels[0],width=270,size=24,middle=True)
            d.line(500,415,565,415,color='#225f95',width=7)
            d.text(720,415,labels[1],width=275,size=24,middle=True)
            return
        d.text(460, 405, labels[0], width=700, size=24)
    d.text(460, 455, ' · '.join(labels[1:]), width=790, size=24, max_lines=1)


def _plot(d, labels, variant):
    _axes(d)
    integration=any(s in variant for s in ('integr','area','quadrature'))
    optimisation=any(s in variant for s in ('optim','descent','minimum','objective'))
    if integration:
        fn=lambda t: 110+55*math.sin(t*math.pi)
        for i in range(8):
            x=120+i*79
            height=fn((i+.5)/8)
            d.rect(x,385-height,77,height,COLORS[i%3],radius=0,width=2)
        d.path([(120+i*6.3,385-fn(i/100)) for i in range(101)], width=6)
    elif optimisation:
        fn=lambda t: 365-220*(t-.5)**2*4
        d.path([(120+i*6.5,fn(i/100)) for i in range(101)], color='#225f95', width=7)
        ts=[.04,.17,.3,.41,.48]
        for i,t in enumerate(ts):
            x,y=120+650*t,fn(t)
            d.circle(x,y,9,COLORS[3] if i<4 else COLORS[2],width=3)
            if i:
                prev=ts[i-1]
                px,py=120+650*prev,fn(prev)
                dx,dy=x-px,y-py
                length=math.hypot(dx,dy)
                d.line(px+9*dx/length,py+9*dy/length,x-12*dx/length,y-12*dy/length,arrow=True,width=3)
    else:
        d.path([(120+i*6.5,345-1.8*i-30*math.sin(i/17)) for i in range(101)],
               color='#225f95',width=6)
        for i in (0,20,40,60,80,100):
            d.circle(120+i*6.5,345-1.8*i-30*math.sin(i/17),8,COLORS[1],width=3)
    d.text(465, 438, ' · '.join(labels), width=780, size=24, max_lines=2)


def _geometry(d, labels, variant):
    if any(s in variant for s in ('earth','globe','geodes','ellipsoid','longitude','celestial')):
        d.circle(350,270,138,COLORS[0])
        d.ellipse(350, 270, 61, 138)
        d.ellipse(350, 270, 138, 45)
        d.line(350,270,440,178,arrow=True)
        d.circle(440,178,10,COLORS[3],width=3)
        d.text(700,230,labels[0],width=280,size=24)
        d.text(700,335,labels[1],width=280,size=24)
    elif any(s in variant for s in ('spline','bezier','curve')):
        control=[(110,370),(285,100),(615,410),(805,160)]
        d.path(control,color='#62778b',width=3)
        points=[]
        for i in range(101):
            t=i/100
            points.append(tuple(sum(coef*p[axis] for coef,p in zip(
                ((1-t)**3,3*(1-t)**2*t,3*(1-t)*t*t,t**3),control)) for axis in (0,1)))
        d.path(points,color='#225f95',width=7)
        for i,(x,y) in enumerate(control):
            d.circle(x,y,10,COLORS[i],width=3)
        d.text(460,490,' · '.join(labels),width=800,size=23,max_lines=2)
    else:
        for cx in (255,665):
            d.line(cx-120,325,cx+130,325,arrow=True,width=3)
            d.line(cx,390,cx,125,arrow=True,width=3)
        triangle=[(0,0),(95,0),(40,-110)]
        d.path([(255+x,325+y) for x,y in triangle],fill=COLORS[0],close=True)
        angle=-math.pi/4
        rotated=[(665+x*math.cos(angle)-y*math.sin(angle),
                  325+x*math.sin(angle)+y*math.cos(angle)) for x,y in triangle]
        d.path(rotated,fill=COLORS[1],close=True)
        d.line(405,255,500,255,arrow=True)
        d.text(255,440,labels[0],width=330,size=24)
        d.text(665,440,labels[1],width=330,size=24)


def _bytes(d, labels, variant):
    if 'base64' in variant or 'six_bit' in variant:
        for row,(count,width,label) in enumerate(((3,8,labels[0]),(4,6,labels[1]))):
            y=150+160*row
            for i in range(24):
                d.rect(100+i*30,y,27,50,COLORS[(i//width)%4],radius=3,width=2)
            for i in range(count):
                d.text(100+(i*width+width/2)*30-1.5,y+83,f'{width} bit',width=180,size=23)
        d.text(460,120,labels[0],width=760,size=24)
        d.text(460,455,labels[1],width=760,size=24)
    elif any(s in variant for s in ('checksum','crc','hash_avalanche','digest')):
        for row,data in enumerate(('A B C D','A B X D')):
            d.label_box(85,135+155*row,260,80,data,COLORS[0 if row==0 else 4])
            d.line(365,175+155*row,530,175+155*row,arrow=True)
            d.label_box(560,135+155*row,260,80,'101101' if row==0 else '011010',COLORS[1+row])
        d.text(215,445,labels[0],width=350,size=24)
        d.text(690,445,labels[1],width=350,size=24)
    elif any(s in variant for s in ('compress','run_length','repetition')):
        for i,char in enumerate('AAAABBBCC'):
            d.label_box(80+i*84,145,75,70,char,COLORS['ABC'.index(char)])
        d.line(460,235,460,295,arrow=True)
        for i,label in enumerate(('4 × A','3 × B','2 × C')):
            d.label_box(170+i*200,325,180,70,label,COLORS[i])
        d.text(460,455,' · '.join(labels),width=780,size=23,max_lines=2)
    else:
        for row in range(2):
            for i,width in enumerate((150,300,210)):
                x=(90,255,570)[i]
                d.rect(x,145+155*row,width,90,COLORS[(i+row)%len(COLORS)])
                d.text(x+width/2,198+155*row,labels[i % len(labels)],width=width-20,size=22)
        d.line(825,190,825,340,arrow=True,width=5)


def _matrix(d, labels, variant):
    for row in range(3):
        for col in range(3):
            d.rect(110+col*70,145+row*70,62,62,COLORS[row],radius=5,width=3)
            d.text(141+col*70,185+row*70,str((row+col)%3),width=50,size=23)
    d.text(385,270,'×',width=70,size=48)
    for i in range(3):
        d.rect(445,145+i*70,65,62,COLORS[i],radius=5,width=3)
        d.text(477,185+i*70,str(i+1),width=50,size=23)
    d.line(555,250,625,250,arrow=True)
    for i,value in enumerate((8,5,5)):
        d.rect(680,145+i*70,65,62,COLORS[3],radius=5,width=3)
        d.text(712,185+i*70,str(value),width=50,size=23)
    d.text(460,435,' · '.join(labels),width=790,size=24,max_lines=2)


def _neural(d, labels):
    columns=[[(140,160),(140,285),(140,410)],
             [(440,125),(440,225),(440,325),(440,425)],[(755,225),(755,350)]]
    for left,right in zip(columns,columns[1:]):
        for x,y in left:
            for xx,yy in right:
                d.line(x+23,y,xx-23,yy,color='#536f88',width=2)
    for i,nodes in enumerate(columns):
        for x,y in nodes:
            d.circle(x,y,23,COLORS[i],width=4)
    for x,label in zip((140,440,755),(labels[0],labels[1],labels[-1])):
        d.text(x,520,label,width=270,size=21,max_lines=1)
    if len(labels)>3:
        d.text(620,120,labels[2],width=230,size=21,max_lines=1)


def _feedback(d, labels):
    labels=(labels+['measurement','target','error'])[:6]
    d.circle(145,230,32,COLORS[1])
    d.text(145,240,'−',width=40,size=28)
    d.label_box(280,180,230,100,labels[1],COLORS[0])
    d.label_box(630,180,230,100,labels[2],COLORS[2])
    d.line(50,230,105,230,arrow=True)
    d.line(183,230,263,230,arrow=True)
    d.line(527,230,613,230,arrow=True)
    d.path([(745,290),(745,385),(580,385)],width=5)
    d.line(615,385,580,385,arrow=True,width=5)
    d.label_box(350,340,220,85,labels[3],COLORS[3])
    d.path([(338,385),(145,385),(145,272)],width=5)
    d.line(145,310,145,272,arrow=True,width=5)
    d.text(145,145,labels[0],width=230,size=23)
    d.text(225,190,labels[4],width=100,size=19)


def _clusters(d, labels):
    _axes(d)
    distant=[(170,175),(230,215),(195,290),(290,330),(690,155),(765,210),(735,345)]
    nearest=[(470,210),(515,260),(570,210)]
    query=(520,210)
    for x,y in distant:
        d.circle(x,y,10,COLORS[0],width=3)
    for x,y in nearest:
        d.line(*query,x,y,color='#4e705f',width=2,dash=True)
        d.circle(x,y,11,COLORS[2],width=4)
    d.circle(*query,13,COLORS[3],width=4)
    d.text(230,135,labels[0],width=240,size=22)
    d.text(520,155,labels[1],width=220,size=22)
    d.text(540,325,labels[2],width=270,size=22)
    d.text(460,446,'schematic · not measured data',width=750,size=21)


def _relationships(d, labels, positions, edges):
    """Explicit dependencies, never an arbitrary decorative cycle."""
    d.minimum_scale = 1
    sizes = [_card_size(label, 180, 132) for label in labels]
    columns = sorted({x for x, _ in positions})
    column_widths = {x: max(size[0] for size, position in zip(sizes, positions)
                           if position[0] == x) for x in columns}
    centers = {}
    cursor = 0
    for x in columns:
        centers[x] = cursor+column_widths[x]/2
        cursor += column_widths[x]+46
    # Preserve the authored vertical order and relative branch positions.
    # Only occupied nodes in the same column determine the required spacing.
    vertical = .62
    for i, ((x, y), (_, h)) in enumerate(zip(positions, sizes)):
        for (xx, yy), (_, hh) in zip(positions[i+1:], sizes[i+1:]):
            if x == xx and y != yy:
                vertical = max(vertical, ((h+hh)/2+35)/abs(yy-y))
    top = min(y for _, y in positions)
    positions = [(centers[x], (y-top)*vertical) for x, y in positions]
    for first, second in edges:
        x,y=positions[first]
        xx,yy=positions[second]
        dx,dy=xx-x,yy-y
        distance = math.hypot(dx, dy)
        def boundary(index):
            width, height = sizes[index]
            return min(width/2/abs(dx) if dx else math.inf,
                       height/2/abs(dy) if dy else math.inf)
        a, b = boundary(first), boundary(second)
        d.line(x+dx*(a+8/distance), y+dy*(a+8/distance),
               xx-dx*(b+11/distance), yy-dy*(b+11/distance), arrow=True, width=4.5)
    for i,((x,y),label,(width,height)) in enumerate(zip(positions,labels,sizes)):
        d.label_box(x-width/2,y-height/2,width,height,label,COLORS[i%len(COLORS)])
    return positions, sizes


def _shared_bus(d, labels):
    d.line(100,330,820,330,width=11,color='#225f95')
    # Labels specify sensor, medium, controller and actuator, not a chain.
    for index,(x,label) in enumerate(zip((160,460,760),(labels[0],labels[2],labels[3]))):
        d.label_box(x-110,140,220,95,label,COLORS[index])
        d.line(x,240,x,330,width=5)
        d.circle(x,330,9,COLORS[index],width=3)
    d.text(460,410,labels[1],width=700,size=27)


def _lost_update(d, labels):
    d.text(205,125,labels[0],width=300,size=24)
    d.text(715,125,labels[1],width=300,size=24)
    d.label_box(360,150,200,70,'value = 5',COLORS[1])
    d.label_box(95,240,220,60,'read 5 → 6',COLORS[0])
    d.label_box(605,240,220,60,'read 5 → 6',COLORS[3])
    d.line(360,190,225,227,arrow=True,width=4)
    d.line(560,190,695,227,arrow=True,width=4)
    d.line(225,313,370,355,arrow=True,width=4)
    d.line(695,313,550,355,arrow=True,width=4)
    d.label_box(360,350,200,65,'value = 6',COLORS[3])
    d.text(460,470,labels[2]+' · '+labels[3],width=800,size=23)


def _unicode_grapheme(d, labels):
    for x,char,code,color in ((180,'e','U+0065',COLORS[0]),(450,'◌́','U+0301',COLORS[1])):
        d.rect(x-90,160,180,125,color)
        d.text(x,240,char,size=67,width=150)
        d.text(x,330,code,size=25,width=200)
    d.text(315,236,'+',size=52,width=60)
    d.line(560,225,645,225,arrow=True)
    d.rect(680,160,150,125,COLORS[2])
    d.text(755,240,'é',size=67,width=120)
    for x,label in zip((180,450,755),labels):
        d.text(x,405,label,width=245,size=24)


def _array(d, labels):
    for i in range(8):
        x=105+i*88
        d.rect(x,205,80,85,COLORS[1] if i==3 else COLORS[0],radius=8)
        d.text(x+40,180,str(i),width=75,size=28)
        d.text(x+40,259,str((i+1)*10),width=75,size=26)
    d.line(409,380,409,310,arrow=True)
    d.text(460,435,labels[0]+' · '+labels[1],width=750,size=26)
    d.text(460,125,'index',width=300,size=23)


def _table(d, labels, variant):
    if variant=='sql_table':
        cells=[['item','stock'],['apple','3'],['pear','0'],['plum','7']]
    elif variant=='scientific_dimensions':
        cells=[['time / position','x = 0','x = 1'],['t = 0','12 °C','14 °C'],
               ['t = 1','13 °C','15 °C'],['t = 2','14 °C','16 °C']]
    else:
        cells=[['','A','B','C'],['1','price','count','total'],['2','4','3','= A2 × B2'],
               ['3','2','5','= A3 × B3']]
    width=720/len(cells[0])
    for row,values in enumerate(cells):
        for col,value in enumerate(values):
            color=COLORS[0] if row==0 else COLORS[2] if variant=='sql_table' and row in (1,3) else BLANK
            d.label_box(100+col*width,135+row*65,width-5,60,value,color)
    d.text(460,440,' · '.join(labels),width=790,size=24,max_lines=2)


def _chunks(d, labels):
    for row in range(4):
        for col in range(8):
            color=COLORS[((row//2)*4+col//2)%len(COLORS)]
            d.rect(160+col*65,145+row*55,60,50,color,radius=4,width=2)
    for row in (0,2):
        for col in (0,2,4,6):
            d.rect(156+col*65,141+row*55,129,109,'none',radius=6,width=4)
    d.rect(353,134,64,233,'none',radius=4,stroke='#a23547',width=7)
    d.text(460,435,' · '.join(labels),width=780,size=24,max_lines=2)


def _pdf(d, labels):
    d.rect(245,112,365,315,BLANK,radius=8,width=4)
    d.text(425,166,'A page',width=300,size=27)
    d.line(280,195,560,195,width=4)
    d.line(280,214,475,214,width=4)
    d.path([(300,365),(340,265),(390,365)],color='#225f95',width=7)
    for row in range(4):
        for col in range(4):
            d.rect(430+col*32,265+row*32,30,30,COLORS[(row+col)%len(COLORS)],radius=1,width=1)
    d.text(115,165,labels[0],width=200,size=24)
    d.line(190,163,255,163,arrow=True,width=3)
    d.text(120,315,labels[1],width=210,size=24)
    d.line(205,325,280,325,arrow=True,width=3)
    d.text(750,320,labels[2],width=240,size=24)
    d.line(640,320,575,320,arrow=True,width=3)


def _stream(d, labels):
    for row in range(2):
        for i in range(12):
            d.rect(105+i*59,145+row*170,55,66,COLORS[0 if i<5 else 1],radius=4,width=2)
    d.rect(99,138,296,80,'none',radius=4,width=5)
    d.rect(398,138,415,80,'none',radius=4,width=5)
    for x,w in ((99,178),(280,296),(579,234)):
        d.rect(x,308,w,80,'none',radius=4,width=5)
    d.text(250,125,labels[0],width=280,size=24)
    d.text(600,125,labels[1],width=380,size=24)
    d.text(460,450,labels[2],width=750,size=25)


def _checksum(d, labels):
    d.minimum_scale = 1
    cell_width, step, cell_height = 46, 52, 56
    bit_width = step*5+cell_width
    result_x, result_width = bit_width+66, 150
    for row,bits in enumerate(('010010','010110')):
        y = row*150
        for i,bit in enumerate(bits):
            d.label_box(i*step,y,cell_width,cell_height,bit,
                        COLORS[3] if row and i==3 else COLORS[0])
        d.line(bit_width+9,y+cell_height/2,result_x-10,y+cell_height/2,arrow=True,width=5)
        d.label_box(result_x,y,result_width,cell_height,
                    '101101' if row==0 else '011010',COLORS[1+row])
    d.text(bit_width/2,-30,labels[0],width=bit_width)
    d.text(bit_width/2,250,labels[1],width=bit_width)
    d.text(result_x+result_width/2,250,labels[-1],width=205)
    d.text((result_x+result_width)/2,340,'illustrative checksum values',width=600)


def _raster_coverage(d, labels):
    for row in range(5):
        for col in range(7):
            d.rect(270+col*65,135+row*54,62,51,
                   COLORS[0] if col < row else COLORS[1] if col == row else BLANK,
                   radius=2,width=2)
    d.line(270,135,595,405,color='#a23547',width=7)
    d.text(135,235,labels[0],width=210,size=24)
    d.line(220,235,360,235,arrow=True,width=3)
    d.text(510,460,labels[1],width=650,size=25)


def _depth_overlap(d, labels):
    d.minimum_scale = .8
    d.rect(250,95,350,260,COLORS[0],radius=12)
    d.path([(420,210),(800,210),(610,520)],fill=COLORS[1],close=True)
    # The rear label stays above the overlap; the front label has an ample
    # band inside the widening triangle.  Both use fixed-size two-line text.
    d.text(395,150,labels[1],width=250,middle=True)
    d.text(610,264,labels[0],width=260,middle=True)
    d.circle(115,345,24,COLORS[3])
    d.line(145,345,420,290,arrow=True,width=3,dash=True)
    d.text(120,415,labels[2],width=200,size=24)


def _collision_bounds(d, labels):
    d.rect(160,145,330,240,'none',radius=5,stroke='#225f95',width=5)
    d.rect(425,190,330,240,'none',radius=5,stroke='#9b541f',width=5)
    d.path([(185,165),(465,165),(190,365)],fill=COLORS[0],close=True)
    d.path([(735,210),(735,405),(455,405)],fill=COLORS[1],close=True)
    d.text(325,120,labels[0],width=300,size=23)
    d.text(615,165,labels[1],width=300,size=23)
    d.text(460,475,labels[2],width=700,size=23)


def _baseline(d, labels):
    d.line(160,335,775,335,color='#a23547',width=4)
    d.text(405,335,'Ag',width=450,size=172)
    d.line(260,395,580,395,arrow=True,width=4)
    d.line(260,380,260,410,width=3)
    d.text(420,440,labels[2],width=380,size=24)
    d.text(770,300,labels[0],width=240,size=24)
    d.text(190,175,labels[1],width=220,size=24)


def _stereo(d, labels):
    for frame in range(4):
        x=95+frame*185
        d.rect(x-5,155,176,170,'none',radius=10,width=4)
        for channel in range(2):
            d.label_box(x+channel*85,185,78,100,('L' if not channel else 'R')+str(frame),COLORS[channel])
        d.text(x+80,360,str(frame),width=165,size=24)
    d.text(460,430,' · '.join(labels),width=780,size=24,max_lines=2)


def _envelope(d, labels):
    _axes(d,y=380,height=260)
    points=[(100,380),(200,145),(295,230),(620,230),(810,380)]
    d.path(points,fill=COLORS[0],color='#225f95',width=6)
    d.text(200,425,labels[0],width=220,size=24)
    d.text(465,425,labels[1],width=220,size=24)
    d.text(745,425,labels[2],width=220,size=24)


def _fourier(d, labels, spectrum=False):
    if spectrum:
        _axes(d)
        for frequency,amplitude,color in ((1,34,COLORS[0]),(3,14,COLORS[3])):
            x=95+200*frequency
            height=6*amplitude
            d.rect(x-27.5,385-height,55,height,color,radius=4)
        d.text(295,423,'f₀',width=100,size=25)
        d.text(695,423,'3 f₀',width=120,size=25)
        d.text(460,475,' · '.join(labels),width=760,size=22,max_lines=1)
        return
    for row,(frequency,amplitude,color) in enumerate(((1,34,COLORS[0]),(3,14,COLORS[3]),(0,1,COLORS[3]))):
        center=155+row*120
        d.line(230,center,830,center,width=2,color='#536f88')
        points=[]
        for i in range(241):
            phase=i/240*4*math.pi
            value=amplitude*math.sin(phase*frequency) if frequency else 34*math.sin(phase)+14*math.sin(3*phase)
            points.append((230+i*2.5,center-value))
        d.path(points,color=color,width=6)
        d.text(120,center+7,labels[row],width=190,size=24,middle=True)


def _modem(d, labels):
    for row,frequency in enumerate((2,5)):
        center=175+row*145
        d.line(250,center,815,center,width=2,color='#62778b')
        clean=[(250+i*2.3,center-35*math.sin(i/240*frequency*2*math.pi)) for i in range(241)]
        noisy=[(x,y+9*math.sin(i*1.73)) for i,(x,y) in enumerate(clean)]
        d.path(noisy,color='#465f76',width=3)
        d.path(clean,color=COLORS[row],width=6)
        d.text(125,center,labels[row],width=210,size=23,middle=True)
    d.text(460,450,labels[2],width=700,size=24)


def _float_spacing(d, labels):
    # A toy binary floating-point format, with the same precision in two binades.
    for row,step in enumerate((38,76)):
        y=205+row*150
        d.line(260,y,820,y,arrow=True,width=4)
        for i in range(0,int(520/step)+1):
            d.circle(280+i*step,y,7,COLORS[row],width=2)
        d.text(130,y,labels[row],width=220,size=23,middle=True)
    d.text(490,450,labels[2],width=720,size=23)


def _bigint(d, labels):
    for row,values in enumerate((('01','99'),('00','01'),('02','00'))):
        for col,value in enumerate(values):
            d.label_box(350+col*180,130+row*100,160,70,value,COLORS[col])
    d.line(315,315,715,315,width=5)
    d.text(285,270,'+',width=60,size=42)
    d.text(430,115,labels[1],width=170,size=21)
    d.text(610,115,labels[0],width=170,size=21)
    d.line(540,235,485,175,arrow=True,width=4)
    d.text(200,180,labels[2],width=220,size=23)
    d.text(460,465,'base 100 · 199 + 1 = 200',width=770,size=24)


def _trig(d, labels):
    cx,cy,r=420,275,145
    d.circle(cx,cy,r,'none',width=4)
    d.line(cx-r-60,cy,cx+r+110,cy,arrow=True,width=3)
    d.line(cx,cy+r+30,cx,cy-r-45,arrow=True,width=3)
    angle=math.pi/3
    x,y=cx+r*math.cos(angle),cy-r*math.sin(angle)
    d.line(cx,cy,x,y,width=6,color='#225f95')
    d.line(cx,cy,x,cy,width=7,color=COLORS[3])
    d.line(x,cy,x,y,width=7,color=COLORS[2])
    # A full 28 px word does not fit inside this small angle.  Show the exact
    # arc and its matching legend below the circle, leaving the radius clear.
    d.path([(cx+42*math.cos(angle*i/24), cy-42*math.sin(angle*i/24))
            for i in range(25)], color=COLORS[1], width=4)
    for index, (label, color) in enumerate(zip(labels, (COLORS[1], COLORS[3], COLORS[2]))):
        legend_y=cy+r+100+index*62
        d.line(cx-115,legend_y,cx-70,legend_y,color=color,width=4)
        d.text(cx+20,legend_y,label,width=200,middle=True)
    d.circle(x,y,8,COLORS[1],width=3)


def _special_plot(d, labels, variant):
    _axes(d)
    if variant=='exponential_growth':
        pts=[(120+i*6.5,375-10*math.exp(i/32)) for i in range(101)]
        d.path(pts,color='#225f95',width=7)
    elif variant=='spline_local_basis':
        # Three overlapping compact-support, piecewise linear B-spline bases.
        for i in range(3):
            x=135+i*160
            d.path([(x,385),(x+160,170),(x+320,385)],color=COLORS[i],width=7)
    elif variant=='fit_residuals':
        fn=lambda x: 375-.29*(x-110)
        d.line(115,fn(115),800,fn(800),color='#225f95',width=6)
        for i,delta in enumerate((25,-30,18,38,-24,14,-15)):
            x=160+i*95
            d.line(x,fn(x),x,fn(x)+delta,color='#a23547',width=4)
            d.circle(x,fn(x)+delta,8,COLORS[1],width=3)
    else:
        fn=lambda t: 340-145*math.exp(-((t-.65)/.14)**2)-45*t
        d.path([(120+i*6.5,fn(i/100)) for i in range(101)],color='#225f95',width=6)
        ts=[0,.18,.35,.48,.55,.60,.65,.70,.75,.82,1]
        for t in ts:
            d.circle(120+650*t,fn(t),7,COLORS[1],width=3)
    d.text(460,440,' · '.join(labels),width=790,size=23,max_lines=2)


def _sampling(d, labels):
    def radical_inverse(i,base):
        value,denom=0,1
        while i:
            i,digit=divmod(i,base)
            denom*=base
            value+=digit/denom
        return value
    for panel in range(2):
        x=95+panel*445
        d.rect(x,145,290,250,BLANK,radius=3,width=4)
        for i in range(1,31):
            if panel:
                xx,yy=radical_inverse(i,2),radical_inverse(i,3)
            else:
                xx=((i*8121+28411)%134456)/134456
                yy=((i*i*28411+8121)%134456)/134456
            d.circle(x+14+xx*262,159+yy*222,5,COLORS[panel],width=2)
        d.text(x+145,445,labels[panel],width=365,size=23)


def _geodesic(d, labels):
    d.circle(430,270,145,COLORS[0])
    first=(430+145*math.cos(-2.5),270+145*math.sin(-2.5))
    last=(430+145*math.cos(-.4),270+145*math.sin(-.4))
    d.line(*first,*last,dash=True,color='#50677d',width=3)
    d.path([(430+145*math.cos(-2.5+2.1*i/80),270+145*math.sin(-2.5+2.1*i/80))
            for i in range(81)],color='#a23547',width=8)
    for x,y in (first,last): d.circle(x,y,9,COLORS[1],width=3)
    d.text(175,205,labels[0],width=200,size=24)
    d.text(710,220,labels[1],width=200,size=24)
    d.text(450,455,labels[2],width=750,size=24)


def _sky(d, labels):
    d.line(125,365,815,365,width=6)
    d.circle(340,365,15,COLORS[2],width=4)
    d.line(340,365,690,160,arrow=True,width=5)
    d.circle(710,148,16,COLORS[1],width=4)
    d.text(340,425,labels[0],width=220,size=24)
    d.text(705,417,labels[1],width=220,size=24)
    d.text(725,110,labels[2],width=250,size=24)
    d.path([(430+0,365),(426,340),(415,316)],color=COLORS[3],width=5)


def _spatial(d, labels):
    for row in range(4):
        for col in range(6):
            d.rect(170+col*95,135+row*65,91,61,BLANK,radius=2,width=2)
    for x,y in ((205,174),(360,210),(530,172),(675,345),(445,260),(580,310)):
        d.circle(x,y,8,COLORS[3],width=3)
    d.rect(360,200,190,130,'none',radius=2,stroke='#a23547',width=6)
    d.text(460,445,' · '.join(labels),width=750,size=24)


def _fields(d, labels):
    d.minimum_scale = 1
    sizes = [_card_size(label, 195, 115) for label in labels]
    height = max(h for _, h in sizes)+16
    x=0
    for i,(width,_) in enumerate(sizes):
        d.label_box(x,0,width,height,labels[i],COLORS[i % len(COLORS)])
        x+=width+9
    d.line(2,height+46,x-11,height+46,arrow=True,width=4)
    d.text((x-9)/2,height+91,'record',width=x-9)


def _sprite_atlas(d, labels):
    for row in range(2):
        for col in range(4):
            x,y=115+col*130,150+row*125
            d.rect(x,y,120,115,COLORS[(row+col)%3],radius=4,width=3)
            cx,cy=x+60,y+45
            d.circle(cx,cy,17,COLORS[1],width=3)
            d.line(cx,cy+18,cx,y+82,width=6)
            phase=(col-1.5)*9
            d.line(cx,y+81,cx-20,y+99+phase/2,width=5)
            d.line(cx,y+81,cx+20,y+99-phase/2,width=5)
    d.rect(240,145,130,125,'none',radius=5,stroke='#a23547',width=6)
    d.text(750,245,labels[0],width=230,size=24)
    d.path([(650,230),(650,120),(305,120)],width=4)
    d.line(305,120,305,140,arrow=True,width=4)
    d.text(380,450,labels[1],width=550,size=24)


def _barcode(d, labels):
    for row in range(9):
        for col in range(9):
            fill=INK if (row*7+col*11+row*col)%5<3 else '#ffffff'
            d.rect(125+col*28,125+row*28,26,26,fill,radius=0,width=0)
    d.rect(120,120,260,260,'none',radius=0,width=4)
    d.rect(232,232,37,37,'none',radius=0,stroke='#a23547',width=4)
    d.line(290,250,570,250,arrow=True,width=4)
    d.rect(620,190,100,100,'#ffffff',radius=0,width=5)
    d.text(670,340,labels[0],width=280,size=24)
    d.text(250,435,labels[1],width=350,size=24)


def _media_timeline(d, labels):
    for row in range(2):
        y=160+row*145
        d.text(115,y+35,labels[row],width=190,size=24,middle=True)
        count=6 if row==0 else 3
        width=570/count
        for i in range(count):
            d.rect(230+i*width,y,width-5,68,COLORS[row],radius=7,width=3)
            d.text(230+(i+.5)*width,y+43,str(i),width=width-15,size=23)
    for x in (230,420,610,800):
        d.line(x,130,x,405,dash=True,color='#50677d',width=3)
    d.line(230,415,825,415,arrow=True,width=4)
    d.text(510,120,labels[2],width=550,size=24)
    d.text(460,470,labels[3],width=700,size=24)


def _prng(d, labels):
    positions=[(150,165),(440,165),(770,300),(440,425),(440,300)]
    edges=[(0,1),(1,4),(4,2),(4,3)]
    positions,sizes=_relationships(d,labels+['step'],positions,edges)
    sx,sy=positions[3]
    tx,ty=positions[1]
    start=sx-sizes[3][0]/2-8
    end=tx-sizes[1][0]/2-11
    outside=min(start,end)-28
    d.path([(start,sy),(outside,sy),(outside,ty)],width=3)
    d.line(outside,ty,end,ty,arrow=True,width=3)


def _scene(d, labels, scene):
    """Render authored semantic primitives with the shared measured style.

    Reference coordinates make the relationships reviewable in the source;
    they do not impose an output canvas or a text scaling factor.  Language
    content stays in the figure's bilingual labels array.
    """
    def fill(value):
        if isinstance(value, int) and 0 <= value < len(COLORS):
            return COLORS[value]
        if value in {'blank', 'none', 'ink'}:
            return {'blank': BLANK, 'none': 'none', 'ink': INK}[value]
        raise ValueError('Unsupported scene palette colour: ' + repr(value))

    for item in scene['elements']:
        op = item.get('op', item.get('type'))
        if op in {'box', 'text'}:
            if 'label' in item:
                value = labels[item['label']]
            else:
                value = str(item['value'])
            if op == 'box':
                d.label_box(item['x'], item['y'], item['w'], item['h'],
                            value, fill(item.get('fill', 0)))
            else:
                d.text(item['x'], item['y'], value, width=item.get('width', 200),
                       size=item.get('size', BODY_SIZE),
                       max_lines=item.get('max_lines', 3),
                       middle=item.get('middle', False))
        elif op in {'line', 'arrow'}:
            d.line(item['x1'], item['y1'], item['x2'], item['y2'],
                   arrow=op == 'arrow' or item.get('arrow', False),
                   color=fill(item.get('color', 'ink')),
                   width=item.get('width', 5), dash=item.get('dash', False))
        elif op == 'rect':
            d.rect(item['x'], item['y'], item['w'], item['h'],
                   fill(item.get('fill', 'blank')),
                   radius=item.get('radius', 12), width=item.get('width', 4),
                   stroke=fill(item.get('color', 'ink')))
        elif op == 'circle':
            d.circle(item['x'], item['y'], item['r'],
                     fill(item.get('fill', 0)), width=item.get('width', 4))
        elif op == 'path':
            d.path(item['points'], color=fill(item.get('color', 'ink')),
                   width=item.get('width', 5), fill=fill(item.get('fill', 'none')),
                   close=item.get('close', False))
        else:
            raise ValueError('Unknown reading scene operation: ' + str(op))


def _draw_figure(figure, language, *, seed=None, creature_count=None):
    """Return a portable SVG for one authored figure specification."""
    if language not in {'ru','en'}:
        raise ValueError('Expected ru or en')
    labels=_labels(figure,language)
    variant=figure.get('variant','')
    kind=figure['kind']
    d=Drawing(figure['title'][language],figure['caption'][language],kind,
              seed=seed or variant, creature_count=creature_count)
    relationships={
        'hash_collision': ([(140,170),(140,360),(460,265),(770,170),(770,360)],[(0,2),(1,2),(2,3),(2,4)]),
        'threads_lock_order': ([(150,155),(465,265),(770,265),(150,375)],[(0,1),(3,1),(1,2)]),
        'event_dispatch': ([(150,135),(150,270),(150,405),(465,270),(770,270)],[(0,3),(1,3),(2,3),(3,4)]),
        'shared_document_leaves': ([(150,155),(150,375),(770,265),(465,120)],[(0,2),(1,2),(3,2)]),
        'spreadsheet_dependencies': ([(140,150),(140,370),(450,260),(760,130),(760,370)],[(0,2),(1,2),(2,4),(3,4)]),
        'document_references': ([(180,150),(180,375),(730,150),(730,375)],[(0,2),(0,3),(1,2),(1,3)]),
        'mqtt_broker': ([(150,260),(465,260),(770,130),(770,260),(770,390)],[(0,1),(1,2),(1,3),(1,4)]),
        'geodata_shape_attributes': ([(150,265),(465,265),(770,150),(770,375)],[(0,1),(1,2),(1,3)]),
        'sensor_fusion_inputs': ([(160,135),(160,270),(160,405),(720,270)],[(0,3),(1,3),(2,3)]),
        'kalman_cycle': ([(150,150),(460,150),(460,380),(770,265)],[(0,1),(1,3),(2,3)]),
        'geodesic_inverse': ([(150,150),(150,380),(460,265),(770,265)],[(0,2),(1,2),(2,3)]),
        'orbit_prediction': ([(150,150),(460,265),(150,380),(770,265)],[(0,1),(2,1),(1,3)]),
        'sprite_animation': ([(150,150),(460,150),(460,380),(770,265)],[(0,1),(1,3),(2,3)]),
        'checksum_compare': ([(150,265),(460,150),(460,380),(770,265)],[(0,1),(0,2),(1,3),(2,3)]),
        'authenticated_encryption': ([(150,150),(150,380),(460,265),(770,265)],[(0,2),(1,2),(2,3)]),
    }
    if kind == 'scene':
        _scene(d, labels, figure['scene'])
    elif variant in relationships:
        _relationships(d,labels,*relationships[variant])
    elif variant=='threads_lost_update': _lost_update(d,labels)
    elif variant=='fieldbus_shared_line': _shared_bus(d,labels)
    elif variant=='unicode_grapheme': _unicode_grapheme(d,labels)
    elif variant=='array_index': _array(d,labels)
    elif variant in {'sql_table','spreadsheet_cells','scientific_dimensions'}: _table(d,labels,variant)
    elif variant=='scientific_chunks': _chunks(d,labels)
    elif variant=='pdf_layers': _pdf(d,labels)
    elif variant=='tcp_framing': _stream(d,labels)
    elif variant=='checksum_corruption': _checksum(d,labels)
    elif variant=='vector_shape_grid': _raster_coverage(d,labels)
    elif variant=='depth_overlap': _depth_overlap(d,labels)
    elif variant=='collision_bounds': _collision_bounds(d,labels)
    elif variant=='font_baseline': _baseline(d,labels)
    elif variant=='stereo_interleaved': _stereo(d,labels)
    elif variant=='synth_envelope': _envelope(d,labels)
    elif variant=='fourier_components': _fourier(d,labels)
    elif variant=='fourier_spectrum': _fourier(d,labels,spectrum=True)
    elif variant=='modem_symbols': _modem(d,labels)
    elif variant=='floating_spacing': _float_spacing(d,labels)
    elif variant=='bigint_limbs': _bigint(d,labels)
    elif variant=='trig_circle': _trig(d,labels)
    elif variant in {'exponential_growth','spline_local_basis','fit_residuals',
                     'adaptive_quadrature','ode_step_sizes'}: _special_plot(d,labels,variant)
    elif variant=='sampling_coverage': _sampling(d,labels)
    elif variant=='earth_geodesic': _geodesic(d,labels)
    elif variant=='observer_sky': _sky(d,labels)
    elif variant=='spatial_cells': _spatial(d,labels)
    elif variant=='sprite_atlas': _sprite_atlas(d,labels)
    elif variant=='barcode_modules': _barcode(d,labels)
    elif variant=='media_timeline': _media_timeline(d,labels)
    elif variant=='prng_state': _prng(d,labels)
    elif variant in {'floating_fields','binary_fields','fieldbus_frame','encrypted_message_parts'}: _fields(d,labels)
    elif any(s in variant for s in ('neural_layers','network_layers','neuron_layers')):
        _neural(d,labels)
    elif any(s in variant for s in ('pid_loop','feedback_loop','control_loop')):
        _feedback(d,labels)
    elif any(s in variant for s in ('embedding_points','embedding_clusters')):
        _clusters(d,labels)
    elif kind=='pipeline': _pipeline(d,labels)
    elif kind=='sequence': _sequence(d,labels)
    elif kind=='tree': _tree(d,labels)
    elif kind=='graph': _graph(d,labels)
    elif kind=='memory': _memory(d,labels,variant)
    elif kind=='grid': _grid(d,labels,variant)
    elif kind=='wave': _wave(d,labels,variant)
    elif kind=='plot': _plot(d,labels,variant)
    elif kind=='geometry': _geometry(d,labels,variant)
    elif kind=='bytes': _bytes(d,labels,variant)
    elif kind=='matrix': _matrix(d,labels,variant)
    else: raise ValueError('Unknown illustration kind: '+kind)
    return d


def render_figure(figure, language, *, seed=None, creature_count=None):
    """Return one self-contained SVG at its measured, unscaled text size."""
    return _draw_figure(figure, language, seed=seed,
                        creature_count=creature_count).finish()


def render_figure_with_report(figure, language, *, seed=None, creature_count=None):
    """Return (SVG, bounds report) for page generation and layout verification."""
    drawing = _draw_figure(figure, language, seed=seed, creature_count=creature_count)
    svg = drawing.finish()
    return svg, drawing.report
