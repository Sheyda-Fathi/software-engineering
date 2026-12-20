def second_largest(nums):
    """return the second largest distinct value in nums, or None"""
    largest = None
    second = None
    for n in nums:
        if largest is None or n > largest:
            second = largest
            largest = n
        elif n != largest and (second is None or n > second):
            second = n
    return second


assert second_largest([3, 1, 4, 1, 5]) == 4
assert second_largest([5, 5, 5]) is None
assert second_largest([2, 1]) == 1
assert second_largest([]) is None
assert second_largest([7, 7, 3]) == 3
print("ok")