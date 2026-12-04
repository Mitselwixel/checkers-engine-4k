import json as J,os,urllib.request as u
BASE=int(os.getenv("CK_NODES",3e4))
M=10**5;URL=os.getenv("MAKEFUN_ENV_URL","")
N=[0,BASE];TT={};KI=[[0,0]]*128;HI={}
R=(0,1,2,3);T=((0,1),(2,3));CR=(15<<28,15)
S=[[((r+b)*4+((f+a-((r+b)&1))>>1))if 0<=f+a<8 and 0<=r+b<8 else-1 for a,b in((-1,1),(1,1),(-1,-1),(1,-1))]for i in range(32)for r,f in[(i>>2,(i&3)*2+(i>>2&1))]]
P=[[S[S[i][d]][d]if S[i][d]+1 else-1 for d in R] for i in range(32)]
MV=b"clhldddcdhhegjjfhllimpplpqqqdddc"
K=[b-70 for b in b"@FICFLICFLOILROI"];KP=K+K[::-1]
class A(Exception):pass
def U(q,o,f,g,p,c,t,e,s,S=S,P=P):
 F=0
 for a in(R if g else T[s]):
  m=S[q][a];l=P[q][a]
  if l>=0 and not o>>l&1 and f>>m&1:
   F=1;B=1<<m;c2=c|B;p2=p+(l,)
   if not g and(1<<l)&CR[s]or not U(l,o&~B,f&~B,g,p2,c2,t,e,s):
    if(p2,c2)not in e:e[p2,c2]=t.append((p2,c2))
 return F
def gen(b,w,k,s):
 o,f=(b,w)if s==0 else(w,b);c=b|w;v=[];e={};m=o
 while m:
  l=m&-m;m^=l;q=l.bit_length()-1;g=k&l;U(q,c,f,g,(q,),0,v,e,s)
 if v:return v
 t=[];m=o
 while m:
  l=m&-m;m^=l;q=l.bit_length()-1;g=k&l;d=R if g else T[s]
  for a in d:y=S[q][a];y>=0 and not c>>y&1 and t.append(((q,y),0))
 return t
def apply(b,w,k,s,p,c):
 x=1<<p[0];y=1<<p[-1];z=k&~c
 if k&x:z^=x|y
 elif y&CR[s]:z|=y
 return((b&~x)|y,w&~c,z,1)if s==0 else(b&~c,(w&~x)|y,z,0)
def ev(b,w,k,s,q):
 n=(b|w).bit_count();t=24-n;v=130+2*t;c=a=h=0;m=b|w
 while m:
  l=m&-m;m^=l;i=l.bit_length()-1;g=1
  if not b&l:g=-1;i=31-i
  if k&l:c+=g*KP[i];h+=g;a+=g*v
  else:c+=g*MV[i];a+=100*g
 c+=v*h;c+=a*t//96;r=c if s==0 else -c;u=min(q,20);r-=u*(2*(r>0)-(r<0))
 return r
def order(m,t,p,k,s):
 k0,k1=KI[p];z=[]
 for h,c in m:
  v=10000*(h==t)+8000*(h==k0)+7000*(h==k1)+(not c)*min(HI.get(h,0),300)
  y=c
  while y:
   o=y&-y;y^=o;v+=130 if k&o else 100
  if not k>>h[0]&1 and(1<<h[-1])&CR[s]:v+=30
  z.append((-v,h,c))
 return[p[1:]for p in sorted(z)]
def search(b,w,k,s,d,a,e,p,q):
 N[0]+=1
 if N[0]>N[1]:raise A
 if q>=40:return 0
 y=(b,w,k,s,q);g=TT.get(y)or(0,0,0,0);t=g[3]
 if g[0]>=d:
  c=g[2]-p*(g[2]>99000)+p*(g[2]<-99000)
  if g[1]==1 or g[1]==2 and c>=e or g[1]==3 and c<=a:return c
 if d<=0:
  v=ev(b,w,k,s,q)
  if v>=e:return e
  a=max(a,v)
  c=gen(b,w,k,s)
  if not c:return -M+p
  if not c[0][1]:return a
  for h,o in order(c,None,p,k,s):
   nb,nw,nk,ns=apply(b,w,k,s,h,o);r=-search(nb,nw,nk,ns,d-1,-e,-a,p+1,0)
   if r>a:a=r
   if a>=e:break
  return a
 v=gen(b,w,k,s)
 if not v:return -M+p
 v=order(v,t,p,k,s);B=-M-1;f=None;x=a
 for i,(h,c) in enumerate(v):
  nb,nw,nk,ns=apply(b,w,k,s,h,c);z=0 if c else q+1
  r=-search(nb,nw,nk,ns,d-1,-x-1,-x,p+1,z)if i else-search(nb,nw,nk,ns,d-1,-e,-x,p+1,z)
  if i and x<r<e:r=-search(nb,nw,nk,ns,d-1,-e,-x,p+1,z)
  if r>B:B=r;f=h
  if r>x:x=r
  if x>=e:
   if not c:KI[p]=[h,KI[p][0]];HI[h]=HI.get(h,0)+d*d
   break
 c=B+p*(B>99000)-p*(B<-99000)
 TT[y]=(d,2 if B>=e else 3 if B<=a else 1,c,f)
 return B
def choose(b,w,k,s,q):
 v=gen(b,w,k,s)
 if len(v)==1:return v[0][0]
 n=(b|w).bit_count();N[1]=BASE+(n<=10)*10**4
 z=[[0,p,c] for p,c in v];B=v[0][0];d=1;N[0]=0;len(TT)>150000 and TT.clear()
 while d<33:
  r=B
  try:
   z.sort();a=-M
   for j,y in enumerate(z):
    _,p,c=y;nb,nw,nk,ns=apply(b,w,k,s,p,c);u=0 if c else q+1
    o=-search(nb,nw,nk,ns,d-1,-a-1,-a,1,u)if j else-search(nb,nw,nk,ns,d-1,-M,-a,1,u)
    if j and a<o<M:o=-search(nb,nw,nk,ns,d-1,-M,-a,1,u)
    y[0]=-o
    if o>a:a=o;B=p
   d+=1
  except A:B=r;break
 return B
def parse(t):
 p=t.split();b=w=k=0
 for i,ch in enumerate(p[0]):
  y=1<<i
  if ch in'bB':b|=y
  elif ch in'wW':w|=y
  if ch.isupper():k|=y
 return b,w,k,0 if p[1]=='b' else 1,int(p[2])
def post(p,d):
 r=u.Request(URL+p,J.dumps(d).encode(),{"Content-Type":"application/json"})
 with u.urlopen(r,timeout=30) as z:return J.load(z)
def main():
 g=post("/game",{})
 while 1:
  s=g.get("status")
  if s=="done":break
  if s=="your_move":
   b,w,k,s,q=parse(g["position"]);l=g["legal_moves"];p=choose(b,w,k,s,q);m="".join(chr(97+(i&3)*2+(i>>2&1))+str(i//4+1)for i in p)
   if m not in l:m=l[0]
   g=post("/move",{"game":g["game"],"move":m})
  else:g=post("/game",{})
if __name__=="__main__":main()
