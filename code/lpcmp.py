# Compare ceil(LP relaxation) with exact T_c(n).  Usage: python3 lpcmp.py c N
import sys,math
from dp import exact_T
from colgen import solve
from fractions import Fraction as F
c=int(sys.argv[1]); N=int(sys.argv[2])
T=exact_T(c,N)
bad=[]
for n in range(c+1,N+1):
    f=solve(n,c)[0]; L=F(f).limit_denominator(1000)
    if math.ceil(L)!=T[n]: bad.append((n,str(L),T[n]))
print(c,'ceil(LP)!=T at',bad)
