#!/usr/bin/env python3
"""Check public footprint geometry, local documentation links and package scope.
SPDX-License-Identifier: Apache-2.0
This is a package check, not hardware, firmware or manufacturing qualification.
"""
import collections
import json
from pathlib import Path
import re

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
    variants=[('TB3222_Castellated_17x17mm',12,0),('TB3222_Castellated_M1p4_17x17mm',12,4),('TB3222_M1p4_17x17mm',0,4)]
    result=[]
    for name,np,nh in variants:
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
                    size=child(p,'size');require(close(size[1],2.2) and close(size[2],1.6),f'{name}: pad size')
        require(sorted(tuple(map(float,child(p,'at')[1:3])) for p in holes)==(sorted((x-8.5,y-8.5) for x,y in D['mounting']['centers']) if nh else []),f'{name}: host hole locations')
        for h in holes:require(close(child(h,'drill')[1],1.6),f'{name}: host drill')
        records=[]
        for line in (ROOT/'hardware/easyeda'/f'{name}.efoo').read_text().splitlines():
            a,b=line.removesuffix('|').split('||',1);records.append((json.loads(a),json.loads(b)))
        require(records[0][1]['docType']=='FOOTPRINT',f'{name}: native document type')
        allowed={'DOCHEAD','META','LAYER','ACTIVE_LAYER','CANVAS','POLY','PAD','FILL','ATTR'}
        require(all(a['type'] in allowed for a,b in records),f'{name}: internal circuit record detected')
        ep=[b for a,b in records if a['type']=='PAD'];eh=[b for a,b in records if a['type']=='FILL']
        require((len(ep),len(eh))==(np,nh),f'{name}: EasyEDA counts')
        require(all(not b.get('netName') for a,b in records),f'{name}: native file must be netless')
        require(all(b['layerId'] in [3,48,49] for a,b in records if a['type']=='POLY'),f'{name}: unexpected copper geometry')
        if np:
            require(collections.Counter(x['num'] for x in ep)==collections.Counter({str(i):2 for i in range(1,7)}),f'{name}: native logical pin numbers')
            for p in ep:
                pin=next(pn for pn in D['pins'] if str(pn['number'])==p['num'])
                require(p['layerId']==1 and p['hole'] is None,f'{name}: SMD type')
                require(close(abs(p['centerX'])*.0254,8.5) and close(p['centerY']*.0254,8.5-pin['edge_y']),f'{name}: native pad coordinates')
                require(close(p['defaultPad']['width']*.0254,2.2) and close(p['defaultPad']['height']*.0254,1.6),f'{name}: native pad size')
        for h in eh:
            require(h['layerId']==12 and len(h['path'])==1 and h['path'][0][0]=='CIRCLE',f'{name}: NPTH-only fills')
            c=h['path'][0];require(close(c[3]*.0254,.8) and close(abs(c[1])*.0254,5.5) and close(abs(c[2])*.0254,5.5),f'{name}: native host holes')
        result.append({'name':name,'smd_pads':np,'npth_host_holes':nh})
    files=[p for p in ROOT.rglob('*') if p.is_file() and '__pycache__' not in p.parts and '.git' not in p.parts]
    forbidden={'.eprj','.eprj2','.eprj3','.epro','.epro2','.epcb','.epcb2','.esch','.esch2','.gbr','.drl','.zip'}
    for p in files:
        require(p.suffix.lower() not in forbidden,f'Internal/manufacturing file: {p.name}')
        rel=p.relative_to(ROOT).as_posix()
        require(not rel.startswith(('config/','boards/','examples/')) and rel!='build.yaml',f'Untested keyboard example: {rel}')
        text=p.read_text(encoding='utf-8')
        require(not re.search(r'gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{30,}|[?&]token=[A-Za-z0-9]{20,}',text),f'Potential credential: {rel}')
        if p.suffix=='.md':
            for target in re.findall(r'\]\(([^)]+)\)',text):
                if re.match(r'https?://|#|mailto:',target):continue
                target=target.split('#')[0]
                require((p.parent/target).resolve().is_file(),f'Broken link: {rel} -> {target}')
    for name in ['README.md','README.zh-CN.md','README.ja.md']:
        text=(ROOT/name).read_text(encoding='utf-8')
        require(all(x in text for x in ['PAW3222LU-TJDU','3.3 V','1.0 mm','M1.4','README']),f'{name}: missing common specification')
    return {'files_checked':len(files),'footprints':result,'status':'pass'}

if __name__=='__main__':
    print(json.dumps(check(),ensure_ascii=False,indent=2))
