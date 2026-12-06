def remove_duplicates(nums:list):
    """remove duplicates from a list while keeping the original order"""
    seen=set()
    result=[]
    for n in nums:
        if not n in seen:
            seen.add(n)
            result.append(n)
    return result


assert remove_duplicates([1, 2, 2, 3, 1, 4]) == [1, 2, 3, 4]
assert remove_duplicates([5, 5, 5]) == [5]
assert remove_duplicates([]) == []
print('ok')