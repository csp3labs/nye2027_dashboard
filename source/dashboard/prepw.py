import pyarrow.parquet as pq,shapely as sh,numpy as np,json,re,collections,math
from shapely import wkb
from shapely.geometry import box
from shapely.ops import nearest_points,unary_union
A={'bgc':(121.0492,14.5510,2300),'moa':(120.9800,14.5365,3400),'mkt':(121.0240,14.5570,2700),'all':(121.0150,14.5470,9000)}
K=111320
rd=lambda t,c:[(r,wkb.loads(r['geometry'])) for r in pq.read_table(f'geo/{t}.parquet',columns=c+['geometry']).to_pylist()]
S=rd('segment',['subtype','class','names']);W=rd('water',['subtype','class']);B=rd('building',['height','num_floors'])
L=[g for r,g in rd('land',['subtype','class']) if r['class']=='island' and g.geom_type=='Polygon' and g.contains(sh.Point(120.982,14.535))]
nm=lambda r:(r['names'] or {}).get('primary') or ''
def road(p,x0,x1,y0=14.5,y1=14.6):
    return unary_union([g for r,g in S if re.search(p,nm(r)) and r['subtype']=='road' and g.intersects(box(x0,y0,x1,y1))])
import pickle;out={}
CL={'motorway':3,'trunk':3,'primary':3,'secondary':2,'tertiary':1,'residential':0,'unclassified':0,'living_street':0,'pedestrian':0,'service':-1}
for k,(X,Y,w) in A.items():
    kx=K*math.cos(math.radians(Y));bb=box(X-w/kx/1,Y-w/K,X+w/kx,Y+w/K)
    T=lambda g:sh.transform(g,lambda p:np.c_[(p[:,0]-X)*kx,(p[:,1]-Y)*K])
    ln=lambda g:[np.round(np.array(q.coords),1).tolist() for q in getattr(g,'geoms',[g]) if q.geom_type=='LineString' and len(q.coords)>1]
    pg=lambda g:[np.round(np.array(q.exterior.coords),1).tolist() for q in getattr(g,'geoms',[g]) if q.geom_type=='Polygon']
    lo=2 if k=='all' else -1
    R=[[CL[r['class']],nm(r),l] for r,g in S if CL.get(r['class'],-9)>=lo and g.intersects(bb) for l in ln(T(g.intersection(bb)).simplify(8 if k=='all' else .7))]
    wa=[p for r,g in W if g.geom_type in('Polygon','MultiPolygon') and g.intersects(bb) for p in pg(T(g.intersection(bb)).simplify(10 if k=='all' else 1.5))]
    la=[p for g in L for p in pg(T(g.intersection(bb)).simplify(8 if k=='all' else 1.5))]
    bd=[]
    if k!='all':
        for r,g in B:
            if g.intersects(bb) and g.geom_type=='Polygon':
                q=T(g).simplify(1)
                if q.area<40:continue
                hh=r['height'] or (r['num_floors'] or 0)*3.6 or min(22,5+q.area**.5*.22);bd.append([round(hh,1),pg(q)[0]])
    json.dump({'o':[X,Y,kx,K],'r':R,'w':wa,'b':bd,'l':la},open(f'geo/{k}_w.json','w'));print(k,len(la),len(R),len(wa),len(bd),max([z[0] for z in bd] or [0]))

# flat ground for the flight between areas: everything in one simple set of shapes, metres from the centre
X,Y=121.0150,14.5475;kx=K*math.cos(math.radians(Y));T=lambda g:sh.transform(g,lambda p:np.c_[(p[:,0]-X)*kx,(p[:,1]-Y)*K])
bb=box(120.955,14.505,121.075,14.590)
rr=lambda c:np.round(np.array(c)).astype(int).tolist()
HOT='^(5th Avenue|Bonifacio High Street|Seaside Boulevard|Ayala Avenue|Makati Avenue|Paseo de Roxas)$'
R=[[3.5 if re.search(HOT,nm(r)) and (r['class'] not in('service',)) else CL[r['class']],rr(q.coords)] for r,g in S if CL.get(r['class'],-9)>=0 for q in getattr(T(g).simplify(4),'geoms',[T(g).simplify(4)]) if q.geom_type=='LineString']
P=lambda g:[rr(q.exterior.coords) for q in getattr(g,'geoms',[g]) if q.geom_type=='Polygon']
json.dump({'r':R,'l':[p for g in L for p in P(T(g.intersection(bb)).simplify(4))],'w':[p for r,g in W if g.geom_type in('Polygon','MultiPolygon') for p in P(T(g).simplify(4))],'b':[P(T(g).simplify(3))[0] for r,g in B if g.geom_type=='Polygon' and g.area*K*kx>220]},open('geo/flat.json','w'),separators=(',',':'));print('flat',len(R))
