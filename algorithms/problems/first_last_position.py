def first_position(arr, target):
    """return the index of the first occurrence of target in a sorted list, or -1"""
    low, high = 0, len(arr) - 1
    result = -1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            result = mid
            high = mid - 1
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return result


def last_position(arr, target):
    """return the index of the last occurrence of target in a sorted list, or -1"""
    low, high = 0, len(arr) - 1
    result = -1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            result = mid
            low = mid + 1
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return result


def first_last_position(arr, target):
    """return (first_index, last_index) of target in a sorted list"""
    return first_position(arr, target), last_position(arr, target)


assert first_last_position([1, 2, 2, 2, 3], 2) == (1, 3)
assert first_last_position([1, 2, 3], 2) == (1, 1)
assert first_last_position([1, 2, 3], 4) == (-1, -1)
assert first_last_position([], 1) == (-1, -1)
assert first_last_position([5, 5, 5], 5) == (0, 2)
print("ok")