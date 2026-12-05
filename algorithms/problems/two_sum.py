def two_sum(nums,target):
    ''' return (i,j) with nums[i] + nums[j] == target (if not , returns None) '''
    seen = {}
    for i,n in enumerate(nums):
        need = target - n
        if need in seen:
            return seen[need],i
        seen[n]=i
    return None


assert two_sum([2, 7, 11, 15], 9) == (0, 1)
assert two_sum([3, 2, 4], 6) == (1, 2)
assert two_sum([1, 2], 10) is None
print("ok")