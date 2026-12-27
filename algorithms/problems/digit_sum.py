def digit_sum(n):
    """return the sum of the digits of n (n >= 0) using recursion"""
    if n == 0:
        return 0
    return n % 10 + digit_sum(n // 10)


assert digit_sum(123) == 6
assert digit_sum(0) == 0
assert digit_sum(9999) == 36
assert digit_sum(7) == 7
print("ok")