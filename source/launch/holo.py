# real map shapes for the launch page holograms: geo/*.parquet (from ov.py) -> holo.json, metres from each centre, x east, y north
import pyarrow.parquet as pq,shapely as sh,numpy as np,json,math,re
from shapely import wkb
from shapely.ops import unary_union
K=111320
rd=lambda t,c:[(r,wkb.loads(r['geometry'])) for r in pq.read_table(f'geo/{t}.parquet',columns=c+['geometry']).to_pylist()]
nm=lambda r:(r['names'] or {}).get('primary') or ''
S=[(r,g) for r,g in rd('segment',['subtype','class','names']) if r['subtype']=='road'];B=rd('building',['height','num_floors','names']);U=rd('land_use',['names'])
L=[g for r,g in rd('land',['subtype','class']) if r['class']=='island' and g.geom_type=='Polygon' and g.contains(sh.Point(120.982,14.535))]
# towers whose height is missing or far too low in the map data; public figures, metres
FIX={'Shangri-La at the Fort':250,'Grand Hyatt Manila':318,'PBCom Tower':259}
CL={'motorway':3,'trunk':3,'primary':3,'secondary':2,'tertiary':1,'residential':0,'unclassified':0,'living_street':0,'pedestrian':0}
A={'bgc':(121.0487,14.5517,620,'^(5th Avenue|Bonifacio High Street)$'),'moa':(120.9809,14.5362,900,'^Seaside Boulevard$'),'mkt':(121.0238,14.5562,600,'^(Ayala Avenue|Makati Avenue|Paseo de Roxas)$')}
out={}
I=lambda c:[int(round(v)) for p in c for v in p]
for k,(X,Y,R,hot) in A.items():
    kx=K*math.cos(math.radians(Y));T=lambda g:sh.transform(g,lambda p:np.c_[(p[:,0]-X)*kx,(p[:,1]-Y)*K]);C=sh.Point(0,0).buffer(R)
    near=lambda g:abs(g.bounds[0]-X)*kx<R*2.5 and abs(g.bounds[1]-Y)*K<R*2.5
    b=[]
    for r,g in B:
        if g.geom_type!='Polygon' or not near(g):continue
        q=T(g).simplify(1.5)
        if q.geom_type!='Polygon' or not C.contains(q.centroid) or q.area<120:continue
        h=FIX.get(nm(r)) or r['height'] or (r['num_floors'] or 0)*3.6 or min(24,6+q.area**.5*.25)
        b.append((q.area*h,[int(round(h)),I(sh.geometry.polygon.orient(q).exterior.coords[:-1])]))
    b=[x for _,x in sorted(b,key=lambda z:-z[0])[:520]]
    rs=[]
    for r,g in S:
        c=CL.get(r['class'],-9)
        if c<0 or not near(g):continue
        h=bool(re.search(hot,nm(r)))
        q=T(g).intersection(C).simplify(2)
        for l in getattr(q,'geoms',[q]):
            if l.geom_type=='LineString' and l.length>8:rs.append([4 if h else c,I(l.coords)])
    o={'b':b,'r':rs}
    if k=='moa':o['l']=[I(p.exterior.coords) for g in L for p in getattr(T(g).simplify(5).intersection(C),'geoms',[T(g).simplify(5).intersection(C)]) if p.geom_type=='Polygon' and p.area>500]
    if k=='mkt':o['g']=[I(T(g).simplify(2).exterior.coords) for r,g in U if nm(r)=='Ayala Triangle Gardens' and g.geom_type=='Polygon']
    out[k]=o;print(k,len(b),len(rs),max(x[0] for x in b),{q:len(o.get(q,[])) for q in 'lg'})
X,Y=121.0150,14.5480;kx=K*math.cos(math.radians(Y));T=lambda g:sh.transform(g,lambda p:np.c_[(p[:,0]-X)*kx/10,(p[:,1]-Y)*K/10])
C=sh.Point(0,0).buffer(560);m=[]
for r,g in S:
    c=CL.get(r['class'],-9)
    if c<1:continue
    q=T(g).intersection(C).simplify(.8)
    for l in getattr(q,'geoms',[q]):
        if l.geom_type=='LineString' and l.length>4:m.append([c,I(l.coords)])
co=T(unary_union(L)).boundary.intersection(C).simplify(1)
m+=[[4,I(l.coords)] for l in getattr(co,'geoms',[co]) if l.geom_type=='LineString']
at=lambda a:[round((a[0]-X)*kx/10),round((a[1]-Y)*K/10)]
out['all']={'r':m,'p':[at(A[k]) for k in('bgc','moa','mkt')]}
s=json.dumps(out,separators=(',',':'));open('holo.json','w').write(s);print(len(m),len(s),out['all']['p'])
