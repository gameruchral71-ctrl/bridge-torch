# Bridge and torch with crossing times 1, 2, ..., n: a closed formula for every bridge capacity

[![checks](https://github.com/gameruchral71-ctrl/bridge-torch/actions/workflows/checks.yml/badge.svg)](https://github.com/gameruchral71-ctrl/bridge-torch/actions/workflows/checks.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

People 1, 2, ..., n cross a bridge at night; person i takes i minutes, at most c people
fit on the bridge, and one torch must go on every trip. T_c(n) is the least total time.

Thang Pang Ern and Sayson (J. Integer Seq. 29 (2026), arXiv:2608.05190) solved c = 3 and left
open whether a short closed formula or bounded-order recurrence exists for c >= 4.
This note proves one for every c >= 3. With n + 3 = g c + d, 0 <= d < c:

    T_c(n) = c g(g+1)/2 + (g+1) d - 10 + ceil( (3g + max(0, d-c+3)) / 2 )

for all n >= 5c - 5 (n >= 7 when c = 3). Equivalently T_c(n) = T_c(n-2c) + 2n - c + 9.

- Paper (readable PDF): `paper/main.pdf` (LaTeX source `paper/main.tex`)
- Code: `code/` (exact search `dij.c`, exact DP `model2.cpp`, LP/ILP checks, weight checks); run `make check` there

Status: draft, not peer reviewed.

Credits: Uchral Nyam-Osor proposed the research direction (find a recent paper's open
problem and solve it). Claude, an AI model by Anthropic, chose the problem, did the
mathematics and computations, and wrote the paper.

## Rerunning the checks

You need a C and a C++ compiler, `make`, and Python 3.10 or newer. The checks themselves use only
the Python standard library.

    git clone https://github.com/gameruchral71-ctrl/bridge-torch && cd bridge-torch/code
    make check         # builds model2 and dij, runs every check below (about 20 seconds)
    make check-full    # the ranges quoted in the paper: c <= 40 and c <= 300 (several minutes)

Each check prints `PASSED` or `FAILED` and exits non-zero on failure. GitHub Actions runs
`make check` on every pull request and every push to `main`.

| script | what it checks |
|---|---|
| `formula.py [cmax]` | the closed formula against the exact DP `model2.cpp`, for n <= 20c |
| `ucheck.py [cmin cmax]` | the lower-bound recursion against the exact DP |
| `crosscheck.py [nmax]` | the exact DP against `dij.c`, a shortest-path search over all states |
| `verify_dual.py [cmax mult]` | feasibility of the lower-bound weights, exact arithmetic |
| `qtable.py [cmin cmax]` | the window inequalities behind the lower bound, exact arithmetic |
| `smallc.py` | optimal bags and replayed crossing sequences for 3 <= c <= 7 |
| `bags.py [cmin cmax [real]]` | the same for c >= 8 (`real` also replays the sequences) |

Exploration scripts, not part of the proof. They need `pip install -r requirements.txt`
(NumPy, SciPy, SymPy), except `per2.py`, `upat.py` and `conf.py`:

| script | example |
|---|---|
| `bag.py c nmin nmax` | `python3 bag.py 4 5 8`: integer program over bags, with its LP relaxation |
| `colgen.py c nmin nmax`, `lpcmp.py c N` | `python3 lpcmp.py 4 20`: LP relaxation by column generation |
| `symb.py` | symbolic cost of each family of bags |
| `per2.py cmin cmax mult` | `python3 per2.py 4 8 12`: the recurrence on exact values |
| `upat.py`, `conf.py c nmin nmax` | pattern of the weights; search over ordered bags |

## Licence

Code in this repository is released under the [MIT License](LICENSE). To cite it, see
[CITATION.cff](CITATION.cff). Bug reports are welcome as GitHub issues.
