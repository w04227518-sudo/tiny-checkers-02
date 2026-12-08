import os,json,urllib.request as u
INF=99999;NB=15000
def nb(i,dr,df):
 r=i>>2;f=(i&3)*2+(r&1);a=r+dr;b=f+df
 return(a<<2)+((b-(a&1))//2) if 0<=a<8 and 0<=b<8 else -1
D=((1,-1),(1,1),(-1,-1),(-1,1))
S=[nb(i,dr,df) for i in range(32) for dr,df in D]
J=[nb(i,2*dr,2*df) for i in range(32) for dr,df in D]
def cap(b,i,p,pa,ta,o):
 r=0
 for d in range(4):
  if p*p!=4 and d//2!=(p<0):continue
  m=S[i*4+d];j=J[i*4+d]
  if m>=0 and j>=0 and b[m]and b[m]*p<0 and not b[j]:
   q=b[m];b[m]=0;b[i]=0;b[j]=p;r=1
   if(p==1 and j>=28)or(p==-1 and j<4):o.append((pa+(j,),ta+(m,)))
   else:r|=cap(b,j,p,pa+(j,),ta+(m,),o)
   b[m]=q;b[i]=p;b[j]=0
 if not r and len(pa)>1:o.append((pa,ta))
 return r
def moves(b,s):
 o=[]
 for i,p in enumerate(b):
  if p*s>0:cap(b,i,p,(i,),(),o)
 if o:return o
 for i,p in enumerate(b):
  if p*s>0:
   for d in range(4):
    if p*p!=4 and d//2!=(p<0):continue
    j=S[i*4+d]
    if j>=0 and not b[j]:o.append(((i,j),()))
 return o
def do(b,mv):
 pa,ta=mv;p=b[pa[0]];cs=[b[t] for t in ta]
 for t in ta:b[t]=0
 b[pa[0]]=0
 cr=(p==1 and pa[-1]>=28)or(p==-1 and pa[-1]<4)
 b[pa[-1]]=2 if cr and p>0 else(-2 if cr else p)
 return p,cs,cr
def undo(b,mv,p,cs,cr):
 pa,ta=mv;b[pa[-1]]=0;b[pa[0]]=p
 for t,v in zip(ta,cs):b[t]=v
def ev(b):
 n=sum(1 for p in b if p);kv=140+(24-n)*6
 s=0;bk=0;wk=0;eb=0;ew=0
 for i,p in enumerate(b):
  if not p:continue
  r=i>>2;f=(i&3)*2+(r&1);c=4 if 2<=f<=5 else 0
  if abs(p)==1:
   a=r if p>0 else 7-r
   s+=p*(100+3*a+c+(6 if a==0 else 0)+(10 if a>=5 else 0))
  else:
   q=p//2;kb=3+max(0,10-n) if 2<=f<=5 and 2<=r<=5 else 0
   s+=q*(kv+kb);bk+=q>0;wk+=q<0
   cc=min(r,7-r)+min(f,7-f);eb+=(6-cc)*(q>0);ew+=(6-cc)*(q<0)
 d=bk-wk
 if n<=8 and d:s+=8*d*(ew if d>0 else eb)
 return s
class Abort(Exception):pass
N=[0];TT={}
def ordr(ms,tm):
 def k(mv):
  v=10000 if mv==tm else 0
  if mv[1]:v+=1000+10*len(mv[1])
  return -v
 return sorted(ms,key=k)
def qs(b,s,a,be,pl,pc):
 N[0]+=1
 if N[0]>=NB:raise Abort
 ms=moves(b,s)
 if not ms:return -INF+pl
 if not ms[0][1]:
  v=ev(b)*s
  return v-pc*2*(1 if v>0 else -1 if v<0 else 0)
 bs=-INF
 for mv in sorted(ms,key=lambda m:-len(m[1])):
  p,cs,cr=do(b,mv)
  try:v=-qs(b,-s,-be,-a,pl+1,0)
  finally:undo(b,mv,p,cs,cr)
  if v>bs:bs=v
  if v>a:a=v
  if a>=be:break
 return bs
def sr(b,s,a,be,d,pl,pc):
 N[0]+=1
 if N[0]>=NB:raise Abort
 if d<=0:return qs(b,s,a,be,pl,pc)
 ms=moves(b,s)
 if not ms:return -INF+pl
 k=(bytes([p+2 for p in b]),s,pc)
 e=TT.get(k)
 tm=e[3] if e else None
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:a=max(a,e[1])
  else:be=min(be,e[1])
  if a>=be:return e[1]
 bs=-INF;bm=None;aa=a
 for mv in ordr(ms,tm):
  p,cs,cr=do(b,mv)
  np=0 if mv[1] else pc+1
  try:v=-sr(b,-s,-be,-a,d-1,pl+1,np)
  finally:undo(b,mv,p,cs,cr)
  if v>bs:bs=v;bm=mv
  if v>a:a=v
  if a>=be:break
 TT[k]=(d,bs,2 if bs<=aa else 1 if bs>=be else 0,bm)
 return bs
def choose(b,s,pc):
 ms=moves(b,s)
 if not ms:return None,0
 if len(ms)==1:return ms[0],0
 if len(TT)>200000:TT.clear()
 best=ms[0];bs=-INF
 for d in range(1,11):
  N[0]=0
  a=-INF;cb=ms[0];ok=True
  for mv in ordr(ms,best):
   p,cs,cr=do(b,mv)
   np=0 if mv[1] else pc+1
   try:v=-sr(b,-s,-INF,-a,d-1,1,np)
   except Abort:undo(b,mv,p,cs,cr);ok=False;break
   undo(b,mv,p,cs,cr)
   if v>a:a=v;cb=mv
  if not ok:break
  best,bs=cb,a
  if a>9000:break
 return best,bs
U=os.environ.get("MAKEFUN_ENV_URL")
def rq(p,d):
 r=u.Request(U+p,data=json.dumps(d).encode(),headers={"Content-Type":"application/json"})
 try:
  with u.urlopen(r) as x:return json.load(x)
 except Exception:raise SystemExit(1)
g=0
if U:
 while True:
  st=rq("/game",{})
  if st.get("status")=="done":break
  if st.get("status")!="your_move":break
  g=st.get("game",g)
  pa=st["position"].split()
  bd=[{".":0,"b":1,"B":2,"w":-1,"W":-2}[c] for c in pa[0]]
  s=1 if pa[1]=="b" else -1
  pc=int(pa[2]) if len(pa)>2 else 0
  mv,sc=choose(bd,s,pc)
  lm=st.get("legal_moves") or []
  tx=""
  if mv:tx="".join("abcdefgh"[(q&3)*2+((q>>2)&1)]+str((q>>2)+1) for q in mv[0])
  if tx not in lm:tx=lm[0] if lm else ""
  rq("/move",{"game":g,"move":tx})
