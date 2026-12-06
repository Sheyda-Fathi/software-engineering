def merge_sorted(arr1,arr2):
    """merge two already-sorted lists into one sorted list"""
    i=j=0
    result = []
    while i < len(arr1) and j < len(arr2):
            if arr1[i] <= arr2[j]:
                result.append(arr1[i])
                i+=1
            else:
                result.append(arr2[j])
                j+=1
    result.extend(arr1[i:])
    result.extend(arr2[j:])
    return result


assert merge_sorted([1, 3, 5], [2, 4, 6]) == [1, 2, 3, 4, 5, 6]
assert merge_sorted([1, 2, 3], []) == [1, 2, 3]
assert merge_sorted([], []) == []
assert merge_sorted([1, 1, 2], [1, 3]) == [1, 1, 1, 2, 3]
print('ok')