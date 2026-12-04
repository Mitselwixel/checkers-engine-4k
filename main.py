import json as J,os,urllib.request as u
BASE=int(os.getenv("CK_NODES",3e4))
M=10**5;URL=os.getenv("MAKEFUN_ENV_URL")
N=[0,BASE];TT={};KI=[[0,0]]*128;HI={}
R=(0,1,2,3);T=((0,1),(2,3))
S=[c-41 for c in b"(-((-.((./((/0((12)*23*+34+,4(,((5(-56-.67./78/09:12:;23;<34<(4("]
S+=[31-S[127-j]if S[127-j]+1 else-1 for j in range(64,128)]
MV=b"clhldddcdhhegjjfhllimpplpqqqdddc"
K=[b-70 for b in b"@FICFLICFLOILROI"];KP=K+K[::-1]
BK=b';?FC?FJC6;EA|;?GD<@D;6?EB|:>GC>GKD5:D@|:>FB5:KF<?EA|;>EB>EIB<?FC|;>FC<?C<8?KF|<?EA8<IE:>FC|<?HD?HEB8<IE|9=EA;>GC>GKD|9=FB=FJC<?C<'.split(b'|')
A=Exception
def U(q,o,f,g,p,c,t,s,S=S):
 F=0
 for a in(R if g else T[s]):
  m=S[q*4+a];l=S[m*4+a]if m+1 else-1
  if l+1 and not o>>l&1 and f>>m&1:
   F=1;B=1<<m;c2=c|B;p2=p+(l,)
   if not g and l>>2==7-7*s or not U(l,o&~B,f&~B,g,p2,c2,t,s):
    (p2,c2)in t or t.append((p2,c2))
 return F
def gen(b,w,k,s):
 o,f=((w,b),(b,w))[s^1];c=b|w;v=[];m=o
 while m:
  l=m&-m;m^=l;q=l.bit_length()-1;g=k&l;U(q,c,f,g,(q,),0,v,s)
 if v:return v
 t=[];m=o
 while m:
  l=m&-m;m^=l;q=l.bit_length()-1;g=k&l;d=R if g else T[s]
  for a in d:y=S[q*4+a];y+1 and not c>>y&1 and t.append(((q,y),0))
 return t
def apply(b,w,k,s,p,c):
 x=1<<p[0];y=1<<p[-1];z=k&~c
 if k&x:z^=x|y
 elif p[-1]>>2==7-7*s:z|=y
 return(((b&~x)|y,w&~c,z,1),(b&~c,(w&~x)|y,z,0))[s]
def ev(b,w,k,s,q):
 n=(b|w).bit_count();t=24-n;v=130+2*t;c=a=h=0;m=b|w
 while m:
  l=m&-m;m^=l;i=l.bit_length()-1;g=1
  if not b&l:g=-1;i^=31
  if k&l:c+=g*KP[i];h+=g;a+=g*v
  else:c+=g*MV[i];a+=100*g
 c+=v*h+a*t//96;r=c*(1-2*s);u=min(q,20);r-=u*(2*(r>0)-(r<0))
 return r
def order(m,t,p,k,s):
 k0,k1=KI[p];z=[]
 for h,c in m:
  v=10000*(h==t)+8000*(h==k0)+7000*(h==k1)+(not c)*min(HI.get(h,0),300)
  v+=100*c.bit_count()+30*(k&c).bit_count()
  if not k>>h[0]&1 and h[-1]>>2==7-7*s:v+=30
  z.append((-v,h,c))
 return sorted(z)
def search(b,w,k,s,d,a,e,p,q):
 N[0]+=1
 if N[0]>N[1]:raise A
 if q>=40:return 0
 y=(b,w,k,s,q);g=TT.get(y,(0,0,0,0));t=g[3]
 if g[0]>=d:
  c=g[2];c+=p*(c<-99000)-p*(c>99000)
  if g[1]==1 or g[1]==2 and c>=e or g[1]==3 and c<=a:return c
 if d<=0:
  a=max(a,ev(b,w,k,s,q))
  if a>=e:return e
  c=gen(b,w,k,s)
  if not c:return -M+p
  if not c[0][1]:return a
  for _,h,o in order(c,None,p,k,s):
   r=-search(*apply(b,w,k,s,h,o),d-1,-e,-a,p+1,0)
   a=max(a,r)
   if a>=e:break
  return a
 v=gen(b,w,k,s)
 if not v:return -M+p
 v=order(v,t,p,k,s);B=-M-1;f=None;x=a
 for i,(_,h,c) in enumerate(v):
  W=apply(b,w,k,s,h,c);z=(q+1)*(c==0)
  r=-search(*W,d-1,-x-1,-x,p+1,z)if i else-search(*W,d-1,-e,-x,p+1,z)
  if i and x<r<e:r=-search(*W,d-1,-e,-x,p+1,z)
  if r>B:B=r;f=h
  x=max(x,r)
  if x>=e:
   if not c:KI[p]=[h,KI[p][0]];HI[h]=HI.get(h,0)+d*d
   break
 c=B+p*(B>99000)-p*(B<-99000)
 TT[y]=(d,1+(B>=e)+2*(B<=a),c,f)
 return B
D={}
for l in BK:
 b,w,k,s=4095,4095<<20,0,0
 for j in range(0,12,2):
  u=l[j]-49,l[j+1]-49;y=(b,w,k,s);D[y]=D.get(y,[])+[u];b,w,k,s=apply(b,w,k,s,u,dict(gen(b,w,k,s))[u])
def choose(b,w,k,s,q):
 m=D.get((b,w,k,s))
 if m:return m[0]
 v=gen(b,w,k,s)
 if len(v)==1:return v[0][0]
 n=(b|w).bit_count();N[1]=BASE+(n<=10)*10**4
 z=[[0,p,c] for p,c in v];B=v[0][0];N[0]=0;len(TT)>150000 and TT.clear()
 for d in range(1,33):
  r=B
  try:
   z.sort();a=-M
   for j,y in enumerate(z):
    _,p,c=y;W=apply(b,w,k,s,p,c);u=(q+1)*(c==0)
    o=-search(*W,d-1,-a-1,-a,1,u)if j else-search(*W,d-1,-M,-a,1,u)
    if j and a<o<M:o=-search(*W,d-1,-M,-a,1,u)
    y[0]=-o
    if o>a:a=o;B=p
  except A:B=r;break
 return B
def parse(t):
 p=t.split();b,w,k=(sum(1<<i for i,c in enumerate(p[0])if c in s)for s in("bB","wW","BW"));return b,w,k,p[1]=='w',int(p[2])
def post(p,d):return J.load(u.urlopen(u.Request(URL+p,J.dumps(d).encode(),{"Content-Type":"application/json"}),timeout=30))
def main():
 g=post("/game",{})
 while(s:=g.get("status"))!="done":
  if s=="your_move":
   b,w,k,s,q=parse(g["position"]);l=g["legal_moves"];p=choose(b,w,k,s,q);m="".join(chr(97+(i&3)*2+(i>>2&1))+str(i//4+1)for i in p)
   if m not in l:m=l[0]
   g=post("/move",{"game":g["game"],"move":m})
  else:g=post("/game",{})
if __name__=="__main__":main()
