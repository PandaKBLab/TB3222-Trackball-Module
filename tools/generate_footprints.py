#!/usr/bin/env python3
"""Generate host-board land patterns from the public module interface only.
SPDX-License-Identifier: Apache-2.0
No internal module circuitry, component placements or copper routing is used.
"""
import json
import math
from pathlib import Path
import uuid
from clearance_geometry import cutouts, silk

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / 'hardware/interface.json').read_text(encoding='utf-8'))
VARIANTS = [('TB3222_Castellated_17x17mm', True, False, False),
            ('TB3222_Castellated_M1p4_17x17mm', True, True, False),
            ('TB3222_M1p4_17x17mm', False, True, False),
            ('TB3222_Castellated_M1p4_LensSlot_17x17mm', True, True, True)]

def mm(v):
    return round(v / 0.0254, 6)

def uid(name):
    return uuid.uuid5(uuid.NAMESPACE_URL, 'https://github.com/PandaKBLab/TB3222-Trackball-Module/' + name).hex[:16]

def design_description(slot):
    return 'TB3222 PAW3222LU-TJDU host footprint; '+('B: one connected lens/passive/FPC cutout, central 9.5x7.9 mm, R0.5, FPC extension 0.4 mm' if slot else 'A: three lens-post slots, 2x 2.0x2.4 mm and 1x 2.5x2.9 mm; central substrate retained')

def kicad(name, pads, holes, slot=False):
    lines = [f'(footprint "{name}"', '  (version 20241229)', '  (generator "tb3222_public_interface")',
             '  (layer "F.Cu")',
             f'  (descr "{design_description(slot)}; sensor face up, FPC at bottom; module PCB 1mm")',
             '  (tags "TB3222 PAW3222LU-TJDU trackball module")',
             '  (attr smd)' if pads else '  (attr through_hole)',
             '  (fp_text reference "REF**" (at 0 -10) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15))))',
             f'  (fp_text value "{name}" (at 0 10.4) (layer "F.Fab") (effects (font (size 0.8 0.8) (thickness 0.12))))']
    # Rounded 17mm body, R1; fabrication outline is not a PCB cutout.
    for a,b in [((-7.5,-8.5),(7.5,-8.5)),((8.5,-7.5),(8.5,7.5)),((7.5,8.5),(-7.5,8.5)),((-8.5,7.5),(-8.5,-7.5))]:
        lines.append(f'  (fp_line (start {a[0]} {a[1]}) (end {b[0]} {b[1]}) (stroke (width 0.1) (type default)) (layer "F.Fab"))')
    for start,mid,end in [((7.5,-8.5),(8.207107,-8.207107),(8.5,-7.5)),((8.5,7.5),(8.207107,8.207107),(7.5,8.5)),((-7.5,8.5),(-8.207107,8.207107),(-8.5,7.5)),((-8.5,-7.5),(-8.207107,-8.207107),(-7.5,-8.5))]:
        lines.append(f'  (fp_arc (start {start[0]} {start[1]}) (mid {mid[0]} {mid[1]}) (end {end[0]} {end[1]}) (stroke (width 0.1) (type default)) (layer "F.Fab"))')
    courtyard_bottom=9.5 if slot else 9
    lines += [f'  (fp_rect (start -10 -9) (end 10 {courtyard_bottom}) (stroke (width 0.05) (type default)) (fill none) (layer "F.CrtYd"))',
              '  (fp_line (start -8 -8.8) (end 8 -8.8) (stroke (width 0.12) (type default)) (layer "F.SilkS"))',
              '  (fp_text user "FPC / 1 -> 6" (at 0 7.4) (layer "F.Fab") (effects (font (size 0.7 0.7) (thickness 0.1))))',
              '  (fp_text user "SENSOR FACE UP" (at 0 0) (layer "F.Fab") (effects (font (size 0.7 0.7) (thickness 0.1))))']
    bottom_ranges=[(-8,DATA['host_window']['fpc_zone_bounds'][0]-8.5-.36),(DATA['host_window']['fpc_zone_bounds'][2]-8.5+.36,8)] if slot else [(-8,8)]
    for a,b in bottom_ranges:lines.append(f'  (fp_line (start {a:.6f} 8.8) (end {b:.6f} 8.8) (stroke (width 0.12) (type default)) (layer "F.SilkS"))')
    if pads:
        lines.append('  (fp_circle (center -10.3 6.35) (end -10.1 6.35) (stroke (width 0.12) (type default)) (fill solid) (layer "F.SilkS"))')
        for p in DATA['pins']:
            y = round(p['edge_y'] - 8.5, 2)
            for x in [-8.5, 8.5]:
                shape='rect' if p['number']==1 else 'oval'
                size='1.8 1.8' if p['number']==1 else '2.2 1.6'
                lines.append(f'  (pad "{p["number"]}" smd {shape} (at {x} {y}) (size {size}) (layers "F.Cu" "F.Paste" "F.Mask") (solder_mask_margin 0.05))')
                tx = -6.5 if x < 0 else 6.5
                lines.append(f'  (fp_text user "{p["number"]}:{p["signal"]}" (at {tx} {y}) (layer "F.Fab") (effects (font (size 0.6 0.6) (thickness 0.09))))')
    if holes:
        for x,y in DATA['mounting']['centers']:
            lines.append(f'  (pad "" np_thru_hole circle (at {x-8.5} {y-8.5}) (size 1.6 1.6) (drill 1.6) (layers "*.Cu" "*.Mask"))')
    opt=DATA['optical_outline'];cx,cy=[v-8.5 for v in opt['center']]
    def rect(layer,width,height,stroke=.15):
        lines.append(f'  (fp_rect (start {cx-width/2:.6f} {cy-height/2:.6f}) (end {cx+width/2:.6f} {cy+height/2:.6f}) (stroke (width {stroke}) (type default)) (fill none) (layer "{layer}"))')
    rect('F.Fab',opt['width'],opt['height'],.1)
    def emit_segments(segments,layer,stroke):
        for seg in segments:
            if seg[0]=='line':
                a,b=seg[1:];points=f'(start {a[0]-8.5:.6f} {a[1]-8.5:.6f}) (end {b[0]-8.5:.6f} {b[1]-8.5:.6f})';typ='fp_line'
            else:
                a,m,b=seg[1:4];points=f'(start {a[0]-8.5:.6f} {a[1]-8.5:.6f}) (mid {m[0]-8.5:.6f} {m[1]-8.5:.6f}) (end {b[0]-8.5:.6f} {b[1]-8.5:.6f})';typ='fp_arc'
            lines.append(f'  ({typ} {points} (stroke (width {stroke}) (type default)) (layer "{layer}"))')
    emit_segments(silk(DATA,slot),'F.SilkS',.15)
    for loop in cutouts(DATA,slot):emit_segments(loop,'Edge.Cuts',.05)
    return '\n'.join(lines + [')',''])

def easyeda(name, pads, holes, slot=False):
    client = uid(name + '/client')
    seq = 0
    lines = []
    def record(typ, body, key=None):
        nonlocal seq
        h = {'type':typ}
        if typ != 'DOCHEAD':
            seq += 1
            h.update(ticket=seq, id=key or uid(name + '/' + str(seq)), client=client)
        lines.append(json.dumps(h,separators=(',',':')) + '||' + json.dumps(body,separators=(',',':')) + '|')
    record('DOCHEAD', {'docType':'FOOTPRINT','client':client,'uuid':uid(name),'updateTime':1793779200000,'version':'1793779200000','editVersion':'4.1.93','user':{}})
    record('META',{'title':name,'description':design_description(slot),'tags':['TB3222','PAW3222LU-TJDU'],'source':''},'META')
    layers = [(1,'TOP','Top Layer','#FF0000'),(2,'BOTTOM','Bottom Layer','#0000FF'),
              (3,'TOP_SILK','Top Silkscreen Layer','#FFCC00'),(4,'BOT_SILK','Bottom Silkscreen Layer','#66CC33'),
              (5,'TOP_SOLDER_MASK','Top Solder Mask Layer','#800080'),(6,'BOT_SOLDER_MASK','Bottom Solder Mask Layer','#AA00FF'),
              (7,'TOP_PASTE_MASK','Top Paste Mask Layer','#808080'),(8,'BOT_PASTE_MASK','Bottom Paste Mask Layer','#800000'),
              (12,'MULTI','Multi-Layer','#C0C0C0'),(48,'COMPONENT_SHAPE','Component Shape Layer','#AAAAAA'),
              (49,'COMPONENT_MARKING','Component Marking Layer','#FFFF00'),(50,'PIN_SOLDERING','Pin Soldering Layer','#CCCCCC'),
              (51,'PIN_FLOATING','Pin Floating Layer','#CCCCCC'),(52,'COMPONENT_MODEL','Component Model Layer','#CCCCCC')]
    for lid,typ,label,color in layers:
        record('LAYER',{'layerType':typ,'layerName':label,'use':True,'show':True,'locked':False,'activeColor':color,'activateTransparency':1,'inactiveColor':color,'inactiveTransparency':0.5},json.dumps(['LAYER',lid],separators=(',',':')))
    record('ACTIVE_LAYER',{'layerId':1})
    record('CANVAS',{'originX':0,'originY':0,'unit':'mm','gridXSize':mm(0.5),'gridYSize':mm(0.5),'snapXSize':mm(0.05),'snapYSize':mm(0.05),'gridType':'NONE','multiGridType':'NONE','highlightValue':0.5,'layerBrightness':'NORMAL'},'CANVAS')
    def poly(layer,points,width=0.1):
        path=[mm(points[0][0]),mm(-points[0][1]),'L']
        for x,y in points[1:]: path += [mm(x),mm(-y)]
        record('POLY',{'groupId':0,'netName':'','layerId':layer,'width':mm(width),'path':path,'locked':False,'zIndex':seq,'polyType':'NORMAL'})
    # R1 fabrication outline, approximated at 11.25-degree arc intervals.
    points=[]
    for cx,cy,start in [(7.5,-7.5,-90),(7.5,7.5,0),(-7.5,7.5,90),(-7.5,-7.5,180)]:
        for i in range(9):
            t=math.radians(start+i*11.25)
            points.append((round(cx+math.cos(t),6),round(cy+math.sin(t),6)))
    points.append(points[0])
    poly(48,points)
    cb=9.5 if slot else 9
    poly(49,[(-10,-9),(10,-9),(10,cb),(-10,cb),(-10,-9)],0.05)
    poly(3,[(-8,-8.8),(8,-8.8)],0.12)
    bottom_ranges=[(-8,DATA['host_window']['fpc_zone_bounds'][0]-8.5-.36),(DATA['host_window']['fpc_zone_bounds'][2]-8.5+.36,8)] if slot else [(-8,8)]
    for a,b in bottom_ranges:poly(3,[(a,8.8),(b,8.8)],0.12)
    if pads:
        poly(3,[(-10.2,6.05),(-10.2,6.65),(-9.9,6.35),(-10.2,6.05)],0.12)
        for p in DATA['pins']:
            for x in [-8.5,8.5]:
                shape='RECT' if p['number']==1 else 'OVAL'
                width=height=1.8
                if p['number']!=1:width,height=2.2,1.6
                record('PAD',{'groupId':0,'netName':'','layerId':1,'num':str(p['number']),'centerX':mm(x),'centerY':mm(8.5-p['edge_y']),'padAngle':0,'hole':None,'defaultPad':{'padType':shape,'width':mm(width),'height':mm(height),'radius':0},'specialPad':[],'padOffsetX':0,'padOffsetY':0,'relativeAngle':0,'plated':True,'padType':'NORMAL','topSolderExpansion':mm(0.05),'bottomSolderExpansion':mm(0.05),'topPasteExpansion':0,'bottomPasteExpansion':0,'locked':False,'zIndex':seq,'connectMode':None,'spokeSpace':None,'spokeWidth':None,'spokeAngle':None,'padLen':0})
    if holes:
        for x,y in DATA['mounting']['centers']:
            record('FILL',{'groupId':0,'netName':'','layerId':12,'width':0,'fillStyle':'SOLID','path':[['CIRCLE',mm(x-8.5),mm(8.5-y),mm(0.8)]],'locked':False,'zIndex':seq,'isBridgingCopper':False,'networkList':[],'refs':[]})
    opt=DATA['optical_outline'];cx,cy=[v-8.5 for v in opt['center']]
    def outline(layer,width,height):
        poly(layer,[(cx-width/2,cy-height/2),(cx+width/2,cy-height/2),(cx+width/2,cy+height/2),(cx-width/2,cy+height/2),(cx-width/2,cy-height/2)],.15)
    outline(48,opt['width'],opt['height'])
    def native_path(segments):
        def pt(p):return [mm(p[0]-8.5),mm(8.5-p[1])]
        path=pt(segments[0][1])
        for seg in segments:
            if seg[0]=='line':path+=['L']+pt(seg[2])
            else:path+=['ARC',-seg[4]]+pt(seg[3])
        return path
    for seg in silk(DATA,slot):
        record('POLY',{'groupId':0,'netName':'','layerId':3,'width':mm(.15),'path':native_path([seg]),'locked':False,'zIndex':seq,'polyType':'NORMAL'})
    for loop in cutouts(DATA,slot):
        record('FILL',{'groupId':0,'netName':'','layerId':12,'width':0,'fillStyle':'SOLID','path':[native_path(loop)],'locked':False,'zIndex':seq,'isBridgingCopper':False,'networkList':[],'refs':[]})
    for key,value in [('Footprint',name),('Designator','U?')]:
        record('ATTR',{'groupId':0,'parentId':'','layerId':3,'x':None,'y':None,'key':key,'value':value,'keyVisible':False,'valueVisible':False,'fontFamily':'default','fontSize':mm(1),'strokeWidth':mm(0.15),'bold':False,'italic':False,'origin':'LEFT_BOTTOM','angle':0,'reverse':False,'expansion':0,'mirror':False,'locked':False,'zIndex':seq})
    return '\n'.join(lines).removesuffix('|')

def kicad_symbols():
    lines=['(kicad_symbol_lib (version 20241209) (generator "tb3222_public_interface")']
    for name,pads,holes,slot in VARIANTS:
        lines += [f'  (symbol "{name}" (pin_names (offset 0.508)) (exclude_from_sim no) (in_bom yes) (on_board yes)',
                  '    (property "Reference" "U" (at 0 11.43 0) (effects (font (size 1.27 1.27))))',
                  '    (property "Value" "TB3222" (at 0 -11.43 0) (effects (font (size 1.27 1.27))))',
                  f'    (property "Footprint" "TB3222:{name}" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))',
                  '    (property "Datasheet" "https://github.com/PandaKBLab/TB3222-Trackball-Module" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))',
                  '    (property "Sensor" "PAW3222LU-TJDU" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))',
                  f'    (symbol "{name}_0_1"',
                  '      (rectangle (start -6.35 8.89) (end 6.35 -8.89) (stroke (width 0.254) (type default)) (fill (type background)))',
                  '      (text "TB3222" (at 0 7.366 0) (effects (font (size 1.27 1.27))))',
                  f'      (text "{"PAW3222LU-TJDU" if pads else "FPC / MECHANICAL"}" (at 0 -7.366 0) (effects (font (size 0.889 0.889))))',
                  '    )']
        if pads:
            lines.append(f'    (symbol "{name}_1_1"')
            for num,signal,x,y,angle,typ in [(4,'SCLK',-10.16,5.08,0,'input'),(1,'SDIO',-10.16,0,0,'bidirectional'),(2,'NCS',-10.16,-5.08,0,'input'),(6,'VCC',10.16,5.08,180,'power_in'),(3,'MOTION',10.16,0,180,'output'),(5,'GND',10.16,-5.08,180,'power_in')]:
                lines.append(f'      (pin {typ} line (at {x} {y} {angle}) (length 3.81) (name "{signal}" (effects (font (size 1.27 1.27)))) (number "{num}" (effects (font (size 1.27 1.27)))))')
            lines.append('    )')
        lines.append('  )')
    return '\n'.join(lines+[')',''])

def main():
    kd=ROOT/'hardware/kicad/TB3222.pretty'
    ed=ROOT/'hardware/easyeda'
    kd.mkdir(parents=True,exist_ok=True);ed.mkdir(parents=True,exist_ok=True)
    for name,pads,holes,slot in VARIANTS:
        (kd/(name+'.kicad_mod')).write_text(kicad(name,pads,holes,slot),encoding='utf-8',newline='\n')
        (ed/(name+'.efoo')).write_text(easyeda(name,pads,holes,slot),encoding='utf-8',newline='\n')
    (ROOT/'hardware/kicad/TB3222.kicad_sym').write_text(kicad_symbols(),encoding='utf-8',newline='\n')
    print('Generated 4 KiCad and 4 EasyEDA external module footprints.')

if __name__=='__main__': main()
