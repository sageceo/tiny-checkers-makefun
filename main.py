import json,os,sys,urllib.request as u,urllib.error as e,time
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("MAKEFUN_ENV_URL")
F="abcdefgh"
def P(p,b):
 r=u.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r)as x:return json.load(x)
 except e.HTTPError as x:sys.exit(f"{p}: HTTP {x.code} {x.read().decode(errors='replace')}")
D=[[-1]*4 for _ in[0]*32]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2
 for k,(dr,df)in enumerate(((-1,-1),(-1,1),(1,-1),(1,1))):
  nr,nf=r+dr,f+df
  if 0<=nr<8 and 0<=nf<8 and(nr+nf)%2==0:D[i][k]=nr*4+nf//2
def S(p):
 u=p.split();return list(u[0]),u[1],int(u[2])
J=lambda a,b:[j for j in D[a]if j>=0 and b in D[j]][0]
def M(b,f,t):
 b=b[:];p=b[f];b[f]=".";b[t]=p
 if p=="b"and t>=28:b[t]="B"
 if p=="w"and t<=3:b[t]="W"
 return b
def G(b,s):
 e=s=="b";o="wW"if e else"bB";m=[];c=[]
 for i,pc in enumerate(b):
  if pc not in("bB"if e else"wW"):continue
  k=pc.isupper()
  for d in range(4):
   j=D[i][d]
   if j==-1:continue
   if b[j]==".":
    if k:m+=[[i,j]]
    elif e and j>i:m+=[[i,j]]
    elif not e and j<i:m+=[[i,j]]
  for d in range(4):
   j=D[i][d]
   if j==-1:continue
   l=D[j][d]
   if l==-1:continue
   if b[j]in o and b[l]==".":
    if k:c+=[[i,l]]
    elif e and l>i:c+=[[i,l]]
    elif not e and l<i:c+=[[i,l]]
 if c:
  C=[]
  def X(p,bd,pc):
   l=p[-1];f=0
   for d in range(4):
    j=D[l][d]
    if j==-1:continue
    k=D[j][d]
    if k==-1:continue
    if bd[j]in o and bd[k]==".":
     if pc.isupper():pass
     elif e and k>l:pass
     elif not e and k<l:pass
     else:continue
     f=1;nb=bd[:];nb[p[0]]=nb[l]=nb[j]=".";nb[k]=pc;q=pc
     if pc=="b"and k>=28:nb[k]="B";q="B"
     if pc=="w"and k<=3:nb[k]="W";q="W"
     if q!=pc:C.append(p+[k])
     else:X(p+[k],nb,q)
   if not f:C.append(p)
  for i in{m[0]for m in c}:X([i],b,b[i])
  return C
 return m
def V(b):
 v=0
 for i,pc in enumerate(b):
  if pc==".":continue
  w=100 if pc.islower()else 140;r=i//4
  if pc in"bB":v+=w+(7-r)*3+(3 if i in(0,3,28,31)else 0)
  else:v-=w+r*3+(3 if i in(0,3,28,31)else 0)
 return v
TT={};nodes=0;L=4000
def Q(b,s,a,b_,d):
 global nodes;nodes+=1
 if nodes>=L or d>=20:return V(b)if s=="b"else -V(b)
 h=hash("".join(b)+s)
 if h in TT and TT[h][1]>=d:return TT[h][0]
 mv=G(b,s)
 if not mv:return -10000 if s=="b"else 10000
 vs=V(b)if s=="b"else -V(b)
 if vs>=b_:return vs
 a=max(a,vs)
 for m in mv:
  nb=b[:];f=m[0]
  for t in m[1:]:
   if t not in D[f]:nb[J(f,t)]="."
   f=t
  nb=M(nb,m[0],m[-1])
  sc=-Q(nb,"w"if s=="b"else"b",-b_,-a,d+1)
  if sc>a:a=sc
  if a>=b_:break
 TT[h]=(a,d);return a
def A(b,s,d):
 global nodes;nodes+=1
 if nodes>=L:return (V(b)if s=="b"else -V(b)),0
 mv=G(b,s)
 if not mv:return (-10000 if s=="b"else 10000),0
 if d==0:return Q(b,s,-10000,10000,0),mv[0]
 a=-10000;bm=0
 for m in mv:
  nb=b[:];f=m[0]
  for t in m[1:]:
   if t not in D[f]:nb[J(f,t)]="."
   f=t
  nb=M(nb,m[0],m[-1])
  sc=-A(nb,"w"if s=="b"else"b",d-1)[0]
  if sc>a:a=sc;bm=m
  if a>=10000:break
 return a,bm

# Speed test
if __name__=="__main__"and"test"in sys.argv:
 b=["b","b","b","b","b","b","b","b","b","b","b","b",".",".",".",".",".",".",".",".","w","w","w","w","w","w","w","w","w","w","w","w"]
 s="b";total=0;t0=time.time()
 for _ in range(100):
  nodes=0;TT.clear();A(b,s,6)
  total+=nodes
 t1=time.time()
 print(f"nodes/sec: {total/(t1-t0):.0f}",file=sys.stderr)
 sys.exit(0)

while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,s,c=S(g["position"]);nodes=0;TT.clear();bm=0
  for d in range(1,50):
   sc,mv=A(b,s,d)
   if nodes>=L:break
   bm=mv
  mv=bm
  if not mv:mv=g["legal_moves"][0]
  else:mv="".join(F[(x%4)*2+(x//4)%2]+str(x//4+1)for x in mv)
  g=P("/move",{"game":g["game"],"move":mv})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)