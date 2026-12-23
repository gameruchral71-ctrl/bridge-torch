"""Cross-check the two exact programs: dij.c (shortest path over all states, any groups,
any returns) against model2.cpp (DP over ordered bags), for small n.
Usage: python3 crosscheck.py [nmax=11]"""
import os, subprocess, sys
from dp import HERE, exact_T

if __name__ == '__main__':
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 11
    dij = os.path.join(HERE, 'dij')
    if not os.path.exists(dij):
        sys.exit('dij is not built: run "make" first')
    bad = []
    for c in range(3, 8):
        T = exact_T(c, nmax)
        for n in range(1, nmax + 1):
            d = int(subprocess.check_output([dij, str(n), str(c)]))
            if d != T[n]:
                bad.append((c, n, d, T[n]))
    print('CROSS-CHECK dij = model2 for 3 <= c <= 7, n <= %d:' % nmax, 'FAILED %r' % bad if bad else 'PASSED')
    sys.exit(1 if bad else 0)
