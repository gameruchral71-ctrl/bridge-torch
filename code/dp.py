"""Run the exact DP ./model2 (built from model2.cpp) from any working directory."""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
EXE = os.path.join(HERE, 'model2')

def exact_T(c, N):
    """Return [None, T_c(1), ..., T_c(N)] from the exact DP."""
    if not os.path.exists(EXE):
        sys.exit('model2 is not built: run "make -C %s" first' % HERE)
    return [None] + list(map(int, subprocess.check_output([EXE, str(c), str(N)]).split()))
