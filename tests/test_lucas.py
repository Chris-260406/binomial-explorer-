import sys
sys.path.insert(0, '..')
from src.lucas import lucas_theorem_mod_p, binomial_mod_p_direct

def test_lucas_matches_direct():
    for n in range(1, 20):
        for k in range(0, n+1):
            for p in [2, 3, 5, 7]:
                assert lucas_theorem_mod_p(n, k, p) == binomial_mod_p_direct(n, k, p)
                