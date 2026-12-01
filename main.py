import json,os,random,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
def nx(q,a,b,n):
 r=(q>>2)+a*n;f=(q&3)*2+(q>>2&1)+b*n
 return r*4+(f>>1) if 0<=r<8 and 0<=f<8 else -1
D=((1,-1),(1,1),(-1,-1),(-1,1))
S=[[nx(q,a,b,1) for a,b in D] for q in range(32)]
J=[[nx(q,a,b,2) for a,b in D] for q in range(32)]
VM=(99,108,104,108,100,100,100,99,101,105,105,102,104,107,107,103,106,110,110,107,111,114,114,110,115,116,116,116,100,100,100,99)
VK=(294,300,303,297,300,306,303,297,300,306,309,303,306,312,309,303,303,309,312,306,303,309,306,300,297,303,306,300,297,303,300,294)
def tb(v):return [[sum(v[8*j+i] for i in range(8) if x>>i&1) for x in range(256)] for j in range(4)]
TM=tb(VM);TK=tb(VK);UM=tb(VM[::-1]);UK=tb(VK[::-1])
CR=(15<<28,15);TT={};R=random.Random(7);Z=[R.getrandbits(64) for _ in range(170)]
def gen(b,w,k,c):
 us=(b,w)[c];th=(w,b)[c];oc=us|th
 cr=CR[c];ds=(0,1) if c==0 else (2,3);out=[];pl=[]
 p=us
 while p:
  y=p&-p;q=y.bit_length()-1;p^=y;pl.append(q)
  g=k>>q&1
  jm(q,g,(0,1,2,3) if g else ds,oc^y,th,0,cr,(q,),out)
 if out:return out
 for q in pl:
  g=k>>q&1
  for d in ((0,1,2,3) if g else ds):
   t=S[q][d]
   if t>=0 and not oc>>t&1:out.append(((q,t),0))
 return out
def jm(q,kg,ds,oc,th,tk,cr,pa,out):
 an=False
 for d in ds:
  l=J[q][d]
  if l<0 or oc>>l&1:continue
  m=S[q][d]
  if not th>>m&1:continue
  an=True;t=tk|1<<m
  if not kg and cr>>l&1:out.append((pa+(l,),t))
  else:jm(l,kg,ds,oc&~(1<<m),th&~(1<<m),t,cr,pa+(l,),out)
 if not an and tk:out.append((pa,tk))
def E(T,x):return T[0][x&255]+T[1][x>>8&255]+T[2][x>>16&255]+T[3][x>>24&255]
def ev(b,w,k,c):
 s=E(TM,b&~k)+E(TK,b&k)-E(UM,w&~k)-E(UK,w&k)
 return s if c==0 else -s
def ap(b,w,k,c,h,f,t,tk):
 y=1<<f;z=1<<t
 kg=k>>f&1;nk=kg or (CR[c]>>t&1)
 kk=k&~tk
 if kg:kk^=y|z
 elif nk:kk|=z
 h^=Z[(c*2+kg)*32+f]^Z[(c*2+nk)*32+t]^Z[128]
 v=tk
 while v:
  u=v&-v;q=u.bit_length()-1;v^=u
  h^=Z[((1-c)*2+(k>>q&1))*32+q]
 if c==0:return b^y|z,w&~tk,kk,h
 return b&~tk,w^y|z,kk,h
N=0;LIM=6000
class AB(Exception):pass
def srch(b,w,k,c,h,d,a,t,p,q):
 global N;N+=1
 if N>LIM:raise AB
 if q>=40:return 0
 ky=h^Z[129+q];e=TT.get(ky)
 if e and e[0]>=d and (e[2]==0 or e[2]==1 and e[1]>=t or e[2]==2 and e[1]<=a):return e[1]
 mv=gen(b,w,k,c)
 if not mv:return -100000+p
 cp=mv[0][1]
 if d<=0 and not cp:return ev(b,w,k,c)
 if cp:mv.sort(key=lambda m:m[1].bit_count(),reverse=True)
 if e and e[3] in mv:mv.remove(e[3]);mv.insert(0,e[3])
 bs=-1000000;bm=mv[0];a0=a
 for pa,tk in mv:
  nb,nw,nk,nh=ap(b,w,k,c,h,pa[0],pa[-1],tk)
  s=-srch(nb,nw,nk,1-c,nh,d-1,-t,-a,p+1,0 if tk else q+1)
  if s>bs:bs=s;bm=(pa,tk)
  if s>a:a=s
  if a>=t:break
 TT[ky]=(d,bs,0 if bs>a0 and bs<t else 1 if bs>=t else 2,bm)
 return bs
def root(b,w,k,c,h,q):
 mv=gen(b,w,k,c)
 if len(mv)==1:return mv[0]
 sc=dict.fromkeys(mv,0);best=mv[0]
 for d in range(1,16):
  global N;N=0
  try:
   od=sorted(mv,key=lambda m:-sc[m]);a=-1000000
   for m in od:
    nb,nw,nk,nh=ap(b,w,k,c,h,m[0][0],m[0][-1],m[1])
    sc[m]=-srch(nb,nw,nk,1-c,nh,d-1,-1000000,-a,1,0 if m[1] else q+1)
    if sc[m]>a:a=sc[m]
   best=max(od,key=lambda m:sc[m])
   if sc[best]>=99900:break
  except AB:break
 return best
def post(p,bo):
 with u.urlopen(U+p,json.dumps(bo).encode()) as s:return json.load(s)
def choose(pos,legal):
 p=pos.split();s=p[0];sd=p[1]=="w";qc=int(p[2])
 b=sum(1<<i for i,c in enumerate(s) if c in"bB");w=sum(1<<i for i,c in enumerate(s) if c in"wW");k=sum(1<<i for i,c in enumerate(s) if c in"BW")
 h=Z[128] if sd else 0
 for bb,o in((b,0),(w,2)):
  x=bb
  while x:
   y=x&-x;q=y.bit_length()-1;x^=y;h^=Z[(o+(k>>q&1))*32+q]
 try:
  pa,tk=root(b,w,k,sd,h,qc)
  t="".join("abcdefgh"[(q&3)*2+((q>>2)&1)]+str((q>>2)+1) for q in pa)
  return [t]+[m for m in legal if m!=t]
 except Exception:return sorted(legal,key=lambda m:-(len(m)//2-1) if abs(int(m[3])-int(m[1]))==2 else 0)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  for mv in choose(g["position"],g["legal_moves"]):
   try:g=post("/move",{"game":g["game"],"move":mv});break
   except Exception:continue
  else:g=post("/resign",{"game":g["game"]})
