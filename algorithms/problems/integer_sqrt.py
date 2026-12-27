def integer_sqrt(n):
    """return floor(sqrt(n)) using binary search"""
    if n < 2:
        return n
    low, high = 1, n
    result = 0
    while low <= high:
        mid = (low + high) // 2
        if mid * mid <= n:
            result = mid
            low = mid + 1
        else:
            high = mid - 1
    return result


assert integer_sqrt(0) == 0
assert integer_sqrt(1) == 1
assert integer_sqrt(8) == 2
assert integer_sqrt(16) == 4
assert integer_sqrt(99) == 9
assert integer_sqrt(10**12) == 10**6
print("ok")