import math
from .lucas import binomial_small

def crr_option_price(S0: float, K: float, T: float, r: float, sigma: float, n: int, option_type: str = "call") -> float:
    """Cox-Ross-Rubinstein binomial option pricing."""
    dt = T / n
    u = math.exp(sigma * math.sqrt(dt))
    d = 1 / u
    p = (math.exp(r * dt) - d) / (u - d)

    price = 0.0
    for k in range(n + 1):
        ST = S0 * (u ** k) * (d ** (n - k))
        payoff = max(ST - K, 0) if option_type == "call" else max(K - ST, 0)
        prob = binomial_small(n, k) * (p ** k) * ((1 - p) ** (n - k))
        price += prob * payoff

    return price * math.exp(-r * T)