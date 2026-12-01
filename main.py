import json,os,urllib.request as R
U=os.environ.get("MAKEFUN_ENV_URL","");Z=range(32)
RK=[i//4 for i in Z];FL=[(i%4)*2+(i//4)%2 for i in Z]
SQ=["abcdefgh"[FL[i]]+str(RK[i]+1)for i in Z];MR=[(7-RK[i])*4+FL[i]//2 for i in Z]
ST=[[(RK[i]+dr)*4+(FL[i]+df)//2 if 0<=RK[i]+dr<8 and 0<=FL[i]+df<8 else-1 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1))]for i in Z]
JP=[[(ST[i][d],ST[ST[i][d]][d]if ST[i][d]>=0 else-1)for d in range(4)]for i in Z]
IX={s:i for i,s in enumerate(SQ)}
V=(-160,-100,0,100,160);DR=((0,1,2,3),(2,3),(),(0,1),(0,1,2,3))
PM=[RK[i]*(RK[i]+3)//2+int((3.5-abs(FL[i]-3.5))*1.5)+int(3.5-abs(RK[i]-3.5))+(5 if RK[i]==0 else 0)-(2 if FL[i]in(0,7)else 0)for i in Z]
PK=[int((7-abs(FL[i]-3.5)-abs(RK[i]-3.5))*3)for i in Z]
W=[[V[p+2]+(PM[i]if p==1 else-PM[MR[i]]if p==-1 else PK[i]if p==2 else-PK[i]if p==-2 else 0)for i in Z]for p in(-2,-1,0,1,2)]
def D(b,i,s,p,path,out):
 e=0
 for d in DR[p+2]:
  m,l=JP[i][d]
  if l>=0 and b[m]*s<0 and b[l]==0:
   e=1;n=b[:];n[i]=0;n[m]=0
   if abs(p)<2 and RK[l]==7*(s>0):out+=[path+(l,)]
   else:n[l]=p;D(n,l,s,p,path+(l,),out)
 if not e and len(path)>1:out+=[path]
def G(b,s):
 o=[];[D(b,i,s,p,(i,),o)for i,p in enumerate(b)if p*s>0]
 if o:return o,1
 return[(i,t)for i,p in enumerate(b)if p*s>0 for t in(ST[i][d]for d in DR[p+2])if t>=0 and b[t]==0],0
def M(a,c):return((RK[a]+RK[c])//2)*4+((FL[a]+FL[c])//2)//2
def A(b,m,s):
 n=b[:];p=n[m[0]];n[m[0]]=0;cap=0
 for a,c in zip(m,m[1:]):
  if abs(RK[c]-RK[a])==2:n[M(a,c)]=0;cap=1
 if abs(p)<2 and RK[m[-1]]==7*(s>0):p=2*s
 n[m[-1]]=p;return n,cap
def E(b,s):
 sc=mob=mat=np=0
 for i,p in enumerate(b):
  if p:
   np+=1;mat+=V[p+2];sc+=W[p+2][i];sg=(p>0)*2-1;mc=0
   for d in DR[p+2]:
    t=ST[i][d];l=JP[i][d][1]
    if t>=0:
     if b[t]==0:mc+=1
     elif b[t]*p<0 and l>=0 and b[l]==0:mc+=2
   mob+=sg*mc
 return s*(sc+mob*2+mat//8*(np<=10))
class X(Exception):pass
N=0;T={};K={};H={}
def O(b,ms,cap,tt,ply):
 def k(m):
  p=b[m[0]]+2;v=H.get(m,0)+W[p][m[-1]]-W[p][m[0]]+(m==tt)*100000+(K.get(ply)==m)*5000
  if cap:
   for a,c in zip(m,m[1:]):v+=abs(V[b[M(a,c)]+2])*10
  return-v
 return sorted(ms,key=k)
def Q(b,s,nc,a,be,ply):
 global N;N+=1
 if N>20000:raise X()
 if nc>=40:return 0
 ms,cap=G(b,s)
 if not ms:return-100000+ply
 if not cap:return E(b,s)
 best=-10**9
 for m in O(b,ms,1,None,ply):
  nb,_=A(b,m,s);v=-Q(nb,-s,0,-be,-a,ply+1);best=max(best,v);a=max(a,v)
  if a>=be:break
 return best
def S(b,s,nc,dep,a,be,ply):
 global N;N+=1
 if N>20000:raise X()
 if nc>=40:return 0
 if dep<=0:return Q(b,s,nc,a,be,ply)
 key=(tuple(b),s,nc*(nc>28));e=T.get(key);tt=e[3]if e else None
 if e and e[0]>=dep and(e[2]==0 or(e[2]==1 and e[1]>=be)or(e[2]==2 and e[1]<=a)):return e[1]
 ms,cap=G(b,s)
 if not ms:return-100000+ply
 a0=a;best=-10**9;bm=ms[0]
 for m in O(b,ms,cap,tt,ply):
  nb,cp=A(b,m,s);pr=abs(b[m[0]])<2 and RK[m[-1]]in(0,7)
  v=-S(nb,-s,0 if cp else nc+1,dep-1+cp+pr,-be,-a,ply+1)
  if v>best:best=v;bm=m
  a=max(a,v)
  if a>=be:
   if not cap:K[ply]=m;H[m]=H.get(m,0)+dep*dep
   break
 T[key]=(dep,best,(best>=be)+2*(best<=a0),bm)
 return best
def C(b,s,nc,legal):
 global N,T,K,H
 N=0;T={};K={};H={}
 ms=[tuple(IX[x[j:j+2]]for j in range(0,len(x),2))for x in legal]
 if len(ms)==1:return ms[0]
 cap=abs(RK[ms[0][1]]-RK[ms[0][0]])>1;best=ms[0]
 for dep in range(1,25):
  try:
   a=-10**9;bd=best;bv=-10**9
   for m in O(b,ms,cap,best,0):
    nb,cp=A(b,m,s);pr=abs(b[m[0]])<2 and RK[m[-1]]in(0,7)
    v=-S(nb,-s,0 if cp else nc+1,dep-1+cp+pr,-10**9,-a,1)
    if v>bv:bv=v;bd=m
    a=max(a,v)
   best=bd
   if bv>99000:break
  except X:break
 return best
def P(p,body):return json.load(R.urlopen(R.Request(U+p,data=json.dumps(body).encode(),headers={"content-type":"application/json"})))
def main():
 while True:
  g=P("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   f=g["position"].split();b=[[0,1,2,-1,-2][".bBwW".index(c)]for c in f[0]]
   m=C(b,(f[1]=='b')*2-1,int(f[2]),g["legal_moves"])
   g=P("/move",{"game":g["game"],"move":''.join(SQ[i]for i in m)})
if __name__=="__main__":main()
