import json,os,random,urllib.request as R
U=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh";G=[(0,1),(2,3),range(4)];DR=[1,1,-1,-1];DF=[-1,1,-1,1]
S=[[-1]*4 for _ in range(32)];J=[r[:]for r in S];N=[""]*32
for q in range(32):
 r=q//4;f=q%4*2+(r&1);N[q]=F[f]+str(r+1)
 for d in range(4):
  x,y=r+DR[d],f+DF[d]
  if 0<=x<8 and 0<=y<8:S[q][d]=x*4+y//2
  x,y=x+DR[d],y+DF[d]
  if 0<=x<8 and 0<=y<8:J[q][d]=x*4+y//2
VV=[0]*128
for q in range(32):
 r=q//4;f=q%4*2+(r&1);v=[0,0,2,5,9,14,21,0][r]
 if 1<r<6 and 1<f<6:v+=3
 if f in(0,7):v-=1
 if r==0:v+=6 if f in(2,6)else 3
 VV[q]=100+v;VV[95-q]=100+v;VV[32+q]=VV[96+q]=126+2*(min(f,7-f)+min(r,7-r))
g=random.Random(7).getrandbits;Z=[g(64)for _ in[0]*129]
TT={};HS=[0]*2048;ND=0;NL=0;NB=14000
class A(Exception):pass
def df(sq,pa,cp,ck,kg,oc,em,ek,sd,ot):
 a=0
 for d in G[2 if kg else sd]:
  m=S[sq][d];l=J[sq][d]
  if m<0 or l<0 or oc>>l&1:continue
  b=1<<m
  if not(em&b or ek&b):continue
  a=1;c2=ck|b if ek&b else ck
  if not kg and l>>2==7-7*sd:ot.append((pa[0],l,cp|b,c2,1,pa+(l,)))
  else:df(l,pa+(l,),cp|b,c2,kg,oc^b^(1<<sq)^(1<<l),em&~b,ek&~b,sd,ot)
 if not a and cp:ot.append((pa[0],sq,cp,ck,0,pa))
def gn(P,sd):
 o=sd*2;e=o^2;um,uk,em,ek=P[o],P[o+1],P[e],P[e+1];oc=um|uk|em|ek;ot=[];u=um|uk;ps=[]
 while u:
  b=u&-u;ps.append(b.bit_length()-1);u^=b
 for sq in ps:df(sq,(sq,),0,0,uk>>sq&1,oc,em,ek,sd,ot)
 if ot:return ot
 for sq in ps:
  kg=uk>>sq&1
  for d in G[2 if kg else sd]:
   t=S[sq][d]
   if t>=0 and not oc>>t&1:ot.append((sq,t,0,0,not kg and t>>2==7-7*sd,(sq,t)))
 return ot
def mk(P,sd,ev,mt,hh,m):
 f,t,cp,ck,w,p=m;u=1<<f;v=1<<t;o=sd*2;e=o^2;kg=P[o+1]>>f&1;sg=1-2*sd;Q=P[:]
 a=o+1 if kg else o;n=o+1 if kg or w else o;Q[a]^=u;Q[n]|=v
 Q[e]&=~cp;Q[e+1]&=~cp;ev+=sg*(VV[n*32+t]-VV[a*32+f]);mt+=sg*(30 if w else 0)
 hh^=Z[a*32+f]^Z[n*32+t]^Z[128];q=cp
 while q:
  b=q&-q;s=q.bit_length()-1;q^=b;k=ck>>s&1;j=(e+k)*32+s;ev+=sg*VV[j];mt+=sg*(100+30*k);hh^=Z[j]
 return Q,ev,mt,hh
def sr(P,sd,ev,mt,hh,q,dep,al,be,pl):
 global ND
 ND+=1
 if ND>NL>0:raise A
 if q>=40:return 0
 ky=hh^(q<<20)^pl;e=TT.get(ky);tm=e[3]if e else 0
 if e and e[0]>=dep:
  v=e[2]
  if not e[1] or e[1]==1 and v>=be or e[1]==2 and v<=al:return v
 mv=gn(P,sd)
 if not mv:return -100000+pl
 if dep<=0 and not mv[0][2]:
  v=ev+mt*(24-(P[0]|P[1]|P[2]|P[3]).bit_count())//96
  return v*(1-2*sd)
 sc=[]
 for m in mv:
  f,t,c,k,w,p=m;s=HS[sd<<10|f<<5|t]
  if c:s=(1<<27)+16*c.bit_count()+8*(c&P[3-sd*2]).bit_count()+(30 if w else 0)
  if tm and(f,t,c)==tm:s=1<<28
  sc.append((-s,m))
 sc.sort();a0=al;best=-100001
 for i,(s,m) in enumerate(sc):
  Q,ev2,mt2,hh2=mk(P,sd,ev,mt,hh,m);nq=0 if m[2] else q+1
  if i==0:v=-sr(Q,sd^1,ev2,mt2,hh2,nq,dep-1,-be,-best,pl+1)
  else:
   v=-sr(Q,sd^1,ev2,mt2,hh2,nq,dep-1,-best-1,-best,pl+1)
   if best<v<be:v=-sr(Q,sd^1,ev2,mt2,hh2,nq,dep-1,-be,-best,pl+1)
  if v>best:best=v;bmv=m
  if best>=be:
   if not m[2] and not m[4]:HS[sd<<10|m[0]<<5|m[1]]+=dep*dep+1
   break
 TT[ky]=dep,2 if best<=a0 else 1 if best>=be else 0,best,bmv[:3]
 return best
def ch(pos,legal):
 global ND,NL
 s,si,q=pos.split();sd=si!='b';q=int(q);P=[0]*4;ev=mt=hh=0
 for i,o in enumerate(s):
  if o=='.':continue
  b=1<<i;idx="bBwW".index(o);j=idx<<5|i;P[idx]|=b;hh^=Z[j];sg=1-2*(idx>1);ev+=sg*VV[j];mt+=sg*(130-30*(idx&1==0))
 if sd:hh^=Z[128]
 mv=gn(P,sd)
 if not mv:return legal[0]
 if len(mv)==1:return ''.join(N[x] for x in mv[0][5])
 od=mv;ND=0;bm=mv[0]
 for dep in range(1,17):
  if ND>=NB:break
  NL=NB*(dep>1);best=-100001;no=[]
  try:
   for i,m in enumerate(od):
    Q,ev2,mt2,hh2=mk(P,sd,ev,mt,hh,m);nq=0 if m[2] else q+1
    v=-sr(Q,sd^1,ev2,mt2,hh2,nq,dep-1,-100001,-best,1)
    no.append((-v,m))
    if v>best:best=v
  except A:break
  no.sort();od=[m for _,m in no];bm=no[0][1]
  if no[0][0]<-90000:break
 r=''.join(N[x] for x in bm[5])
 return r if r in legal else legal[0]
def post(p,b):return json.load(R.urlopen(R.Request(U+p,json.dumps(b).encode())))
g=post("/game",{})
while g["status"]!="done":
 TT.clear()
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":ch(g["position"],g["legal_moves"])})
 g=post("/game",{})
