import json,os,sys,urllib.request as U
E=os.environ["MAKEFUN_ENV_URL"]
D={1:(0,1),-1:(2,3),2:(0,1,2,3),-2:(0,1,2,3)}
RC=[(i//4,(i%4)*2+(i//4)%2)for i in range(32)];R,FC=zip(*RC)
def IX(r,f):return r*4+(f-r%2)//2 if 0<=r<8 and 0<=f<8 else -1
def MID(a,c):return IX((R[a]+R[c])//2,(FC[a]+FC[c])//2)
DR=((1,-1),(1,1),(-1,-1),(-1,1));ST=[];JP=[]
for i in range(32):
 r,f=RC[i];s=[];j=[]
 for dr,df in DR:
  r1,f1=r+dr,f+df;r2,f2=r+2*dr,f+2*df
  s.append(IX(r1,f1))
  j.append((IX(r1,f1),IX(r2,f2))if IX(r2,f2)>=0 else None)
 ST.append(tuple(s));JP.append(tuple(j))
MIR=[IX(7-r,f)for r,f in RC];ADV=(6,5,6,10,15,22,32,0);PM=[];PK=[]
for i in range(32):
 r,f=RC[i];c=3.5-abs(f-3.5)
 PM.append(100+ADV[r]+int(c*2));PK.append(300+int((c+3.5-abs(r-3.5))*3))
def dfs(b,i,p,path,out):
 f=0
 for d in D[p]:
  j=JP[i][d]
  if j:
   m,l=j
   if b[m]*p<0 and b[l]==0:
    f=1;v=b[m];b[i]=0;b[m]=0;b[l]=p;q=path+[l]
    if p*p==1 and R[l]==(7 if p>0 else 0):out.append(tuple(q))
    else:dfs(b,l,p,q,out)
    b[i]=p;b[m]=v;b[l]=0
 if not f and len(path)>1:out.append(tuple(path))
def gen(b,sd):
 caps=[];ms=[]
 for i in range(32):
  p=b[i]
  if p*sd>0:
   dfs(b,i,p,[i],caps)
   for d in D[p]:
    t=ST[i][d]
    if t>=0 and b[t]==0:ms.append((i,t))
 return (caps,1)if caps else(ms,0)
def app(b,mv):
 nb=list(b);p=nb[mv[0]];nb[mv[0]]=0
 for x,y in zip(mv,mv[1:]):
  if abs(R[x]-R[y])==2:nb[MID(x,y)]=0
 if p*p==1 and R[mv[-1]]==(7 if p>0 else 0):p*=2
 nb[mv[-1]]=p;return nb
def ev(b):
 s=md=n=0
 for i in range(32):
  p=b[i]
  if p:
   n+=1;v=100 if p*p==1 else 300
   if p>0:s+=PM[i]if p==1 else PK[i];md+=v
   else:s-=PM[MIR[i]]if p==-1 else PK[MIR[i]];md-=v
   for d in D[p]:
    t=ST[i][d]
    if t>=0 and b[t]==0:s+=2 if p>0 else -2
 return s+md*(24-n)//8
TT={};HIST=[[0]*32 for _ in range(32)];KILL=[[0,0]for _ in range(256)]
NODES=0;BUD=11000
class Ab(Exception):pass
def order(b,ms,ttm,pl):
 def sc(m):
  s=1000000 if m==ttm else 0
  for x,y in zip(m,m[1:]):
   if abs(R[x]-R[y])==2:
    v=b[MID(x,y)];s+=100000+(300 if v*v==4 else 100)
  if abs(b[m[0]])==1 and R[m[-1]]in(0,7):s+=50000
  if m in KILL[pl]:s+=40000
  return s+HIST[m[0]][m[-1]]
 ms.sort(key=sc,reverse=True)
def search(b,sd,d,a,be,nc,pl):
 global NODES;NODES+=1
 if NODES>BUD:raise Ab
 if nc>=40:return 0
 ms,cap=gen(b,sd)
 if not ms:return -100000+pl
 if d<=0 and not cap:return sd*ev(b)
 key=(tuple(b),sd);ttm=None;ent=TT.get(key)
 if ent:
  ttm=ent[3]
  if ent[0]>=d:
   sc,fl=ent[1],ent[2]
   if fl==0:return sc
   if fl==1:a=max(a,sc)
   else:be=min(be,sc)
   if a>=be:return sc
 order(b,ms,ttm,pl);best=-10**9;bm=ms[0];a0=a;nd=d-1 if len(ms)>1 else d
 for i,m in enumerate(ms):
  nb=app(b,m);ncn=0 if cap else nc+1;r=1 if i>2 and d>2 and not cap else 0
  v=-search(nb,-sd,nd-r,-be,-a,ncn,pl+1)
  if r and v>a:v=-search(nb,-sd,nd,-be,-a,ncn,pl+1)
  if v>best:best=v;bm=m
  if v>a:a=v
  if a>=be:
   if not cap:KILL[pl]=[m,KILL[pl][0]];HIST[m[0]][m[-1]]+=d*d
   break
 if not ent or d>=ent[0]:
  TT[key]=(d,best,0 if a0<best<be else 1 if best>=be else 2,bm)
 return best
def root(b,sd,nc):
 global NODES
 if len(TT)>150000:TT.clear()
 ms,cap=gen(b,sd)
 if len(ms)==1:return ms[0]
 order(b,ms,None,0);best=ms[0];NODES=0
 for d in range(1,40):
  a=-10**9;cb=best;cs=-10**9
  try:
   for m in ms:
    v=-search(app(b,m),-sd,d-1,-10**9,-a,0 if cap else nc+1,1)
    if v>cs:cs=v;cb=m
    if v>a:a=v
  except Ab:break
  best=cb;ms.remove(best);ms.insert(0,best)
  if cs>90000:break
 return best
def post(path,body):
 req=U.Request(E+path,data=json.dumps(body).encode())
 try:
  with U.urlopen(req)as r:return json.load(r)
 except Exception:return None
MAP=dict(zip(".bBwW",(0,1,2,-1,-2)))
while True:
 g=post("/game",{})
 if not g or g["status"]=="done":break
 while g["status"]=="your_move":
  a=g["position"].split();b=[MAP[c]for c in a[0]];L=g["legal_moves"]
  try:mv="".join("abcdefgh"[FC[s]]+str(R[s]+1)for s in root(b,1 if a[1]=="b"else -1,int(a[2])))
  except Exception:mv=L[0]
  if mv not in L:mv=L[0]
  g=post("/move",{"game":g["game"],"move":mv})or post("/move",{"game":g["game"],"move":L[0]})
  if not g:sys.exit(1)
