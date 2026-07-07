import sys
sys.path.insert(0, '..')
from src.kummer import kummer_valuation, carries_in_base_p, prime_factorization_exponent

def test_kummer_matches_carries():
    for n in range(1, 30):
        for k in range(0, n+1):
            for p in [2, 3, 5, 7]:
                assert kummer_valuation(n, k, p) == carries_in_base_p(n, k, p)

def test_edge_cases():
    assert kummer_valuation(10, 0, 2) == 0
    assert kummer_valuation(10, 10, 2) == 0
    assert kummer_valuation(10, 11, 2) == 0

def test_legendre_formula():
    assert prime_factorization_exponent(10, 2) == 8  # 10! has 2^8