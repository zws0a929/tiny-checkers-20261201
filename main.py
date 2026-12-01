import os,json,random,urllib.request as u
W=os.environ["MAKEFUN_ENV_URL"]
def nz(q,a,b,z):
 v=(q>>2)+a*z;e=(q&3)*2+(q>>2&1)+b*z
 return v*4+(e>>1) if 0<=v<8 and 0<=e<8 else -1
C=((1,-1),(1,1),(-1,-1),(-1,1))
P=[[nz(q,a,b,1) for a,b in C] for q in range(32)]
K=[[nz(q,a,b,2) for a,b in C] for q in range(32)]
VA=(99,108,104,108,100,100,100,99,101,105,105,102,104,107,107,103,106,110,110,107,111,114,114,110,115,116,116,116,100,100,100,99)
VB=(294,300,303,297,300,306,303,297,300,306,309,303,306,312,309,303,303,309,312,306,303,309,306,300,297,303,306,300,297,303,300,294)
def mk(v):return [[sum(v[8*j+i] for i in range(8) if x>>i&1) for x in range(256)] for j in range(4)]
TA=mk(VA);TB=mk(VB);UA=mk(VA[::-1]);UB=mk(VB[::-1])
CQ=(15<<28,15);TU={};G=random.Random(7);Q=[G.getrandbits(64) for _ in range(170)]
def gmn(b,w,k,c):
 ow=(b,w)[c];fo=(w,b)[c];al=ow|fo
 cr=CQ[c];ds=(0,1) if c==0 else (2,3);rs=[];ls=[]
 x=ow
 while x:
  y=x&-x;q=y.bit_length()-1;x^=y;ls.append(q)
  h=k>>q&1
  jp(q,h,(0,1,2,3) if h else ds,al^y,fo,0,cr,(q,),rs)
 if rs:return rs
 for q in ls:
  h=k>>q&1
  for i in ((0,1,2,3) if h else ds):
   t=P[q][i]
   if t>=0 and not al>>t&1:rs.append(((q,t),0))
 return rs
def jp(q,kg,ds,al,fo,tk,cr,pa,rs):
 fd=False
 for i in ds:
  l=K[q][i]
  if l<0 or al>>l&1:continue
  m=P[q][i]
  if not fo>>m&1:continue
  fd=True;t=tk|1<<m
  if not kg and cr>>l&1:rs.append((pa+(l,),t))
  else:jp(l,kg,ds,al&~(1<<m),fo&~(1<<m),t,cr,pa+(l,),rs)
 if not fd and tk:rs.append((pa,tk))
def F(T,x):return T[0][x&255]+T[1][x>>8&255]+T[2][x>>16&255]+T[3][x>>24&255]
def vl(b,w,k,c):
 v=F(TA,b&~k)+F(TB,b&k)-F(UA,w&~k)-F(UB,w&k)
 return v if c==0 else -v
def ay(b,w,k,c,h,f,t,tk):
 a=1<<f;o=1<<t
 kg=k>>f&1;nk=kg or (CQ[c]>>t&1)
 kn=k&~tk
 if kg:kn^=a|o
 elif nk:kn|=o
 h^=Q[(c*2+kg)*32+f]^Q[(c*2+nk)*32+t]^Q[128]
 x=tk
 while x:
  u=x&-x;q=u.bit_length()-1;x^=u
  h^=Q[((1-c)*2+(k>>q&1))*32+q]
 if c==0:return b^a|o,w&~tk,kn,h
 return b&~tk,w^a|o,kn,h
M=0;LMX=6000
class AC(Exception):pass
def sea(b,w,k,c,h,d,l,g,p,n):
 global M;M+=1
 if M>LMX:raise AC
 if n>=40:return 0
 ky=h^Q[129+n];y=TU.get(ky)
 if y and y[0]>=d and (y[2]==0 or y[2]==1 and y[1]>=g or y[2]==2 and y[1]<=l):return y[1]
 ms=gmn(b,w,k,c)
 if not ms:return -100000+p
 cp=ms[0][1]
 if d<=0 and not cp:return vl(b,w,k,c)
 if cp:ms.sort(key=lambda m:m[1].bit_count(),reverse=True)
 if y and y[3] in ms:ms.remove(y[3]);ms.insert(0,y[3])
 bv=-1000000;bb=ms[0];a0=l
 for pa,tk in ms:
  nb,nw,nk,nh=ay(b,w,k,c,h,pa[0],pa[-1],tk)
  v=-sea(nb,nw,nk,1-c,nh,d-1,-g,-l,p+1,0 if tk else n+1)
  if v>bv:bv=v;bb=(pa,tk)
  if v>l:l=v
  if l>=g:break
 TU[ky]=(d,bv,0 if bv>a0 and bv<g else 1 if bv>=g else 2,bb)
 return bv
def rot(b,w,k,c,h,q):
 ms=gmn(b,w,k,c)
 if len(ms)==1:return ms[0]
 sc=dict.fromkeys(ms,0);bt=ms[0]
 for i in range(1,16):
  global M;M=0
  try:
   od=sorted(ms,key=lambda x:-sc[x]);a=-1000000
   for x in od:
    nb,nw,nk,nh=ay(b,w,k,c,h,x[0][0],x[0][-1],x[1])
    sc[x]=-sea(nb,nw,nk,1-c,nh,i-1,-1000000,-a,1,0 if x[1] else q+1)
    if sc[x]>a:a=sc[x]
   bt=max(od,key=lambda x:sc[x])
   if sc[bt]>=99900:break
  except AC:break
 return bt
def rq(p,bo):
 with u.urlopen(W+p,json.dumps(bo).encode()) as s:return json.load(s)
def pick(pos,legal):
 z=pos.split();g=z[0];sw=z[1]=="w";qn=int(z[2])
 b=sum(1<<i for i,c in enumerate(g) if c in"bB");w=sum(1<<i for i,c in enumerate(g) if c in"wW");k=sum(1<<i for i,c in enumerate(g) if c in"BW")
 h=Q[128] if sw else 0
 for xx,j in((b,0),(w,2)):
  v=xx
  while v:
   y=v&-v;q=y.bit_length()-1;v^=y;h^=Q[(j+(k>>q&1))*32+q]
 try:
  pc,tk=rot(b,w,k,sw,h,qn)
  n="".join("abcdefgh"[(q&3)*2+((q>>2)&1)]+str((q>>2)+1) for q in pc)
  return [n]+[m for m in legal if m!=n]
 except Exception:return sorted(legal,key=lambda x:-(len(x)//2-1) if abs(int(x[3])-int(x[1]))==2 else 0)
while True:
 r=rq("/game",{})
 if r["status"]=="done":break
 while r["status"]=="your_move":
  for ms in pick(r["position"],r["legal_moves"]):
   try:r=rq("/move",{"game":r["game"],"move":ms});break
   except Exception:continue
  else:r=rq("/resign",{"game":r["game"]})
