from __future__ import annotations

from typing import Any

PROBLEMS: list[dict[str, Any]] = [
    # ------------------------------------------------------------------
    # #71 Subsets
    # ------------------------------------------------------------------
    {
        "id": 71,
        "slug": "subsets",
        "title": "Subsets",
        "act_slug": "backtracking",
        "order": 1,
        "difficulty": "Medium",
        "pattern_tags": ["Backtracking", "Bit Manipulation", "Subsets"],
        "statement": (
            "Given an integer array `nums` of **unique** elements, return all possible subsets "
            "(the power set).\n\n"
            "The solution set must not contain duplicate subsets. You may return the subsets in any order."
        ),
        "examples": [
            {
                "input": "nums = [1, 2, 3]",
                "output": "[[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]",
                "explanation": "A 3-element set has 2^3 = 8 subsets.",
            },
            {
                "input": "nums = [0]",
                "output": "[[], [0]]",
                "explanation": "A 1-element set has the empty subset and itself.",
            },
        ],
        "constraints": [
            "1 <= len(nums) <= 10",
            "-10 <= nums[i] <= 10",
            "All elements of `nums` are unique.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def subsets(self, nums: list[int]) -> list[list[int]]:\n"
            "        pass\n"
        ),
        "method_name": "subsets",
        "runner_type": "function",
        "comparison_mode": "unordered_nested",
        "visible_tests": [
            {
                "name": "Three elements",
                "input": [[1, 2, 3]],
                "expected": [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]],
            },
            {"name": "Single zero", "input": [[0]], "expected": [[], [0]]},
        ],
        "hidden_tests": [
            {"name": "Two elements", "input": [[1, 2]], "expected": [[], [1], [2], [1, 2]]},
            {
                "name": "Negative elements",
                "input": [[-3, -1, 2]],
                "expected": [[], [-3], [-1], [2], [-3, -1], [-3, 2], [-1, 2], [-3, -1, 2]],
            },
            {
                "name": "Four elements (16 subsets)",
                "input": [[1, 2, 3, 4]],
                "expected": [
                    [], [1], [2], [3], [4],
                    [1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4],
                    [1, 2, 3], [1, 2, 4], [1, 3, 4], [2, 3, 4],
                    [1, 2, 3, 4],
                ],
            },
            {
                "name": "Boundary values -10 and 10",
                "input": [[-10, 10]],
                "expected": [[], [-10], [10], [-10, 10]],
            },
            {
                "name": "Unsorted input values",
                "input": [[5, -2, 0]],
                "expected": [[], [5], [-2], [0], [5, -2], [5, 0], [-2, 0], [5, -2, 0]],
            },
        ],
        "hints": [
            "For each element in `nums`, you have a binary decision: include it in the current subset or skip it.",
            "Track a mutable `path` list during backtracking and append a shallow copy `path.copy()` whenever you record a subset.",
            "Define `dfs(start)`: immediately record `res.append(path.copy())`, then loop `for i in range(start, len(nums)): path.append(nums[i]); dfs(i + 1); path.pop()`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def subsets(self, nums: list[int]) -> list[list[int]]:\n"
                "        res: list[list[int]] = []\n"
                "        path: list[int] = []\n"
                "        n = len(nums)\n"
                "\n"
                "        def dfs(start: int) -> None:\n"
                "            res.append(path.copy())\n"
                "            for i in range(start, n):\n"
                "                path.append(nums[i])\n"
                "                dfs(i + 1)\n"
                "                path.pop()\n"
                "\n"
                "        dfs(0)\n"
                "        return res\n"
            ),
            "time_complexity": "O(n * 2^n)",
            "space_complexity": "O(n) auxiliary (O(n * 2^n) output)",
            "explanation": (
                "Backtracking explores all `2^n` combinations by advancing `start` strictly forward, "
                "recording a copy of `path` at every recursion node."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #72 Combination Sum
    # ------------------------------------------------------------------
    {
        "id": 72,
        "slug": "combination-sum",
        "title": "Combination Sum",
        "act_slug": "backtracking",
        "order": 2,
        "difficulty": "Medium",
        "pattern_tags": ["Backtracking", "DFS", "Pruning"],
        "statement": (
            "Given an array of **distinct** positive integers `candidates` and a target integer "
            "`target`, return a list of all **unique combinations** of `candidates` where the chosen "
            "numbers sum to `target`. You may return the combinations in any order.\n\n"
            "The **same** number may be chosen from `candidates` an **unlimited** number of times. "
            "Two combinations are unique if the frequency of at least one chosen number differs."
        ),
        "examples": [
            {
                "input": "candidates = [2, 3, 6, 7], target = 7",
                "output": "[[2, 2, 3], [7]]",
                "explanation": "2 + 2 + 3 = 7 and 7 = 7 are the only valid multisets summing to 7.",
            },
            {
                "input": "candidates = [2, 3, 5], target = 8",
                "output": "[[2, 2, 2, 2], [2, 3, 3], [3, 5]]",
                "explanation": "All three combinations sum to 8 using elements with reuse.",
            },
            {
                "input": "candidates = [2], target = 1",
                "output": "[]",
                "explanation": "No combination of 2s can sum to 1.",
            },
        ],
        "constraints": [
            "1 <= len(candidates) <= 30",
            "2 <= candidates[i] <= 40",
            "All elements of `candidates` are distinct.",
            "1 <= target <= 40",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:\n"
            "        pass\n"
        ),
        "method_name": "combinationSum",
        "runner_type": "function",
        "comparison_mode": "unordered_nested",
        "visible_tests": [
            {"name": "Target 7", "input": [[2, 3, 6, 7], 7], "expected": [[2, 2, 3], [7]]},
            {"name": "Target 8", "input": [[2, 3, 5], 8], "expected": [[2, 2, 2, 2], [2, 3, 3], [3, 5]]},
            {"name": "Impossible target", "input": [[2], 1], "expected": []},
        ],
        "hidden_tests": [
            {"name": "Single exact match", "input": [[5], 5], "expected": [[5]]},
            {"name": "Single repeated element", "input": [[3], 9], "expected": [[3, 3, 3]]},
            {"name": "Unsorted candidates", "input": [[8, 7, 4, 3], 11], "expected": [[3, 4, 4], [3, 8], [4, 7]]},
            {"name": "No valid combination with odd target", "input": [[2, 4, 6], 7], "expected": []},
            {"name": "Multiple decompositions", "input": [[2, 3, 4], 6], "expected": [[2, 2, 2], [2, 4], [3, 3]]},
        ],
        "hints": [
            "To avoid generating permutations of the same combination (like `[2, 3, 2]` and `[2, 2, 3]`), enforce non-decreasing index selection by passing a `start` index.",
            "Because each candidate may be reused infinitely, recurse with `dfs(i, remaining - candidates[i])` (keeping `i`, not `i + 1`).",
            "Sort `candidates` ascending first so whenever `candidates[i] > remaining` you can `break` out of the loop early to prune all larger candidates.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:\n"
                "        candidates.sort()\n"
                "        res: list[list[int]] = []\n"
                "        path: list[int] = []\n"
                "        n = len(candidates)\n"
                "\n"
                "        def dfs(start: int, rem: int) -> None:\n"
                "            if rem == 0:\n"
                "                res.append(path.copy())\n"
                "                return\n"
                "            for i in range(start, n):\n"
                "                val = candidates[i]\n"
                "                if val > rem:\n"
                "                    break\n"
                "                path.append(val)\n"
                "                dfs(i, rem - val)\n"
                "                path.pop()\n"
                "\n"
                "        dfs(0, target)\n"
                "        return res\n"
            ),
            "time_complexity": "O(N^(T/M + 1)) where M = min(candidates), T = target",
            "space_complexity": "O(T/M) recursion stack",
            "explanation": (
                "Sorting enables early termination when `val > rem`, and passing `start = i` allows "
                "unlimited reuse of `candidates[i]` while guaranteeing canonical non-decreasing combinations."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #73 Combination Sum II
    # ------------------------------------------------------------------
    {
        "id": 73,
        "slug": "combination-sum-ii",
        "title": "Combination Sum II",
        "act_slug": "backtracking",
        "order": 3,
        "difficulty": "Medium",
        "pattern_tags": ["Backtracking", "Sorting", "Duplicate Pruning"],
        "statement": (
            "Given a collection of candidate numbers `candidates` (which may contain duplicates) and "
            "a target number `target`, find all **unique combinations** in `candidates` where the "
            "candidate numbers sum to `target`.\n\n"
            "Each number in `candidates` may only be used **once** in a combination. The solution set "
            "must not contain duplicate combinations. You may return them in any order."
        ),
        "examples": [
            {
                "input": "candidates = [10, 1, 2, 7, 6, 1, 5], target = 8",
                "output": "[[1, 1, 6], [1, 2, 5], [1, 7], [2, 6]]",
                "explanation": "Each element instance is used at most once and duplicate combinations are excluded.",
            },
            {
                "input": "candidates = [2, 5, 2, 1, 2], target = 5",
                "output": "[[1, 2, 2], [5]]",
                "explanation": "Both [1, 2, 2] and [5] sum to 5 without repeating identical combinations.",
            },
        ],
        "constraints": [
            "1 <= len(candidates) <= 100",
            "1 <= candidates[i] <= 50",
            "1 <= target <= 30",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:\n"
            "        pass\n"
        ),
        "method_name": "combinationSum2",
        "runner_type": "function",
        "comparison_mode": "unordered_nested",
        "visible_tests": [
            {
                "name": "Duplicate 1s target 8",
                "input": [[10, 1, 2, 7, 6, 1, 5], 8],
                "expected": [[1, 1, 6], [1, 2, 5], [1, 7], [2, 6]],
            },
            {
                "name": "Duplicate 2s target 5",
                "input": [[2, 5, 2, 1, 2], 5],
                "expected": [[1, 2, 2], [5]],
            },
        ],
        "hidden_tests": [
            {"name": "All identical elements exact sum", "input": [[1, 1, 1, 1], 2], "expected": [[1, 1]]},
            {"name": "Sum of all elements less than target", "input": [[1, 2, 3], 10], "expected": []},
            {"name": "Single element matches target", "input": [[7], 7], "expected": [[7]]},
            {"name": "Single element misses target", "input": [[7], 3], "expected": []},
            {
                "name": "Many duplicates with pruning",
                "input": [[1] * 25 + [2, 3], 5],
                "expected": [[1, 1, 1, 1, 1], [1, 1, 1, 2], [1, 1, 3], [2, 3]],
            },
        ],
        "hints": [
            "Sort `candidates` first so identical values are adjacent and exceeding `rem` triggers an immediate `break`.",
            "Each element may be used at most once, so recurse with `dfs(i + 1, rem - candidates[i])`.",
            "To skip duplicate combinations without skipping legitimate repeated values at deeper recursion levels, skip siblings with `if i > start and candidates[i] == candidates[i - 1]: continue`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:\n"
                "        candidates.sort()\n"
                "        res: list[list[int]] = []\n"
                "        path: list[int] = []\n"
                "        n = len(candidates)\n"
                "\n"
                "        def dfs(start: int, rem: int) -> None:\n"
                "            if rem == 0:\n"
                "                res.append(path.copy())\n"
                "                return\n"
                "            for i in range(start, n):\n"
                "                if i > start and candidates[i] == candidates[i - 1]:\n"
                "                    continue\n"
                "                val = candidates[i]\n"
                "                if val > rem:\n"
                "                    break\n"
                "                path.append(val)\n"
                "                dfs(i + 1, rem - val)\n"
                "                path.pop()\n"
                "\n"
                "        dfs(0, target)\n"
                "        return res\n"
            ),
            "time_complexity": "O(2^n * n) worst case (heavily pruned)",
            "space_complexity": "O(n) recursion stack",
            "explanation": (
                "Sorting plus the sibling duplicate guard `i > start and candidates[i] == candidates[i - 1]` "
                "ensures each unique multiset summing to `target` is emitted exactly once."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #74 Permutations
    # ------------------------------------------------------------------
    {
        "id": 74,
        "slug": "permutations",
        "title": "Permutations",
        "act_slug": "backtracking",
        "order": 4,
        "difficulty": "Medium",
        "pattern_tags": ["Backtracking", "DFS", "Permutations"],
        "statement": (
            "Given an array `nums` of **distinct** integers, return all possible permutations. "
            "You may return the answer in any order."
        ),
        "examples": [
            {
                "input": "nums = [1, 2, 3]",
                "output": "[[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]",
                "explanation": "There are 3! = 6 distinct permutations of [1, 2, 3].",
            },
            {
                "input": "nums = [0, 1]",
                "output": "[[0, 1], [1, 0]]",
                "explanation": "There are 2! = 2 permutations.",
            },
            {
                "input": "nums = [1]",
                "output": "[[1]]",
                "explanation": "A single element has 1 permutation.",
            },
        ],
        "constraints": [
            "1 <= len(nums) <= 6",
            "-10 <= nums[i] <= 10",
            "All integers in `nums` are unique.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def permute(self, nums: list[int]) -> list[list[int]]:\n"
            "        pass\n"
        ),
        "method_name": "permute",
        "runner_type": "function",
        "comparison_mode": "unordered_list",
        "visible_tests": [
            {
                "name": "Three elements",
                "input": [[1, 2, 3]],
                "expected": [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]],
            },
            {"name": "Two elements", "input": [[0, 1]], "expected": [[0, 1], [1, 0]]},
            {"name": "Single element", "input": [[1]], "expected": [[1]]},
        ],
        "hidden_tests": [
            {"name": "Negative values", "input": [[-1, 0, 1]], "expected": [[-1, 0, 1], [-1, 1, 0], [0, -1, 1], [0, 1, -1], [1, -1, 0], [1, 0, -1]]},
            {"name": "Two negative extremes", "input": [[-10, 10]], "expected": [[-10, 10], [10, -10]]},
            {
                "name": "Four elements (24 permutations)",
                "input": [[1, 2, 3, 4]],
                "expected": [
                    [1, 2, 3, 4], [1, 2, 4, 3], [1, 3, 2, 4], [1, 3, 4, 2], [1, 4, 2, 3], [1, 4, 3, 2],
                    [2, 1, 3, 4], [2, 1, 4, 3], [2, 3, 1, 4], [2, 3, 4, 1], [2, 4, 1, 3], [2, 4, 3, 1],
                    [3, 1, 2, 4], [3, 1, 4, 2], [3, 2, 1, 4], [3, 2, 4, 1], [3, 4, 1, 2], [3, 4, 2, 1],
                    [4, 1, 2, 3], [4, 1, 3, 2], [4, 2, 1, 3], [4, 2, 3, 1], [4, 3, 1, 2], [4, 3, 2, 1],
                ],
            },
            {"name": "Single negative element", "input": [[-5]], "expected": [[-5]]},
            {"name": "Unsorted 3 elements", "input": [[9, -3, 4]], "expected": [[9, -3, 4], [9, 4, -3], [-3, 9, 4], [-3, 4, 9], [4, 9, -3], [4, -3, 9]]},
        ],
        "hints": [
            "Unlike subsets or combinations, order matters in permutations, so every unused element is eligible at every position.",
            "Either maintain a boolean `used` array alongside `path`, or swap `nums[first]` with `nums[i]` in place for `i in range(first, n)`.",
            "With in-place swapping: at `first == n`, append `nums.copy()`. Otherwise for `i` from `first` to `n - 1`, swap `(first, i)`, recurse on `first + 1`, and swap back to restore state.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def permute(self, nums: list[int]) -> list[list[int]]:\n"
                "        res: list[list[int]] = []\n"
                "        n = len(nums)\n"
                "\n"
                "        def dfs(first: int) -> None:\n"
                "            if first == n:\n"
                "                res.append(nums.copy())\n"
                "                return\n"
                "            for i in range(first, n):\n"
                "                nums[first], nums[i] = nums[i], nums[first]\n"
                "                dfs(first + 1)\n"
                "                nums[first], nums[i] = nums[i], nums[first]\n"
                "\n"
                "        dfs(0)\n"
                "        return res\n"
            ),
            "time_complexity": "O(n * n!)",
            "space_complexity": "O(n) auxiliary (O(n * n!) output)",
            "explanation": (
                "In-place swap backtracking fixes one position at a time from `0` to `n - 1`, generating "
                "all `n!` orderings with zero extra `used` array allocations."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #75 Subsets II
    # ------------------------------------------------------------------
    {
        "id": 75,
        "slug": "subsets-ii",
        "title": "Subsets II",
        "act_slug": "backtracking",
        "order": 5,
        "difficulty": "Medium",
        "pattern_tags": ["Backtracking", "Sorting", "Duplicate Pruning"],
        "statement": (
            "Given an integer array `nums` that **may contain duplicates**, return all possible "
            "subsets (the power set).\n\n"
            "The solution set **must not** contain duplicate subsets. You may return the subsets in any order."
        ),
        "examples": [
            {
                "input": "nums = [1, 2, 2]",
                "output": "[[], [1], [1, 2], [1, 2, 2], [2], [2, 2]]",
                "explanation": "The subset [1, 2] appears only once even though 2 occurs twice.",
            },
            {
                "input": "nums = [0]",
                "output": "[[], [0]]",
                "explanation": "Single element produces two subsets.",
            },
        ],
        "constraints": [
            "1 <= len(nums) <= 10",
            "-10 <= nums[i] <= 10",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:\n"
            "        pass\n"
        ),
        "method_name": "subsetsWithDup",
        "runner_type": "function",
        "comparison_mode": "unordered_nested",
        "visible_tests": [
            {
                "name": "One duplicate value",
                "input": [[1, 2, 2]],
                "expected": [[], [1], [1, 2], [1, 2, 2], [2], [2, 2]],
            },
            {"name": "Single element", "input": [[0]], "expected": [[], [0]]},
        ],
        "hidden_tests": [
            {
                "name": "All identical elements",
                "input": [[4, 4, 4]],
                "expected": [[], [4], [4, 4], [4, 4, 4]],
            },
            {
                "name": "Unsorted duplicates separated in input",
                "input": [[2, 1, 2]],
                "expected": [[], [1], [2], [1, 2], [2, 2], [1, 2, 2]],
            },
            {
                "name": "Two distinct duplicate pairs",
                "input": [[1, 1, 2, 2]],
                "expected": [[], [1], [1, 1], [2], [1, 2], [1, 1, 2], [2, 2], [1, 2, 2], [1, 1, 2, 2]],
            },
            {
                "name": "Negative duplicates",
                "input": [[-1, -1, 0]],
                "expected": [[], [-1], [-1, -1], [0], [-1, 0], [-1, -1, 0]],
            },
            {
                "name": "All distinct elements",
                "input": [[3, 1, 2]],
                "expected": [[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]],
            },
        ],
        "hints": [
            "Sort `nums` first so duplicate values sit side-by-side.",
            "At any recursion depth `start`, choosing the second copy of a value without having chosen the first copy generates a duplicate subset.",
            "In `for i in range(start, n):`, skip siblings whenever `i > start and nums[i] == nums[i - 1]`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:\n"
                "        nums.sort()\n"
                "        res: list[list[int]] = []\n"
                "        path: list[int] = []\n"
                "        n = len(nums)\n"
                "\n"
                "        def dfs(start: int) -> None:\n"
                "            res.append(path.copy())\n"
                "            for i in range(start, n):\n"
                "                if i > start and nums[i] == nums[i - 1]:\n"
                "                    continue\n"
                "                path.append(nums[i])\n"
                "                dfs(i + 1)\n"
                "                path.pop()\n"
                "\n"
                "        dfs(0)\n"
                "        return res\n"
            ),
            "time_complexity": "O(n * 2^n)",
            "space_complexity": "O(n) auxiliary",
            "explanation": (
                "Sorting groups duplicates together, and `if i > start and nums[i] == nums[i - 1]: continue` "
                "prunes duplicate sibling branches at the same depth while still permitting multiple copies "
                "along a single descending path."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #76 Word Search
    # ------------------------------------------------------------------
    {
        "id": 76,
        "slug": "word-search",
        "title": "Word Search",
        "act_slug": "backtracking",
        "order": 6,
        "difficulty": "Medium",
        "pattern_tags": ["Backtracking", "DFS", "Grid"],
        "statement": (
            "Given an `m x n` grid of characters `board` and a string `word`, return `True` if `word` "
            "exists in the grid, and `False` otherwise.\n\n"
            "The word can be constructed from letters of sequentially adjacent cells (horizontally or "
            "vertically neighboring). The same letter cell may not be used more than once."
        ),
        "examples": [
            {
                "input": 'board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "ABCCED"',
                "output": "True",
                "explanation": "Path (0,0)->(0,1)->(0,2)->(1,2)->(2,2)->(2,1) spells ABCCED.",
            },
            {
                "input": 'board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "SEE"',
                "output": "True",
                "explanation": "Path (1,3)->(2,3)->(2,2) spells SEE.",
            },
            {
                "input": 'board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "ABCB"',
                "output": "False",
                "explanation": "Reusing cell (0,1) 'B' is forbidden.",
            },
        ],
        "constraints": [
            "1 <= m, n <= 6",
            "1 <= len(word) <= 15",
            "`board` and `word` consist only of lowercase and uppercase English letters.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def exist(self, board: list[list[str]], word: str) -> bool:\n"
            "        pass\n"
        ),
        "method_name": "exist",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {
                "name": "Found winding path ABCCED",
                "input": [
                    [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]],
                    "ABCCED",
                ],
                "expected": True,
            },
            {
                "name": "Found short suffix SEE",
                "input": [
                    [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]],
                    "SEE",
                ],
                "expected": True,
            },
            {
                "name": "Cell reuse forbidden ABCB",
                "input": [
                    [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]],
                    "ABCB",
                ],
                "expected": False,
            },
        ],
        "hidden_tests": [
            {"name": "Single cell match", "input": [[["a"]], "a"], "expected": True},
            {"name": "Single cell case mismatch", "input": [[["a"]], "A"], "expected": False},
            {"name": "Word longer than total grid cells", "input": [[["a", "b"], ["c", "d"]], "abcde"], "expected": False},
            {
                "name": "Backtracking restores cell for alternate branch",
                "input": [
                    [["A", "B", "C", "E"], ["S", "F", "E", "S"], ["A", "D", "E", "E"]],
                    "ABCESEEEFS",
                ],
                "expected": True,
            },
            {
                "name": "Snake path across 3x3 board",
                "input": [
                    [["a", "b", "c"], ["f", "e", "d"], ["g", "h", "i"]],
                    "abcdefghi",
                ],
                "expected": True,
            },
            {
                "name": "Pruning frequency check on repeated letters",
                "input": [
                    [["a", "a", "a"], ["a", "a", "a"], ["a", "a", "b"]],
                    "aaaaaaaaab",
                ],
                "expected": False,
            },
        ],
        "hints": [
            "Start a DFS from every cell `(r, c)` matching `word[0]`, advancing index `k` across its 4 orthogonal neighbors.",
            "Mark the current cell visited in place (`board[r][c] = '#'`) before recursing and restore `board[r][c] = ch` afterward so sibling branches can use it.",
            "Add two fast prunings before searching: (1) if `word` requires more of any character than exists on `board`, return `False`; (2) if `word[0]` occurs more often on `board` than `word[-1]`, reverse `word` so the DFS starts from the rarer endpoint.",
        ],
        "solution": {
            "code": (
                "from collections import Counter\n"
                "\n"
                "class Solution:\n"
                "    def exist(self, board: list[list[str]], word: str) -> bool:\n"
                "        rows, cols = len(board), len(board[0])\n"
                "        if len(word) > rows * cols:\n"
                "            return False\n"
                "        board_counts = Counter(ch for row in board for ch in row)\n"
                "        word_counts = Counter(word)\n"
                "        for ch, need in word_counts.items():\n"
                "            if board_counts[ch] < need:\n"
                "                return False\n"
                "        if board_counts[word[0]] > board_counts[word[-1]]:\n"
                "            word = word[::-1]\n"
                "\n"
                "        wlen = len(word)\n"
                "\n"
                "        def dfs(r: int, c: int, idx: int) -> bool:\n"
                "            if board[r][c] != word[idx]:\n"
                "                return False\n"
                "            if idx == wlen - 1:\n"
                "                return True\n"
                "            saved = board[r][c]\n"
                "            board[r][c] = '#'\n"
                "            nxt = idx + 1\n"
                "            found = (\n"
                "                (r > 0 and dfs(r - 1, c, nxt))\n"
                "                or (r + 1 < rows and dfs(r + 1, c, nxt))\n"
                "                or (c > 0 and dfs(r, c - 1, nxt))\n"
                "                or (c + 1 < cols and dfs(r, c + 1, nxt))\n"
                "            )\n"
                "            board[r][c] = saved\n"
                "            return found\n"
                "\n"
                "        for r in range(rows):\n"
                "            for c in range(cols):\n"
                "                if dfs(r, c, 0):\n"
                "                    return True\n"
                "        return False\n"
            ),
            "time_complexity": "O(m * n * 3^L) where L = len(word)",
            "space_complexity": "O(L) recursion stack",
            "explanation": (
                "In-place cell marking eliminates visited-set overhead, while frequency validation and "
                "starting from the rarer endpoint of `word` dramatically prune pathological boards."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #77 Palindrome Partitioning
    # ------------------------------------------------------------------
    {
        "id": 77,
        "slug": "palindrome-partitioning",
        "title": "Palindrome Partitioning",
        "act_slug": "backtracking",
        "order": 7,
        "difficulty": "Medium",
        "pattern_tags": ["Backtracking", "String", "Palindrome"],
        "statement": (
            "Given a string `s`, partition `s` such that every substring in the partition is a "
            "**palindrome**. Return all possible palindrome partitionings of `s`.\n\n"
            "You may return the partitions in any order."
        ),
        "examples": [
            {
                "input": 's = "aab"',
                "output": '[["a", "a", "b"], ["aa", "b"]]',
                "explanation": 'Both ["a","a","b"] and ["aa","b"] consist solely of palindromic substrings.',
            },
            {
                "input": 's = "a"',
                "output": '[["a"]]',
                "explanation": "Single character is a palindrome.",
            },
        ],
        "constraints": [
            "1 <= len(s) <= 16",
            "`s` consists only of lowercase English letters.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def partition(self, s: str) -> list[list[str]]:\n"
            "        pass\n"
        ),
        "method_name": "partition",
        "runner_type": "function",
        "comparison_mode": "unordered_list",
        "visible_tests": [
            {"name": 'String "aab"', "input": ["aab"], "expected": [["a", "a", "b"], ["aa", "b"]]},
            {"name": 'Single char "a"', "input": ["a"], "expected": [["a"]]},
        ],
        "hidden_tests": [
            {
                "name": 'All identical "aaa"',
                "input": ["aaa"],
                "expected": [["a", "a", "a"], ["a", "aa"], ["aa", "a"], ["aaa"]],
            },
            {
                "name": 'No multi-char palindromes "abc"',
                "input": ["abc"],
                "expected": [["a", "b", "c"]],
            },
            {
                "name": 'Full palindrome "aba"',
                "input": ["aba"],
                "expected": [["a", "b", "a"], ["aba"]],
            },
            {
                "name": 'Nested palindromes "abba"',
                "input": ["abba"],
                "expected": [["a", "b", "b", "a"], ["a", "bb", "a"], ["abba"]],
            },
            {
                "name": 'Mixed "efe"',
                "input": ["efe"],
                "expected": [["e", "f", "e"], ["efe"]],
            },
        ],
        "hints": [
            "Think of partitioning `s[start:]` as choosing a cut point `end` such that `s[start : end + 1]` is a palindrome, then recursively partitioning `s[end + 1:]`.",
            "When `start == len(s)`, append `path.copy()` to `res`.",
            "Optional optimization: precompute a 2-D boolean table `is_pal[i][j]` in O(n^2) so palindrome checks inside backtracking take O(1) time.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def partition(self, s: str) -> list[list[str]]:\n"
                "        n = len(s)\n"
                "        is_pal = [[False] * n for _ in range(n)]\n"
                "        for i in range(n - 1, -1, -1):\n"
                "            for j in range(i, n):\n"
                "                if s[i] == s[j] and (j - i <= 2 or is_pal[i + 1][j - 1]):\n"
                "                    is_pal[i][j] = True\n"
                "\n"
                "        res: list[list[str]] = []\n"
                "        path: list[str] = []\n"
                "\n"
                "        def dfs(start: int) -> None:\n"
                "            if start == n:\n"
                "                res.append(path.copy())\n"
                "                return\n"
                "            for end in range(start, n):\n"
                "                if is_pal[start][end]:\n"
                "                    path.append(s[start : end + 1])\n"
                "                    dfs(end + 1)\n"
                "                    path.pop()\n"
                "\n"
                "        dfs(0)\n"
                "        return res\n"
            ),
            "time_complexity": "O(n * 2^n)",
            "space_complexity": "O(n^2) DP table + O(n) stack",
            "explanation": (
                "Precomputing `is_pal[i][j]` in O(n^2) lets backtracking branch only on valid palindromic "
                "prefixes in O(1) per check."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #78 Letter Combinations of a Phone Number
    # ------------------------------------------------------------------
    {
        "id": 78,
        "slug": "letter-combinations-of-a-phone-number",
        "title": "Letter Combinations of a Phone Number",
        "act_slug": "backtracking",
        "order": 8,
        "difficulty": "Medium",
        "pattern_tags": ["Backtracking", "String", "Hash Map"],
        "statement": (
            "Given a string `digits` containing digits from `'2'` to `'9'` inclusive, return all "
            "possible letter combinations that the number could represent on a telephone keypad. "
            "You may return the answer in any order.\n\n"
            "Keypad mapping: `2 -> abc`, `3 -> def`, `4 -> ghi`, `5 -> jkl`, `6 -> mno`, "
            "`7 -> pqrs`, `8 -> tuv`, `9 -> wxyz`.\n\n"
            "If `digits` is empty, return an empty list `[]`."
        ),
        "examples": [
            {
                "input": 'digits = "23"',
                "output": '["ad","ae","af","bd","be","bf","cd","ce","cf"]',
                "explanation": "Cartesian product of 'abc' and 'def' gives 9 two-letter strings.",
            },
            {
                "input": 'digits = ""',
                "output": "[]",
                "explanation": "Empty input returns an empty list (not ['']).",
            },
            {
                "input": 'digits = "2"',
                "output": '["a", "b", "c"]',
                "explanation": "Digit 2 maps to 'a', 'b', and 'c'.",
            },
        ],
        "constraints": [
            "0 <= len(digits) <= 4",
            "`digits[i]` is a digit in the range `['2', '9']`.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def letterCombinations(self, digits: str) -> list[str]:\n"
            "        pass\n"
        ),
        "method_name": "letterCombinations",
        "runner_type": "function",
        "comparison_mode": "unordered_list",
        "visible_tests": [
            {
                "name": 'Two digits "23"',
                "input": ["23"],
                "expected": ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"],
            },
            {"name": "Empty string", "input": [""], "expected": []},
            {"name": 'Single digit "2"', "input": ["2"], "expected": ["a", "b", "c"]},
        ],
        "hidden_tests": [
            {"name": 'Four-letter digit "7"', "input": ["7"], "expected": ["p", "q", "r", "s"]},
            {"name": 'Four-letter digit "9"', "input": ["9"], "expected": ["w", "x", "y", "z"]},
            {
                "name": 'Repeated digit "22"',
                "input": ["22"],
                "expected": ["aa", "ab", "ac", "ba", "bb", "bc", "ca", "cb", "cc"],
            },
            {
                "name": 'Four-letter pair "79"',
                "input": ["79"],
                "expected": [
                    "pw", "px", "py", "pz",
                    "qw", "qx", "qy", "qz",
                    "rw", "rx", "ry", "rz",
                    "sw", "sx", "sy", "sz",
                ],
            },
            {
                "name": 'Three digits "234"',
                "input": ["234"],
                "expected": [
                    "adg", "adh", "adi", "aeg", "aeh", "aei", "afg", "afh", "afi",
                    "bdg", "bdh", "bdi", "beg", "beh", "bei", "bfg", "bfh", "bfi",
                    "cdg", "cdh", "cdi", "ceg", "ceh", "cei", "cfg", "cfh", "cfi",
                ],
            },
        ],
        "hints": [
            "Handle the edge case `if not digits: return []` immediately so you do not accidentally return `['']`.",
            "Map each digit `'2'..'9'` to its corresponding string of 3 or 4 letters.",
            "Backtrack over `idx` from `0` to `len(digits)`: append each candidate letter to `path`, recurse on `idx + 1`, and pop; when `idx == len(digits)`, join `''.join(path)`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def letterCombinations(self, digits: str) -> list[str]:\n"
                "        if not digits:\n"
                "            return []\n"
                "        keypad = {\n"
                "            '2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl',\n"
                "            '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz',\n"
                "        }\n"
                "        res: list[str] = []\n"
                "        path: list[str] = []\n"
                "        n = len(digits)\n"
                "\n"
                "        def dfs(idx: int) -> None:\n"
                "            if idx == n:\n"
                "                res.append(''.join(path))\n"
                "                return\n"
                "            for ch in keypad[digits[idx]]:\n"
                "                path.append(ch)\n"
                "                dfs(idx + 1)\n"
                "                path.pop()\n"
                "\n"
                "        dfs(0)\n"
                "        return res\n"
            ),
            "time_complexity": "O(n * 4^n)",
            "space_complexity": "O(n) recursion stack",
            "explanation": (
                "Depth-first backtracking branches over the 3 or 4 letters of `digits[idx]` at each "
                "level, joining `path` into a string at depth `n`."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #79 N-Queens
    # ------------------------------------------------------------------
    {
        "id": 79,
        "slug": "n-queens",
        "title": "N-Queens",
        "act_slug": "backtracking",
        "order": 9,
        "difficulty": "Hard",
        "pattern_tags": ["Backtracking", "Constraint Propagation", "Hash Set"],
        "statement": (
            "The **n-queens** puzzle is the problem of placing `n` queens on an `n x n` chessboard "
            "such that no two queens attack each other (no two queens share the same row, column, or diagonal).\n\n"
            "Given an integer `n`, return all distinct solutions to the n-queens puzzle. Each solution "
            "is a list of `n` strings of length `n`, where `'Q'` represents a queen and `'.'` represents "
            "an empty square. You may return the solutions in any order."
        ),
        "examples": [
            {
                "input": "n = 4",
                "output": '[[".Q..","...Q","Q...","..Q."],["..Q.","Q...","...Q",".Q.."]]',
                "explanation": "There are exactly two distinct valid placements for 4 queens on a 4x4 board.",
            },
            {
                "input": "n = 1",
                "output": '[["Q"]]',
                "explanation": "A single queen occupies the only square.",
            },
        ],
        "constraints": [
            "1 <= n <= 9",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def solveNQueens(self, n: int) -> list[list[str]]:\n"
            "        pass\n"
        ),
        "method_name": "solveNQueens",
        "runner_type": "function",
        "comparison_mode": "unordered_list",
        "visible_tests": [
            {
                "name": "n = 4 (2 solutions)",
                "input": [4],
                "expected": [
                    [".Q..", "...Q", "Q...", "..Q."],
                    ["..Q.", "Q...", "...Q", ".Q.."],
                ],
            },
            {"name": "n = 1 (1 solution)", "input": [1], "expected": [["Q"]]},
        ],
        "hidden_tests": [
            {"name": "n = 2 (no solution)", "input": [2], "expected": []},
            {"name": "n = 3 (no solution)", "input": [3], "expected": []},
            {
                "name": "n = 5 (10 solutions)",
                "input": [5],
                "expected": [
                    ["Q....", "..Q..", "....Q", ".Q...", "...Q."],
                    ["Q....", "...Q.", ".Q...", "....Q", "..Q.."],
                    [".Q...", "...Q.", "Q....", "..Q..", "....Q"],
                    [".Q...", "....Q", "..Q..", "Q....", "...Q."],
                    ["..Q..", "Q....", "...Q.", ".Q...", "....Q"],
                    ["..Q..", "....Q", ".Q...", "...Q.", "Q...."],
                    ["...Q.", "Q....", "..Q..", "....Q", ".Q..."],
                    ["...Q.", ".Q...", "....Q", "..Q..", "Q...."],
                    ["....Q", ".Q...", "...Q.", "Q....", "..Q.."],
                    ["....Q", "..Q..", "Q....", "...Q.", ".Q..."],
                ],
            },
            {
                "name": "n = 6 (4 solutions)",
                "input": [6],
                "expected": [
                    [".Q....", "...Q..", ".....Q", "Q.....", "..Q...", "....Q."],
                    ["..Q...", ".....Q", ".Q....", "....Q.", "Q.....", "...Q.."],
                    ["...Q..", "Q.....", "....Q.", ".Q....", ".....Q", "..Q..."],
                    ["....Q.", "..Q...", "Q.....", ".....Q", "...Q..", ".Q...."],
                ],
            },
            {
                "name": "n = 7 (40 solutions)",
                "input": [7],
                "expected": [
                    ["Q......", "..Q....", "....Q..", "......Q", ".Q.....", "...Q...", ".....Q."],
                    ["Q......", "...Q...", "......Q", "..Q....", ".....Q.", ".Q.....", "....Q.."],
                    ["Q......", "....Q..", ".Q.....", ".....Q.", "..Q....", "......Q", "...Q..."],
                    ["Q......", ".....Q.", "...Q...", ".Q.....", "......Q", "....Q..", "..Q...."],
                    [".Q.....", "...Q...", "Q......", "......Q", "....Q..", "..Q....", ".....Q."],
                    [".Q.....", "...Q...", ".....Q.", "Q......", "..Q....", "....Q..", "......Q"],
                    [".Q.....", "....Q..", "Q......", "...Q...", "......Q", "..Q....", ".....Q."],
                    [".Q.....", "....Q..", "..Q....", "Q......", "......Q", "...Q...", ".....Q."],
                    [".Q.....", "....Q..", "......Q", "...Q...", "Q......", "..Q....", ".....Q."],
                    [".Q.....", ".....Q.", "..Q....", "......Q", "...Q...", "Q......", "....Q.."],
                    [".Q.....", "......Q", "....Q..", "..Q....", "Q......", ".....Q.", "...Q..."],
                    ["..Q....", "Q......", ".....Q.", ".Q.....", "....Q..", "......Q", "...Q..."],
                    ["..Q....", "Q......", ".....Q.", "...Q...", ".Q.....", "......Q", "....Q.."],
                    ["..Q....", "....Q..", "......Q", ".Q.....", "...Q...", ".....Q.", "Q......"],
                    ["..Q....", ".....Q.", ".Q.....", "....Q..", "Q......", "...Q...", "......Q"],
                    ["..Q....", "......Q", ".Q.....", "...Q...", ".....Q.", "Q......", "....Q.."],
                    ["..Q....", "......Q", "...Q...", "Q......", "....Q..", ".Q.....", ".....Q."],
                    ["...Q...", "Q......", "..Q....", ".....Q.", ".Q.....", "......Q", "....Q.."],
                    ["...Q...", "Q......", "....Q..", ".Q.....", ".....Q.", "..Q....", "......Q"],
                    ["...Q...", ".Q.....", "......Q", "....Q..", "..Q....", "Q......", ".....Q."],
                    ["...Q...", ".....Q.", "Q......", "..Q....", "....Q..", "......Q", ".Q....."],
                    ["...Q...", "......Q", "..Q....", ".....Q.", ".Q.....", "....Q..", "Q......"],
                    ["...Q...", "......Q", "....Q..", ".Q.....", ".....Q.", "Q......", "..Q...."],
                    ["....Q..", "Q......", "...Q...", "......Q", "..Q....", ".....Q.", ".Q....."],
                    ["....Q..", "Q......", ".....Q.", "...Q...", ".Q.....", "......Q", "..Q...."],
                    ["....Q..", ".Q.....", ".....Q.", "..Q....", "......Q", "...Q...", "Q......"],
                    ["....Q..", "..Q....", "Q......", ".....Q.", "...Q...", ".Q.....", "......Q"],
                    ["....Q..", "......Q", ".Q.....", "...Q...", ".....Q.", "Q......", "..Q...."],
                    ["....Q..", "......Q", ".Q.....", ".....Q.", "..Q....", "Q......", "...Q..."],
                    [".....Q.", "Q......", "..Q....", "....Q..", "......Q", ".Q.....", "...Q..."],
                    [".....Q.", ".Q.....", "....Q..", "Q......", "...Q...", "......Q", "..Q...."],
                    [".....Q.", "..Q....", "Q......", "...Q...", "......Q", "....Q..", ".Q....."],
                    [".....Q.", "..Q....", "....Q..", "......Q", "Q......", "...Q...", ".Q....."],
                    [".....Q.", "..Q....", "......Q", "...Q...", "Q......", "....Q..", ".Q....."],
                    [".....Q.", "...Q...", ".Q.....", "......Q", "....Q..", "..Q....", "Q......"],
                    [".....Q.", "...Q...", "......Q", "Q......", "..Q....", "....Q..", ".Q....."],
                    ["......Q", ".Q.....", "...Q...", ".....Q.", "Q......", "..Q....", "....Q.."],
                    ["......Q", "..Q....", ".....Q.", ".Q.....", "....Q..", "Q......", "...Q..."],
                    ["......Q", "...Q...", "Q......", "....Q..", ".Q.....", ".....Q.", "..Q...."],
                    ["......Q", "....Q..", "..Q....", "Q......", ".....Q.", "...Q...", ".Q....."],
                ],
            },
        ],
        "hints": [
            "Place exactly one queen per row `r = 0..n-1` so row conflicts are impossible by construction.",
            "Identify the two diagonal families algebraically: every cell on the same main diagonal (`\\`) shares `r - c`, and every cell on the same anti-diagonal (`/`) shares `r + c`.",
            "Maintain three O(1) sets: `cols`, `diag1` (`r - c`), and `diag2` (`r + c`). Try every safe column `c` in row `r`, record `queens[r] = c`, recurse on `r + 1`, and undo on backtrack.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def solveNQueens(self, n: int) -> list[list[str]]:\n"
                "        res: list[list[str]] = []\n"
                "        cols: set[int] = set()\n"
                "        diag1: set[int] = set()  # r - c\n"
                "        diag2: set[int] = set()  # r + c\n"
                "        placement: list[int] = []\n"
                "\n"
                "        def dfs(r: int) -> None:\n"
                "            if r == n:\n"
                "                res.append(['.' * c + 'Q' + '.' * (n - 1 - c) for c in placement])\n"
                "                return\n"
                "            for c in range(n):\n"
                "                d1 = r - c\n"
                "                d2 = r + c\n"
                "                if c in cols or d1 in diag1 or d2 in diag2:\n"
                "                    continue\n"
                "                cols.add(c)\n"
                "                diag1.add(d1)\n"
                "                diag2.add(d2)\n"
                "                placement.append(c)\n"
                "                dfs(r + 1)\n"
                "                placement.pop()\n"
                "                cols.remove(c)\n"
                "                diag1.remove(d1)\n"
                "                diag2.remove(d2)\n"
                "\n"
                "        dfs(0)\n"
                "        return res\n"
            ),
            "time_complexity": "O(n!)",
            "space_complexity": "O(n) auxiliary",
            "explanation": (
                "Row-by-row placement with O(1) `cols`, `r - c`, and `r + c` conflict sets checks every "
                "candidate square in constant time and formats board strings only upon reaching row `n`."
            ),
        },
    },
]
