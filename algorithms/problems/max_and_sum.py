def max_and_sum(nums):
    '''
    return (biggest number,sum of all elements)
    this function returns (None,0) for empty list input
    '''
    if not nums : return None,0
    largest = nums[0]
    total = 0
    for n in nums:
        if n > largest :
            largest = n
        total += n
    return largest,total

assert max_and_sum([10,20,30]) == (30,60)
assert max_and_sum([]) == (None,0)
assert max_and_sum([-1,-5]) == (-1,-6)
print("ok")