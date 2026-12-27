# City and province outlines for the territories on the loading page: python3 terr.py division_area.parquet terr.json water.parquet ph_division_area.parquet
# division_area.parquet = Overture Maps divisions, land areas of the Philippines (get it with ovd.py). Kilometres from Metro Manila, x east, y north
import json,math,sys,pyarrow.parquet as pq,shapely
from shapely.ops import unary_union
LON,LAT=121.03,14.56
CITY=['Manila','Mandaluyong','San Juan','Makati','Taguig','Pateros','Pasay','Parañaque','Las Piñas','Muntinlupa','Quezon City','Malabon','Valenzuela','Navotas','Caloocan','Pasig','Marikina','Antipolo']
T=[r for r in pq.read_table(sys.argv[1]).to_pylist() if r['class']=='land'];G=lambda r:shapely.make_valid(shapely.from_wkb(r['geometry']))
city={}
for r in T:
    n=r['names']['primary']
    if r['subtype']=='locality' and n in CITY and (r['region']=='PH-00' or n=='Antipolo'):
        g=G(r);city[n]=max(city.get(n,g),g,key=lambda x:x.area)
assert set(city)==set(CITY),set(CITY)-set(city)
prov={r['names']['primary']:G(r) for r in T if r['subtype']=='county'}
print(sorted(prov))
KEEP='Abra Albay Apayao Aurora Bataan Batanes Batangas Benguet Bulacan Cagayan Camarines_Norte Camarines_Sur Catanduanes Cavite Ifugao Ilocos_Norte Ilocos_Sur Isabela Kalinga La_Union Laguna Marinduque Masbate Mountain_Province Nueva_Ecija Nueva_Vizcaya Occidental_Mindoro Oriental_Mindoro Palawan Pampanga Pangasinan Quezon Quirino Rizal Romblon Sorsogon Tarlac Zambales'.replace('_','~').split()
KEEP=[k.replace('~',' ') for k in KEEP];assert not set(KEEP)-set(prov),set(KEEP)-set(prov)
prov={k:prov[k] for k in KEEP}
prov['Rizal']=prov['Rizal'].difference(city['Antipolo'])
# the outlines run into Manila Bay and Laguna de Bay: cut the water out (water.parquet = Overture base/water, get it with ovw.py)
W=unary_union([shapely.make_valid(shapely.from_wkb(r['geometry'])) for r in pq.read_table(sys.argv[3]).to_pylist() if r['subtype']=='ocean' or (r['names']or{}).get('primary')=='Laguna de Bay'])
for D in(city,prov):
    for k in D:
        if D[k].intersects(W):D[k]=D[k].difference(W)
km=lambda x,y:(round((x-LON)*107.53,2),round((y-LAT)*110.57,2))
def rings(g,least):
    o=[]
    for p in sorted(getattr(g,'geoms',[g]),key=lambda p:-p.area):
        if p.geom_type!='Polygon' or p.area<least and o:continue
        c=[]
        for x,y in p.exterior.coords:
            q=km(x,y)
            if c[-2:]!=list(q):c+=q
        if len(c)>=8:o.append(c)
    return o
near={**city,'Rizal':prov['Rizal']};far={k:v for k,v in prov.items() if k!='Rizal'}
out={}
for D,tol,least in((near,.0011,.00003),(far,.007,.0009)):
    k=list(D);S=shapely.coverage_simplify([unary_union([p for p in getattr(shapely.set_precision(D[i],1e-5),'geoms',[shapely.set_precision(D[i],1e-5)]) if p.geom_type=='Polygon']) for i in k],tol)
    for i,g in zip(k,S):out[i]=rings(g,least)
# the rest of the country, one piece per island, named +1, +2...: ph_division_area.parquet is the same data for the whole country (get it with ovp.py)
LUZ={'PH-00','PH-01','PH-02','PH-03','PH-05','PH-15','PH-40','PH-41'}
rest=unary_union([G(r).buffer(.002) for r in pq.read_table(sys.argv[4]).to_pylist() if r['subtype']=='region' and r['class']=='land' and r['region'] not in LUZ]).buffer(-.002)
for i,g in enumerate(sorted((g for g in rest.simplify(.014).geoms if g.area>.0025),key=lambda g:-g.area)):out[f'+{i+1}']=rings(g,0)
json.dump(out,open(sys.argv[2],'w'),separators=(',',':'),ensure_ascii=False)
print(len(out),len(json.dumps(out)),{k:len(v) for k,v in out.items()})
