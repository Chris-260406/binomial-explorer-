def prime_factorization_exponent(n: int, p: int) -> int:
    """Legendre's formula: exponent of prime p in n!"""
    exp = 0
    power = p
    while power <= n:
        exp += n // power
        power *= p
    return exp

def kummer_valuation(n: int, k: int, p: int) -> int:
    """Kummer's theorem: exponent of p in C(n, k) via Legendre's formula."""
    if k < 0 or k > n:
        return 0
    return (
        prime_factorization_exponent(n, p)
        - prime_factorization_exponent(k, p)
        - prime_factorization_exponent(n - k, p)
    )

def carries_in_base_p(n: int, k: int, p: int) -> int:
    """Kummer's theorem: number of carries when adding k and n-k in base p equals v_p(C(n,k))."""
    r = n - k
    carry = 0
    count = 0
    while k > 0 or r > 0 or carry:
        k_digit = k % p
        r_digit = r % p
        s = k_digit + r_digit + carry
        carry = 1 if s >= p else 0
        if carry:
            count += 1
        k //= p
        r //= p
    return count
