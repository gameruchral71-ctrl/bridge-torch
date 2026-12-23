CC ?= gcc
CXX ?= g++
PYTHON ?= python3

all: model2 dij

model2: model2.cpp
	$(CXX) -O2 -Wall -o $@ $<

dij: dij.c
	$(CC) -O2 -Wall -o $@ $<

# Every check exits non-zero on failure. Takes about a minute; standard library only.
check: all
	$(PYTHON) formula.py 20
	$(PYTHON) ucheck.py 3 20
	$(PYTHON) crosscheck.py
	$(PYTHON) verify_dual.py 16 10
	$(PYTHON) qtable.py 4 60
	$(PYTHON) smallc.py
	$(PYTHON) bags.py 8 40
	$(PYTHON) bags.py 8 12 real

# The ranges quoted in the paper (several minutes).
check-full: check
	$(PYTHON) formula.py 40
	$(PYTHON) qtable.py 4 300

clean:
	rm -f model2 dij

.PHONY: all check check-full clean
