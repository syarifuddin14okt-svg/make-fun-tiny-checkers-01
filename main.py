import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
NB=[]
for i in range(32):
 r=i//4;c=(i%4)*2+r%2;d=[]
 for dr,dc in ((1,-1),(1,1),(-1,-1),(-1,1)):
  nr=r+dr;nc=c+dc
  if 0<=nr<8 and 0<=nc<8:
   j=nr*4+nc//2;mr=nr+dr;mc=nc+dc
   k=mr*4+mc//2 if 0<=mr<8 and 0<=mc<8 else -1
   d.append((j,k))
  else:d.append((-1,-1))
 NB.append(d)
def jps(B,s,i,p,pa,ca,E,S,D):
 r=[]
 for d in (0,1,2,3) if p==S else D:
  m,l=NB[i][d]
  if l>=0 and B[m] in E and B[l]==".":
   q=B[m];B[m]=".";B[i]=".";B[l]=p
   if (p=="b" and l>=28) or (p=="w" and l<4):r.append((pa+(l,),ca+(m,)))
   else:
    x=jps(B,s,l,p,pa+(l,),ca+(m,),E,S,D);r+=x if x else [(pa+(l,),ca+(m,))]
   B[l]=".";B[m]=q;B[i]=p
 return r
def gen(B,s):
 S=s.upper();E="wW" if s=="b" else "bB";D=(0,1) if s=="b" else (2,3);mv=[]
 for i,p in enumerate(B):
  if p==s or p==S:
   for pa,ca in jps(B,s,i,p,(),(),E,S,D):mv.append((i,pa,ca))
 if mv:return mv
 for i,p in enumerate(B):
  if p==s or p==S:
   for d in (0,1,2,3) if p==S else D:
    m,l=NB[i][d]
    if m>=0 and B[m]==".":mv.append((i,(m,),()))
 return mv
def do(B,m):
 i,pa,ca=m;p=B[i];B[i]="."
 for c in ca:B[c]="."
 B[pa[-1]]=p.upper() if (p=="b" and pa[-1]>=28) or (p=="w" and pa[-1]<4) else p
def ev(B):
 t=0;n=0
 for i,p in enumerate(B):
  if p==".":continue
  n+=1;r=i//4;c=(i%4)*2+r%2
  if p=="b":t+=100+8*r+(4 if 2<=c<=5 else 0)
  elif p=="w":t-=100+8*(7-r)+(4 if 2<=c<=5 else 0)
  elif p=="B":t+=168+3*(3-abs(c-3))+3*(3-abs(r-3))
  else:t-=168+3*(3-abs(c-3))+3*(3-abs(r-3))
 return t*(40-n)//24
N=0;BUD=15000;TT={};K=[0]*16;H=[[0]*32 for _ in range(32)]
class Out(Exception):pass
def ab(B,s,d,a,b):
 global N
 N+=1
 if N>BUD:raise Out
 ms=gen(B,s)
 if not ms:return -9999-d
 if d<=0:
  q=ev(B) if s=="b" else -ev(B)
  if q>=b:return b
  if q>a:a=q
  for m in ms:
   if not m[2]:return a
   C=B[:];do(C,m)
   q=-ab(C,"w" if s=="b" else "b",0,-b,-a)
   if q>=b:return b
   if q>a:a=q
  return a
 key="".join(B)+s+str(d);e=TT.get(key)
 def ord(m):
  v=len(m[2])*20
  if (B[m[0]]=="b" and m[1][-1]>=28) or (B[m[0]]=="w" and m[1][-1]<4):v+=6
  if e and m==e[2]:v+=100
  if K[d]==m:v+=60
  v+=min(24,H[m[0]][m[1][0]])
  return -v
 ms.sort(key=ord);lo=-99999;hi=99999;bm=ms[0]
 for m in ms:
  C=B[:];do(C,m)
  q=-ab(C,"w" if s=="b" else "b",d-1,-b,-a)
  if q>=b:
   TT[key]=(q,1,m)
   if not m[2]:K[d]=m;H[m[0]][m[1][0]]+=d
   return b
  if q>a:a=q;bm=m
 TT[key]=(a,0,bm);return a
def sq(mv):return [mv[i:i+2] for i in range(0,len(mv),2)]
def ix(a):return (int(a[1])-1)*4+(ord(a[0])-97)//2
def nm(i):return F[(i%4)*2+(i//4)%2]+str(i//4+1)
def choose(pos,legal):
 global N
 B=list(pos.split()[0]);s=pos.split()[1]
 if len(legal)==1:return legal[0]
 lm=[]
 for mv in legal:
  q=sq(mv);pa=tuple(ix(x) for x in q[1:]);ca=[]
  for a,b in zip(q,q[1:]):
   if abs(int(b[1])-int(a[1]))==2:ca.append(ix(chr((ord(a[0])+ord(b[0]))//2)+str((int(a[1])+int(b[1]))//2)))
  lm.append((ix(q[0]),pa,tuple(ca)))
 best=lm[0];TT.clear()
 for d in (2,4,6,8,10):
  N=0
  try:
   bs=-99999;bm=lm[0]
   for m in lm:
    C=B[:];do(C,m)
    q=-ab(C,"w" if s=="b" else "b",d-1,-99999,-bs)
    if q>bs:bs=q;bm=m
   best=bm
  except Out:break
 i,pa,ca=best;out=nm(i)
 for x in pa:out+=nm(x)
 return out
def post(p,bd):
 rq=u.Request(E+p,data=json.dumps(bd).encode(),headers={"content-type":"application/json"})
 with u.urlopen(rq) as r:return json.load(r)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  try:mv=choose(g["position"],g["legal_moves"])
  except Exception:mv=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":mv})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
