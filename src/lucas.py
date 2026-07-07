def lucas_theorem_mod_p(n: int, k: int, p: int) -> int:
    """Lucas' theorem: C(n,k) mod p from base-p digit expansion."""
    if k < 0 or k > n:
        return 0
    result = 1
    while n > 0 or k > 0:
        n_digit = n % p
        k_digit = k % p
        if k_digit > n_digit:
            return 0
        result = (result * binomial_small(n_digit, k_digit)) % p
        n //= p
        k //= p
    return result

def binomial_small(n: int, k: int) -> int:
    """Direct C(n,k) for small n (used as base case in Lucas)."""
    if k < 0 or k > n:
        return 0
    k = min(k, n - k)
    num = 1
    den = 1
    for i in range(k):
        num *= (n - i)
        den *= (i + 1)
    return num // den

def binomial_mod_p_direct(n: int, k: int, p: int) -> int:
    """Brute-force C(n,k) mod p, for verifying Lucas against small n."""
    return binomial_small(n, k) % p
