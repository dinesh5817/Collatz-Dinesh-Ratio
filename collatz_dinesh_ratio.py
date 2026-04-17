# ========================================================
# Collatz-Dinesh Ratio (CDR)
# CDR(n) = n / σ(n)   where σ(n) = steps to reach 1
# ========================================================
# Collatz-Dinesh Ratio (CDR)
# CDR(n) = n / σ(n)   where σ(n) = steps to reach 1

def collatz_steps(n):
    """Returns the total number of Collatz steps to reach 1."""
    if n < 1:
        raise ValueError("n must be a positive integer")
    if n == 1:
        return 0
    
    steps = 0
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        steps += 1
    return steps


def cdr(n):
    """Computes CDR(n) = n / σ(n)"""
    steps = collatz_steps(n)
    if steps == 0:
        return None                     # undefined for n=1
    return n / steps


# ====================== Main Program ======================
n = int(input("Enter a positive integer n: "))
result = cdr(n)

if result is None:
    print("CDR(1) is undefined")
else:
    print(f"CDR({n}) = {result:.3f}")
