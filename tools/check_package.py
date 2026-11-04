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
        require((len(ep),len(eh))==(np,nh+int(slot)),f'{name}: EasyEDA counts')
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
            else:
                require(slot and c[0]=='R',f'{name}: unexpected hole shape')
                require(close(c[3]*.0254,3) and close(c[4]*.0254,6) and close(c[6]*.0254,.5),f'{name}: native window size/radius')
                require(close((c[1]+c[3]/2)*.0254,D['host_window']['center'][0]-8.5) and close((c[2]-c[4]/2)*.0254,8.5-D['host_window']['center'][1]),f'{name}: native window position')
        edge=[x for x in kd if isinstance(x,list) and x[0] in ['fp_line','fp_arc'] and child(x,'layer')[1]=='Edge.Cuts']
        require(len(edge)==(8 if slot else 0),f'{name}: closed optical cutout')
        if slot:
            endpoints=collections.Counter(tuple(round(float(v),6) for v in child(x,tag)[1:3]) for x in edge for tag in ['start','end'])
            require(len(endpoints)==8 and set(endpoints.values())=={2},f'{name}: open or disconnected Edge.Cuts')
            xs=[p[0] for p in endpoints];ys=[p[1] for p in endpoints]
            require(close(max(xs)-min(xs),3) and close(max(ys)-min(ys),6),f'{name}: KiCad cutout dimensions')
            require(close((max(xs)+min(xs))/2,D['host_window']['center'][0]-8.5) and close((max(ys)+min(ys))/2,D['host_window']['center'][1]-8.5),f'{name}: KiCad cutout position')
        silk=[b for a,b in records if a['type']=='POLY' and b['layerId']==3][-1]['path']
        coords=[float(v)*.0254 for v in silk if isinstance(v,(int,float))];xs=coords[::2];ys=coords[1::2]
        require(close(max(xs)-min(xs),3.6 if slot else D['optical_outline']['width']) and close(max(ys)-min(ys),6.6 if slot else D['optical_outline']['height']),f'{name}: optical silkscreen outline')
        result.append({'name':name,'smd_pads':np,'npth_host_holes':nh,'optical_window':slot})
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
    for name in ['README.md','README.zh-CN.md','README.ja.md']:
        text=(ROOT/name).read_text(encoding='utf-8')
        require(all(x in text for x in ['PAW3222LU-TJDU','3.3 V','1.0 mm','M1.4','README']),f'{name}: missing common specification')
    return {'files_checked':len(files),'footprints':result,'status':'pass'}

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
        require(set(names)=={'device2.json','ProLib_4pcs_2026-11-04.elibu'},'Unexpected device archive contents')
        for name in names:require(z.read(name)==(folder/'library-source'/name).read_bytes(),'Archive does not match reviewable source')
        meta=json.loads(z.read('device2.json'))
        require([len(meta[g]) for g in ['devices','symbols','footprints']]==[4,2,4],'Native library object counts')
        require(not meta.get('panelLibs'),'Unexpected panel library')
        require({d['display_title'] for d in meta['devices'].values()}==expected_names,'Native device names')
        docs={};doc_types={};current=None
        for line in z.read('ProLib_4pcs_2026-11-04.elibu').decode('utf-8').splitlines():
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
            require(len(holes)==expected+int(window),'Native associated cutouts')

if __name__=='__main__':
    print(json.dumps(check(),ensure_ascii=False,indent=2))
