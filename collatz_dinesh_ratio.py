# ========================================================
# Collatz-Dinesh Ratio (CDR) Explorer
# File: collatz_dinesh_ratio.py
# Author: Dinesh Krishnan
# Date: April 2026
# ========================================================

def collatz_steps(n):
    """
    Returns the total stopping time σ(n) — number of steps to reach 1.
    """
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
    """
    Collatz-Dinesh Ratio: CDR(n) = n / σ(n)
    """
    steps = collatz_steps(n)
    if steps == 0:
        return None  # undefined for n=1
    return n / steps


# ====================== Demo ======================
if __name__ == "__main__":
    print("=== Collatz-Dinesh Ratio (CDR) Explorer ===\n")
    
    # Your original example
    print(f"n = 42")
    print(f"Steps to 1 = {collatz_steps(42)}")
    print(f"CDR(42)    = {cdr(42):.3f}\n")
    
    # Table from the paper
    print("n\t\tσ(n)\t\tCDR(n)")
    print("-" * 40)
    test_numbers = [2, 4, 8, 16, 32, 42, 64, 27]
    
    for num in test_numbers:
        s = collatz_steps(num)
        ratio = cdr(num)
        print(f"{num:<8}\t{s:<8}\t{ratio:.3f}")
    
    print("\nTry it yourself! Just call cdr(n) or collatz_steps(n)")