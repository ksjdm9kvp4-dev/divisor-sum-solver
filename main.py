import os,sys
from math import gcd,isqrt

# Primes below 1000 and their product: one C-speed gcd strips every
# small prime factor of a number at once.
_s=bytearray(b'\x01')*1000
for _i in range(2,32):
    if _s[_i]: _s[_i*_i:1000:_i]=b'\x00'*len(_s[_i*_i:1000:_i])
SMALL=[i for i in range(2,1000) if _s[i]]
SMALL_SET=set(SMALL)
PRIM=1
for _p in SMALL: PRIM*=_p

def is_prime(n):
    if n<1000: return n in SMALL_SET
    if gcd(n,PRIM)!=1: return False
    d=n-1; r=(d&-d).bit_length()-1; d>>=r
    # This base set is deterministic for every n < 2^64.
    for a in (2,325,9375,28178,450775,9780504,1795265022):
        a%=n
        if not a: continue
        x=pow(a,d,n)
        if x==1 or x==n-1: continue
        for _ in range(r-1):
            x=x*x%n
            if x==n-1: break
        else:
            return False
    return True

def rho(n):
    # Brent's cycle search, gcd batched every 128 steps; the start and
    # constant come from a fixed LCG seeded by n, retrying with the next
    # pair whenever a run collapses to n (deterministic output).
    seed=n^0x9e3779b97f4a7c15
    while True:
        seed=(seed*6364136223846793005+1442695040888963407)&0xffffffffffffffff
        y=seed%n; c=1+(seed>>32)%(n-1)
        g=r=q=1; x=ys=0
        while g==1:
            x=y
            for _ in range(r): y=(y*y+c)%n
            k=0
            while k<r and g==1:
                ys=y
                step=128 if r-k>128 else r-k
                for _ in range(step):
                    y=(y*y+c)%n
                    q=q*(x-y)%n
                g=gcd(q,n); k+=128
            r<<=1
        if g==n:
            g=1
            while g==1:
                ys=(ys*ys+c)%n
                g=gcd(x-ys,n)
        if g!=n: return g

def factor(n,out,mul=1):
    if n==1: return
    if is_prime(n):
        out[n]=out.get(n,0)+mul; return
    r=isqrt(n)
    if r*r==n:
        factor(r,out,mul*2); return
    c=round(n**(1/3))
    for t in (c-2,c-1,c,c+1,c+2):
        if t>1 and t*t*t==n:
            factor(t,out,mul*3); return
    if n.bit_length()>48:
        # Fermat: catches products of two close large primes at once.
        a=isqrt(n)+1; b2=a*a-n
        for _ in range(1024):
            b=isqrt(b2)
            if b*b==b2:
                factor(a-b,out,mul); factor(a+b,out,mul); return
            b2+=2*a+1; a+=1
    d=rho(n)
    factor(d,out,mul); factor(n//d,out,mul)

CACHE={}
def sigma(x):
    v=CACHE.get(x)
    if v is not None: return v
    out={}; n=x; g=gcd(n,PRIM)
    if g>1:
        for p in SMALL:
            if p*p>g:
                if g>1:
                    e=0
                    while n%g==0: n//=g; e+=1
                    out[g]=e
                break
            if g%p==0:
                e=0
                while n%p==0: n//=p; e+=1
                out[p]=e
                while g%p==0: g//=p
                if g==1: break
    if n>1: factor(n,out)
    s=1
    for p,e in out.items():
        s*=p+1 if e==1 else (p**(e+1)-1)//(p-1)
    CACHE[x]=s
    return s

def main():
    idir=os.environ.get('MAKEFUN_INPUT_DIR','/input')
    odir=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
    data=name=None
    try:
        for f in os.listdir(idir):
            if f.endswith('.in'):
                name=f[:-3]
                with open(os.path.join(idir,f),'rb') as fh: data=fh.read()
                break
    except OSError:
        pass
    if data is None: data=sys.stdin.buffer.read()
    nums=list(map(int,data.split()))
    if not nums: return
    res='\n'.join(str(sigma(v)) for v in nums[1:1+nums[0]])+'\n'
    if name is None:
        sys.stdout.write(res)
    else:
        os.makedirs(odir,exist_ok=True)
        with open(os.path.join(odir,name+'.out'),'w') as fh: fh.write(res)

if __name__=='__main__':
    main()
