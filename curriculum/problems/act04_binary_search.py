from __future__ import annotations

from typing import Any

PROBLEMS: list[dict[str, Any]] = [
    # ------------------------------------------------------------------
    # #22 Binary Search
    # ------------------------------------------------------------------
    {
        "id": 22,
        "slug": "binary-search",
        "title": "Binary Search",
        "act_slug": "binary-search",
        "order": 1,
        "difficulty": "Easy",
        "pattern_tags": ["Binary Search", "Sorted Array"],
        "statement": (
            "Given an array of integers `nums` which is sorted in strictly ascending order, and an "
            "integer `target`, write a function to search `target` in `nums`.\n\n"
            "If `target` exists, return its index. Otherwise, return `-1`. You must write an algorithm "
            "with **O(log n)** runtime complexity."
        ),
        "examples": [
            {
                "input": "nums = [-1, 0, 3, 5, 9, 12], target = 9",
                "output": "4",
                "explanation": "9 exists in nums at index 4.",
            },
            {
                "input": "nums = [-1, 0, 3, 5, 9, 12], target = 2",
                "output": "-1",
                "explanation": "2 does not exist in nums, so return -1.",
            },
        ],
        "constraints": [
            "1 <= len(nums) <= 10^4",
            "-10^4 < nums[i], target < 10^4",
            "All integers in `nums` are unique and sorted in ascending order.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def search(self, nums: list[int], target: int) -> int:\n"
            "        pass\n"
        ),
        "method_name": "search",
        "runner_type": "function",
        "comparison_mode": "exact",
        "stress_test_code": (
            "def generate_stress_tests():\n"
            "    n = 50000\n"
            "    nums = list(range(0, n * 2, 2))\n"
            "    return [\n"
            "        {\n"
            "            'name': 'Stress O(log n) target near tail (n=50000)',\n"
            "            'input': [nums, (n - 2) * 2],\n"
            "            'expected': n - 2,\n"
            "        },\n"
            "        {\n"
            "            'name': 'Stress O(log n) absent odd target (n=50000)',\n"
            "            'input': [nums, n * 2 - 1],\n"
            "            'expected': -1,\n"
            "        },\n"
            "    ]\n"
        ),
        "visible_tests": [
            {"name": "Target present", "input": [[-1, 0, 3, 5, 9, 12], 9], "expected": 4},
            {"name": "Target absent", "input": [[-1, 0, 3, 5, 9, 12], 2], "expected": -1},
        ],
        "hidden_tests": [
            {"name": "Single element found", "input": [[5], 5], "expected": 0},
            {"name": "Single element missing", "input": [[5], -5], "expected": -1},
            {"name": "Target at index 0", "input": [[-10, -3, 0, 4, 8], -10], "expected": 0},
            {"name": "Target at last index", "input": [[-10, -3, 0, 4, 8], 8], "expected": 4},
            {"name": "Target smaller than minimum", "input": [[1, 3, 5, 7], 0], "expected": -1},
            {"name": "Target larger than maximum", "input": [[1, 3, 5, 7], 10], "expected": -1},
            {"name": "Two elements second match", "input": [[2, 5], 5], "expected": 1},
        ],
        "hints": [
            "Maintain a closed search interval `[l, r]` guaranteed to contain `target` if it exists.",
            "Compare `nums[mid]` with `target` where `mid = (l + r) // 2` to discard half of the remaining indices in O(1).",
            "Loop `while l <= r`: return `mid` on equality, set `l = mid + 1` if `nums[mid] < target`, or `r = mid - 1` if `nums[mid] > target`. Return `-1` after the loop.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def search(self, nums: list[int], target: int) -> int:\n"
                "        l, r = 0, len(nums) - 1\n"
                "        while l <= r:\n"
                "            mid = (l + r) // 2\n"
                "            if nums[mid] == target:\n"
                "                return mid\n"
                "            if nums[mid] < target:\n"
                "                l = mid + 1\n"
                "            else:\n"
                "                r = mid - 1\n"
                "        return -1\n"
            ),
            "time_complexity": "O(log n)",
            "space_complexity": "O(1)",
            "explanation": (
                "Closed-interval binary search halves `[l, r]` on each probe until `nums[mid] == target` "
                "or the interval becomes empty."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #23 Search a 2D Matrix
    # ------------------------------------------------------------------
    {
        "id": 23,
        "slug": "search-a-2d-matrix",
        "title": "Search a 2D Matrix",
        "act_slug": "binary-search",
        "order": 2,
        "difficulty": "Medium",
        "pattern_tags": ["Binary Search", "Matrix"],
        "statement": (
            "You are given an `m x n` integer `matrix` with the following two properties:\n\n"
            "1. Each row is sorted in non-decreasing order.\n"
            "2. The first integer of each row is strictly greater than the last integer of the previous row.\n\n"
            "Given an integer `target`, return `True` if `target` is in `matrix` or `False` otherwise.\n\n"
            "You must write a solution in **O(log(m * n))** time complexity."
        ),
        "examples": [
            {
                "input": "matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 3",
                "output": "True",
                "explanation": "3 is located at row 0, column 1.",
            },
            {
                "input": "matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 13",
                "output": "False",
                "explanation": "13 does not appear anywhere in the matrix.",
            },
        ],
        "constraints": [
            "1 <= m, n <= 100",
            "-10^4 <= matrix[i][j], target <= 10^4",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:\n"
            "        pass\n"
        ),
        "method_name": "searchMatrix",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {
                "name": "Target present in first row",
                "input": [[[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 3],
                "expected": True,
            },
            {
                "name": "Target absent",
                "input": [[[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 13],
                "expected": False,
            },
        ],
        "hidden_tests": [
            {"name": "1x1 match", "input": [[[1]], 1], "expected": True},
            {"name": "1x1 miss", "input": [[[1]], 2], "expected": False},
            {"name": "Single row matrix", "input": [[[1, 4, 7, 11]], 11], "expected": True},
            {"name": "Single column matrix", "input": [[[1], [3], [5], [9]], 5], "expected": True},
            {"name": "Target at bottom-right corner", "input": [[[1, 3, 5], [7, 9, 11]], 11], "expected": True},
            {"name": "Target smaller than top-left", "input": [[[1, 3, 5], [7, 9, 11]], 0], "expected": False},
            {"name": "Target larger than bottom-right", "input": [[[1, 3, 5], [7, 9, 11]], 12], "expected": False},
        ],
        "hints": [
            "Row-major concatenation of the matrix produces a single globally sorted array of length `m * n`.",
            "You do not need to actually flatten the matrix: virtual 1-D index `mid` maps directly to `(mid // cols, mid % cols)`.",
            "Run standard binary search over `[0, m * n - 1]`, reading `val = matrix[mid // cols][mid % cols]` at each step.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:\n"
                "        if not matrix or not matrix[0]:\n"
                "            return False\n"
                "        rows, cols = len(matrix), len(matrix[0])\n"
                "        l, r = 0, rows * cols - 1\n"
                "        while l <= r:\n"
                "            mid = (l + r) // 2\n"
                "            val = matrix[mid // cols][mid % cols]\n"
                "            if val == target:\n"
                "                return True\n"
                "            if val < target:\n"
                "                l = mid + 1\n"
                "            else:\n"
                "                r = mid - 1\n"
                "        return False\n"
            ),
            "time_complexity": "O(log(m * n))",
            "space_complexity": "O(1)",
            "explanation": (
                "Treating the `m x n` grid as a virtual sorted array of length `m * n` via `divmod(mid, cols)` "
                "performs a single clean O(log(m * n)) binary search with O(1) space."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #24 Koko Eating Bananas
    # ------------------------------------------------------------------
    {
        "id": 24,
        "slug": "koko-eating-bananas",
        "title": "Koko Eating Bananas",
        "act_slug": "binary-search",
        "order": 3,
        "difficulty": "Medium",
        "pattern_tags": ["Binary Search on Answer", "Greedy"],
        "statement": (
            "Koko loves to eat bananas. There are `n` piles of bananas, where the `i`-th pile has "
            "`piles[i]` bananas. The guards will return in `h` hours.\n\n"
            "Koko chooses an integer eating speed `k` (bananas per hour). Each hour, she picks one "
            "pile and eats `k` bananas from it. If the pile has fewer than `k` bananas, she finishes "
            "the pile and does not eat any more bananas during that hour.\n\n"
            "Return the **minimum integer** speed `k` such that she can eat all the bananas within `h` hours."
        ),
        "examples": [
            {
                "input": "piles = [3, 6, 7, 11], h = 8",
                "output": "4",
                "explanation": "At k=4, hours needed = ceil(3/4)+ceil(6/4)+ceil(7/4)+ceil(11/4) = 1+2+2+3 = 8 <= 8.",
            },
            {
                "input": "piles = [30, 11, 23, 4, 20], h = 5",
                "output": "30",
                "explanation": "With h == len(piles), she must finish every pile in 1 hour, requiring k = max(piles) = 30.",
            },
            {
                "input": "piles = [30, 11, 23, 4, 20], h = 6",
                "output": "23",
                "explanation": "At k=23, hours needed = 2 + 1 + 1 + 1 + 1 = 6 <= 6.",
            },
        ],
        "constraints": [
            "1 <= len(piles) <= 10^4",
            "len(piles) <= h <= 10^9",
            "1 <= piles[i] <= 10^9",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def minEatingSpeed(self, piles: list[int], h: int) -> int:\n"
            "        pass\n"
        ),
        "method_name": "minEatingSpeed",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Standard 4 piles", "input": [[3, 6, 7, 11], 8], "expected": 4},
            {"name": "Exact one hour per pile", "input": [[30, 11, 23, 4, 20], 5], "expected": 30},
            {"name": "One extra hour", "input": [[30, 11, 23, 4, 20], 6], "expected": 23},
        ],
        "hidden_tests": [
            {"name": "Single pile plenty of hours", "input": [[10], 10], "expected": 1},
            {"name": "Single pile exact division", "input": [[10], 2], "expected": 5},
            {"name": "Single pile ceiling division", "input": [[10], 3], "expected": 4},
            {"name": "Huge h returns speed 1", "input": [[3, 6, 7, 11], 10**9], "expected": 1},
            {"name": "Large pile values", "input": [[10**9], 2], "expected": 500_000_000},
            {"name": "All piles of size 1", "input": [[1, 1, 1, 1], 4], "expected": 1},
        ],
        "hints": [
            "Notice monotonicity: if speed `k` finishes all piles within `h` hours, any speed `> k` also finishes within `h` hours.",
            "The minimum possible answer lies in `[1, max(piles)]`. For any candidate speed `mid`, total hours is `sum((p + mid - 1) // mid for p in piles)`.",
            "Binary search with `l, r = 1, max(piles)` and `while l < r`: if `hours <= h`, keep `mid` by setting `r = mid`; otherwise set `l = mid + 1`. Return `l`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def minEatingSpeed(self, piles: list[int], h: int) -> int:\n"
                "        l, r = 1, max(piles)\n"
                "        while l < r:\n"
                "            mid = (l + r) // 2\n"
                "            hours = sum((p + mid - 1) // mid for p in piles)\n"
                "            if hours <= h:\n"
                "                r = mid\n"
                "            else:\n"
                "                l = mid + 1\n"
                "        return l\n"
            ),
            "time_complexity": "O(n log(max(piles)))",
            "space_complexity": "O(1)",
            "explanation": (
                "Binary search on the monotonic answer space `[1, max(piles)]` finds the smallest speed "
                "whose integer ceiling-division sum does not exceed `h`."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #25 Find Minimum in Rotated Sorted Array
    # ------------------------------------------------------------------
    {
        "id": 25,
        "slug": "find-minimum-in-rotated-sorted-array",
        "title": "Find Minimum in Rotated Sorted Array",
        "act_slug": "binary-search",
        "order": 4,
        "difficulty": "Medium",
        "pattern_tags": ["Binary Search", "Rotated Array"],
        "statement": (
            "Suppose an array of length `n` sorted in ascending order is rotated between `1` and `n` "
            "times. For example, `[0, 1, 2, 4, 5, 6, 7]` might become `[4, 5, 6, 7, 0, 1, 2]`.\n\n"
            "Given the sorted rotated array `nums` of **unique** elements, return the minimum element "
            "of this array in **O(log n)** time."
        ),
        "examples": [
            {
                "input": "nums = [3, 4, 5, 1, 2]",
                "output": "1",
                "explanation": "Original array [1, 2, 3, 4, 5] rotated 3 times.",
            },
            {
                "input": "nums = [4, 5, 6, 7, 0, 1, 2]",
                "output": "0",
                "explanation": "Original array [0, 1, 2, 4, 5, 6, 7] rotated 4 times.",
            },
            {
                "input": "nums = [11, 13, 15, 17]",
                "output": "11",
                "explanation": "Array is unrotated (rotated n times); minimum is at index 0.",
            },
        ],
        "constraints": [
            "1 <= len(nums) <= 5000",
            "-5000 <= nums[i] <= 5000",
            "All integers in `nums` are unique.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def findMin(self, nums: list[int]) -> int:\n"
            "        pass\n"
        ),
        "method_name": "findMin",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Rotated mid", "input": [[3, 4, 5, 1, 2]], "expected": 1},
            {"name": "Rotated 4 times", "input": [[4, 5, 6, 7, 0, 1, 2]], "expected": 0},
            {"name": "Unrotated sorted", "input": [[11, 13, 15, 17]], "expected": 11},
        ],
        "hidden_tests": [
            {"name": "Single element", "input": [[42]], "expected": 42},
            {"name": "Two elements rotated", "input": [[2, 1]], "expected": 1},
            {"name": "Two elements sorted", "input": [[1, 2]], "expected": 1},
            {"name": "Minimum at last index", "input": [[2, 3, 4, 5, 1]], "expected": 1},
            {"name": "Minimum at index 1", "input": [[5, 1, 2, 3, 4]], "expected": 1},
            {"name": "Negative elements rotated", "input": [[0, 5, -10, -5, -1]], "expected": -10},
        ],
        "hints": [
            "A rotated sorted array splits into two ascending segments; the minimum is the first element of the right segment.",
            "Compare `nums[mid]` with `nums[r]`: if `nums[mid] > nums[r]`, `mid` lies in the left (larger) segment, so the pivot minimum must lie strictly to the right (`l = mid + 1`).",
            "Otherwise `nums[mid] <= nums[r]`, meaning the minimum is at `mid` or to its left (`r = mid`). Loop `while l < r` and return `nums[l]`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def findMin(self, nums: list[int]) -> int:\n"
                "        l, r = 0, len(nums) - 1\n"
                "        while l < r:\n"
                "            mid = (l + r) // 2\n"
                "            if nums[mid] > nums[r]:\n"
                "                l = mid + 1\n"
                "            else:\n"
                "                r = mid\n"
                "        return nums[l]\n"
            ),
            "time_complexity": "O(log n)",
            "space_complexity": "O(1)",
            "explanation": (
                "Comparing `nums[mid]` against `nums[r]` classifies which sorted half `mid` occupies, "
                "halving the search interval each iteration until `l == r` points directly to the minimum."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #26 Search in Rotated Sorted Array
    # ------------------------------------------------------------------
    {
        "id": 26,
        "slug": "search-in-rotated-sorted-array",
        "title": "Search in Rotated Sorted Array",
        "act_slug": "binary-search",
        "order": 5,
        "difficulty": "Medium",
        "pattern_tags": ["Binary Search", "Rotated Array"],
        "statement": (
            "There is an integer array `nums` sorted in strictly ascending order (with distinct values) "
            "that may have been rotated at an unknown pivot index `k`.\n\n"
            "Given the rotated array `nums` and an integer `target`, return the index of `target` if "
            "it is in `nums`, or `-1` if it is not in `nums`. You must write an algorithm with "
            "**O(log n)** runtime complexity."
        ),
        "examples": [
            {
                "input": "nums = [4, 5, 6, 7, 0, 1, 2], target = 0",
                "output": "4",
                "explanation": "0 is located at index 4.",
            },
            {
                "input": "nums = [4, 5, 6, 7, 0, 1, 2], target = 3",
                "output": "-1",
                "explanation": "3 is not in nums.",
            },
            {
                "input": "nums = [1], target = 0",
                "output": "-1",
                "explanation": "0 is not in the single-element array.",
            },
        ],
        "constraints": [
            "1 <= len(nums) <= 5000",
            "-10^4 <= nums[i], target <= 10^4",
            "All values of `nums` are unique.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def search(self, nums: list[int], target: int) -> int:\n"
            "        pass\n"
        ),
        "method_name": "search",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Target in right rotated half", "input": [[4, 5, 6, 7, 0, 1, 2], 0], "expected": 4},
            {"name": "Target missing", "input": [[4, 5, 6, 7, 0, 1, 2], 3], "expected": -1},
            {"name": "Single element missing", "input": [[1], 0], "expected": -1},
        ],
        "hidden_tests": [
            {"name": "Single element found", "input": [[1], 1], "expected": 0},
            {"name": "Two elements rotated find second", "input": [[3, 1], 1], "expected": 1},
            {"name": "Two elements rotated find first", "input": [[3, 1], 3], "expected": 0},
            {"name": "Target in left sorted half", "input": [[4, 5, 6, 7, 0, 1, 2], 5], "expected": 1},
            {"name": "Unrotated array target at end", "input": [[1, 2, 3, 4, 5], 5], "expected": 4},
            {"name": "Target at pivot boundary", "input": [[6, 7, 8, 1, 2, 3, 4, 5], 8], "expected": 2},
            {"name": "Negative values rotated", "input": [[5, 10, -20, -10, -5, 0], -10], "expected": 3},
        ],
        "hints": [
            "Whenever you split a rotated sorted array at `mid`, at least one of the two halves `[l..mid]` or `[mid..r]` is strictly sorted.",
            "Check `nums[l] <= nums[mid]` (note `<=` handles 2-element windows where `l == mid`) to determine whether the left half is sorted.",
            "If the left half is sorted, test `nums[l] <= target < nums[mid]` to decide whether to go left (`r = mid - 1`) or right (`l = mid + 1`); otherwise test `nums[mid] < target <= nums[r]` on the sorted right half.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def search(self, nums: list[int], target: int) -> int:\n"
                "        l, r = 0, len(nums) - 1\n"
                "        while l <= r:\n"
                "            mid = (l + r) // 2\n"
                "            if nums[mid] == target:\n"
                "                return mid\n"
                "            if nums[l] <= nums[mid]:\n"
                "                if nums[l] <= target < nums[mid]:\n"
                "                    r = mid - 1\n"
                "                else:\n"
                "                    l = mid + 1\n"
                "            else:\n"
                "                if nums[mid] < target <= nums[r]:\n"
                "                    l = mid + 1\n"
                "                else:\n"
                "                    r = mid - 1\n"
                "        return -1\n"
            ),
            "time_complexity": "O(log n)",
            "space_complexity": "O(1)",
            "explanation": (
                "Each step identifies the sorted half around `mid` and performs a range containment check "
                "to eliminate half of the search space in O(1), achieving O(log n) total time."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #27 Time Based Key-Value Store
    # ------------------------------------------------------------------
    {
        "id": 27,
        "slug": "time-based-key-value-store",
        "title": "Time Based Key-Value Store",
        "act_slug": "binary-search",
        "order": 6,
        "difficulty": "Medium",
        "pattern_tags": ["Binary Search", "Hash Map", "Design"],
        "statement": (
            "Design a time-based key-value data structure that can store multiple values for the same "
            "key at different timestamps and retrieve the key's value at a certain timestamp.\n\n"
            "Implement the `TimeMap` class:\n"
            "- `TimeMap()` initializes the object.\n"
            "- `set(key: str, value: str, timestamp: int) -> None` stores `key` with `value` at `timestamp`.\n"
            "- `get(key: str, timestamp: int) -> str` returns the value set for `key` with the largest "
            "`timestamp_prev <= timestamp`. If there are no such values, return `\"\"`.\n\n"
            "All timestamps passed to `set` are strictly increasing."
        ),
        "examples": [
            {
                "input": '["TimeMap","set","get","get","set","get","get"], [[],["foo","bar",1],["foo",1],["foo",3],["foo","bar2",4],["foo",4],["foo",5]]',
                "output": '[None, None, "bar", "bar", None, "bar2", "bar2"]',
                "explanation": "get('foo', 3) returns the latest value at or before 3 ('bar'); after setting at 4, queries at 4 and 5 return 'bar2'.",
            },
            {
                "input": '["TimeMap","set","get"], [[],["a","v1",5],["a",2]]',
                "output": '[None, None, ""]',
                "explanation": "No entry exists for 'a' at timestamp <= 2.",
            },
        ],
        "constraints": [
            "1 <= len(key), len(value) <= 100",
            "1 <= timestamp <= 10^7",
            "All timestamps of `set` are strictly increasing.",
            "At most 2 * 10^5 calls will be made to `set` and `get`.",
        ],
        "starter_code": (
            "class TimeMap:\n"
            "    def __init__(self) -> None:\n"
            "        pass\n"
            "\n"
            "    def set(self, key: str, value: str, timestamp: int) -> None:\n"
            "        pass\n"
            "\n"
            "    def get(self, key: str, timestamp: int) -> str:\n"
            "        pass\n"
        ),
        "method_name": None,
        "runner_type": "design_class",
        "comparison_mode": "exact",
        "visible_tests": [
            {
                "name": "Standard set and get sequence",
                "input": [
                    ["TimeMap", "set", "get", "get", "set", "get", "get"],
                    [[], ["foo", "bar", 1], ["foo", 1], ["foo", 3], ["foo", "bar2", 4], ["foo", 4], ["foo", 5]],
                ],
                "expected": [None, None, "bar", "bar", None, "bar2", "bar2"],
            },
            {
                "name": "Query before first timestamp",
                "input": [["TimeMap", "set", "get"], [[], ["a", "v1", 5], ["a", 2]]],
                "expected": [None, None, ""],
            },
        ],
        "hidden_tests": [
            {
                "name": "Unknown key returns empty string",
                "input": [["TimeMap", "get"], [[], ["missing", 10]]],
                "expected": [None, ""],
            },
            {
                "name": "Multiple keys interleaved",
                "input": [
                    ["TimeMap", "set", "set", "set", "get", "get", "get", "get"],
                    [
                        [],
                        ["love", "high", 10],
                        ["love", "low", 20],
                        ["hate", "mild", 15],
                        ["love", 5],
                        ["love", 10],
                        ["love", 15],
                        ["hate", 20],
                    ],
                ],
                "expected": [None, None, None, None, "", "high", "high", "mild"],
            },
            {
                "name": "Exact boundary hits across many versions",
                "input": [
                    ["TimeMap", "set", "set", "set", "set", "get", "get", "get", "get", "get"],
                    [
                        [],
                        ["k", "v1", 2],
                        ["k", "v2", 4],
                        ["k", "v3", 6],
                        ["k", "v4", 8],
                        ["k", 1],
                        ["k", 2],
                        ["k", 5],
                        ["k", 7],
                        ["k", 100],
                    ],
                ],
                "expected": [None, None, None, None, None, "", "v1", "v2", "v3", "v4"],
            },
            {
                "name": "Same value repeated at newer timestamps",
                "input": [
                    ["TimeMap", "set", "set", "get", "get"],
                    [[], ["x", "same", 1], ["x", "same", 10], ["x", 5], ["x", 10]],
                ],
                "expected": [None, None, None, "same", "same"],
            },
            {
                "name": "Large timestamp boundary",
                "input": [
                    ["TimeMap", "set", "get", "get"],
                    [[], ["big", "ok", 10_000_000], ["big", 9_999_999], ["big", 10_000_000]],
                ],
                "expected": [None, None, "", "ok"],
            },
        ],
        "hints": [
            "Because `set` timestamps are strictly increasing, appending to a per-key list keeps every key's timestamps sorted automatically in O(1) per `set`.",
            "For `get(key, timestamp)`, you need the rightmost entry with `ts <= timestamp` — an exact binary search (`bisect_right` minus 1).",
            "Store `self._times[key]` and `self._vals[key]` (or tuples `(ts, val)`). Call `idx = bisect.bisect_right(times, timestamp) - 1`; return `vals[idx]` if `idx >= 0` else `''`.",
        ],
        "solution": {
            "code": (
                "import bisect\n"
                "from collections import defaultdict\n"
                "\n"
                "class TimeMap:\n"
                "    def __init__(self) -> None:\n"
                "        self._times: defaultdict[str, list[int]] = defaultdict(list)\n"
                "        self._vals: defaultdict[str, list[str]] = defaultdict(list)\n"
                "\n"
                "    def set(self, key: str, value: str, timestamp: int) -> None:\n"
                "        self._times[key].append(timestamp)\n"
                "        self._vals[key].append(value)\n"
                "\n"
                "    def get(self, key: str, timestamp: int) -> str:\n"
                "        times = self._times.get(key)\n"
                "        if not times:\n"
                "            return ''\n"
                "        idx = bisect.bisect_right(times, timestamp) - 1\n"
                "        return self._vals[key][idx] if idx >= 0 else ''\n"
            ),
            "time_complexity": "O(1) set, O(log m) get",
            "space_complexity": "O(n)",
            "explanation": (
                "Parallel lists per key keep timestamps sorted in O(1) per `set`. On `get`, "
                "`bisect_right(times, timestamp) - 1` locates the greatest timestamp `<= query` in O(log m) time."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #28 Median of Two Sorted Arrays
    # ------------------------------------------------------------------
    {
        "id": 28,
        "slug": "median-of-two-sorted-arrays",
        "title": "Median of Two Sorted Arrays",
        "act_slug": "binary-search",
        "order": 7,
        "difficulty": "Hard",
        "pattern_tags": ["Binary Search", "Divide and Conquer", "Partition"],
        "statement": (
            "Given two sorted arrays `nums1` and `nums2` of sizes `m` and `n` respectively, return "
            "the **median** of the two sorted arrays.\n\n"
            "The overall runtime complexity must be **O(log(min(m, n)))**."
        ),
        "examples": [
            {
                "input": "nums1 = [1, 3], nums2 = [2]",
                "output": "2.0",
                "explanation": "Merged array is [1, 2, 3], so the median is 2.0.",
            },
            {
                "input": "nums1 = [1, 2], nums2 = [3, 4]",
                "output": "2.5",
                "explanation": "Merged array is [1, 2, 3, 4], so the median is (2 + 3) / 2 = 2.5.",
            },
        ],
        "constraints": [
            "0 <= m, n <= 1000",
            "1 <= m + n <= 2000",
            "-10^6 <= nums1[i], nums2[i] <= 10^6",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:\n"
            "        pass\n"
        ),
        "method_name": "findMedianSortedArrays",
        "runner_type": "function",
        "comparison_mode": "float_tol",
        "visible_tests": [
            {"name": "Odd total length", "input": [[1, 3], [2]], "expected": 2.0},
            {"name": "Even total length", "input": [[1, 2], [3, 4]], "expected": 2.5},
        ],
        "hidden_tests": [
            {"name": "First array empty odd", "input": [[], [1]], "expected": 1.0},
            {"name": "Second array empty even", "input": [[2, 4], []], "expected": 3.0},
            {"name": "All elements equal", "input": [[0, 0], [0, 0]], "expected": 0.0},
            {"name": "Negative values", "input": [[-5, -3, -1], [-4, -2, 0]], "expected": -2.5},
            {"name": "Disjoint arrays second smaller", "input": [[10, 20, 30], [1, 2, 3, 4]], "expected": 4.0},
            {"name": "Interleaved uneven sizes", "input": [[1, 3, 8, 9, 15], [7, 11, 18, 19, 21, 25]], "expected": 11.0},
            {"name": "Single element each", "input": [[1], [2]], "expected": 1.5},
        ],
        "hints": [
            "The median splits the combined `m + n` elements into a left half of size `(m + n + 1) // 2` and a right half such that every left element is `<=` every right element.",
            "Always binary search the cut position `i` on the shorter array `A` (`0 <= i <= len(A)`), which fixes `j = half - i` in `B` cleanly within bounds.",
            "Use `-inf` and `+inf` sentinels when a partition hits index `0` or array length. If `A_left <= B_right` and `B_left <= A_right`, compute the median from `max(A_left, B_left)` (and `min(A_right, B_right)` for even total length); otherwise adjust `l` or `r`.",
        ],
        "solution": {
            "code": (
                "import math\n"
                "\n"
                "class Solution:\n"
                "    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:\n"
                "        a, b = nums1, nums2\n"
                "        if len(a) > len(b):\n"
                "            a, b = b, a\n"
                "        m, n = len(a), len(b)\n"
                "        total = m + n\n"
                "        half = (total + 1) // 2\n"
                "        l, r = 0, m\n"
                "        while l <= r:\n"
                "            i = (l + r) // 2\n"
                "            j = half - i\n"
                "            a_left = a[i - 1] if i > 0 else -math.inf\n"
                "            a_right = a[i] if i < m else math.inf\n"
                "            b_left = b[j - 1] if j > 0 else -math.inf\n"
                "            b_right = b[j] if j < n else math.inf\n"
                "            if a_left <= b_right and b_left <= a_right:\n"
                "                if total % 2 == 1:\n"
                "                    return float(max(a_left, b_left))\n"
                "                return (max(a_left, b_left) + min(a_right, b_right)) / 2.0\n"
                "            if a_left > b_right:\n"
                "                r = i - 1\n"
                "            else:\n"
                "                l = i + 1\n"
                "        return 0.0\n"
            ),
            "time_complexity": "O(log(min(m, n)))",
            "space_complexity": "O(1)",
            "explanation": (
                "Binary searching the partition cut `i` in the shorter array guarantees `j = half - i` "
                "remains valid. Boundary sentinels `-inf`/`+inf` cleanly handle empty left or right "
                "partitions, converging in O(log(min(m, n))) steps."
            ),
        },
    },
]
