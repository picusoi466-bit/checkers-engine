import json,os,urllib.request as R
U=os.environ["MAKEFUN_ENV_URL"]
MATE=100000;KV=175;BUDGET=20000
S=[-1]*128;J=[-1]*128
def ix(a,b):return a*4+(b>>1)if 0<=a<8 and 0<=b<8 else-1
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d in range(4):
  dr=1-d//2*2;df=d%2*2-1
  i=q*4+d;S[i]=ix(r+dr,f+df);J[i]=ix(r+2*dr,f+2*df)
T=")2.2***)+//,.11-044158849:::***)$*-'*0-'*03-063--360-30*'-0*'-*$"
TT={};K1=[0]*128;C1=[0]*128
G=[0]*3
def jumps(st,q,kg,a,z,oc,th,tk,cr,mv):
 n=False
 for d in range(a,z+1):
  land=J[q*4+d]
  if land<0 or oc>>land&1:continue
  mid=S[q*4+d]
  if not th>>mid&1:continue
  n=True;t=tk|(1<<mid)
  if not kg and cr>>land&1:mv.append((st|land<<5|1024,t))
  else:u=~(1<<mid);jumps(st,land,kg,a,z,oc&u,th&u,t,cr,mv)
 if not n and tk:mv.append((st|q<<5,tk))
def gen(b,w,k,s):
 us=(b,w)[s];th=(w,b)[s];oc=b|w
 cr=15<<28*(1-s);mf=2*s
 mv=[];m=us
 while m:
  l=m&-m;m^=l;q=l.bit_length()-1;kg=k>>q&1
  a=mf*(not kg);z=a+1+2*kg
  jumps(q,q,kg,a,z,oc&~(1<<q),th,0,cr,mv)
 if mv:return mv
 m=us
 while m:
  l=m&-m;m^=l;q=l.bit_length()-1;kg=k>>q&1
  a=mf*(not kg);z=a+1+2*kg
  for d in range(a,z+1):
   t=S[q*4+d]
   if t>=0 and not oc>>t&1:mv.append((q|t<<5|1024*(not kg and cr>>t&1),0))
 return mv
def ev(b,w,k,s):
 mat=po=pc=0
 for m,g in((b,1),(w,-1)):
  while m:
   l=m&-m;m^=l;q=l.bit_length()-1;pc+=1
   if k>>q&1:mat+=g*KV;po+=g*(ord(T[q+32 if g>0 else 63-q])-42)
   else:mat+=g*100;po+=g*(ord(T[q if g>0 else 31-q])-42)
 sc=mat+po+int(mat*(24-pc)/96)+4
 return sc*(1-2*s)
def ap(b,w,k,s,m,c,q):
 f=m&31;t=m>>5&31
 b2,w2=(b&~(1<<f)|(1<<t),w&~c)if s==0 else(b&~c,w&~(1<<f)|(1<<t))
 k2=k&~c
 if k>>f&1:k2=k2&~(1<<f)|(1<<t)
 elif m>>10&1:k2|=1<<t
 return b2,w2,k2,(q+1)*(not c)
def aj(x,p):return x+p if x>MATE-128 else x-p if x<-MATE+128 else x
def neg(b,w,k,s,q,p,d,a,be,pl):
 G[0]+=1
 if G[0]>=G[1]>0:G[2]=1;return 0
 if q>=40:return 0
 mv=gen(b,w,k,s)
 if not mv:return -MATE+pl
 if p>=400:return 0
 cap=mv[0][1]
 if pl>=128 or d<=0 and not cap:return ev(b,w,k,s)
 if d<0:d=0
 key=(b,w,k,s,q);e=TT.get(key)
 tm,tc=e[3:]if e else(-1,0)
 if e and e[0]>=d:
  sc=aj(e[1],-pl)
  if e[2]<2 or e[2]==2 and sc>=be or e[2]==3 and sc<=a:return sc
 o=[]
 for m,c in mv:
  sc=0
  if(m,c)==(tm,tc):sc=6<<30
  elif c:sc=(5<<30)+c.bit_count()*8+(c&k).bit_count()*2+(m>>10&1)
  elif m>>10&1:sc=4<<30
  elif m==K1[pl]and c==C1[pl]:sc=3<<30|1
  o.append((-sc,m,c))
 o.sort();a0=a;best=-MATE;bm,bc=mv[0]
 for _,m,c in o:
  nb,nw,nk,nq=ap(b,w,k,s,m,c,q)
  sc=-neg(nb,nw,nk,1-s,nq,p+1,d-1,-be,-a,pl+1)
  if G[2]:return 0
  if sc>best:best=sc;bm=m;bc=c
  if sc>a:a=sc
  if a>=be:
   if not c and m>>10&1==0:
    if K1[pl]!=m or C1[pl]:K1[pl],C1[pl]=m,0
   break
 fl=1+(best<=a0)*2+(best>=be)
 sc=aj(best,pl)
 if len(TT)>3e5:TT.clear()
 TT[key]=(d,sc,fl,bm,bc)
 return best
def root(b,w,k,s,q,p):
 mv=gen(b,w,k,s)
 if len(mv)==1:return mv[0]
 od=mv;bm,bc=od[0]
 G[0]=0;G[2]=0
 for d in range(1,65):
  G[1]=(d>1)*BUDGET
  a=-MATE;sc=[]
  for m,c in od:
   nb,nw,nk,nq=ap(b,w,k,s,m,c,q)
   v=-neg(nb,nw,nk,1-s,nq,p+1,d-1,-MATE,-a,1)
   if G[2]:break
   sc.append((v,m,c))
   if v>a:a=v
  if G[2]:break
  od=[(m,c)for _,m,c in sorted(sc,key=lambda x:-x[0])];bm,bc=od[0]
  if sc[0][0]>=MATE-128:break
 return bm,bc
def post(pt,bo):
 return json.load(R.urlopen(U+pt,json.dumps(bo).encode()))
def sq(n):
 return ix(int(n[1])-1,ord(n[0])-97)
def parse(t):
 f=t.split();b=w=k=0
 for i,c in enumerate(f[0]):
  if c!='.':
   v=1<<i
   if c in'bB':b|=v
   else:w|=v
   if c.isupper():k|=v
 return b,w,k,f[1]>'b',int(f[2])
def match(legal,m,c):
 for v in legal:
  sqs=[v[i:i+2]for i in range(0,len(v),2)]
  if(sq(sqs[0]),sq(sqs[-1]))!=(m&31,m>>5&31):continue
  caps=0
  for x,y in zip(sqs,sqs[1:]):
   a=sq(x);b=sq(y)
   if abs((b>>2)-(a>>2))==2:caps|=1<<(a+b+(a>>2&1))//2
  if caps==c:return v
 return None
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,w,k,s,q=parse(g["position"])
  m,c=root(b,w,k,s,q,g["plies"])
  mv=match(g["legal_moves"],m,c)
  if not mv:exit()
  g=post("/move",{"game":g["game"],"move":mv})

