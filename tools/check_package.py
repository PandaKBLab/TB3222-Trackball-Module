#!/usr/bin/env python3
"""Check public footprint geometry, local documentation links and package scope.
SPDX-License-Identifier: Apache-2.0
This is a package check, not hardware, firmware or manufacturing qualification.
"""
import collections
import json
from pathlib import Path
import re
import zipfile
import math

ROOT=Path(__file__).resolve().parents[1]
D=json.loads((ROOT/'hardware/interface.json').read_text(encoding='utf-8'))

def require(ok,message):
    if not ok: raise AssertionError(message)

def close(a,b): return abs(float(a)-float(b)) < 0.003

def sexpr(text):
    tokens=re.findall(r'"(?:\\.|[^"\\])*"|\(|\)|[^\s()]+',text)
    stack=[];result=None
    for t in tokens:
        if t=='(':
            item=[]
            if stack:stack[-1].append(item)
            stack.append(item)
        elif t==')':
            require(bool(stack),'Unbalanced KiCad expression')
            result=stack.pop()
        else:
            require(bool(stack),'Atom outside KiCad expression')
            stack[-1].append(json.loads(t) if t.startswith('"') else t)
    require(not stack and isinstance(result,list),'Incomplete KiCad expression')
    return result

def child(node,name):
    return next((x for x in node if isinstance(x,list) and x and x[0]==name),None)


def native_loop(path):
    def pt(x,y):return (float(x)*.0254,-float(y)*.0254)
    a=pt(path[0],path[1]);result=[];i=2
    while i<len(path):
        command=path[i];i+=1
        if command=='L':
            b=pt(path[i],path[i+1]);i+=2;result.append(('line',a,b));a=b
        elif command=='ARC':
            angle=-float(path[i])*math.pi/180;b=pt(path[i+1],path[i+2]);i+=3
            dx=b[0]-a[0];dy=b[1]-a[1];k=.5/math.tan(angle/2)
            c=((a[0]+b[0])/2-dy*k,(a[1]+b[1])/2+dx*k)
            rx=a[0]-c[0];ry=a[1]-c[1]
            mid=(c[0]+rx*math.cos(angle/2)-ry*math.sin(angle/2),c[1]+rx*math.sin(angle/2)+ry*math.cos(angle/2))
            result.append(('arc',a,mid,b));a=b
        else:raise AssertionError('Unexpected native cutout command '+str(command))
    require(math.dist(a,result[0][1])<.003,'Open native cutout')
    return result

def geometry_key(seg):
    a=tuple(tuple(round(float(v),4) for v in p) for p in seg[1:])
    return (seg[0],min(a,tuple(reversed(a))))

def validate_cutouts(name,kd,records,design_b):
    edge=[x for x in kd if isinstance(x,list) and x[0] in ['fp_line','fp_arc'] and child(x,'layer')[1]=='Edge.Cuts']
    ksegs=[]
    for e in edge:
        pts=[tuple(map(float,child(e,t)[1:3])) for t in (['start','mid','end'] if e[0]=='fp_arc' else ['start','end'])]
        require(math.dist(pts[0],pts[-1])>.001,f'{name}: zero length cut edge')
        ksegs.append(('arc' if e[0]=='fp_arc' else 'line',*pts))
    require(len(edge)==(24 if design_b else 12),f'{name}: cutout segment count')
    endpoints=collections.Counter(tuple(round(float(v),5) for v in p) for s in ksegs for p in [s[1],s[-1]])
    require(set(endpoints.values())=={2},f'{name}: non-closed/branched Edge.Cuts')
    graph={p:set() for p in endpoints}
    for s in ksegs:
        a,b=[tuple(round(float(v),5) for v in p) for p in [s[1],s[-1]]];graph[a].add(b);graph[b].add(a)
    remaining=set(graph);loops=[]
    while remaining:
        todo=[remaining.pop()];seen=set(todo)
        while todo:
            for p in graph[todo.pop()]:
                if p in remaining:remaining.remove(p);seen.add(p);todo.append(p)
        loops.append(seen)
    require(len(loops)==(1 if design_b else 3),f'{name}: disconnected or merged cutout')
    nh=[b for a,b in records if a['type']=='FILL' and b.get('layerId')==12 and b['path'][0][0]!='CIRCLE']
    require(len(nh)==len(loops),f'{name}: native opening count')
    nsegs=[s for h in nh for s in native_loop(h['path'][0])]
    require(collections.Counter(map(geometry_key,ksegs))==collections.Counter(map(geometry_key,nsegs)),f'{name}: KiCad/EasyEDA cutout geometry mismatch')
    if design_b:
        points=[p for s in ksegs for p in s[1:]];xs=[p[0] for p in points];ys=[p[1] for p in points]
        require(close(max(xs)-min(xs),9.5) and close(max(ys)-min(ys),15),f'{name}: B cutout envelope')
        require(close(max(ys),8.9) and close(min(ys),-6.1),f'{name}: B FPC extension / top clearance')
    else:
        for post in D['lens']['holes']:
            x,y=[v-8.5 for v in post['center']]
            matches=[s for s in ksegs if s[0]=='arc' and abs(s[2][0]-x)<.003 and abs(s[2][1]-y)<post['host_slot_height']/2+.003]
            require(len(matches)==2,f'{name}: A lens slot center')
            require(close(max(s[2][1] for s in matches)-min(s[2][1] for s in matches),post['host_slot_height']),f'{name}: A slot height')
            line_segments=[s for s in ksegs if s[0]=='line' and close(abs(s[1][0]-x),post['host_slot_width']/2) and close((s[1][1]+s[-1][1])/2,y)]
            require(len(line_segments)==2,f'{name}: A slot width/location')

def check():
    require(D['sensor']=='PAW3222LU-TJDU','Incorrect sensor model')
    require(D['body']['pcb_thickness']==1 and D['electrical']['supply_v']==3.3 and D['electrical']['logic_v']==3.3,'Electrical/mechanical contract changed')
    variants=[('TB3222_Castellated_17x17mm',12,0,False),('TB3222_Castellated_M1p4_17x17mm',12,4,False),('TB3222_M1p4_17x17mm',0,4,False),('TB3222_Castellated_M1p4_LensSlot_17x17mm',12,4,True)]
    result=[]
    for name,np,nh,slot in variants:
        kd=sexpr((ROOT/'hardware/kicad/TB3222.pretty'/f'{name}.kicad_mod').read_text())
        require(kd[0]=='footprint' and kd[1]==name,f'{name}: KiCad document type')
        require(not any(x[0] in ['segment','via','zone','model'] for x in kd if isinstance(x,list)),f'{name}: unexpected board/internal data')
        pads=[x for x in kd if isinstance(x,list) and x[0]=='pad']
        smd=[x for x in pads if x[2]=='smd'];holes=[x for x in pads if x[2]=='np_thru_hole']
        require((len(smd),len(holes))==(np,nh),f'{name}: KiCad counts')
        if np:
            require(collections.Counter(x[1] for x in smd)==collections.Counter({str(i):2 for i in range(1,7)}),f'{name}: duplicated logical pin numbers')
            for pin in D['pins']:
                ps=[p for p in smd if p[1]==str(pin['number'])]
                require(sorted(float(child(p,'at')[1]) for p in ps)==[-8.5,8.5],f'{name}: pad X')
                for p in ps:
                    require(close(child(p,'at')[2],pin['edge_y']-8.5),f'{name}: pad Y')
                    size=child(p,'size');w,h=(1.8,1.8) if pin['number']==1 else (2.2,1.6)
                    require(close(size[1],w) and close(size[2],h),f'{name}: pad size')
                    require(p[3]==('rect' if pin['number']==1 else 'oval'),f'{name}: pin-1 identification shape')
        require(sorted(tuple(map(float,child(p,'at')[1:3])) for p in holes)==(sorted((x-8.5,y-8.5) for x,y in D['mounting']['centers']) if nh else []),f'{name}: host hole locations')
        for h in holes:require(close(child(h,'drill')[1],1.6),f'{name}: host drill')
        records=[]
        for line in (ROOT/'hardware/easyeda'/f'{name}.efoo').read_text().splitlines():
            a,b=line.removesuffix('|').split('||',1);records.append((json.loads(a),json.loads(b)))
        require(records[0][1]['docType']=='FOOTPRINT',f'{name}: native document type')
        allowed={'DOCHEAD','META','LAYER','ACTIVE_LAYER','CANVAS','POLY','PAD','FILL','ATTR'}
        require(all(a['type'] in allowed for a,b in records),f'{name}: internal circuit record detected')
        ep=[b for a,b in records if a['type']=='PAD'];eh=[b for a,b in records if a['type']=='FILL']
        require((len(ep),len(eh))==(np,nh+(1 if slot else 3)),f'{name}: EasyEDA counts')
        require(all(not b.get('netName') for a,b in records),f'{name}: native file must be netless')
        require(all(b['layerId'] in [3,48,49] for a,b in records if a['type']=='POLY'),f'{name}: unexpected copper geometry')
        if np:
            require(collections.Counter(x['num'] for x in ep)==collections.Counter({str(i):2 for i in range(1,7)}),f'{name}: native logical pin numbers')
            for p in ep:
                pin=next(pn for pn in D['pins'] if str(pn['number'])==p['num'])
                require(p['layerId']==1 and p['hole'] is None,f'{name}: SMD type')
                require(close(abs(p['centerX'])*.0254,8.5) and close(p['centerY']*.0254,8.5-pin['edge_y']),f'{name}: native pad coordinates')
                w,h=(1.8,1.8) if p['num']=='1' else (2.2,1.6)
                require(close(p['defaultPad']['width']*.0254,w) and close(p['defaultPad']['height']*.0254,h),f'{name}: native pad size')
                require(p['defaultPad']['padType']==('RECT' if p['num']=='1' else 'OVAL'),f'{name}: native identification shape')
        for h in eh:
            require(h['layerId']==12 and len(h['path'])==1,f'{name}: NPTH-only fills')
            c=h['path'][0]
            if c[0]=='CIRCLE':
                require(close(c[3]*.0254,.8) and close(abs(c[1])*.0254,5.5) and close(abs(c[2])*.0254,5.5),f'{name}: native host holes')
        edge=[x for x in kd if isinstance(x,list) and x[0] in ['fp_line','fp_arc'] and child(x,'layer')[1]=='Edge.Cuts']
        validate_cutouts(name,kd,records,slot)
        result.append({'name':name,'smd_pads':np,'npth_host_holes':nh,'design':'B' if slot else 'A','lens_post_slots':0 if slot else 3,'connected_clearance_openings':1 if slot else 3})
    check_devices(variants)
    files=[p for p in ROOT.rglob('*') if p.is_file() and '__pycache__' not in p.parts and '.git' not in p.parts]
    forbidden={'.eprj','.eprj2','.eprj3','.epro','.epro2','.epcb','.epcb2','.esch','.esch2','.gbr','.drl','.zip'}
    for p in files:
        require(p.suffix.lower() not in forbidden,f'Internal/manufacturing file: {p.name}')
        rel=p.relative_to(ROOT).as_posix()
        require(not rel.startswith(('config/','boards/','examples/')) and rel!='build.yaml',f'Untested keyboard example: {rel}')
        if p.suffix=='.elibz2':continue
        if p.suffix=='.png':
            require(rel=='docs/images/TB3222-device-symbol.png' and p.read_bytes().startswith(b'\x89PNG\r\n\x1a\n'),'Unexpected raster asset')
            continue
        text=p.read_text(encoding='utf-8')
        require(not re.search(r'gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{30,}|[?&]token=[A-Za-z0-9]{20,}',text),f'Potential credential: {rel}')
        if p.suffix=='.md':
            for target in re.findall(r'\]\(([^)]+)\)',text):
                if re.match(r'https?://|#|mailto:',target):continue
                target=target.split('#')[0]
                linked=(p.parent/target).resolve()
                require(linked.is_relative_to(ROOT) and linked.exists(),f'Broken link: {rel} -> {target}')
    check_documentation_languages()
    return {'files_checked':len(files),'footprints':result,'status':'pass'}

def check_documentation_languages():
    languages = {
        'en': 'English', 'zh-CN': '简体中文', 'ja': '日本語', 'de': 'Deutsch',
        'fr': 'Français', 'es': 'Español', 'pt-BR': 'Português (Brasil)',
        'ko': '한국어', 'it': 'Italiano', 'ru': 'Русский', 'pl': 'Polski',
    }
    localized = ROOT / 'docs/languages'
    readmes = {
        code: localized / f'README.{code}.md' for code in languages
    }
    readmes.update(en=ROOT / 'README.md', ja=ROOT / 'README.ja.md')
    readmes['zh-CN'] = ROOT / 'README.zh-CN.md'
    guides = {code: localized / f'GUIDE.{code}.md' for code in languages}
    for pages, companions in [(readmes, guides), (guides, readmes)]:
        for code, page in pages.items():
            text = page.read_text(encoding='utf-8')
            menu = text.splitlines()[2].split(' · ')
            require(len(menu) == len(languages), f'{page.name}: incomplete language menu')
            for entry, (target_code, label) in zip(menu, languages.items()):
                if target_code == code:
                    require(entry == f'**{label}**', f'{page.name}: wrong active language')
                    continue
                link = re.fullmatch(r'\[(.+)\]\(([^)]+)\)', entry)
                require(
                    link and link[1] == label and
                    (page.parent / link[2]).resolve() == pages[target_code],
                    f'{page.name}: incorrect link for {label}',
                )
            links = re.findall(r'\]\(([^)]+)\)', text)
            require(
                any((page.parent / link).resolve() == companions[code]
                    for link in links if not link.startswith(('https:', 'http:'))),
                f'{page.name}: missing link to its companion page',
            )
            for value in ['PAW3222LU-TJDU', '3.3 V', '1.0 mm', 'M1.4']:
                require(value in text, f'{page.name}: missing common specification {value}')
            if pages is guides:
                for pin in D['pins']:
                    coordinate = re.escape(f"{pin['edge_y']:.2f}")
                    row = rf"^\| {pin['number']} \| {pin['signal']} \| [^|]+ \| {coordinate} \|$"
                    require(
                        re.search(row, text, re.M),
                        f"{page.name}: missing pin row for {pin['signal']}",
                    )

def check_devices(variants):
    expected_names={v[0] for v in variants}
    symbols=sexpr((ROOT/'hardware/kicad/TB3222.kicad_sym').read_text(encoding='utf-8'))
    syms=[x for x in symbols if isinstance(x,list) and x[0]=='symbol']
    require({s[1] for s in syms}==expected_names,'KiCad device variants')
    expected_pinmap={str(p['number']):p['signal'] for p in D['pins']}
    for s in syms:
        pins=[p for unit in s if isinstance(unit,list) and unit[0]=='symbol' for p in unit if isinstance(p,list) and p[0]=='pin']
        require({child(p,'number')[1]:child(p,'name')[1] for p in pins}==({} if s[1]=='TB3222_M1p4_17x17mm' else expected_pinmap),'KiCad symbol pin mapping')
        fp=next(p[2] for p in s if isinstance(p,list) and p[:2]==['property','Footprint'])
        require(fp=='TB3222:'+s[1],'KiCad default footprint association')
    folder=ROOT/'hardware/easyeda'
    with zipfile.ZipFile(folder/'TB3222_Module_Library.elibz2') as z:
        names=z.namelist()
        require(len(names)==2 and 'device2.json' in names and sum(n.endswith('.elibu') for n in names)==1,'Unexpected device archive contents')
        source_name=next(n for n in names if n.endswith('.elibu'))
        for name in names:require(z.read(name)==(folder/'library-source'/name).read_bytes(),'Archive does not match reviewable source')
        meta=json.loads(z.read('device2.json'))
        require([len(meta[g]) for g in ['devices','symbols','footprints']]==[4,2,4],'Native library object counts')
        require(not meta.get('panelLibs'),'Unexpected panel library')
        require({d['display_title'] for d in meta['devices'].values()}==expected_names,'Native device names')
        docs={};doc_types={};current=None
        for line in z.read(source_name).decode('utf-8').splitlines():
            try:a,b=line.rstrip('|').split('||',1);a=json.loads(a);b=json.loads(b)
            except (ValueError,json.JSONDecodeError):continue
            if a['type']=='DOCHEAD':
                current=b['uuid'];doc_types[current]=b['docType'];docs.setdefault(current,[])
                require(b['docType'] in ['SYMBOL','FOOTPRINT'],'Internal PCB/schematic document in library')
                require(not b.get('user'),'Account metadata in public library')
            docs[current].append((a,b))
        require(set(docs)==set(meta['symbols'])|set(meta['footprints']),'Native dependency source missing')
        for group in ['devices','symbols','footprints']:
            for d in meta[group].values():
                for key in ['creator','modifier','owner']:require(not d.get(key,{}).get('uuid'),'Personal owner metadata')
        for d in meta['devices'].values():
            attrs=d['attributes'];sym=attrs['Symbol'];fp=attrs['Footprint']
            require(sym in meta['symbols'] and fp in meta['footprints'],'Missing device dependency')
            require(meta['footprints'][fp]['display_title']==d['display_title'],'Device/footprint association mismatch')
            require(attrs['Sensor']=='PAW3222LU-TJDU' and attrs['Supply']=='3.3 V','Device contract')
            records=docs[sym];pins=[a['id'] for a,b in records if a['type']=='PIN'];pinmap={}
            for pid in pins:
                pa={b['key']:b['value'] for a,b in records if a['type']=='ATTR' and b.get('parentId')==pid}
                pinmap[str(pa['Pin Number'])]=pa['Pin Name']
            mechanical=d['display_title']=='TB3222_M1p4_17x17mm'
            require(pinmap==({} if mechanical else expected_pinmap),'Native external pin mapping')
            fprecs=docs[fp]
            require(not any(a['type'] in ['LINE','VIA','COMPONENT','PAD_NET','POUR','TEARDROP'] for a,b in fprecs),'Internal routing in native library')
            pads=[b for a,b in fprecs if a['type']=='PAD']
            require(len(pads)==(0 if mechanical else 12),'Native associated pad count')
            for p in pads:
                shape='RECT' if p['num']=='1' else 'OVAL';w,h=(1.8,1.8) if p['num']=='1' else (2.2,1.6)
                require(p['defaultPad']['padType']==shape and close(p['defaultPad']['width']*.0254,w) and close(p['defaultPad']['height']*.0254,h),'Native associated pad identification')
                require(close(abs(p['centerX'])*.0254,8.5),'Native associated pad center')
            holes=[b for a,b in fprecs if a['type']=='FILL' and b.get('layerId')==12]
            expected=0 if d['display_title']=='TB3222_Castellated_17x17mm' else 4
            window=d['display_title'].find('LensSlot')>=0
            require(len(holes)==expected+(1 if window else 3),'Native associated cutouts')
            kd=sexpr((ROOT/'hardware/kicad/TB3222.pretty'/(d['display_title']+'.kicad_mod')).read_text())
            validate_cutouts(d['display_title']+' associated',kd,fprecs,window)

if __name__=='__main__':
    print(json.dumps(check(),ensure_ascii=False,indent=2))
