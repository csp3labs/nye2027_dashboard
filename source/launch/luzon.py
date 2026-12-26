# Luzon's coast and province borders for the loading page, from Natural Earth (public domain): python3 luzon.py ph.json luzon.json
# ph.json = the Philippine features of ne_10m_admin_1_states_provinces. Kilometres from Metro Manila, x east, y north
import json,math,sys
from shapely.geometry import shape,mapping
from shapely.ops import unary_union,linemerge
LON,LAT=121.03,14.56
F=json.load(open(sys.argv[1]))['features'];R=('Ilocos','Cagayan','Cordillera','Central Luzon','CALABARZON','MIMAROPA','Bicol','National Capital')
keep=[f for f in F if any(r in(f['properties'].get('region')or'')for r in R) and f['properties']['name']not in('Palawan','Puerto Princesa','Batanes')]
km=lambda x,y:(round((x-LON)*math.cos(math.radians(15))*111.32,1),round((y-LAT)*110.57,1))
def flat(cs):
    o=[]
    for c in cs:
        p=km(*c[:2])
        if o[-2:]!=list(p):o+=p
    return o
ncr=unary_union([shape(f['geometry']).buffer(0)for f in keep if'National Capital'in f['properties']['region']])
prov=[shape(f['geometry']).buffer(0)for f in keep if'National Capital'not in f['properties']['region']]+[ncr]
land=unary_union([p.buffer(.004)for p in prov]).buffer(-.004).simplify(.006)
isl=[g for g in land.geoms if g.area>.0012]
b=unary_union([p.boundary.simplify(.006)for p in prov]).difference(land.boundary.buffer(.02))
m=linemerge(b);b=[g for g in(m.geoms if hasattr(m,'geoms')else[m])if g.length>.05]
d={'c':[flat(g.exterior.coords)for g in isl],'p':[flat(g.coords)for g in b]}
json.dump(d,open(sys.argv[2],'w'),separators=(',',':'));print(len(d['c']),len(d['p']),len(json.dumps(d)),land.bounds)
