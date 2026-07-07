import sys
sys.path.insert(0, '..')
from src.crr_pricing import crr_option_price

def test_call_price_positive():
    price = crr_option_price(S0=100, K=100, T=1, r=0.05, sigma=0.2, n=50, option_type="call")
    assert price > 0

def test_put_call_parity_approx():
    call = crr_option_price(S0=100, K=100, T=1, r=0.05, sigma=0.2, n=100, option_type="call")
    put = crr_option_price(S0=100, K=100, T=1, r=0.05, sigma=0.2, n=100, option_type="put")
    import math
    lhs = call - put
    rhs = 100 - 100 * math.exp(-0.05)
    assert abs(lhs - rhs) < 0.5

def test_deep_itm_call():
    price = crr_option_price(S0=200, K=100, T=1, r=0.05, sigma=0.2, n=50, option_type="call")
    assert price > 90
    