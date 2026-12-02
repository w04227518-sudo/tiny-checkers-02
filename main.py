import os,json,urllib.request as u
I=99999;N=[0];TT={}
D=((1,-1),(1,1),(-1,-1),(-1,1));S=[-1]*128;J=[-1]*128
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1)
 for d in range(4):
  a,b=D[d];x=r+a;y=f+b
  if 0<=x<8 and 0<=y<8:S[i*4+d]=x*4+(y-(x&1))//2
  x=r+2*a;y=f+2*b
  if 0<=x<8 and 0<=y<8:J[i*4+d]=x*4+(y-(x&1))//2
class A(Exception):pass
def ds(p):return range(4) if p*p==4 else range(2) if p>0 else range(2,4)
def cap(b,i,p,pa,tk,o):
 j=0
 for d in ds(p):
  m=S[i*4+d]
  if m>=0 and b[m]*p<0:
   l=J[i*4+d]
   if l>=0 and not b[l]:
    j=1;q=b[m];b[m]=0;b[i]=0;b[l]=p
    if p==1 and l>27 or p==-1 and l<4:o.append((pa+(l,),tk+(m,)))
    else:cap(b,l,p,pa+(l,),tk+(m,),o)
    b[m]=q;b[i]=p;b[l]=0
 if not j and len(pa)>1:o.append((pa,tk))
def mv(b,s):
 o=[]
 for i,p in enumerate(b):
  if p*s>0:cap(b,i,p,(i,),(),o)
 if o:return o
 for i,p in enumerate(b):
  if p*s>0:
   for d in ds(p):
    l=S[i*4+d]
    if l>=0 and not b[l]:o.append(((i,l),()))
 return o
def do(b,m):
 a,t=m;p=b[a[0]];v=[b[x] for x in t]
 for x in t:b[x]=0
 b[a[0]]=0;c=p==1 and a[-1]>27 or p==-1 and a[-1]<4;b[a[-1]]=p*2 if c else p
 return p,v,c
def un(b,m,o,v,c):
 a,t=m;b[a[-1]]=0;b[a[0]]=o
 for x,y in zip(t,v):b[x]=y
def ev(b):
 n=32-b.count(0);k=140+(24-n)*6;g=3+max(0,10-n);t=0
 for i,p in enumerate(b):
  if p:
   r=i>>2;f=(i&3)*2+(r&1);s=1 if p>0 else -1
   if p*p==1:
    q=r if p>0 else 7-r;t+=s*(100+3*q+4*(2<=f<=5)+6*(q==0)+8*(q>4))
   else:t+=s*(k+g*(2<=f<=5 and 2<=r<=5))
 return t
def qs(b,s,al,be,pl):
 N[0]+=1
 if N[0]>=20000:raise A
 m=mv(b,s)
 if not m:return -I+pl
 c=[x for x in m if x[1]]
 if not c:return ev(b)*s
 c.sort(key=lambda x:-len(x[1]))
 for x in c:
  o=do(b,x)
  try:v=-qs(b,-s,-be,-al,pl+1)
  finally:un(b,x,*o)
  if v>al:al=v
  if al>=be:break
 return al
def sr(b,s,al,be,d,pl):
 N[0]+=1
 if N[0]>=20000:raise A
 if d<=0:return qs(b,s,al,be,pl)
 m=mv(b,s)
 if not m:return -I+pl
 k=(bytes([p+2 for p in b]),s);e=TT.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>al:al=e[1]
  if e[2]==2 and e[1]<be:be=e[1]
  if al>=be:return e[1]
 a=al;bm=0;bs=-I
 m.sort(key=lambda x:(10000 if e and x==e[3] else 0)+(1000+10*len(x[1]) if x[1] else 0),reverse=True)
 for x in m:
  o=do(b,x)
  try:v=-sr(b,-s,-be,-al,d-1,pl+1)
  finally:un(b,x,*o)
  if v>bs:bs=v;bm=x
  if v>al:al=v
  if al>=be:break
 TT[k]=(d,bs,1 if bs>=be else 2 if bs<=a else 0,bm)
 return bs
def ch(b,s):
 m=mv(b,s)
 if len(m)<2:return m[0]
 if len(TT)>200000:TT.clear()
 bm=m[0];bs=-I
 for d in range(1,11):
  N[0]=0;al=-I;cb=bm;cs=-I
  try:
   for x in m:
    o=do(b,x)
    try:v=-sr(b,-s,-I,-al,d-1,1)
    finally:un(b,x,*o)
    if v>cs:cs=v;cb=x
    if v>al:al=v
  except A:break
  bm,bs=cb,cs
  if bs>9000:break
 return bm
def post(p,d):
 q=u.Request(U+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
 try:
  with u.urlopen(q) as r:return json.load(r)
 except Exception as e:
  if getattr(e,'code',0) and e.code>=400:raise SystemExit(1)
  raise
U=os.environ.get('MAKEFUN_ENV_URL')
if not U:raise SystemExit(2)
while 1:
 g=post('/game',{})
 if g.get('status')=='done':break
 if g.get('status')!='your_move':break
 p=g['position'].split();b=[0]*32
 for i,h in enumerate(p[0]):b[i]=(0,1,2,-1,-2)['.bBwW'.find(h)]
 s=1 if p[1]=='b' else -1
 m=ch(b,s);t=''.join('abcdefgh'[(x&3)*2+((x>>2)&1)]+str((x>>2)+1) for x in m[0])
 if t not in g['legal_moves']:t=g['legal_moves'][0]
 post('/move',{'game':g['game'],'move':t})
