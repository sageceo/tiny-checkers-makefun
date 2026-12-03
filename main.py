import os,sys,json,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
def P(p,d):
 q=u.Request(U+p,json.dumps(d).encode(),{"Content-Type":"application/json"})
 try:
  with u.urlopen(q,timeout=9)as r:return json.load(r)
 except Exception:return{}
def ix(r,f):return r*4+f//2 if 0<=r<8 and 0<=f<8 and(r+f)%2==0 else-1
N=[[]for _ in range(32)];J=[[]for _ in range(32)]
for i in range(32):
 r,f=i//4,(i%4)*2+i//4%2
 for a in(-1,1):
  for b in(-1,1):
   j=ix(r+a,f+b);l=ix(r+2*a,f+2*b)
   if j>=0:N[i].append(j)
   if l>=0:J[i].append((j,l))
def G(b,s,z=0):
 m='bB'if s=='b'else'wW';o='wW'if s=='b'else'bB';w=1 if s=='b'else-1;c=[]
 def X(p,d,pc):
  k=p[-1];f=0;g=pc.isupper()
  for j,l in J[k]:
   if(g or j//4-k//4==w)and d[j]in o and d[l]=='.':
    f=1;n=d[:];n[k]='.';n[j]='.';n[l]=pc
    if pc=='b'and l>=28:n[l]='B';c.append(p+[l])
    elif pc=='w'and l<=3:n[l]='W';c.append(p+[l])
    else:X(p+[l],n,pc)
  if not f and len(p)>1:c.append(p)
 for i,pc in enumerate(b):
  if pc in m:X([i],b,pc)
 if c:return c
 if z:return[]
 q=[]
 for i,pc in enumerate(b):
  if pc in m:
   for j in N[i]:
    if(pc.isupper()or j//4-i//4==w)and b[j]=='.':q.append((i,j))
 return q
def M(b,v):
 n=b[:];p=n[v[0]];n[v[0]]='.';f=v[0]
 for t in v[1:]:
  if t not in N[f]:
   for j in N[f]:
    if t in N[j]:n[j]='.'
  f=t
 n[v[-1]]=p
 if p=='b'and v[-1]>=28:n[v[-1]]='B'
 if p=='w'and v[-1]<=3:n[v[-1]]='W'
 return n
def E(b):
 s=0
 for i,pc in enumerate(b):
  if pc=='b':s+=100+i//4*5
  elif pc=='B':s+=280
  elif pc=='w':s-=135-i//4*5
  elif pc=='W':s-=280
 return s
L=4000;C=[0];H=[0];T={}
def Q(b,s,a,be):
 if C[0]>=L:H[0]=1;return 0
 C[0]+=1
 t=E(b)if s=='b'else-E(b)
 if t>=be:return be
 if t>a:a=t
 for v in G(b,s,1):
  x=-Q(M(b,v),'w'if s=='b'else'b',-be,-a)
  if x>=be:return be
  if x>a:a=x
 return a
def A(b,s,d,a,be):
 if C[0]>=L:H[0]=1;return 0
 C[0]+=1
 if d==0:return Q(b,s,a,be)
 k=(tuple(b),s,d)
 if k in T:return T[k]
 ms=G(b,s)
 if not ms:return-9999-d
 ms.sort(key=len,reverse=True)
 v=-99999
 for mv in ms:
  x=-A(M(b,mv),'w'if s=='b'else'b',d-1,-be,-a)
  if x>v:v=x
  if v>a:a=v
  if a>=be:break
 T[k]=v
 return v
def B(b,s):
 ms=G(b,s)
 if not ms:return None
 if len(ms)==1:return ms[0]
 ms.sort(key=len,reverse=True);T.clear();C[0]=0;bm=ms[0]
 for d in range(1,40):
  H[0]=0;a=-99999;mv=bm
  for v in ms:
   x=-A(M(b,v),'w'if s=='b'else'b',d-1,-99999,99999)
   if x>a:a=x;mv=v
  if H[0]:break
  bm=mv
 return bm
def S(i):return chr(97+(i%4)*2+i//4%2)+str(i//4+1)
def V(v):return''.join(S(i)for i in v)
if len(sys.argv)>1 and sys.argv[1]=='test':
 import time
 b=list('bbbbbbbbbbbb........wwwwwwwwwwww');t=time.time();n=0
 for _ in range(20):B(b,'b');n+=C[0]
 print('nodes/sec',n/(time.time()-t))
 sys.exit()
while 1:
 g=P('/game',{})
 if not g or g.get('status')=='done':break
 if g.get('status')=='over':continue
 p=g.get('position','')
 if len(p)<34:continue
 b=list(p[:32]);s=p[33];mv=B(b,s)
 if mv is None:P('/resign',{'game':g.get('game',0)});continue
 r=P('/move',{'game':g.get('game',0),'move':V(mv)})
 if not r.get('game'):
  for v in G(b,s):
   if v!=mv:
    r=P('/move',{'game':g.get('game',0),'move':V(v)})
    if r.get('game'):break
