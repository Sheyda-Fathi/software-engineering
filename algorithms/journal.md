# Algorithm Journal

| # | Problem | Category | Idea | Time | Space | Notes |
|---|---------|----------|------|------|-------|-------|
| 1 | max_and_sum | array | one pass, track max and total | O(n) | O(1) | handle the empty list |
| 2 | reverse_string | string | slice with step -1 | O(n) | O(n) | strings are immutable, so a new one is built |
| 3 | is_palindrome | string | two pointers from both ends | O(n) | O(n) | lower() creates a new string |
| 4 | two_sum | hashmap | store seen values, look up the missing one | O(n) | O(n) | two loops would be O(n^2) |
| 5 | is_balanced | stack | push opening brackets, pop on closing | O(n) | O(n) | check the stack is empty at the end |
| 6 | binary_search | search | halve the range each step (sorted list) | O(log n) | O(1) | use low <= high, not < |
| 7 | remove_duplicates | array | set for seen values + list to keep order | O(n) | O(n) | a set alone loses order; x in set is O(1) vs x in list O(n) |
| 8 | merge_sorted | array | two pointers, take the smaller one each step | O(n+m) | O(n+m) | extend with the leftover of the finished list; <= keeps it stable |
| 9 | missing_number | math | expected sum (1 to n+1) minus actual sum | O(n) | O(1) | range is 1 to n+1; formula k*(k+1)//2 with k = n+1 |
| 10 | word_count | hashmap | split, lowercase, count in a dict | O(n) | O(k) | k = unique words; split() without args handles extra whitespace |
| 11 | anagram | hashmap | count chars in a dict, consume it on the second word | O(n) | O(k) | early exit on length; get(w, 0) avoids KeyError |
| 12 | first_unique_char | hashmap | count all chars, then scan the string again for count == 1 | O(n) | O(k) | do not sort the dict; two passes over the string is O(n) |
| 13 | has_duplicate | hashset | add to a set, return True on first repeat | O(n) | O(n) | early exit beats len(set) != len(nums) |
| 14 | intersection | hashset | set both lists and use & (set intersection) | O(n+m) | O(n+m) | x in list is O(m); set + & makes it linear in one line |
| 15 | group_anagrams | hashmap | key = sorted word, dict of lists | O(n*k log k) | O(n*k) | "".join(sorted(w)) makes a hashable key; dict maps each sorted form to its group |
| 16 | most_frequent | hashmap | count with dict, then max(counts, key=counts.get) | O(n) | O(k) | handle empty list first; max on empty dict raises ValueError |
| 17 | longest_unique_substring | sliding window | two pointers + set, shrink from left on repeat | O(n) | O(k) | use `while` (not `if`) to shrink; each char enters/exits once |
| 18 | isomorphic | hashmap | two dicts for a one-to-one mapping in both directions | O(n) | O(k) | one dict is not enough: "ab" vs "aa" passes it |
| 19 | stack | stack | list, append/pop from the end | O(1) per op | O(n) | pop() from the end is O(1); pop(0) is O(n) |
| 20 | queue | queue | collections.deque, append/popleft | O(1) per op | O(n) | deque.popleft() is O(1); list.pop(0) is O(n) |
| 21 | min_stack | stack | auxiliary stack tracking the running minimum | O(1) per op | O(n) | use `<=` (not `<`) so equal values both go in min_stack |
| 22 | factorial | recursion | n! = n × (n-1)!, base case 0! = 1 | O(n) | O(n) | base case must be n == 0 |
| 23 | fibonacci | recursion | recursion + memoization with a dict | O(n) | O(n) | memo=None (not memo={}) to avoid shared-default bug; without memo it's O(2^n) |
| 24 | power | recursion | fast exponentiation: halve exp each step | O(log exp) | O(log exp) | even exp → half*half; odd exp → base * power(base, exp-1) |
| 25 | palindrome_recursive | recursion | two ends: compare first/last, recurse on inner | O(n) | O(n) | base case len(s) <= 1; s[1:-1] drops both ends |
| 26 | subsets | backtracking | include-or-skip each element; copy current when recording | O(n · 2^n) | O(n · 2^n) | current.copy() on append; current.pop() after the recursive call |
| 27 | bubble_sort | sorting | compare adjacent pairs, swap if out of order | O(n^2) | O(1) | break early if a pass makes no swaps; inner loop to n-i-1 |
| 28 | merge_sort | sorting | split in half, sort recursively, merge with two pointers | O(n log n) | O(n) | base case len <= 1; merge is the same two-pointer algorithm as problem #5 |
| 29 | first_last_position | search | two binary searches: one goes left, one goes right | O(log n) | O(1) | don't break on arr[mid]==target; save result and keep going |
| 30 | tree_depth | tree | recursion: 1 + max(depth(left), depth(right)) | O(n) | O(h) | base case None → 0; use max, not min; +1 for the node itself |
| 31 | inorder_traversal | tree | recursion: left, node, right | O(n) | O(h) | in a BST, inorder gives sorted order |
| 32 | bfs | graph | deque queue + visited set, level by level | O(V + E) | O(V) | deque.popleft() is O(1); add to visited before enqueue |
| 33 | dfs | graph | recursion + visited set, go deep before backtracking | O(V + E) | O(V) | add to visited before recursing; same as BFS but with recursion instead of a queue |
| 34 | count_vowels | string | set of vowels + sum over lowercased chars | O(n) | O(1) | lower() handles case; set membership is O(1) |
| 35 | second_largest | array | one pass: track largest and second largest distinct | O(n) | O(1) | ignore duplicates; n != largest before updating second |
| 36 | remove_element | array | two pointers: read scans, write marks the kept prefix | O(n) | O(1) | in place, keep order; return the new length k |
| 37 | rotate_list | array | k %= len; slice last k + first n-k | O(n) | O(n) | handle empty list first (k % 0 raises); k=0 returns a copy |
| 38 | digit_sum | recursion | n % 10 + digit_sum(n // 10), base case 0 | O(log n) | O(log n) | no str(), no loop; depth = number of digits |
| 39 | selection_sort | sorting | find the min in the unsorted part, swap with its first slot | O(n^2) | O(1) | fewer swaps than bubble (O(n) vs O(n^2)); not stable |
| 40 | integer_sqrt | search | binary search on [0, n]: mid*mid <= n → go right | O(log n) | O(1) | no math.sqrt; save result=mid, not just move low |
| 41 | eval_postfix | stack | push numbers, pop two on operators (right first) | O(n) | O(n) | first pop is right operand; int(left/right) truncates toward zero, not // |
| 42 | simplify_path | stack | split on '/', pop on '..', push dirs, join with '/' | O(n) | O(n) | guard `if stack` before pop; empty part and '.' are ignored |
| 43 | queue_two_stacks | queue | in_stack for pushes, out_stack for pops; transfer when out is empty | O(1) amortized | O(n) | transfer reverses order so the oldest ends up on top; only transfer when out_stack is empty |
| 44 | min_remove_to_make_valid | stack | stack of '(' indices, set of indices to remove | O(n) | O(n) | unmatched ')' marked immediately; leftover '(' marked at the end; join unmarked chars |
| 45 | permutations | backtracking | try each unused element, recurse, undo | O(n · n!) | O(n · n!) | copy current on append; reset used[i] after the recursive call |
| 46 | hanoi | recursion | move n-1 to spare, move largest, move n-1 to target | O(2^n) | O(n) | base case n == 0; use extend (not append) for the sub-results |
| 47 | kth_largest | heap | min-heap of size k; pop smallest when size > k | O(n log k) | O(k) | root is the k-th largest; sorted version is O(n log n) |
| 48 | search_rotated | search | binary search: one half is always sorted, pick it | O(log n) | O(1) | use `<=` for the sorted-half check; check nums[mid] == target first |
| 49 | connected_components | graph | DFS from each unvisited node, count components | O(V + E) | O(V) | loop over all nodes, not just one; each DFS marks a whole component |
| 50 | shortest_path | graph | BFS level by level with (node, dist) in the queue | O(V + E) | O(V) | BFS gives shortest in unweighted graphs; check neighbor == goal before visited |