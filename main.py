import json,os,urllib.request as u
U=os.environ['MAKEFUN_ENV_URL']
M=b'@IEIAAA@BFFCEHHDGKKHLOOKPQQQAAA@'
G=b';AD>AGD>AGJDGMJDDJMGDJGA>DGA>DA;'
S=[]
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1)
 S.append([x*4+(y>>1)if 0<=x<8 and 0<=y<8 else-1 for x,y in((r+1,f-1),(r+1,f+1),(r-1,f-1),(r-1,f+1))])
DR=[(0,1),(2,3),(0,1,2,3)]
MA=100000;N=0;AB=0;LIM=20000
TT={};KL=[0]*256;KC=[0]*256;HS=[0]*2048
def bits(m):
 while m:
  b=m&-m;m^=b;yield b.bit_length()-1
def jp(sq,fr,kg,oc2,th2,tk,pa,sd,cr,o):
 an=0
 for d in DR[2 if kg else sd]:
  md=S[sq][d]
  if md<0:continue
  ld=S[md][d]
  if ld<0 or oc2>>ld&1 or not th2>>md&1:continue
  an=1;t=tk|1<<md
  if not kg and ld>>2==cr:o.append((fr,ld,t,1,pa+(ld,)))
  else:jp(ld,fr,kg,oc2&~(1<<md),th2&~(1<<md),t,pa+(ld,),sd,cr,o)
 if not an and tk:o.append((fr,sq,tk,0,pa))
def gn(P):
 B,W,K,sd=P[:4]
 us=(B,W)[sd];th=(W,B)[sd];oc=B|W;cr=7*(1-sd);o=[]
 for sq in bits(us):jp(sq,sq,K>>sq&1,oc^1<<sq,th,0,(sq,),sd,cr,o)
 if o:return o
 for sq in bits(us):
  kg=K>>sq&1
  for d in DR[2 if kg else sd]:
   t=S[sq][d]
   if t>=0 and not oc>>t&1:o.append((sq,t,0,1 if not kg and t>>2==cr else 0,(sq,t)))
 return o
def ev(P):
 B,W,K,sd=P[:4];mt=0;ps=0
 for m,sg in((B,1),(W,-1)):
  for sq in bits(m):
   q=sq if sg>0 else 31-sq
   if K>>sq&1:mt+=sg*130;ps+=sg*(G[q]-65)
   else:mt+=sg*100;ps+=sg*(M[q]-65)
 n=(B|W).bit_count();v=mt+ps+int(mt*(24-n)/96)
 return v if sd==0 else -v
def mk(P,mv):
 fr,to,cp,cr,_=mv
 B,W,K,sd,qu=P[:5]
 kg=K>>fr&1
 if sd==0:B=B^1<<fr|1<<to;W&=~cp
 else:W=W^1<<fr|1<<to;B&=~cp
 K&=~cp
 if kg:K^=1<<fr|1<<to
 elif cr:K|=1<<to
 P[0]=B;P[1]=W;P[2]=K;P[3]=1-sd;P[4]=0 if cp else qu+1;P[5]+=1
def sr(P,d,al,be,pl):
 global N,AB
 if AB:return 0
 N+=1
 if N>=LIM:AB=1;return 0
 if P[4]>=40:return 0
 ms=gn(P)
 if not ms:return -MA+pl
 if P[5]>=400:return 0
 if pl>=128 or d<=0 and not ms[0][2]:return ev(P)
 if d<0:d=0
 k=tuple(P[:5]);e=TT.get(k);tm=0
 if e:
  tm=e[3]
  if e[0]>=d:
   s=e[2]
   if s>MA-200:s-=pl
   elif s<-MA+200:s+=pl
   if e[1]==1 or e[1]==2 and s>=be or e[1]==3 and s<=al:return s
 def ky(mv):
  fr,to,cp,cr,_=mv;pk=fr|to<<5|cr<<10
  if mv==tm:return 600
  if cp:return 500+cp.bit_count()*10+cr
  if cr:return 400
  if pk==KL[pl*2]and cp==KC[pl*2]:return 300
  if pk==KL[pl*2+1]and cp==KC[pl*2+1]:return 290
  return min(HS[P[3]*1024+fr*32+to],299)
 ms.sort(key=ky,reverse=True)
 a0=al;best=-MA-1;bm=ms[0]
 for mv in ms:
  uu=P[:];mk(P,mv);s=-sr(P,d-1,-be,-al,pl+1);P[:]=uu
  if AB:return 0
  if s>best:best=s;bm=mv
  if s>al:al=s
  if al>=be:
   if not mv[2] and not mv[3]:
    pk=mv[0]|mv[1]<<5|mv[3]<<10
    if KL[pl*2]!=pk or KC[pl*2]!=mv[2]:
     KL[pl*2+1]=KL[pl*2];KC[pl*2+1]=KC[pl*2];KL[pl*2]=pk;KC[pl*2]=mv[2]
    HS[P[3]*1024+mv[0]*32+mv[1]]+=d*d+1
   break
 st=best+pl if best>MA-200 else best-pl if best<-MA+200 else best
 TT[k]=(d,1+(best>=be)+2*(best<=a0),st,bm)
 if len(TT)>3e5:TT.clear()
 return best
def ch(P):
 global N,AB
 TT.clear()
 for a in(KL,KC,HS):a[:]=[0]*len(a)
 ms=gn(P)
 if len(ms)==1:return ms[0]
 N=0;AB=0;best=ms[0];sc=[0]*len(ms)
 for d in range(1,65):
  al=-MA-1
  for i,mv in enumerate(ms):
   uu=P[:];mk(P,mv);s=-sr(P,d-1,-MA-1,-al,1);P[:]=uu;sc[i]=s
   if AB:break
   if s>al:al=s
  if AB:break
  pr=sorted(zip(sc,ms),reverse=True);sc=[s for s,_ in pr];ms=[m for _,m in pr];best=ms[0]
  if sc[0]>=MA-200:break
 return best
def parse(p):
 a,b,q=p.split();B=W=K=0
 for i,c in enumerate(a):
  k='bBwW'.find(c)
  if k>=0:
   if k<2:B|=1<<i
   else:W|=1<<i
   if k&1:K|=1<<i
 return [B,W,K,0 if b=='b' else 1,int(q),0]
def post(p,b):
 try:return json.load(u.urlopen(u.Request(U+p,data=json.dumps(b).encode())))
 except Exception as e:print(p,e)
while True:
 g=post('/game',{})
 if not g or g['status']=='done':break
 while g['status']=='your_move':
  P=parse(g['position']);P[5]=g['plies']
  mv=ch(P);s=''.join('abcdefgh'[(i&3)*2+(i>>2&1)]+str(i//4+1)for i in mv[4])
  if s not in g['legal_moves']:s=g['legal_moves'][0]
  g2=post('/move',{'game':g['game'],'move':s})or post('/move',{'game':g['game'],'move':g['legal_moves'][0]})
  if g2 is None:raise SystemExit('move failed')
  g=g2
