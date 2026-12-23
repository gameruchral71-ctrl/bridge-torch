# F_c(n), and a comparison with the exact DP.  Usage: python3 formula.py [cmax=20]
import sys
def Tf(n,c):
    g,d=divmod(n+3,c)
    x=3*g+max(0,d-c+3)
    return c*g*(g+1)//2+(g+1)*d-10+(x+1)//2
if __name__=='__main__':
    from dp import exact_T
    cmax=int(sys.argv[1]) if len(sys.argv)>1 else 20
    ok=True
    for c in range(3,cmax+1):
        N=20*c
        T=exact_T(c,N)
        bad=[n for n in range(1,N+1) if Tf(n,c)!=T[n]]
        print(c,'formula fails at n<=',max(bad) if bad else None,'; 5c-5 =',5*c-5, '; all n>=%d ok'%(max(bad)+1))
        # claimed range: n >= 7 for c = 3, n >= 5c-5 for c >= 4
        ok&= not bad or max(bad)<(7 if c==3 else 5*c-5)
    print('FORMULA CHECK','PASSED' if ok else 'FAILED','for 3 <= c <=',cmax)
    sys.exit(0 if ok else 1)
