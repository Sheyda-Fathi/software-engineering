def fib(n, memo=None):
    """return the n-th Fibonacci number using memoization"""
    if memo is None:
        memo = {}
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    memo[n] = fib(n - 1, memo) + fib(n - 2, memo)
    return memo[n]


assert fib(0) == 0
assert fib(1) == 1
assert fib(2) == 1
assert fib(5) == 5
assert fib(10) == 55
print("ok")
print('ok')