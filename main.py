import json,os,sys,urllib.request as U
BG=25000
TT={};KL=[0]*40;N=[0]
INF=10**9
A=(0,1,2,3)
DIRS=(None,(0,1),A,(2,3),A)
C1=(0,2,5,7,7,5,2,0)
C2=(0,3,6,9,9,6,3,0)
def rc(i): return i//4,(i%4)*2+((i//4)&1)
def sq(r,f): return r*4+(f-(r&1))//2 if 0<=r<8 and 0<=f<8 else -1
def nm(i): r,f=rc(i);return "abcdefgh"[f]+str(r+1)
ST=[];E1=[];E2=[]
for i in range(32):
  r,f=rc(i)
  ST.append([sq(r+dr,f+df) for dr,df in ((1,-1),(1,1),(-1,-1),(-1,1))])
  E1.append(100+(0,0,3,7,13,22,36,0)[r]+C1[f]+(6 if r==0 else 0))
  E2.append(300+C2[f]+C2[r])
T=[None,E1,E2,[-x for x in E1[::-1]],[-x for x in E2[::-1]]]
def ev(B): return sum(T[p][i] for i,p in enumerate(B) if p)
def mid(a,b):
  ra,fa=rc(a);rb,fb=rc(b)
  return sq((ra+rb)//2,(fa+fb)//2) if abs(ra-rb)==2 else None
def _cap(B,i,pt,out):
  p=B[i];foe=(3,4) if p<3 else (1,2)
  for d in DIRS[p]:
    m=ST[i][d];l=ST[m][d] if m>=0 else -1
    if l<0 or B[l] or B[m] not in foe: continue
    q=B[m];B[i]=0;B[m]=0
    cr=(p==1)*(l>27)+(p==3)*(l<4)
    B[l]=p+1 if cr else p
    pt.append(l)
    if cr: out.append(tuple(pt))
    else:
      n0=len(out);_cap(B,l,pt,out)
      if len(out)==n0: out.append(tuple(pt))
    pt.pop();B[i]=p;B[m]=q;B[l]=0
def gen(B,sd):
  mine=(1,2) if sd==0 else (3,4);out=[]
  for i in range(32):
    if B[i] in mine: _cap(B,i,[i],out)
  if out: return out
  return [(i,s) for i in range(32) if B[i] in mine for d in DIRS[B[i]] if (s:=ST[i][d])>=0 and not B[s]]
def ap(B,pt):
  B=B[:];p=B[pt[0]];B[pt[0]]=0;cap=False
  for a,b in zip(pt,pt[1:]):
    m=mid(a,b)
    if m is not None: B[m]=0;cap=True
  e=pt[-1]
  p+=(p==1)*(e>27)+(p==3)*(e<4)
  B[e]=p
  return B,cap
def mk(B,pt):
  s=0
  for a,b in zip(pt,pt[1:]):
    m=mid(a,b)
    if m is not None: s+=100+200*(B[m]%2<1)
  p=B[pt[0]]
  s+=50*((p==1)*(pt[-1]>27)+(p==3)*(pt[-1]<4))
  return s
def so(B,mv): mv.sort(key=lambda p:-mk(B,p))
class Bail(Exception):pass
def qs(B,sd,nc,a,b,ply):
  N[0]+=1
  if N[0]>BG: raise Bail
  if nc>=40: return 0
  mv=gen(B,sd)
  if not mv: return -100000+ply
  if mid(mv[0][0],mv[0][1]) is None: return (ev(B) if sd==0 else -ev(B))*(80-nc)//80
  so(B,mv)
  bs=-INF
  for p in mv:
    B2,cp=ap(B,p);s=-qs(B2,1-sd,0,-b,-a,ply+1)
    if s>bs: bs=s
    if s>a: a=s
    if a>=b: break
  return bs
def srch(B,sd,nc,dep,a,b,ply):
  N[0]+=1
  if N[0]>BG: raise Bail
  if nc>=40: return 0
  if dep<=0: return qs(B,sd,nc,a,b,ply)
  key=(bytes(B),sd,nc);e=TT.get(key);ttm=e[3] if e else None
  if e and e[0]>=dep:
    if e[2]==0: return e[1]
    if e[2]==1: a=max(a,e[1])
    else: b=min(b,e[1])
    if a>=b: return e[1]
  mv=gen(B,sd)
  if not mv: return -100000+ply
  mv.sort(key=lambda p:(p!=ttm,-mk(B,p),p!=KL[ply]))
  bs=-INF;bm=None;a0=a
  for p in mv:
    B2,cp=ap(B,p);X=(B2,1-sd,0 if cp else nc+1,dep-1)
    s=-srch(*X,-b,-a,ply+1) if bs==-INF else -srch(*X,-a-1,-a,ply+1)
    if bs>-INF and a<s<b: s=-srch(*X,-b,-a,ply+1)
    if s>bs: bs=s;bm=p
    if s>a: a=s
    if a>=b:
      if mid(p[0],p[1]) is None: KL[ply]=p
      break
  TT[key]=(dep,bs,2 if bs<=a0 else 1 if bs>=b else 0,bm)
  return bs
def choose(B,sd,nc):
  mv=gen(B,sd)
  if len(mv)<2: return mv[0]
  N[0]=0
  so(B,mv)
  bs=mv[0]
  try:
    for dep in range(1,13):
      a=-INF
      for p in mv:
        B2,cp=ap(B,p);s=-srch(B2,1-sd,0 if cp else nc+1,dep-1,-INF,-a,1)
        if s>a: a=s;bs=p
      mv.remove(bs);mv.insert(0,bs)
  except Bail: pass
  return bs
EU=os.getenv("MAKEFUN_ENV_URL") or sys.exit("no env url")
def post(pt,d):
  try: return json.load(U.urlopen(U.Request(EU+pt,data=json.dumps(d).encode(),headers={"content-type":"application/json"})))
  except Exception: sys.exit(pt)
def parse(pos):
  t=pos.split()
  return [".bBwW".index(c) for c in t[0]],0 if t[1]=="b" else 1,int((t+["0"])[2])
while True:
  g=post("/game",{})
  if g["status"]=="done": break
  while g["status"]=="your_move":
    B,side,nc=parse(g["position"])
    lm=g["legal_moves"]
    ms="".join(nm(i) for i in choose(B,side,nc))
    if ms not in lm:
      ms=next((x for x in lm if x[:2]==ms[:2] and x[-2:]==ms[-2:]),lm[0])
    g=post("/move",{"game":g["game"],"move":ms})
