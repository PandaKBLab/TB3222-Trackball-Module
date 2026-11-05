"""Public host-cutout geometry, in mm, module-top-left X right/Y down.
SPDX-License-Identifier: Apache-2.0
"""
import math

def b_polygon(data):
    w=data['host_window'];cx,cy=w['center']
    ml,mr=cx-w['width']/2,cx+w['width']/2
    mt,mb=cy-w['height']/2,cy+w['height']/2
    tl,tt,tr,tb=w['top_zone_bounds'];bl,bt,br,bb=w['fpc_zone_bounds']
    assert tb>mt and bt<mb and ml<tl<tr<mr and ml<bl<br<mr
    return [(tl,tt),(tr,tt),(tr,mt),(mr,mt),(mr,mb),(br,mb),
            (br,bb),(bl,bb),(bl,mb),(ml,mb),(ml,mt),(tl,mt)]

def rounded_polygon(poly,radius=.5,offset=0):
    signs=[]
    for i,p in enumerate(poly):
        a=poly[i-1];b=poly[(i+1)%len(poly)]
        signs.append(1 if (p[0]-a[0])*(b[1]-p[1])-(p[1]-a[1])*(b[0]-p[0])>0 else -1)
    q=[]
    for i,p in enumerate(poly):
        a=poly[i-1];b=poly[(i+1)%len(poly)]
        n1=math.dist(a,p);n2=math.dist(p,b)
        u=((p[0]-a[0])/n1,(p[1]-a[1])/n1);v=((b[0]-p[0])/n2,(b[1]-p[1])/n2)
        q.append((p[0]+(u[1]+v[1])*offset,p[1]-(u[0]+v[0])*offset))
    arcs=[]
    for i,p in enumerate(q):
        a=q[i-1];b=q[(i+1)%len(q)];d1=math.dist(a,p);d2=math.dist(p,b)
        r=min(radius+signs[i]*offset,d1*.45,d2*.45)
        u=((p[0]-a[0])/d1,(p[1]-a[1])/d1);v=((b[0]-p[0])/d2,(b[1]-p[1])/d2)
        start=(p[0]-u[0]*r,p[1]-u[1]*r);end=(p[0]+v[0]*r,p[1]+v[1]*r)
        c=(start[0]+v[0]*r,start[1]+v[1]*r)
        angle=math.atan2(start[1]-c[1],start[0]-c[0])+signs[i]*math.pi/4
        mid=(c[0]+r*math.cos(angle),c[1]+r*math.sin(angle))
        arcs.append((start,mid,end,signs[i]*90))
    seg=[]
    for i,arc in enumerate(arcs):
        prior=arcs[i-1][2]
        if math.dist(prior,arc[0])>1e-8:seg.append(('line',prior,arc[0]))
        seg.append(('arc',*arc))
    return seg

def capsule(center,width,height):
    x,y=center;r=width/2;d=(height-width)/2
    assert height>width>0
    a=(x+r,y-d);b=(x+r,y+d);c=(x-r,y+d);e=(x-r,y-d)
    return [('line',a,b),('arc',b,(x,y+d+r),c,180),
            ('line',c,e),('arc',e,(x,y-d-r),a,180)]

def cutouts(data,design_b):
    if design_b:return [rounded_polygon(b_polygon(data),data['host_window']['corner_radius'])]
    return [capsule(p['center'],p['host_slot_width'],p['host_slot_height']) for p in data['lens']['holes']]

def normal_silk(data):
    cx,cy=data['optical_outline']['center'];w,h=data['optical_outline']['normal_silkscreen_size']
    l,r,t,b=cx-w/2,cx+w/2,cy-h/2,cy+h/2
    edges=[((l,t),(r,t)),((r,t),(r,b)),((r,b),(l,b)),((l,b),(l,t))];out=[]
    margin=data['host_footprint']['slot_silkscreen_clearance']+data['optical_outline']['silkscreen_width']/2
    for a,z in edges:
        axis=0 if abs(a[1]-z[1])<1e-8 else 1;other=1-axis
        start,end=sorted((a[axis],z[axis]));intervals=[(start,end)]
        for p in data['lens']['holes']:
            hx=p['host_slot_width']/2+margin;hy=p['host_slot_height']/2+margin;px,py=p['center']
            lo=[px-hx,py-hy];hi=[px+hx,py+hy]
            if lo[other]<=a[other]<=hi[other]:
                new=[]
                for aa,bb in intervals:
                    if hi[axis]<=aa or lo[axis]>=bb:new.append((aa,bb));continue
                    if aa<lo[axis]:new.append((aa,lo[axis]))
                    if bb>hi[axis]:new.append((hi[axis],bb))
                intervals=new
        for aa,bb in intervals:
            out.append(('line',(aa,a[other]) if axis==0 else (a[other],aa),
                        (bb,a[other]) if axis==0 else (a[other],bb)))
    return out

def silk(data,design_b):
    return rounded_polygon(b_polygon(data),data['host_window']['corner_radius'],data['host_window']['silkscreen_clearance']) if design_b else normal_silk(data)

def svg_path(segments,transform=lambda p:p):
    d=[]
    for i,seg in enumerate(segments):
        a=transform(seg[1]);b=transform(seg[-2] if seg[0]=='arc' else seg[2])
        if i==0:d.append(f'M{a[0]:.6f},{a[1]:.6f}')
        if seg[0]=='line':d.append(f'L{b[0]:.6f},{b[1]:.6f}')
        else:
            mid=transform(seg[2]);end=transform(seg[3]);angle=seg[4]*math.pi/180
            r=math.dist(a,end)/(2*math.sin(abs(angle)/2))
            d.append(f'A{r:.6f},{r:.6f} 0 {int(abs(seg[4])>180)} {int(seg[4]>0)} {end[0]:.6f},{end[1]:.6f}')
    return ' '.join(d)+' Z'
