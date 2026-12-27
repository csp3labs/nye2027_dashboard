import sys,re,requests,io,concurrent.futures as cf,pyarrow as pa,pyarrow.parquet as pq,time
theme,typ,cols=sys.argv[1],sys.argv[2],sys.argv[3].split(',')
B="https://overturemaps-us-west-2.s3.us-west-2.amazonaws.com/";X0,Y0,X1,Y1=116.8,7.6,124.6,21.3
S=requests.Session();S.mount('https://',requests.adapters.HTTPAdapter(pool_maxsize=40,max_retries=3))
class F(io.RawIOBase):
    def __init__(s,u,n):s.u,s.n,s.p=u,n,0
    def seekable(s):return True
    def readable(s):return True
    def tell(s):return s.p
    def seek(s,o,w=0):s.p=o if w==0 else s.p+o if w==1 else s.n+o;return s.p
    def read(s,k=-1):
        k=s.n-s.p if k is None or k<0 else min(k,s.n-s.p)
        if k<=0:return b''
        d=S.get(s.u,headers={'Range':f'bytes={s.p}-{s.p+k-1}'},timeout=60);d.raise_for_status();s.p+=k;return d.content
    def readinto(s,b):
        d=s.read(len(b));b[:len(d)]=d;return len(d)
ks=[];tok=''
while 1:
    r=S.get(B,params={'list-type':2,'prefix':f'release/2026-12-16.0/theme={theme}/type={typ}/',**({'continuation-token':tok} if tok else {})},timeout=30).text
    ks+=re.findall(r'<Key>(.*?\.parquet)</Key>.*?<Size>(\d+)</Size>',r,re.S);m=re.search('<NextContinuationToken>(.*?)<',r)
    if not m:break
    tok=m[1]
def one(k):
    f=pq.ParquetFile(F(B+k[0],int(k[1])));md=f.metadata;hit=[]
    ix={md.schema.column(i).path:i for i in range(len(md.schema))}
    for g in range(md.num_row_groups):
        st=lambda c:md.row_group(g).column(ix['bbox.'+c]).statistics
        if st('xmin').min<=X1 and st('xmax').max>=X0 and st('ymin').min<=Y1 and st('ymax').max>=Y0:hit.append(g)
    out=[]
    for g in hit:
        t=f.read_row_group(g,columns=cols+['bbox','geometry']);b=t['bbox'].combine_chunks()
        import pyarrow.compute as pc
        q=pc.and_(pc.and_(pc.less_equal(b.field('xmin'),X1),pc.greater_equal(b.field('xmax'),X0)),pc.and_(pc.less_equal(b.field('ymin'),Y1),pc.greater_equal(b.field('ymax'),Y0)))
        t=t.filter(pc.and_(q,pc.and_(pc.equal(t['country'],'PH'),pc.is_in(t['subtype'],pa.array(['region','county','localadmin','locality','macrocounty','macroregion'])))))
        if len(t):out.append(t)
    return out
t0=time.time();R=[]
with cf.ThreadPoolExecutor(8) as e:
    for o in e.map(one,ks):R+=o
T=pa.concat_tables(R);pq.write_table(T,f'geo/{typ}.parquet');print(typ,len(ks),'files',len(T),'rows',round(time.time()-t0),'s')
