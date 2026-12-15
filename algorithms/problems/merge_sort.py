def merge(a, b):
    """merge two already-sorted lists into one sorted list (two pointers)"""
    i = j = 0
    result = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
    result.extend(a[i:])
    result.extend(b[j:])
    return result


def merge_sort(arr):
    """sort a list in ascending order using merge sort"""
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)


assert merge_sort([5, 3, 8, 1, 2]) == [1, 2, 3, 5, 8]
assert merge_sort([]) == []
assert merge_sort([1]) == [1]
assert merge_sort([3, 1, 2]) == [1, 2, 3]
assert merge_sort([2, 2, 1]) == [1, 2, 2]
print("ok")