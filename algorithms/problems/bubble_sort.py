def bubble_sort(arr):
    """sort a list in ascending order using bubble sort"""
    arr = arr.copy()
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


assert bubble_sort([5, 3, 8, 1]) == [1, 3, 5, 8]
assert bubble_sort([]) == []
assert bubble_sort([1]) == [1]
assert bubble_sort([3, 1, 2]) == [1, 2, 3]
assert bubble_sort([2, 2, 1]) == [1, 2, 2]
print("ok")