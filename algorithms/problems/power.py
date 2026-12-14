def power(base, exp):
    """return base raised to exp using fast exponentiation"""
    if exp == 0:
        return 1
    if exp % 2 == 0:
        half = power(base, exp // 2)
        return half * half
    else:
        return base * power(base, exp - 1)

assert power(2, 0) == 1
assert power(2, 1) == 2
assert power(2, 10) == 1024
assert power(5, 3) == 125
assert power(3, 4) == 81
print("ok")