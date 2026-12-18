import os,math;B=range(2,38)
def P(n):
 d=n-1;s=(d&-d).bit_length()-1;d>>=s;return all(pow(a,d,n)%(n-1)<2 or any(pow(a,d<<i,n)==n-1 for i in range(1,s))for a in B)
def R(n):
 for c in range(1,9):
  x=y=2;d=1
  while d<2:x=(x*x+c)%n;y=(y*y+c)%n;y=(y*y+c)%n;d=math.gcd(x-y,n)
  if d<n:return d
Q=lambda n:n if P(n)else Q(R(n))
def S(n):
 if n<2:return 1
 p=next((p for p in B if n%p<1),0)or(n if P(n)else Q(R(n)));t=1
 while n%p<1:n//=p;t=t*p+1
 return t*S(n)
E=os.environ.get;i=E('MAKEFUN_INPUT_DIR','/input');o=E('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(i)[0];a=open(i+'/'+f).read().split()
open(o+'/'+f[:-2]+'out','w').write('\n'.join(str(S(int(x)))for x in a[1:]))
