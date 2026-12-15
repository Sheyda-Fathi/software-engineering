def subsets(nums):
    """return all subsets (the power set) of a list of unique elements"""
    result = []

    def backtrack(index, current):
        if index == len(nums):
            result.append(current.copy())
            return
        
        backtrack(index + 1, current)
        current.append(nums[index])
        backtrack(index + 1, current)
        current.pop()

    backtrack(0, [])
    return result


def normalize(subs):
    return sorted([sorted(s) for s in subs])

assert normalize(subsets([1, 2, 3])) == normalize([[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]])
assert normalize(subsets([0])) == normalize([[], [0]])
assert normalize(subsets([])) == normalize([[]])
print("ok")