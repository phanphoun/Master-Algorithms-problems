# Python Algorithms Course: Beginner → Expert
This handout contains **100 exercises** with short guidance and starter code.
## Lessons (high-level)
### Course Roadmap (Beginner → Expert)
- Python basics for algorithms: I/O, loops, functions, data structures
- Core patterns: hashing, two pointers, sliding window, prefix sums
- Core DS: stack/queue/heap, tree, graph, union-find
- Algorithm families: sorting & searching, recursion/backtracking, greedy, DP
- Advanced: shortest paths, MST, SCC, segment trees, string algorithms, flows

### How to Read Problems (Competitive-Style)
- Identify: input constraints, output format, edge cases
- Choose: data structure + algorithm pattern
- Prove: correctness idea (invariants / greedy choice / DP state)
- Estimate: time & space complexity
- Implement: clean solve() and test small cases

### Complexity Crash Course
- Big-O: how runtime grows with n
- Common: O(1), O(log n), O(n), O(n log n), O(n^2)
- Hash tables average O(1) ops; heaps O(log n)
- DP often trades space for speed
- Know limits: n=1e5 → O(n log n) ok; n=2e3 → O(n^2) ok

### Patterns You’ll Reuse Everywhere
- Hash map (counting, lookup): Two Sum, frequencies
- Two pointers: sorted arrays, partitioning
- Sliding window: fixed / variable size windows
- Prefix sums: fast range queries
- Monotonic stack: next greater, histogram

### Graphs Essentials
- Representations: adjacency list vs matrix
- BFS for unweighted shortest paths
- DFS for components, cycles, topo
- Dijkstra for non-negative weights
- Union-Find for connectivity & MST

### Dynamic Programming Essentials
- DP state: what subproblem are you solving?
- Transition: how to combine smaller subproblems
- Base cases
- Order of computation (top-down memo vs bottom-up)
- Space optimization when state depends on previous row/col

## Exercises
### 01. (Beginner) Sum of Two Numbers
**Problem:** Read two integers a and b and print their sum.

**How to solve (idea):**
- Parse input into two integers.
- Compute a + b.
- Print the result as an integer.

**Starter code:**
```python
def solve(a: int, b: int) -> int:
    return a + b
```

### 02. (Beginner) Odd or Even
**Problem:** Given an integer n, return 'odd' if n is odd, else 'even'.

**How to solve (idea):**
- Use n % 2 to check parity.
- Branch with if/else.
- Return the correct string.

**Starter code:**
```python
def parity(n: int) -> str:
    # TODO
    pass
```

### 03. (Beginner) Maximum of Three
**Problem:** Given three integers a, b, c, return the largest.

**How to solve (idea):**
- Use Python's max(a, b, c) or compare manually.
- Avoid sorting (not needed).
- Return the maximum value.

**Starter code:**
```python
def max3(a: int, b: int, c: int) -> int:
    # TODO
    pass
```

### 04. (Beginner) Count Vowels
**Problem:** Given a string s, count how many characters are vowels (a,e,i,o,u). Case-insensitive.

**How to solve (idea):**
- Lowercase the string.
- Iterate through characters and count if in a vowel set.
- Return the count.

**Starter code:**
```python
def count_vowels(s: str) -> int:
    vowels = set('aeiou')
    # TODO
    pass
```

### 05. (Beginner) Reverse a List
**Problem:** Given a list of integers, return a new list in reverse order (do not mutate input).

**How to solve (idea):**
- Use slicing a[::-1] or reversed().
- Return a new list.
- Confirm original list unchanged.

**Starter code:**
```python
def reversed_copy(arr: list[int]) -> list[int]:
    # TODO
    pass
```

### 06. (Beginner) Second Largest
**Problem:** Return the second largest distinct value in a list. If it doesn't exist, return None.

**How to solve (idea):**
- Track the largest and second largest distinct values.
- Skip duplicates of the maximum.
- Edge cases: <2 distinct values.

**Starter code:**
```python
def second_largest(nums: list[int]) -> int | None:
    # TODO
    pass
```

### 07. (Beginner) Fibonacci (Iterative)
**Problem:** Return the n-th Fibonacci number with F0=0, F1=1.

**How to solve (idea):**
- Handle n=0 and n=1.
- Iteratively update (a,b) = (b, a+b) for n steps.
- Return a.

**Starter code:**
```python
def fib(n: int) -> int:
    # TODO
    pass
```

### 08. (Beginner) Factorial
**Problem:** Compute n! for n>=0.

**How to solve (idea):**
- Initialize result=1.
- Multiply result by each i in 2..n.
- Return result.

**Starter code:**
```python
def factorial(n: int) -> int:
    # TODO
    pass
```

### 09. (Beginner) Palindrome Check
**Problem:** Check if string s is a palindrome ignoring non-alphanumeric characters and case.

**How to solve (idea):**
- Filter to alphanumeric and lowercase.
- Compare cleaned string with its reverse.
- Return True/False.

**Starter code:**
```python
import re

def is_palindrome(s: str) -> bool:
    # TODO
    pass
```

### 10. (Beginner) Linear Search
**Problem:** Given list nums and target x, return index of first occurrence, else -1.

**How to solve (idea):**
- Scan from left to right.
- If nums[i]==x return i.
- If not found return -1.

**Starter code:**
```python
def linear_search(nums: list[int], x: int) -> int:
    # TODO
    pass
```

### 11. (Beginner) Binary Search (Sorted)
**Problem:** Given a sorted list nums and target x, return its index or -1.

**How to solve (idea):**
- Use left/right pointers.
- Compute mid and compare.
- Shrink the range until found or empty.

**Starter code:**
```python
def binary_search(nums: list[int], x: int) -> int:
    lo, hi = 0, len(nums) - 1
    # TODO
    pass
```

### 12. (Beginner) GCD (Euclid)
**Problem:** Compute gcd(a,b) using Euclid's algorithm.

**How to solve (idea):**
- While b != 0: set (a,b) = (b, a%b).
- Return abs(a) for sign safety.
- Works in O(log min(a,b)).

**Starter code:**
```python
def gcd(a: int, b: int) -> int:
    # TODO
    pass
```

### 13. (Beginner) Prime Check
**Problem:** Return True if n is prime (n>=2), else False.

**How to solve (idea):**
- Handle n<2 => False.
- Trial divide i from 2..floor(sqrt(n)).
- If any divides, not prime; otherwise prime.

**Starter code:**
```python
import math

def is_prime(n: int) -> bool:
    # TODO
    pass
```

### 14. (Beginner) Count Frequencies
**Problem:** Given a list nums, return a dictionary mapping value -> count.

**How to solve (idea):**
- Use a dict and increment counts.
- Alternative: collections.Counter.
- Return the mapping.

**Starter code:**
```python
from collections import defaultdict

def freq(nums: list[int]) -> dict[int, int]:
    d = defaultdict(int)
    # TODO
    pass
```

### 15. (Beginner) Two Sum
**Problem:** Given nums and target, return indices (i,j) such that nums[i]+nums[j]=target. Assume one solution.

**How to solve (idea):**
- Scan nums; store seen value -> index.
- For current v, need = target - v.
- If need in map, return (map[need], i).

**Starter code:**
```python
def two_sum(nums: list[int], target: int) -> tuple[int, int]:
    seen = {}
    # TODO
    pass
```

### 16. (Beginner) Prefix Sum Query
**Problem:** Build prefix sums for nums to answer sum of range [l,r] inclusive.

**How to solve (idea):**
- Create prefix array p where p[0]=0 and p[i+1]=p[i]+nums[i].
- Range sum = p[r+1]-p[l].
- Precompute once, answer in O(1).

**Starter code:**
```python
def build_prefix(nums: list[int]) -> list[int]:
    p = [0]
    # TODO
    return p

def range_sum(p: list[int], l: int, r: int) -> int:
    # TODO
    pass
```

### 17. (Beginner) Valid Parentheses
**Problem:** Given a string of brackets '()[]{}', return True if properly nested.

**How to solve (idea):**
- Use a stack for opening brackets.
- On closing bracket, check top matches.
- Valid if stack empty at end and never mismatched.

**Starter code:**
```python
def is_valid_brackets(s: str) -> bool:
    pairs = {')':'(', ']':'[', '}':'{'}
    st = []
    # TODO
    pass
```

### 18. (Beginner) Merge Two Sorted Lists
**Problem:** Given two sorted lists a and b, return a sorted merged list.

**How to solve (idea):**
- Use two pointers i and j.
- Append the smaller current element.
- Append remaining tail.

**Starter code:**
```python
def merge_sorted(a: list[int], b: list[int]) -> list[int]:
    i = j = 0
    out = []
    # TODO
    return out
```

### 19. (Beginner) Bubble Sort (for learning)
**Problem:** Implement bubble sort (educational). Return sorted copy.

**How to solve (idea):**
- Use nested loops; swap adjacent out-of-order.
- Stop early if no swaps in a pass.
- Time is O(n^2); use built-in sort in real code.

**Starter code:**
```python
def bubble_sort(nums: list[int]) -> list[int]:
    a = nums[:]
    # TODO
    return a
```

### 20. (Beginner) Rotate Array
**Problem:** Rotate list nums to the right by k steps. Return new list.

**How to solve (idea):**
- Reduce k with k %= n.
- Use slicing: nums[-k:]+nums[:-k].
- Handle empty list carefully.

**Starter code:**
```python
def rotate(nums: list[int], k: int) -> list[int]:
    # TODO
    pass
```

### 21. (Intermediate) Sliding Window: Max Sum Subarray (k)
**Problem:** Given nums and integer k, return the maximum sum of any contiguous subarray of length k.

**How to solve (idea):**
- Compute the sum of the first window.
- Slide: add new element, remove old element.
- Track maximum over all windows.

**Starter code:**
```python
def max_sum_k(nums: list[int], k: int) -> int:
    # TODO
    pass
```

### 22. (Intermediate) Two Pointers: Remove Duplicates (Sorted)
**Problem:** Given sorted nums, return a new list with duplicates removed (keep one of each).

**How to solve (idea):**
- Walk once, append when current differs from previous.
- Or use slow/fast pointer in-place.
- Time O(n), space O(n) for new list.

**Starter code:**
```python
def dedup_sorted(nums: list[int]) -> list[int]:
    # TODO
    pass
```

### 23. (Intermediate) Two Pointers: Pair with Sum in Sorted Array
**Problem:** Given sorted nums and target, return True if any pair sums to target.

**How to solve (idea):**
- Set i=0, j=n-1.
- If nums[i]+nums[j] < target, i++ else if > target, j--.
- Return True when equal; False if pointers cross.

**Starter code:**
```python
def has_pair_sum(nums: list[int], target: int) -> bool:
    # TODO
    pass
```

### 24. (Intermediate) Anagram Check
**Problem:** Return True if strings a and b are anagrams (same character multiset).

**How to solve (idea):**
- Early exit if lengths differ.
- Count characters with dict/Counter.
- Compare counts.

**Starter code:**
```python
from collections import Counter

def is_anagram(a: str, b: str) -> bool:
    # TODO
    pass
```

### 25. (Intermediate) Group Anagrams
**Problem:** Given list of strings, group anagrams together.

**How to solve (idea):**
- Key each word by sorted letters or 26-count signature.
- Use dict: key -> list of words.
- Return dict values as list of lists.

**Starter code:**
```python
from collections import defaultdict

def group_anagrams(words: list[str]) -> list[list[str]]:
    groups = defaultdict(list)
    # TODO
    return list(groups.values())
```

### 26. (Intermediate) First Non-Repeating Character
**Problem:** Return index of first character in s that appears exactly once, else -1.

**How to solve (idea):**
- Count frequencies in one pass.
- Scan again to find first count==1.
- Return its index.

**Starter code:**
```python
from collections import Counter

def first_unique(s: str) -> int:
    # TODO
    pass
```

### 27. (Intermediate) Min Stack
**Problem:** Design a stack supporting push, pop, top, and get_min in O(1).

**How to solve (idea):**
- Maintain a normal stack and a min-stack.
- On push, also push min(current, previous_min).
- On pop, pop both stacks.

**Starter code:**
```python
class MinStack:
    def __init__(self):
        self.st = []
        self.mins = []

    def push(self, x: int) -> None:
        # TODO
        pass

    def pop(self) -> int:
        # TODO
        pass

    def get_min(self) -> int:
        # TODO
        pass
```

### 28. (Intermediate) Monotonic Stack: Next Greater Element
**Problem:** For each element in nums, return the next element to its right that is greater; else -1.

**How to solve (idea):**
- Use stack of indices with decreasing values.
- When current value > value at stack top, resolve answers.
- Push current index.

**Starter code:**
```python
def next_greater(nums: list[int]) -> list[int]:
    n = len(nums)
    ans = [-1] * n
    st = []  # indices
    # TODO
    return ans
```

### 29. (Intermediate) Heap: K Largest Elements
**Problem:** Return the k largest numbers from nums (any order).

**How to solve (idea):**
- Maintain a min-heap of size k.
- Push each number; if heap grows > k, pop smallest.
- Heap ends with k largest.

**Starter code:**
```python
import heapq

def k_largest(nums: list[int], k: int) -> list[int]:
    h = []
    # TODO
    return h
```

### 30. (Intermediate) Merge Intervals
**Problem:** Given intervals [start,end], merge overlapping intervals.

**How to solve (idea):**
- Sort intervals by start.
- Maintain current merged interval.
- If next overlaps, extend end; else push current and start new.

**Starter code:**
```python
def merge_intervals(intervals: list[tuple[int,int]]) -> list[tuple[int,int]]:
    # TODO
    pass
```

### 31. (Intermediate) Binary Search: First True
**Problem:** Given monotonic predicate f(i) for i in [0,n), find smallest i where f(i) is True, else return n.

**How to solve (idea):**
- Use lo=0, hi=n (hi exclusive).
- Mid; if f(mid) True, hi=mid else lo=mid+1.
- Return lo.

**Starter code:**
```python
from typing import Callable

def first_true(n: int, f: Callable[[int], bool]) -> int:
    lo, hi = 0, n
    # TODO
    return lo
```

### 32. (Intermediate) Binary Search on Answer: Min Capacity
**Problem:** Given weights and days D, find minimal ship capacity to ship in D days (split sequentially).

**How to solve (idea):**
- Capacity is between max(weights) and sum(weights).
- Check(cap): simulate days needed.
- Binary search smallest cap with days<=D.

**Starter code:**
```python
def min_capacity(weights: list[int], D: int) -> int:
    # TODO
    pass
```

### 33. (Intermediate) Recursion: Generate Subsets
**Problem:** Return all subsets (power set) of nums.

**How to solve (idea):**
- Backtracking with index i: choose include/exclude.
- Append a copy of current path at each step.
- Total 2^n subsets.

**Starter code:**
```python
def subsets(nums: list[int]) -> list[list[int]]:
    res = []
    path = []
    # TODO
    return res
```

### 34. (Intermediate) Backtracking: Permutations
**Problem:** Return all permutations of nums (distinct nums).

**How to solve (idea):**
- Use a used[] boolean array.
- Build path until length n.
- Backtrack by unmarking.

**Starter code:**
```python
def permutations(nums: list[int]) -> list[list[int]]:
    res = []
    used = [False] * len(nums)
    # TODO
    return res
```

### 35. (Intermediate) BFS: Shortest Path in Grid
**Problem:** Given a grid with 0=free,1=blocked, find shortest path from (0,0) to (m-1,n-1) with 4-dir moves.

**How to solve (idea):**
- Use BFS since edges are unweighted.
- Maintain queue of (r,c,dist) and visited set.
- Return dist when reaching target.

**Starter code:**
```python
from collections import deque

def shortest_path_grid(grid: list[list[int]]) -> int:
    # TODO
    pass
```

### 36. (Intermediate) DFS: Number of Islands
**Problem:** Given grid of '1'/'0', count connected components of '1' (4-dir).

**How to solve (idea):**
- Scan all cells.
- When you find an unvisited '1', increment count and DFS/BFS to mark component.
- Return count.

**Starter code:**
```python
def num_islands(grid: list[list[str]]) -> int:
    # TODO
    pass
```

### 37. (Intermediate) Tree Traversals
**Problem:** Implement inorder, preorder, postorder traversals for a binary tree.

**How to solve (idea):**
- Use recursion (simplest) or iterative stacks.
- Return list of visited values.
- Test on small trees.

**Starter code:**
```python
class Node:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def inorder(root: Node | None) -> list[int]:
    # TODO
    pass
```

### 38. (Intermediate) Lowest Common Ancestor (BST)
**Problem:** Given a BST root and values p,q, return LCA node value.

**How to solve (idea):**
- If both p,q < root: go left. If both > root: go right.
- Otherwise root is LCA.
- Iterative loop works.

**Starter code:**
```python
def lca_bst(root, p: int, q: int) -> int:
    # TODO
    pass
```

### 39. (Intermediate) DP 1D: Climbing Stairs
**Problem:** You can climb 1 or 2 steps. How many ways to reach step n?

**How to solve (idea):**
- Recurrence: dp[i]=dp[i-1]+dp[i-2].
- Use O(1) space with two variables.
- Return dp[n].

**Starter code:**
```python
def climb(n: int) -> int:
    # TODO
    pass
```

### 40. (Intermediate) DP 1D: House Robber
**Problem:** Max sum of non-adjacent numbers.

**How to solve (idea):**
- dp[i]=max(dp[i-1], dp[i-2]+nums[i]).
- Track prev2, prev1.
- Return prev1.

**Starter code:**
```python
def rob(nums: list[int]) -> int:
    # TODO
    pass
```

### 41. (Intermediate) Greedy: Minimum Coins (Canonical)
**Problem:** Given coin denominations (assume canonical like US coins) and amount, return min coins using greedy.

**How to solve (idea):**
- Sort coins descending.
- Take as many as possible of the largest coin.
- Repeat for remainder.

**Starter code:**
```python
def greedy_coins(coins: list[int], amount: int) -> int:
    # TODO
    pass
```

### 42. (Intermediate) Greedy: Activity Selection
**Problem:** Given intervals (start,end), select max number of non-overlapping intervals.

**How to solve (idea):**
- Sort by end time.
- Take earliest finishing interval, then skip overlaps.
- Count chosen intervals.

**Starter code:**
```python
def max_activities(intervals: list[tuple[int,int]]) -> int:
    # TODO
    pass
```

### 43. (Intermediate) Top K Frequent
**Problem:** Return the k most frequent elements in nums.

**How to solve (idea):**
- Count frequencies with dict.
- Use heap (size k) or bucket sort by frequency.
- Return k elements.

**Starter code:**
```python
from collections import Counter
import heapq

def top_k_frequent(nums: list[int], k: int) -> list[int]:
    # TODO
    pass
```

### 44. (Intermediate) Matrix: Rotate 90°
**Problem:** Rotate an n x n matrix clockwise 90 degrees (return new matrix).

**How to solve (idea):**
- New[i][j] = old[n-1-j][i].
- Alternatively: transpose then reverse each row.
- Return rotated matrix.

**Starter code:**
```python
def rotate90(mat: list[list[int]]) -> list[list[int]]:
    # TODO
    pass
```

### 45. (Intermediate) String: Longest Common Prefix
**Problem:** Given list of strings, return longest common prefix.

**How to solve (idea):**
- Use the shortest string length as limit.
- Compare characters column-wise until mismatch.
- Return prefix built so far.

**Starter code:**
```python
def lcp(strs: list[str]) -> str:
    # TODO
    pass
```

### 46. (Intermediate) String: Valid IP Address
**Problem:** Given a string, determine if it's a valid IPv4 address.

**How to solve (idea):**
- Split by '.' into exactly 4 parts.
- Each part must be digits, 0..255, no leading zeros unless exactly '0'.
- Return True/False.

**Starter code:**
```python
def is_ipv4(s: str) -> bool:
    # TODO
    pass
```

### 47. (Intermediate) Linked List: Reverse
**Problem:** Reverse a singly linked list and return new head.

**How to solve (idea):**
- Iterate with prev and curr pointers.
- Store next before rewiring.
- Return prev as new head.

**Starter code:**
```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def reverse_list(head: ListNode | None) -> ListNode | None:
    # TODO
    pass
```

### 48. (Intermediate) Queue via Two Stacks
**Problem:** Implement a queue with amortized O(1) operations using two stacks.

**How to solve (idea):**
- Use in_stack for enqueue, out_stack for dequeue.
- When dequeuing and out_stack empty, pour from in_stack.
- Dequeue from out_stack.

**Starter code:**
```python
class Queue2Stacks:
    def __init__(self):
        self.ins = []
        self.outs = []

    def push(self, x: int) -> None:
        # TODO
        pass

    def pop(self) -> int:
        # TODO
        pass
```

### 49. (Intermediate) Graph: Detect Cycle in Undirected Graph
**Problem:** Given n and edges, return True if undirected graph has a cycle.

**How to solve (idea):**
- Build adjacency list.
- DFS with parent tracking.
- If visiting a visited node that isn't parent => cycle.

**Starter code:**
```python
def has_cycle_undirected(n: int, edges: list[tuple[int,int]]) -> bool:
    # TODO
    pass
```

### 50. (Intermediate) Topological Sort (DAG)
**Problem:** Given n and directed edges, return a topological ordering or [] if cycle.

**How to solve (idea):**
- Compute indegree for each node.
- Use queue of nodes with indegree 0.
- Pop, append, decrement neighbors; if output size<n => cycle.

**Starter code:**
```python
from collections import deque

def topo_sort(n: int, edges: list[tuple[int,int]]) -> list[int]:
    # TODO
    pass
```

### 51. (Advanced) DP 2D: Edit Distance
**Problem:** Given strings a,b, compute Levenshtein distance (insert/delete/replace cost 1).

**How to solve (idea):**
- dp[i][j]=distance between a[:i] and b[:j].
- Transitions from insert/delete/replace (or match).
- Initialize base cases dp[i][0]=i, dp[0][j]=j.

**Starter code:**
```python
def edit_distance(a: str, b: str) -> int:
    # TODO
    pass
```

### 52. (Advanced) DP 2D: Longest Common Subsequence
**Problem:** Return length of LCS of strings a and b.

**How to solve (idea):**
- dp[i][j]=LCS length for prefixes.
- If chars equal: dp[i][j]=dp[i-1][j-1]+1 else max(dp[i-1][j],dp[i][j-1]).
- Use (m+1)x(n+1) table.

**Starter code:**
```python
def lcs_len(a: str, b: str) -> int:
    # TODO
    pass
```

### 53. (Advanced) DP: Longest Increasing Subsequence (n log n)
**Problem:** Return length of LIS in nums.

**How to solve (idea):**
- Maintain tails array where tails[k]=min tail of increasing subseq length k+1.
- Binary search position for each x.
- Answer is len(tails).

**Starter code:**
```python
import bisect

def lis_len(nums: list[int]) -> int:
    tails = []
    # TODO
    return len(tails)
```

### 54. (Advanced) 0/1 Knapsack
**Problem:** Given weights w, values v, and capacity C, compute maximum value.

**How to solve (idea):**
- dp[c]=max value for capacity c.
- Iterate items; update dp backwards from C..w[i].
- Return dp[C].

**Starter code:**
```python
def knapsack01(w: list[int], v: list[int], C: int) -> int:
    # TODO
    pass
```

### 55. (Advanced) Coin Change (Min Coins)
**Problem:** Given coins and amount, return min number of coins to make amount, or -1.

**How to solve (idea):**
- dp[x]=min coins to make x.
- Initialize dp[0]=0, others=inf.
- For each x, try dp[x-coin]+1.

**Starter code:**
```python
def coin_change(coins: list[int], amount: int) -> int:
    # TODO
    pass
```

### 56. (Advanced) Interval DP: Minimum Cost to Cut a Stick
**Problem:** Given stick length n and cut positions, compute minimum total cut cost.

**How to solve (idea):**
- Add endpoints 0 and n; sort cuts.
- dp[i][j]=min cost to cut interval (i,j) between cuts indices.
- Transition: dp[i][j]=min_k dp[i][k]+dp[k][j]+(cuts[j]-cuts[i]).

**Starter code:**
```python
def min_cut_cost(n: int, cuts: list[int]) -> int:
    # TODO
    pass
```

### 57. (Advanced) Graph: Dijkstra Shortest Path
**Problem:** Given weighted directed graph (non-negative weights), find shortest distances from source.

**How to solve (idea):**
- Use adjacency list (u -> (v,w)).
- Use min-heap of (dist,node).
- Relax edges; skip stale heap entries.

**Starter code:**
```python
import heapq

def dijkstra(n: int, adj: list[list[tuple[int,int]]], src: int) -> list[int]:
    INF = 10**18
    dist = [INF] * n
    # TODO
    return dist
```

### 58. (Advanced) Graph: Bellman-Ford
**Problem:** Given edges (u,v,w), compute shortest paths from src, detect negative cycles.

**How to solve (idea):**
- Initialize dist[src]=0.
- Relax all edges n-1 times.
- One more pass: if any edge relaxes, negative cycle exists.

**Starter code:**
```python
def bellman_ford(n: int, edges: list[tuple[int,int,int]], src: int):
    # TODO
    # return (dist, has_negative_cycle)
    pass
```

### 59. (Advanced) Graph: Floyd-Warshall
**Problem:** All-pairs shortest paths for n<=400-ish. Return dist matrix.

**How to solve (idea):**
- Initialize dist with INF, dist[i][i]=0, dist[u][v]=min(dist[u][v],w).
- Triple loop for k,i,j.
- Update dist[i][j]=min(dist[i][j], dist[i][k]+dist[k][j]).

**Starter code:**
```python
def floyd_warshall(dist: list[list[int]]) -> list[list[int]]:
    # TODO
    pass
```

### 60. (Advanced) Graph: Minimum Spanning Tree (Kruskal)
**Problem:** Given weighted undirected edges, compute MST total weight.

**How to solve (idea):**
- Sort edges by weight.
- Use DSU (union-find) to add edges that connect different components.
- Stop after n-1 edges added.

**Starter code:**
```python
def mst_kruskal(n: int, edges: list[tuple[int,int,int]]) -> int:
    # TODO
    pass
```

### 61. (Advanced) Union-Find with Path Compression
**Problem:** Implement DSU supporting find and union.

**How to solve (idea):**
- Store parent and size/rank arrays.
- find(x) compresses path.
- union(a,b) attaches smaller tree under larger.

**Starter code:**
```python
class DSU:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.size = [1] * n

    def find(self, x: int) -> int:
        # TODO
        pass

    def union(self, a: int, b: int) -> bool:
        # TODO
        # return True if merged
        pass
```

### 62. (Advanced) Fenwick Tree (BIT)
**Problem:** Support point updates and prefix sum queries in O(log n).

**How to solve (idea):**
- BIT uses 1-indexed array.
- Update: while i<=n: bit[i]+=delta; i+=i&-i.
- Query: while i>0: res+=bit[i]; i-=i&-i.

**Starter code:**
```python
class Fenwick:
    def __init__(self, n: int):
        self.n = n
        self.bit = [0]*(n+1)

    def add(self, i: int, delta: int) -> None:
        # TODO
        pass

    def sum(self, i: int) -> int:
        # TODO
        pass
```

### 63. (Advanced) Segment Tree: Range Sum
**Problem:** Build a segment tree for range sum and point update.

**How to solve (idea):**
- Tree node stores sum of segment.
- Build recursively or iteratively.
- Query splits into covered segments; update updates leaf then parents.

**Starter code:**
```python
class SegTree:
    def __init__(self, arr: list[int]):
        self.n = len(arr)
        self.t = [0] * (4 * max(1, self.n))
        # TODO build

    def update(self, idx: int, val: int) -> None:
        # TODO
        pass

    def query(self, l: int, r: int) -> int:
        # TODO
        pass
```

### 64. (Advanced) Trie: Insert/Search
**Problem:** Implement a trie with insert(word) and search(word).

**How to solve (idea):**
- Each node stores children dict and terminal flag.
- Insert by walking/creating nodes.
- Search walks nodes and checks terminal.

**Starter code:**
```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.end = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        # TODO
        pass

    def search(self, word: str) -> bool:
        # TODO
        pass
```

### 65. (Advanced) String: KMP Prefix Function
**Problem:** Compute prefix-function (pi array) for pattern p.

**How to solve (idea):**
- pi[i]=length of longest proper prefix that's also suffix for p[:i+1].
- Use j=pi[i-1] to extend matches.
- Fallback with j=pi[j-1] on mismatch.

**Starter code:**
```python
def prefix_function(p: str) -> list[int]:
    pi = [0] * len(p)
    # TODO
    return pi
```

### 66. (Advanced) String: KMP Search
**Problem:** Find all occurrences of pattern p in text t using KMP.

**How to solve (idea):**
- Precompute pi for p.
- Scan t with pointer j in p.
- On full match (j==len(p)), record start and set j=pi[j-1].

**Starter code:**
```python
def kmp_search(t: str, p: str) -> list[int]:
    # TODO
    pass
```

### 67. (Advanced) String: Rabin-Karp (Rolling Hash)
**Problem:** Find all occurrences of p in t using rolling hash (with verification).

**How to solve (idea):**
- Compute hash of p and first window of t.
- Slide: remove left char contribution, add right char.
- When hashes match, verify by substring comparison.

**Starter code:**
```python
def rabin_karp(t: str, p: str) -> list[int]:
    # TODO
    pass
```

### 68. (Advanced) Backtracking: N-Queens
**Problem:** Return number of solutions to place n queens on n x n board.

**How to solve (idea):**
- Row-by-row placement.
- Track used columns, diag1 (r-c), diag2 (r+c).
- Backtrack and count solutions.

**Starter code:**
```python
def n_queens_count(n: int) -> int:
    # TODO
    pass
```

### 69. (Advanced) Greedy: Jump Game
**Problem:** Given nums where nums[i] is max jump length, return True if can reach last index.

**How to solve (idea):**
- Maintain farthest reachable index.
- For i within reachable, update farthest=max(farthest,i+nums[i]).
- If farthest reaches end, return True.

**Starter code:**
```python
def can_jump(nums: list[int]) -> bool:
    # TODO
    pass
```

### 70. (Advanced) Greedy: Minimum Platforms / Meeting Rooms
**Problem:** Given meeting intervals, return minimum number of rooms required.

**How to solve (idea):**
- Sort start times and end times separately.
- Two pointers: if next start < earliest end, need room else free a room.
- Track maximum rooms used.

**Starter code:**
```python
def min_rooms(intervals: list[tuple[int,int]]) -> int:
    # TODO
    pass
```

### 71. (Advanced) DP: Partition Equal Subset Sum
**Problem:** Return True if nums can be partitioned into two subsets with equal sum.

**How to solve (idea):**
- Total sum must be even; target=sum/2.
- Subset-sum DP with boolean dp[t].
- Update dp backwards for each number.

**Starter code:**
```python
def can_partition(nums: list[int]) -> bool:
    # TODO
    pass
```

### 72. (Advanced) DP: Minimum Path Sum (Grid)
**Problem:** Given grid of non-negative numbers, move right/down from (0,0) to (m-1,n-1) with min sum.

**How to solve (idea):**
- dp[r][c]=grid[r][c]+min(dp[r-1][c],dp[r][c-1]).
- Initialize first row/col.
- Return dp[m-1][n-1].

**Starter code:**
```python
def min_path_sum(grid: list[list[int]]) -> int:
    # TODO
    pass
```

### 73. (Advanced) DP: Unique Paths with Obstacles
**Problem:** Count unique paths in grid with blocked cells (1=blocked).

**How to solve (idea):**
- dp[r][c]=0 if blocked else dp[r-1][c]+dp[r][c-1].
- Initialize start cell carefully (blocked => 0).
- Return dp[m-1][n-1].

**Starter code:**
```python
def unique_paths_obstacles(grid: list[list[int]]) -> int:
    # TODO
    pass
```

### 74. (Advanced) Bitmasking: Subsets via Bits
**Problem:** Generate all subsets of nums using bitmasks (no recursion).

**How to solve (idea):**
- For mask in 0..(1<<n)-1, build subset.
- Check bit i with (mask>>i)&1.
- Append subset.

**Starter code:**
```python
def subsets_bitmask(nums: list[int]) -> list[list[int]]:
    # TODO
    pass
```

### 75. (Advanced) Graph: Shortest Path in DAG
**Problem:** Given a DAG with weights, compute shortest distances from src.

**How to solve (idea):**
- Topologically sort nodes.
- Initialize dist[src]=0, others=INF.
- Relax edges in topo order.

**Starter code:**
```python
def shortest_path_dag(n: int, edges: list[tuple[int,int,int]], src: int) -> list[int]:
    # TODO
    pass
```

### 76. (Advanced) SCC: Kosaraju
**Problem:** Compute strongly connected components of directed graph.

**How to solve (idea):**
- DFS1 to compute finishing order.
- Reverse graph.
- DFS2 in reverse finishing order to extract SCCs.

**Starter code:**
```python
def kosaraju_scc(n: int, edges: list[tuple[int,int]]) -> list[list[int]]:
    # TODO
    pass
```

### 77. (Advanced) Graph: Bridges (Tarjan)
**Problem:** Find all bridges in an undirected graph.

**How to solve (idea):**
- Use DFS timestamps tin and low-link values.
- Edge (u,v) is a bridge if low[v] > tin[u].
- Store bridges during DFS.

**Starter code:**
```python
def bridges(n: int, edges: list[tuple[int,int]]) -> list[tuple[int,int]]:
    # TODO
    pass
```

### 78. (Advanced) Graph: Articulation Points (Tarjan)
**Problem:** Find all articulation points in an undirected graph.

**How to solve (idea):**
- Track tin/low.
- For root: articulation if it has >1 DFS child.
- For non-root u: articulation if exists child v with low[v] >= tin[u].

**Starter code:**
```python
def articulation_points(n: int, edges: list[tuple[int,int]]) -> set[int]:
    # TODO
    pass
```

### 79. (Advanced) Geometry: Orientation of Three Points
**Problem:** Given points a,b,c, return orientation (counterclockwise/clockwise/collinear).

**How to solve (idea):**
- Compute cross product (b-a) x (c-a).
- Sign determines orientation.
- Handle zero as collinear.

**Starter code:**
```python
def orientation(a: tuple[int,int], b: tuple[int,int], c: tuple[int,int]) -> int:
    # TODO
    # return +1 ccw, -1 cw, 0 collinear
    pass
```

### 80. (Advanced) Geometry: Segment Intersection
**Problem:** Return True if two line segments intersect (including endpoints).

**How to solve (idea):**
- Use orientation tests.
- General case: orientations differ.
- Special cases: collinear + on-segment.

**Starter code:**
```python
def segments_intersect(p1, p2, q1, q2) -> bool:
    # TODO
    pass
```

### 81. (Expert) Max Flow: Edmonds–Karp
**Problem:** Compute max flow in directed graph with capacities.

**How to solve (idea):**
- Build residual graph.
- Repeatedly BFS to find augmenting path (shortest in edges).
- Augment by bottleneck capacity; update residuals.

**Starter code:**
```python
from collections import deque

def max_flow_ek(n: int, edges: list[tuple[int,int,int]], s: int, t: int) -> int:
    # TODO
    pass
```

### 82. (Expert) Min-Cost Max-Flow (Successive SPFA/Dijkstra)
**Problem:** Compute min cost to send maximum flow (or k units) in a capacitated network.

**How to solve (idea):**
- Maintain residual edges with cost.
- Repeatedly find shortest path by cost in residual graph.
- Augment and accumulate cost.

**Starter code:**
```python
def min_cost_max_flow(n: int, s: int, t: int, edges):
    # TODO
    pass
```

### 83. (Expert) Suffix Array (O(n log n))
**Problem:** Build suffix array for string s.

**How to solve (idea):**
- Use doubling algorithm: sort by (rank[i], rank[i+k]).
- Update ranks each iteration.
- Stop when ranks are unique.

**Starter code:**
```python
def suffix_array(s: str) -> list[int]:
    # TODO
    pass
```

### 84. (Expert) LCP Array (Kasai)
**Problem:** Given string s and suffix array sa, compute LCP array in O(n).

**How to solve (idea):**
- Compute rank[pos]=index in sa.
- For each i, compare suffix i with previous suffix in sa order.
- Reuse match length k (decrement by 1 each step).

**Starter code:**
```python
def lcp_kasai(s: str, sa: list[int]) -> list[int]:
    # TODO
    pass
```

### 85. (Expert) Aho–Corasick Automaton
**Problem:** Given patterns and a text, find all matches of any pattern in O(n + matches).

**How to solve (idea):**
- Build trie of patterns.
- Build failure links via BFS.
- Scan text and follow transitions/failures to report matches.

**Starter code:**
```python
def aho_corasick(patterns: list[str], text: str):
    # TODO
    pass
```

### 86. (Expert) Suffix Automaton
**Problem:** Build a suffix automaton for s and compute number of distinct substrings.

**How to solve (idea):**
- Extend automaton character by character.
- Each state has link and transitions.
- Distinct substrings = sum(len[state]-len[link[state]]).

**Starter code:**
```python
def distinct_substrings_sam(s: str) -> int:
    # TODO
    pass
```

### 87. (Expert) Heavy-Light Decomposition
**Problem:** Support path queries on a tree by decomposing into heavy paths.

**How to solve (idea):**
- DFS to compute parent, depth, subtree size, heavy child.
- Decompose into chains and assign positions.
- Use segment tree / BIT over positions for queries.

**Starter code:**
```python
def hld_build(n: int, edges: list[tuple[int,int]], root: int = 0):
    # TODO
    pass
```

### 88. (Expert) Lowest Common Ancestor (Binary Lifting)
**Problem:** Preprocess a tree to answer LCA queries in O(log n).

**How to solve (idea):**
- Compute up[k][v] = 2^k-th ancestor via DFS/BFS.
- Lift deeper node up to same depth.
- Lift both nodes down from highest power to find LCA.

**Starter code:**
```python
def lca_preprocess(n: int, edges: list[tuple[int,int]], root: int = 0):
    # TODO
    pass
```

### 89. (Expert) Treap (Randomized BST)
**Problem:** Implement insert, erase, and find in a treap.

**How to solve (idea):**
- Each node has key and random priority.
- BST property by key; heap property by priority.
- Use split/merge operations.

**Starter code:**
```python
import random

class TreapNode:
    def __init__(self, key):
        self.key = key
        self.pr = random.random()
        self.l = None
        self.r = None

# TODO: split, merge, insert, erase
```

### 90. (Expert) Lazy Segment Tree (Range Add, Range Min)
**Problem:** Support adding value to a range and querying range minimum.

**How to solve (idea):**
- Store node min and lazy add tag.
- Push lazy to children when descending.
- Update/query in O(log n).

**Starter code:**
```python
class LazySegTree:
    def __init__(self, arr: list[int]):
        # TODO
        pass

    def range_add(self, l: int, r: int, delta: int) -> None:
        # TODO
        pass

    def range_min(self, l: int, r: int) -> int:
        # TODO
        pass
```

### 91. (Expert) Persistent Segment Tree (K-th Order Statistic)
**Problem:** Build persistent segment tree for prefix versions to answer k-th smallest in subarray.

**How to solve (idea):**
- Coordinate compress values.
- Each prefix i has a root; update creates new path (persistent).
- Query uses difference of two roots to find k-th.

**Starter code:**
```python
def persistent_kth(nums: list[int]):
    # TODO
    pass
```

### 92. (Expert) FFT: Polynomial Multiplication
**Problem:** Multiply two polynomials with FFT (convolution).

**How to solve (idea):**
- Pad size to power of two.
- Use iterative FFT (complex numbers).
- Pointwise multiply then inverse FFT.

**Starter code:**
```python
def convolution(a: list[float], b: list[float]) -> list[int]:
    # TODO
    pass
```

### 93. (Expert) Number Theory: Modular Exponentiation
**Problem:** Compute pow(a,b,mod) via fast exponentiation.

**How to solve (idea):**
- Binary exponentiation: multiply result when bit set.
- Square base each step, shift exponent.
- All operations mod M.

**Starter code:**
```python
def mod_pow(a: int, b: int, mod: int) -> int:
    # TODO
    pass
```

### 94. (Expert) Number Theory: Extended GCD
**Problem:** Return (g,x,y) such that ax + by = g = gcd(a,b).

**How to solve (idea):**
- Use recursion: egcd(b, a%b).
- Back-substitute to compute x,y.
- Use for modular inverse when gcd(a,mod)=1.

**Starter code:**
```python
def egcd(a: int, b: int) -> tuple[int,int,int]:
    # TODO
    pass
```

### 95. (Expert) Chinese Remainder Theorem (Pairwise Coprime)
**Problem:** Solve x ≡ r_i (mod m_i) for pairwise coprime moduli.

**How to solve (idea):**
- Compute M = product(m_i).
- For each i: Mi = M/m_i; inv = Mi^{-1} mod m_i; add r_i*Mi*inv.
- Return x % M.

**Starter code:**
```python
def crt(rems: list[int], mods: list[int]) -> int:
    # TODO
    pass
```

### 96. (Expert) Randomized: Quickselect
**Problem:** Find k-th smallest element in average O(n).

**How to solve (idea):**
- Pick random pivot, partition array.
- Recurse/iterate into the side containing k.
- Careful with indices and duplicates.

**Starter code:**
```python
import random

def quickselect(nums: list[int], k: int) -> int:
    # TODO
    # k is 0-indexed
    pass
```

### 97. (Expert) DP on Trees: Maximum Independent Set
**Problem:** Given a tree with node weights, find maximum weight independent set.

**How to solve (idea):**
- Tree DP: for each node u compute dp0 (u excluded), dp1 (u included).
- dp1 = w[u] + sum(dp0[child]); dp0 = sum(max(dp0,dp1) of child).
- Root answer = max(dp0[root], dp1[root]).

**Starter code:**
```python
def tree_mis(n: int, edges: list[tuple[int,int]], w: list[int]) -> int:
    # TODO
    pass
```

### 98. (Expert) Bitmask DP: Traveling Salesman (n<=20)
**Problem:** Given complete graph distances, compute min tour cost starting at 0 and returning to 0.

**How to solve (idea):**
- dp[mask][i]=min cost to reach i having visited mask.
- Transition by adding a new node j.
- Answer min_i dp[all][i]+dist[i][0].

**Starter code:**
```python
def tsp(dist: list[list[int]]) -> int:
    # TODO
    pass
```

### 99. (Expert) Computational Geometry: Convex Hull (Monotonic Chain)
**Problem:** Given points, return convex hull in counterclockwise order.

**How to solve (idea):**
- Sort points by (x,y).
- Build lower and upper hulls with cross product; pop while not making a left turn.
- Concatenate hulls (avoid duplicate endpoints).

**Starter code:**
```python
def convex_hull(points: list[tuple[int,int]]) -> list[tuple[int,int]]:
    # TODO
    pass
```

### 100. (Expert) Graph: Dinic Max Flow
**Problem:** Compute max flow using Dinic (BFS level graph + DFS blocking flow).

**How to solve (idea):**
- Build residual edges.
- BFS from source to compute levels.
- DFS sends flow along level edges using iter pointers.

**Starter code:**
```python
def max_flow_dinic(n: int, edges: list[tuple[int,int,int]], s: int, t: int) -> int:
    # TODO
    pass
```

