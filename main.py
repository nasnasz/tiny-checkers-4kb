import sys,os,json
import urllib.request as u
A=0xFEFEFEFEFEFEFEFE
B=0x7F7F7F7F7F7F7F7F
U=0xAA00000000000000
W=0x55
Z=100000
f9=0xFFFFFFFFFFFFFFFF
F='abcdefgh'
N=['']*64
S=[-1]*256
J=[-1]*256
for q in range(64):
 r,f=q>>3,q&7
 if(r+f)%2==0:N[q]=F[f]+str(r+1)
 for d,(x,y) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  a,b=r+x,f+y
  if 0<=a<8 and 0<=b<8:S[q*4+d]=a*8+b
  a,b=r+2*x,f+2*y
  if 0<=a<8 and 0<=b<8:J[q*4+d]=a*8+b
M=[0]*64
K=[0]*64
for q in range(64):
 r,f=q>>3,q&7
 M[q]=[2,3,6,10,15,21,28,0][r]+(3 if 2<=f<=5 and 1<=r<=6 else 0)-(2 if f in(0,7) else 0)+(4 if r==0 else 0)
 K[q]=4*(min(f,7-f)+min(r,7-r))-8
T9=[[[sum((M if j<2 else K)[q if j%2==0 else 63-q]for z in range(8)if x>>z&1 for q in[y*8+z])for x in range(256)]for y in range(8)]for j in range(4)]
def Y(m,k):
 t=T9[k]
 return t[0][m&255]+t[1][m>>8&255]+t[2][m>>16&255]+t[3][m>>24&255]+t[4][m>>32&255]+t[5][m>>40&255]+t[6][m>>48&255]+t[7][m>>56&255]
def C(b,w,k,s):
 u=b if s==0 else w
 t=w if s==0 else b
 o=b|w
 m=u&~k
 g=u&k
 if s==0:
  l=((((m<<7&B)&t)<<7)&B)&~o
  l|=((((m<<9&A)&t)<<9)&A)&~o
 else:
  l=((((m>>7&A)&t)>>7)&A)&~o
  l|=((((m>>9&B)&t)>>9)&B)&~o
 l|=((((g<<7&B)&t)<<7)&B)&~o
 l|=((((g<<9&A)&t)<<9)&A)&~o
 l|=((((g>>7&A)&t)>>7)&A)&~o
 l|=((((g>>9&B)&t)>>9)&B)&~o
 return l
def Q(b,w,k,s):
 u=b if s==0 else w
 o=b|w
 m=u&~k
 g=u&k
 if s==0:v=((m<<7)&B)|((m<<9)&A)
 else:v=((m>>7)&A)|((m>>9)&B)
 v|=((g<<7)&B)|((g<<9)&A)|((g>>7)&A)|((g>>9)&B)
 return v&~o
def D(a,q,G,d0,d1,o,t,n,c,z,p,R):
 if len(z)>=256:return
 f=0
 for d in range(d0,d1+1):
  l=J[q*4+d]
  if l<0 or o>>l&1:continue
  m=S[q*4+d]
  if not t>>m&1:continue
  f=1
  v=n|1<<m
  if not G and(c>>l)&1:
   z.append(a|l<<6|v<<12|1<<76)
   if R is not None:R.append(p+N[l])
  else:D(a,l,G,d0,d1,o&~(1<<m),t&~(1<<m),v,c,z,p+N[l],R)
 if not f and n:
  z.append(a|q<<6|n<<12)
  if R is not None:R.append(p)
def H(b,w,k,s,R=None):
 u=b if s==0 else w
 t=w if s==0 else b
 o=b|w
 e=U if s==0 else W
 z=[]
 L=[] if R is not None else None
 m=u&~k
 g=u&k
 if s==0:
  a=((m<<7)&B)&t
  c=((m<<9)&A)&t
  l=((a<<7)&B)&~o
  r=((c<<9)&A)&~o
  h=((g<<7)&B)&t
  j=((g<<9)&A)&t
  x=((g>>7)&A)&t
  y=((g>>9)&B)&t
  d=((h<<7)&B)&~o
  E=((j<<9)&A)&~o
  G2=((x>>7)&A)&~o
  I=((y>>9)&B)&~o
  n=l|r|d|E|G2|I
 else:
  a=((m>>7)&A)&t
  c=((m>>9)&B)&t
  l=((a>>7)&A)&~o
  r=((c>>9)&B)&~o
  h=((g<<7)&B)&t
  j=((g<<9)&A)&t
  x=((g>>7)&A)&t
  y=((g>>9)&B)&t
  d=((h<<7)&B)&~o
  E=((j<<9)&A)&~o
  G2=((x>>7)&A)&~o
  I=((y>>9)&B)&~o
  n=l|r|d|E|G2|I
 if n:
  if s==0:
   q=[((l>>14)&m)|((d>>14)&g),((r>>18)&m)|((E>>18)&g),(G2<<14)&g,(I<<18)&g]
  else:
   q=[(d>>14)&g,(E>>18)&g,((l<<14)&m)|((G2<<14)&g),((r<<18)&m)|((I<<18)&g)]
  v=q[0]|q[1]|q[2]|q[3]
  while v:
   y=v&-v
   q2=y.bit_length()-1
   v^=y
   G3=(k>>q2)&1
   d0=0 if G3 else(0 if s==0 else 2)
   d1=3 if G3 else(1 if s==0 else 3)
   D(q2,q2,G3,d0,d1,o^y,t,0,e,z,N[q2],L)
  if z:
   if R is not None:
    h2={}
    for a2,b2 in zip(z,L):
     if a2 not in h2:h2[a2]=b2
    return[(a2,h2[a2])for a2 in h2],True
   return list(dict.fromkeys(z)),True
 z=[]
 if s==0:
  T=[(((m<<7)&B)&~o,7),(((m<<9)&A)&~o,9),(((g<<7)&B)&~o,7),(((g<<9)&A)&~o,9),(((g>>7)&A)&~o,-7),(((g>>9)&B)&~o,-9)]
 else:
  T=[(((m>>7)&A)&~o,-7),(((m>>9)&B)&~o,-9),(((g<<7)&B)&~o,7),(((g<<9)&A)&~o,9),(((g>>7)&A)&~o,-7),(((g>>9)&B)&~o,-9)]
 for v,dl in T:
  while v:
   y=v&-v
   q2=y.bit_length()-1
   v^=y
   f=q2-dl
   G3=(k>>f)&1
   cr=0 if G3 else(1 if(e>>q2)&1 else 0)
   z.append(f|q2<<6|cr<<76)
   if L is not None:L.append(N[f]+N[q2])
 if R is not None:return list(zip(z,L)),False
 return z,False
def V(b,w,k,s,c,q):
 f=c&63
 t=c>>6&63
 o=c>>12&f9
 e=c>>76
 x,y=1<<f,1<<t
 z=k>>f&1
 if s==0:
  a=(b&~x)|y
  d=w&~o
 else:
  d=(w&~x)|y
  a=b&~o
 n=k&~o
 if z:n=(n&~x)|y
 elif e:n|=y
 return a,d,n,1-s,0 if o else q+1
def E(b,w,k,s):
 a=b&~k
 v=w&~k
 c=b&k
 h=w&k
 i=a.bit_count()
 j=v.bit_count()
 m=c.bit_count()
 n=h.bit_count()
 t=i+j+m+n
 u=150+(24-t)*4
 d=100*(i-j)+u*(m-n)
 e=d+Y(a,0)-Y(v,1)+Y(c,2)-Y(h,3)
 e+=d*(24-t)//96 if d>=0 else -((-d)*(24-t)//96)
 e+=4*(Q(b,w,k,0).bit_count()-Q(b,w,k,1).bit_count())
 return e if s==0 else -e
TT={}
KL=[0]*512
HI=[0]*8192
ND=0
LM=0
AB=False
RP=0
class X(Exception):pass
def F(b,w,k,s,q,a,e,d,p):
 global ND,AB
 ND+=1
 if ND>LM:
  AB=True
  raise X()
 if q>=40:return 0
 if d<=0:
  if not C(b,w,k,s):
   if not Q(b,w,k,s):return -Z+p
   if RP+p>=400:return 0
   return E(b,w,k,s)
 o,ic=H(b,w,k,s)
 if not o:return -Z+p
 if RP+p>=400:return 0
 if d<0:d=0
 y=b|(w<<64)|(k<<128)|(s<<192)|(q<<193)
 tm=-1
 n=TT.get(y)
 if n is not None and n[0]>=d:
  v=n[1]
  if v>Z-200:v-=p
  elif v<-Z+200:v+=p
  if n[2]==1:return v
  if n[2]==2 and v>=e:return v
  if n[2]==3 and v<=a:return v
  tm=n[3]
 sc=[]
 for c in o:
  cp=(c>>12)&f9
  if c==tm:r=1<<30
  elif cp:r=1000000+cp.bit_count()*100+(cp&k).bit_count()*200+((c>>76)&1)*50
  elif(c>>76)&1:r=500000
  elif c==KL[p*2]:r=400001
  elif c==KL[p*2+1]:r=400000
  else:r=HI[s*4096+(c&4095)]
  sc.append((-r,c,cp,(c>>76)&1))
 sc.sort()
 a0=a
 bs=-Z-1
 bm=sc[0][1]
 for i,(_,c,cp,cr) in enumerate(sc):
  if d<=2 and i>5 and not cp and not cr:continue
  nb,nw,nk,ns,nq=V(b,w,k,s,c,q)
  if i==0:
   v=-F(nb,nw,nk,ns,nq,-e,-a,d-1,p+1)
  else:
   if d>=3 and i>=4 and not cp and not cr:
    v=-F(nb,nw,nk,ns,nq,-a-1,-a,d-2,p+1)
    if v>a:v=-F(nb,nw,nk,ns,nq,-a-1,-a,d-1,p+1)
   else:
    v=-F(nb,nw,nk,ns,nq,-a-1,-a,d-1,p+1)
   if a<v<e:v=-F(nb,nw,nk,ns,nq,-e,-a,d-1,p+1)
  if v>bs:bs=v;bm=c
  if v>a:a=v
  if a>=e:
   if not cp and not cr:
    if KL[p*2]!=c:
     KL[p*2+1]=KL[p*2]
     KL[p*2]=c
    HI[s*4096+(c&4095)]+=d*d+1
   break
 v2=bs
 if v2>Z-200:v2+=p
 elif v2<-Z+200:v2-=p
 TT[y]=(d,v2,3 if bs<=a0 else 2 if bs>=e else 1,bm)
 return bs
def R(b,w,k,s,q,rp):
 global ND,LM,AB,RP
 RP=rp
 if len(TT)>200000:TT.clear()
 o,_=H(b,w,k,s,True)
 if len(o)==1:return o[0][0],o[0][1],0
 O=[(c,p,0)for c,p in o]
 bc,bp=O[0][0],O[0][1]
 bd=0
 t=0
 pr=0
 for d in range(1,17):
  if t>=12000:break
  ND=0
  LM=6000 if 12000-t>6000 else 12000-t
  AB=False
  al=-Z-1
  try:
   for idx,(c,p,_) in enumerate(O):
    nb,nw,nk,ns,nq=V(b,w,k,s,c,q)
    if idx==0 and d>1:
     v=-F(nb,nw,nk,ns,nq,-pr-40,-pr+40,d-1,1)
     if v<=pr-40 or v>=pr+40:v=-F(nb,nw,nk,ns,nq,-Z-1,-al,d-1,1)
    else:v=-F(nb,nw,nk,ns,nq,-Z-1,-al,d-1,1)
    O[idx]=(c,p,v)
    if v>al:al=v
  except X:
   t+=ND
   break
  if AB:
   t+=ND
   break
  t+=ND
  O.sort(key=lambda x:-x[2])
  bc,bp=O[0][0],O[0][1]
  bd=d
  pr=O[0][2]
  if O[0][2]>=Z-200:break
 return bc,bp,bd
def G(t):
 x=t.split()
 b=w=k=0
 for i,ch in enumerate(x[0]):
  r=i>>2
  f=(i&3)*2+(r&1)
  q=r*8+f
  if ch=='b':b|=1<<q
  elif ch=='B':b|=1<<q;k|=1<<q
  elif ch=='w':w|=1<<q
  elif ch=='W':w|=1<<q;k|=1<<q
 return b,w,k,0 if x[1]=='b' else 1,int(x[2])
W9=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env url")
def P(p,y):
 r=u.Request(W9+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as z:return json.load(z)
 except Exception as e:sys.exit(str(e))
while 1:
 g=P("/game",{})
 TT.clear()
 if g["status"]=="done":
  print("done",file=sys.stderr)
  break
 while g["status"]=="your_move":
  b,w,k,s,q=G(g["position"])
  m,_=H(b,w,k,s,True)
  l=g["legal_moves"]
  if sorted(x for _,x in m)!=sorted(l):print("GEN MISMATCH",file=sys.stderr)
  c,t,_=R(b,w,k,s,q,g["plies"])
  if t not in l:
   print("ROOT MOVE NOT LEGAL",file=sys.stderr)
   t=l[0]
  g=P("/move",{"game":g["game"],"move":t})
 print("game",g["game"],g["outcome"],g["reason"],file=sys.stderr)
