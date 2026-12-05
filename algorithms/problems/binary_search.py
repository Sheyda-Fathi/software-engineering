def binary_search(a,target):
    '''returns the index of target in a sorted list (if not exists return -1)'''
    low,high = 0, len(a)-1
    while low<= high : 
        mid = (low+high)//2
        if a[mid]==target:
            return mid
        elif a[mid] < target :
            low = a[mid]+1
        else:
            high = mid -1
    return -1


assert binary_search([1, 3, 5, 7, 9], 7) == 3
assert binary_search([1, 3, 5, 7, 9], 4) == -1
assert binary_search([], 1) == -1
print("ok")