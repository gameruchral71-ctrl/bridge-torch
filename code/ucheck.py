# Lower-bound recursion U_c(n) against the exact DP: 3+ceil(U_c(n)) = T_c(n) in the claimed range.
# Usage: python3 ucheck.py [cmin=3 [cmax=20]]
import sys, math
from fractions import Fraction as F
PHI=[F(9,2),F(1),F(-3,2),F(-3)]
def Useq(c,N):
    U=[F(0)]*(N+1)
    for M in range(4,N+1):
        cands=[]
        for j,s in ((3,c-3),(2,c-2),(1,c-1),(0,c)):
            if s<1: continue
            cands.append(U[max(3,M-s)]+M+PHI[j])
        U[M]=min(cands)
    return U
if __name__=="__main__":
  from dp import exact_T
  c0=int(sys.argv[1]) if len(sys.argv)>1 else 3
  c1=int(sys.argv[2]) if len(sys.argv)>2 else 20
  ok=True
  for c in range(c0,c1+1):
      N=12*c
      U=Useq(c,N)
      u=[U[i]-U[i-1] for i in range(4,N+1)]
      mono=all(u[i]>=u[i-1] for i in range(1,len(u))) and u[0]>=F(1,2)
      T=exact_T(c,N)
      diff=[n for n in range(4,N+1) if 3+math.ceil(U[n])!=T[n]]
      print(c,'monotone' if mono else 'NOT monotone','u4=',u[0],' mismatch n:',diff[:12],'... max',max(diff) if diff else None)
      ok&= mono and (not diff or max(diff)<(7 if c==3 else 5*c-5))
  print('RECURSION CHECK','PASSED' if ok else 'FAILED')
  sys.exit(0 if ok else 1)
