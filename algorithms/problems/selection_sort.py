def selection_sort(nums):
    """sort nums in ascending order in place and return it"""
    n = len(nums)
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if nums[j] < nums[min_index]:
                min_index = j
        if min_index != i:
            nums[i], nums[min_index] = nums[min_index], nums[i]
    return nums


assert selection_sort([64, 25, 12, 22, 11]) == [11, 12, 22, 25, 64]
assert selection_sort([]) == []
assert selection_sort([1]) == [1]
assert selection_sort([3, 3, 1]) == [1, 3, 3]
assert selection_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
print("ok")