import sys,json,urllib.request as u,os
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)]
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1)
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8 and (x+y)%2==0:
   j=x*4+(y-(x&1))//2;S[i][d]=j
   x2,y2=r+2*a,f+2*b
   if 0<=x2<8 and 0<=y2<8:J[i][d]=x2*4+(y2-(x2&1))//2
def cap(b,i,p,pa,ta,out):
 f=0
 for d in range(4):
  if p==1 and d>1:continue
  if p==-1 and d<2:continue
  m=S[i][d];j=J[i][d]
  if m>=0 and j>=0 and b[m]*p<0 and b[j]==0:
   f=1;q=b[m];b[m]=0;b[i]=0;b[j]=p
   if (p==1 and j>=28) or (p==-1 and j<4):out.append((pa+(j,),ta+(m,)))
   elif not cap(b,j,p,pa+(j,),ta+(m,),out):out.append((pa+(j,),ta+(m,)))
   b[j]=0;b[i]=p;b[m]=q
 return f
def moves(b,s):
 o=[]
 for i,p in enumerate(b):
  if p*s>0:cap(b,i,p,(i,),(),o)
 if o:return o
 for i,p in enumerate(b):
  if p*s>0:
   for d in range(4):
    if p==1 and d>1:continue
    if p==-1 and d<2:continue
    j=S[i][d]
    if j>=0 and b[j]==0:o.append(((i,j),()))
 return o
def do(b,mv):
 pa,ta=mv;p=b[pa[0]];cp=[b[t] for t in ta]
 for t in ta:b[t]=0
 b[pa[0]]=0;cr=(p==1 and pa[-1]>=28) or (p==-1 and pa[-1]<4)
 b[pa[-1]]=(2 if p>0 else -2) if cr else p
 return p,cp,cr
def undo(b,mv,p,cp,cr):
 pa,ta=mv;b[pa[0]]=p;b[pa[-1]]=0
 for t,v in zip(ta,cp):b[t]=v
def ev(b):
 n=sum(1 for p in b if p);kv=140+(24-n)*6;kb=3+max(0,10-n);s=0
 for i,p in enumerate(b):
  if p:
   r=i>>2;f=(i&3)*2+(r&1);c=4 if 2<=f<=5 else 0;ce=2<=f<=5 and 2<=r<=5
   if p==1:s+=100+3*r+c+(6 if r==0 else 0)+(8 if r>=5 else 0)
   elif p==2:s+=kv+(kb if ce else 0)
   elif p==-1:s-=100+3*(7-r)+c+(6 if r==7 else 0)+(8 if r<=2 else 0)
   else:s-=kv+(kb if ce else 0)
 return s
INF=99999;TT={};N=[0];NB=20000
class A(Exception):pass
def q(b,s,al,be,pl):
 N[0]+=1
 if N[0]>=NB:raise A
 ms=moves(b,s)
 if not ms:return -INF+pl
 cs=[m for m in ms if m[1]]
 if cs:
  cs.sort(key=lambda m:-len(m[1]));v=-INF
  for m in cs:
   p,c,cr=do(b,m)
   try:v=max(v,-q(b,-s,-be,-al,pl+1))
   finally:undo(b,m,p,c,cr)
   if v>=be:return v
   if v>al:al=v
  return v
 return ev(b)*s
def sr(b,s,al,be,d,pl):
 N[0]+=1
 if N[0]>=NB:raise A
 if d<=0:return q(b,s,al,be,pl)
 ms=moves(b,s)
 if not ms:return -INF+pl
 k=(bytes([p+2 for p in b]),s);e=TT.get(k);a0=al;b0=be
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>al:al=e[1]
  if e[2]==2 and e[1]<be:be=e[1]
  if al>=be:return e[1]
 bm=e[3] if e else None
 ms.sort(key=lambda m:-((10000 if m==bm else 0)+(1000+10*len(m[1]) if m[1] else 0)))
 bv=-INF;best=None
 for m in ms:
  p,c,cr=do(b,m)
  try:v=-sr(b,-s,-be,-al,d-1,pl+1)
  finally:undo(b,m,p,c,cr)
  if v>bv:bv=v;best=m
  if v>al:al=v
  if al>=be:break
 TT[k]=(d,bv,0 if bv>a0 and bv<b0 else (1 if bv>=b0 else 2),best)
 return bv
def choose(b,s):
 ms=moves(b,s)
 if len(ms)<=1:return (ms[0] if ms else None),0
 if len(TT)>200000:TT.clear()
 best=None;bs=-INF
 for d in range(1,11):
  N[0]=0
  try:
   al=-INF;bb=None;bv=-INF
   for m in ms:
    p,c,cr=do(b,m)
    try:v=-sr(b,-s,-INF,-al,d-1,1)
    finally:undo(b,m,p,c,cr)
    if v>bv:bv=v;bb=m
    if v>al:al=v
   best=bb;bs=bv
   if bv>9000:break
  except A:break
 return best,bs
E=os.environ.get("MAKEFUN_ENV_URL")
if not E:sys.exit(1)
def post(p,d):
 r=u.Request(E+p,data=json.dumps(d).encode(),headers={"Content-Type":"application/json"})
 return json.load(u.urlopen(r))
def sq(i):
 r=i>>2;f=(i&3)*2+(r&1)
 return "abcdefgh"[f]+str(r+1)
mp={'.':0,'b':1,'B':2,'w':-1,'W':-2}
while True:
 g=post("/game",{})
 if g.get("status")=="done":break
 if g.get("status")!="your_move":break
 pa=g["position"].split();b=[0]*32
 for i,ch in enumerate(pa[0]):b[i]=mp[ch]
 s=1 if pa[1]=="b" else -1
 mv,sc=choose(b,s)
 tx="".join(sq(i) for i in mv[0]) if mv else g["legal_moves"][0]
 if tx not in g["legal_moves"]:tx=g["legal_moves"][0]
 post("/move",{"game":g["game"],"move":tx})
