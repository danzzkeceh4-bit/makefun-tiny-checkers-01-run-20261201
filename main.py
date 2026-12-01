import json,os,urllib.request as R
E=os.environ['MAKEFUN_ENV_URL']
def p(a,b):
 r=R.Request(E+a,data=json.dumps(b).encode(),headers={'Content-Type':'application/json'})
 return json.load(R.urlopen(r))
F='abcdefgh'
N=['']*32;S=[[] for _ in range(32)];J=[[] for _ in range(32)]
for i in range(32):
 r,c=i//4,(i%4)*2+(i//4&1);N[i]=F[c]+str(r+1)
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x,y=r+a,c+b
  if 0<=x<8 and 0<=y<8 and (x+y)%2==0:
   j=x*4+(y-(x&1))//2;S[i].append((j,a));x+=a;y+=b
   if 0<=x<8 and 0<=y<8:J[i].append((j,x*4+(y-(x&1))//2,a))
P=[100+6*(i//4)+8*(i//4==0) for i in range(32)]
W=[100+6*(7-i//4)+8*(i//4==7) for i in range(32)]
K=[10 if 2<=i//4<=5 and 2<=(i%4)*2+(i//4&1)<=5 else 0 for i in range(32)]
def v(B):
 s=0
 for i,q in enumerate(B):
  if q==1:s+=P[i]
  elif q==2:s+=250+K[i]
  elif q==3:s-=W[i]
  elif q==4:s-=250+K[i]
 return s
def j(B,i,q,h,t,o,k,f):
 g=0
 for a,l,d in J[i]:
  w=B[a]
  if not B[l] and w and (w>2)!=(q>2) and (k or d==f):
   B[i]=0;B[l]=q;B[a]=0;h.append(l);t.append(a)
   if q&1 and (l//4==7 if q<3 else not l//4):o.append((tuple(h),tuple(t)))
   else:j(B,l,q,h,t,o,k,f)
   h.pop();t.pop();B[a]=w;B[l]=0;B[i]=q;g=1
 if not g and len(h)>1:o.append((tuple(h),tuple(t)))
def M(B,s):
 c=[]
 for i,q in enumerate(B):
  if q and (q>2)==s:j(B,i,q,[i],[],c,q%2==0,1 if q<3 else -1)
 if c:return c
 o=[]
 for i,q in enumerate(B):
  if q and (q>2)==s:
   k=q%2==0;f=1 if q<3 else -1
   for y,d in S[i]:
    if not B[y] and (k or d==f):o.append(((i,y),()))
 return o
def A(B,m):
 h,t=m;q=B[h[0]];B[h[0]]=0;u=[]
 for x in t:u.append((x,B[x]));B[x]=0
 w=q
 if q==1 and h[-1]//4==7:w=2
 elif q==3 and not h[-1]//4:w=4
 B[h[-1]]=w;return q,u
def U(B,m,z):
 h,t=m;q,u=z;B[h[-1]]=0;B[h[0]]=q
 for x,y in u:B[x]=y
n=0;G=12000;T={};L={}
class X(Exception):pass
def f(B,s,d,a,b,y):
 global n;n+=1
 if n>G:raise X
 k=(bytes(B),s);e=T.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=b:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 m=M(B,s)
 if not m:return -99999+y
 c=[x for x in m if x[1]]
 if d<=0 and not c:return v(B) if s==0 else -v(B)
 def o(x):
  if e and x==e[3]:return 10000
  if x[1]:return 1000+sum(100 if B[t] in(1,3) else 250 for t in x[1])
  if L.get(y)==x:return 500
  z=x[0][-1]
  if(B[x[0][0]]==1 and z//4==7)or(B[x[0][0]]==3 and not z//4):return 200
  return 0
 m.sort(key=o,reverse=True);w=-10**9;z=None;q=a
 for x in m:
  u=A(B,x);t=-f(B,1-s,d-1 if d>0 else 0,-b,-a,y+1);U(B,x,u)
  if t>w:w=t;z=x
  if w>a:a=w
  if a>=b:
   if not x[1]:L[y]=x
   break
 if len(T)>300000:T.clear()
 T[k]=(d,w,0 if w>q and w<b else 1 if w>=b else 2,z)
 return w
def D(w):
 h=[]
 for k in range(0,len(w),2):
  x=F.index(w[k]);y=int(w[k+1])-1;h.append(y*4+(x-(y&1))//2)
 t=[]
 for a,b in zip(h,h[1:]):
  if abs(a//4-b//4)==2:
   y=(a//4+b//4)//2;x=((a%4)*2+(a//4&1)+(b%4)*2+(b//4&1))//2;t.append(y*4+(x-(y&1))//2)
 return tuple(h),tuple(t)
def C(B,s,l):
 global n
 r=[D(w) for w in l]
 if len(r)==1:return l[0]
 b=r[0];n=0
 for d in range(1,13):
  try:
   w2=-10**9;a=-10**9;r.sort(key=lambda x:0 if x==b else 1)
   for x in r:
    z=A(B,x);t=-f(B,1-s,d-1,-10**9,-a,1);U(B,x,z)
    if t>w2:w2=t;b=x
    if w2>a:a=w2
  except X:break
 return ''.join(N[i] for i in b[0])
def Q(z):
 f,s,_=z.split();m={'.':0,'b':1,'B':2,'w':3,'W':4};return [m[c] for c in f],0 if s=='b' else 1
while True:
 g=p('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  B,s=Q(g['position']);m=C(B,s,g['legal_moves'])
  if m not in g['legal_moves']:m=g['legal_moves'][0]
  g=p('/move',{'game':g['game'],'move':m})
