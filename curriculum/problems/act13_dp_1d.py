from __future__ import annotations

from typing import Any

PROBLEMS: list[dict[str, Any]] = [
    # ------------------------------------------------------------------
    # #99 Climbing Stairs
    # ------------------------------------------------------------------
    {
        "id": 99,
        "slug": "climbing-stairs",
        "title": "Climbing Stairs",
        "act_slug": "1d-dp",
        "order": 1,
        "difficulty": "Easy",
        "pattern_tags": ["1-D DP", "Fibonacci", "Rolling State"],
        "statement": (
            "You are climbing a staircase that takes `n` steps to reach the top.\n\n"
            "Each time you can either climb `1` or `2` steps. In how many distinct ways can you "
            "climb to the top?"
        ),
        "examples": [
            {
                "input": "n = 2",
                "output": "2",
                "explanation": "Two ways: (1 + 1) or (2).",
            },
            {
                "input": "n = 3",
                "output": "3",
                "explanation": "Three ways: (1 + 1 + 1), (1 + 2), or (2 + 1).",
            },
        ],
        "constraints": [
            "1 <= n <= 45",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def climbStairs(self, n: int) -> int:\n"
            "        pass\n"
        ),
        "method_name": "climbStairs",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Two steps", "input": [2], "expected": 2},
            {"name": "Three steps", "input": [3], "expected": 3},
        ],
        "hidden_tests": [
            {"name": "Single step", "input": [1], "expected": 1},
            {"name": "Four steps", "input": [4], "expected": 5},
            {"name": "Five steps", "input": [5], "expected": 8},
            {"name": "Ten steps", "input": [10], "expected": 89},
            {"name": "Twenty steps", "input": [20], "expected": 10946},
            {"name": "Maximum constraint n = 45", "input": [45], "expected": 1836311903},
        ],
        "hints": [
            "To land on step `i`, your final move came from either step `i - 1` (a 1-step hop) or step `i - 2` (a 2-step hop).",
            "This yields the recurrence `ways[i] = ways[i - 1] + ways[i - 2]` with base cases `ways[1] = 1` and `ways[2] = 2`.",
            "Because each step depends only on the previous two counts, maintain two rolling variables `prev2, prev1` in O(1) space instead of an O(n) table.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def climbStairs(self, n: int) -> int:\n"
                "        if n <= 2:\n"
                "            return n\n"
                "        prev2, prev1 = 1, 2\n"
                "        for _ in range(3, n + 1):\n"
                "            prev2, prev1 = prev1, prev2 + prev1\n"
                "        return prev1\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(1)",
            "explanation": (
                "Every valid path to step `i` ends with either a 1-step move from `i - 1` or a 2-step "
                "move from `i - 2`. Rolling two integers computes the Fibonacci recurrence in O(n) time "
                "and O(1) auxiliary space."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #100 Min Cost Climbing Stairs
    # ------------------------------------------------------------------
    {
        "id": 100,
        "slug": "min-cost-climbing-stairs",
        "title": "Min Cost Climbing Stairs",
        "act_slug": "1d-dp",
        "order": 2,
        "difficulty": "Easy",
        "pattern_tags": ["1-D DP", "Rolling State"],
        "statement": (
            "You are given an integer array `cost` where `cost[i]` is the cost of the `i`-th step on a "
            "staircase. Once you pay the cost for a step, you can climb either `1` or `2` steps.\n\n"
            "You may start at index `0` or index `1`. Return the **minimum cost** to reach the top of "
            "the floor (one position past the last index `len(cost) - 1`)."
        ),
        "examples": [
            {
                "input": "cost = [10, 15, 20]",
                "output": "15",
                "explanation": "Start at index 1, pay 15, and jump two steps directly to the top.",
            },
            {
                "input": "cost = [1, 100, 1, 1, 1, 100, 1, 1, 100, 1]",
                "output": "6",
                "explanation": "Step on indices 0 -> 2 -> 4 -> 6 -> 7 -> 9 -> top for total cost 6.",
            },
        ],
        "constraints": [
            "2 <= len(cost) <= 1000",
            "0 <= cost[i] <= 999",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def minCostClimbingStairs(self, cost: list[int]) -> int:\n"
            "        pass\n"
        ),
        "method_name": "minCostClimbingStairs",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Three-step staircase", "input": [[10, 15, 20]], "expected": 15},
            {
                "name": "Skip high-cost steps",
                "input": [[1, 100, 1, 1, 1, 100, 1, 1, 100, 1]],
                "expected": 6,
            },
        ],
        "hidden_tests": [
            {"name": "Two steps choose cheaper", "input": [[10, 5]], "expected": 5},
            {"name": "Two steps equal cost", "input": [[7, 7]], "expected": 7},
            {"name": "All zero costs", "input": [[0, 0, 0, 0, 0]], "expected": 0},
            {"name": "Strictly increasing costs", "input": [[1, 2, 3, 4, 5, 6]], "expected": 9},
            {"name": "Strictly decreasing costs", "input": [[6, 5, 4, 3, 2, 1]], "expected": 9},
            {"name": "Alternating zero and max costs", "input": [[999, 0, 999, 0, 999, 0]], "expected": 0},
        ],
        "hints": [
            "Define `dp[i]` as the minimum cost to arrive at position `i` before paying `cost[i]`. The top of the floor is position `n = len(cost)`.",
            "Since you can start at index 0 or 1 for free, `dp[0] = 0` and `dp[1] = 0`. For `i >= 2`, `dp[i] = min(dp[i - 1] + cost[i - 1], dp[i - 2] + cost[i - 2])`.",
            "Compress `dp` into two rolling integers `prev2, prev1 = 0, 0` updated from `i = 2` through `n`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def minCostClimbingStairs(self, cost: list[int]) -> int:\n"
                "        prev2, prev1 = 0, 0\n"
                "        for i in range(2, len(cost) + 1):\n"
                "            cur = min(prev1 + cost[i - 1], prev2 + cost[i - 2])\n"
                "            prev2, prev1 = prev1, cur\n"
                "        return prev1\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(1)",
            "explanation": (
                "Position `i` is reached either from `i - 1` after paying `cost[i - 1]` or from `i - 2` "
                "after paying `cost[i - 2]`. Two rolling state variables track the minimum arrival cost "
                "up to index `n` in O(n) time and O(1) space."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #101 House Robber
    # ------------------------------------------------------------------
    {
        "id": 101,
        "slug": "house-robber",
        "title": "House Robber",
        "act_slug": "1d-dp",
        "order": 3,
        "difficulty": "Medium",
        "pattern_tags": ["1-D DP", "Rolling State"],
        "statement": (
            "You are a professional robber planning to rob houses along a street. Each house has a "
            "certain amount of money stashed, represented by a non-negative integer array `nums`.\n\n"
            "Adjacent houses have connected security systems that automatically alert the police if "
            "two adjacent houses are broken into on the same night.\n\n"
            "Return the **maximum amount of money** you can rob tonight without alerting the police."
        ),
        "examples": [
            {
                "input": "nums = [1, 2, 3, 1]",
                "output": "4",
                "explanation": "Rob house 0 (1) and house 2 (3) for total 1 + 3 = 4.",
            },
            {
                "input": "nums = [2, 7, 9, 3, 1]",
                "output": "12",
                "explanation": "Rob houses 0 (2), 2 (9), and 4 (1) for total 2 + 9 + 1 = 12.",
            },
        ],
        "constraints": [
            "1 <= len(nums) <= 100",
            "0 <= nums[i] <= 400",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def rob(self, nums: list[int]) -> int:\n"
            "        pass\n"
        ),
        "method_name": "rob",
        "runner_type": "function",
        "comparison_mode": "exact",
        "stress_test_code": (
            "def generate_stress_tests():\n"
            "    # Defeats exponential 2^n recursion while running < 5ms for O(n) DP\n"
            "    nums = [(i * 37 + 13) % 401 for i in range(100)]\n"
            "    prev2 = prev1 = 0\n"
            "    for x in nums:\n"
            "        prev2, prev1 = prev1, max(prev1, prev2 + x)\n"
            "    return [\n"
            "        {\n"
            "            'name': 'Stress 100-house DP (defeats 2^n recursion)',\n"
            "            'input': [nums],\n"
            "            'expected': prev1,\n"
            "        }\n"
            "    ]\n"
        ),
        "visible_tests": [
            {"name": "Skip middle house", "input": [[1, 2, 3, 1]], "expected": 4},
            {"name": "Five houses", "input": [[2, 7, 9, 3, 1]], "expected": 12},
        ],
        "hidden_tests": [
            {"name": "Single house", "input": [[9]], "expected": 9},
            {"name": "Two houses pick larger", "input": [[5, 12]], "expected": 12},
            {"name": "Two consecutive skips optimal", "input": [[2, 1, 1, 2]], "expected": 4},
            {"name": "All zeros", "input": [[0, 0, 0, 0]], "expected": 0},
            {"name": "All equal odd count", "input": [[5, 5, 5, 5, 5]], "expected": 15},
            {"name": "All equal even count", "input": [[5, 5, 5, 5]], "expected": 10},
            {"name": "Alternating peaks", "input": [[10, 1, 1, 10, 1, 1, 10]], "expected": 30},
        ],
        "hints": [
            "At house `i`, you have two choices: skip it (keeping the best total through `i - 1`) or rob it (adding `nums[i]` to the best total through `i - 2`).",
            "Notice that sometimes skipping TWO adjacent houses is optimal (e.g., `[2, 1, 1, 2]` -> `2 + 2 = 4`), which the recurrence `dp[i] = max(dp[i - 1], dp[i - 2] + nums[i])` handles automatically.",
            "Compress the DP table to two scalars `prev2, prev1 = 0, 0` and update `prev2, prev1 = prev1, max(prev1, prev2 + x)` for every `x` in `nums`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def rob(self, nums: list[int]) -> int:\n"
                "        prev2, prev1 = 0, 0\n"
                "        for x in nums:\n"
                "            prev2, prev1 = prev1, max(prev1, prev2 + x)\n"
                "        return prev1\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(1)",
            "explanation": (
                "At each house `x`, `prev1` represents the best total ending at or before the prior house, "
                "and `prev2` represents the best total ending at least two houses earlier. Taking "
                "`max(prev1, prev2 + x)` solves the recurrence in O(n) time and O(1) space."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #102 House Robber II
    # ------------------------------------------------------------------
    {
        "id": 102,
        "slug": "house-robber-ii",
        "title": "House Robber II",
        "act_slug": "1d-dp",
        "order": 4,
        "difficulty": "Medium",
        "pattern_tags": ["1-D DP", "Circular Array", "Rolling State"],
        "statement": (
            "You are planning to rob houses arranged in a **circle**, meaning the first house is "
            "adjacent to the last house. Each house contains `nums[i]` money, and adjacent houses "
            "cannot be robbed on the same night.\n\n"
            "Return the **maximum amount of money** you can rob tonight without alerting the police."
        ),
        "examples": [
            {
                "input": "nums = [2, 3, 2]",
                "output": "3",
                "explanation": "House 0 and house 2 are adjacent in the circle, so you can only rob house 1 (3).",
            },
            {
                "input": "nums = [1, 2, 3, 1]",
                "output": "4",
                "explanation": "Rob house 0 (1) and house 2 (3) for total 4.",
            },
            {
                "input": "nums = [1, 2, 3]",
                "output": "3",
                "explanation": "Any pair of houses is adjacent in a 3-house circle; rob house 2 (3).",
            },
        ],
        "constraints": [
            "1 <= len(nums) <= 100",
            "0 <= nums[i] <= 1000",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def rob(self, nums: list[int]) -> int:\n"
            "        pass\n"
        ),
        "method_name": "rob",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Circle of 3", "input": [[2, 3, 2]], "expected": 3},
            {"name": "Circle of 4", "input": [[1, 2, 3, 1]], "expected": 4},
            {"name": "Ascending triple", "input": [[1, 2, 3]], "expected": 3},
        ],
        "hidden_tests": [
            {"name": "Single house edge case", "input": [[7]], "expected": 7},
            {"name": "Two houses pick max", "input": [[4, 9]], "expected": 9},
            {"name": "All zeros", "input": [[0, 0, 0]], "expected": 0},
            {"name": "First and last are largest", "input": [[200, 3, 140, 20, 10]], "expected": 340},
            {"name": "Optimal excludes house 0", "input": [[1, 3, 1, 3, 100]], "expected": 103},
            {"name": "Odd length equal values", "input": [[10, 10, 10, 10, 10]], "expected": 20},
            {"name": "Even length equal values", "input": [[10, 10, 10, 10]], "expected": 20},
        ],
        "hints": [
            "Because house `0` and house `n - 1` are adjacent, no valid solution can rob both of them simultaneously.",
            "Decompose the circular problem into two linear House Robber subproblems: one over `nums[0..n-2]` (excluding the last house) and one over `nums[1..n-1]` (excluding the first house).",
            "Handle `len(nums) == 1` separately first (returning `nums[0]`), then return `max(rob_linear(0, n - 1), rob_linear(1, n))`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def rob(self, nums: list[int]) -> int:\n"
                "        if len(nums) == 1:\n"
                "            return nums[0]\n"
                "\n"
                "        def rob_range(lo: int, hi: int) -> int:\n"
                "            prev2, prev1 = 0, 0\n"
                "            for i in range(lo, hi):\n"
                "                prev2, prev1 = prev1, max(prev1, prev2 + nums[i])\n"
                "            return prev1\n"
                "\n"
                "        return max(rob_range(0, len(nums) - 1), rob_range(1, len(nums)))\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(1)",
            "explanation": (
                "Excluding either the last house or the first house breaks the cycle while covering every "
                "valid circular selection when `n >= 2`. Running index-bounded linear DP avoids slicing "
                "copies and keeps auxiliary space at O(1)."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #103 Longest Palindromic Substring
    # ------------------------------------------------------------------
    {
        "id": 103,
        "slug": "longest-palindromic-substring",
        "title": "Longest Palindromic Substring",
        "act_slug": "1d-dp",
        "order": 5,
        "difficulty": "Medium",
        "pattern_tags": ["1-D DP", "Expand Around Center", "String"],
        "statement": (
            "Given a string `s`, return the **longest palindromic substring** in `s`.\n\n"
            "If multiple palindromic substrings share the maximum length, you may return any one of them."
        ),
        "examples": [
            {
                "input": 's = "babad"',
                "output": '"bab"',
                "explanation": 'Both "bab" and "aba" are valid palindromic substrings of maximum length 3.',
            },
            {
                "input": 's = "cbbd"',
                "output": '"bb"',
                "explanation": 'The longest palindrome is the even-length substring "bb".',
            },
        ],
        "constraints": [
            "1 <= len(s) <= 1000",
            "`s` consists of only digits and English letters.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def longestPalindrome(self, s: str) -> str:\n"
            "        pass\n"
        ),
        "method_name": "longestPalindrome",
        "runner_type": "custom_validator",
        "comparison_mode": "exact",
        "validator_code": (
            "def validate(user_module, test_input, expected):\n"
            "    sol_cls = getattr(user_module, 'Solution', None)\n"
            "    if sol_cls is None:\n"
            "        return False, None, \"Class 'Solution' is not defined.\"\n"
            "    sol = sol_cls()\n"
            "    if not hasattr(sol, 'longestPalindrome'):\n"
            "        return False, None, \"Solution has no method 'longestPalindrome'.\"\n"
            "    if not isinstance(test_input, list) or len(test_input) != 1 or not isinstance(test_input[0], str):\n"
            "        return False, None, 'Custom input must be a 1-element list [s] containing a string.'\n"
            "    s = test_input[0]\n"
            "    actual = sol.longestPalindrome(s)\n"
            "    if not isinstance(actual, str):\n"
            "        return False, actual, f'Expected str return value, got {type(actual).__name__}'\n"
            "    if actual not in s:\n"
            "        return False, actual, f'Returned value {actual!r} is not a substring of input.'\n"
            "    if actual != actual[::-1]:\n"
            "        return False, actual, f'Returned substring {actual!r} is not a palindrome.'\n"
            "    if expected is None:\n"
            "        return True, actual, None\n"
            "    target_len = len(expected) if isinstance(expected, str) else int(expected)\n"
            "    if len(actual) != target_len:\n"
            "        return False, actual, f'Expected palindrome of length {target_len}, got {actual!r} (length {len(actual)}).'\n"
            "    return True, actual, None\n"
        ),
        "visible_tests": [
            {"name": "Odd-length tie (bab or aba)", "input": ["babad"], "expected": "bab"},
            {"name": "Even-length center", "input": ["cbbd"], "expected": "bb"},
        ],
        "hidden_tests": [
            {"name": "Single character", "input": ["a"], "expected": "a"},
            {"name": "Two distinct characters", "input": ["ac"], "expected": "a"},
            {"name": "Entire string is odd palindrome", "input": ["racecar"], "expected": "racecar"},
            {"name": "Entire string is even palindrome", "input": ["abba"], "expected": "abba"},
            {"name": "All identical characters", "input": ["aaaaaa"], "expected": "aaaaaa"},
            {"name": "Palindrome at trailing edge", "input": ["xyz12321"], "expected": "12321"},
            {"name": "Mixed case and digits", "input": ["AaBbA9999"], "expected": "9999"},
        ],
        "hints": [
            "Every palindrome mirrors around its center. There are `2n - 1` possible centers: `n` single-character centers `(i, i)` for odd lengths and `n - 1` gap centers `(i, i + 1)` for even lengths.",
            "Write a helper `expand(l, r)` that expands outward while `l >= 0 and r < len(s) and s[l] == s[r]`, returning the valid bounds `(l + 1, r)`.",
            "Track only the best `(start, end)` indices instead of slicing inside the inner loop, and slice `s[start:end]` once at the end.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def longestPalindrome(self, s: str) -> str:\n"
                "        n = len(s)\n"
                "        best_l, best_r = 0, 1\n"
                "\n"
                "        def expand(l: int, r: int) -> None:\n"
                "            nonlocal best_l, best_r\n"
                "            while l >= 0 and r < n and s[l] == s[r]:\n"
                "                l -= 1\n"
                "                r += 1\n"
                "            if r - (l + 1) > best_r - best_l:\n"
                "                best_l, best_r = l + 1, r\n"
                "\n"
                "        for i in range(n):\n"
                "            expand(i, i)\n"
                "            expand(i, i + 1)\n"
                "        return s[best_l:best_r]\n"
            ),
            "time_complexity": "O(n^2)",
            "space_complexity": "O(1)",
            "explanation": (
                "Expanding outward from every odd center `(i, i)` and even center `(i, i + 1)` checks "
                "all maximal palindromes in O(n^2) worst-case time while tracking only two integer bounds "
                "in O(1) auxiliary space."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #104 Palindromic Substrings
    # ------------------------------------------------------------------
    {
        "id": 104,
        "slug": "palindromic-substrings",
        "title": "Palindromic Substrings",
        "act_slug": "1d-dp",
        "order": 6,
        "difficulty": "Medium",
        "pattern_tags": ["1-D DP", "Expand Around Center", "String"],
        "statement": (
            "Given a string `s`, return the **number of palindromic substrings** in it.\n\n"
            "Substrings with different start or end indices are counted as distinct substrings even if "
            "they consist of the same characters."
        ),
        "examples": [
            {
                "input": 's = "abc"',
                "output": "3",
                "explanation": 'Three palindromic substrings: "a", "b", "c".',
            },
            {
                "input": 's = "aaa"',
                "output": "6",
                "explanation": 'Six palindromic substrings: "a", "a", "a", "aa", "aa", "aaa".',
            },
        ],
        "constraints": [
            "1 <= len(s) <= 1000",
            "`s` consists of lowercase English letters.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def countSubstrings(self, s: str) -> int:\n"
            "        pass\n"
        ),
        "method_name": "countSubstrings",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "All distinct characters", "input": ["abc"], "expected": 3},
            {"name": "Three identical characters", "input": ["aaa"], "expected": 6},
        ],
        "hidden_tests": [
            {"name": "Single character", "input": ["z"], "expected": 1},
            {"name": "Even palindrome", "input": ["abba"], "expected": 6},
            {"name": "Odd palindrome", "input": ["racecar"], "expected": 10},
            {"name": "Alternating characters", "input": ["ababa"], "expected": 9},
            {"name": "All identical length 5", "input": ["aaaaa"], "expected": 15},
            {"name": "Disjoint palindromic clusters", "input": ["aabcc"], "expected": 7},
        ],
        "hints": [
            "Every palindromic substring has a unique center `(i, i)` (odd length) or `(i, i + 1)` (even length).",
            "Expanding outward from a center increments the total count by 1 for each matching pair `s[l] == s[r]`.",
            "Sum the number of valid expansions over all `i` in `range(len(s))` for both `(i, i)` and `(i, i + 1)` in O(n^2) time and O(1) space.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def countSubstrings(self, s: str) -> int:\n"
                "        n = len(s)\n"
                "        total = 0\n"
                "\n"
                "        def expand(l: int, r: int) -> int:\n"
                "            count = 0\n"
                "            while l >= 0 and r < n and s[l] == s[r]:\n"
                "                count += 1\n"
                "                l -= 1\n"
                "                r += 1\n"
                "            return count\n"
                "\n"
                "        for i in range(n):\n"
                "            total += expand(i, i) + expand(i, i + 1)\n"
                "        return total\n"
            ),
            "time_complexity": "O(n^2)",
            "space_complexity": "O(1)",
            "explanation": (
                "Each valid expansion step around an odd or even center corresponds bijectively to one "
                "palindromic substring, counting all of them in O(n^2) time and O(1) extra space."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #105 Decode Ways
    # ------------------------------------------------------------------
    {
        "id": 105,
        "slug": "decode-ways",
        "title": "Decode Ways",
        "act_slug": "1d-dp",
        "order": 7,
        "difficulty": "Medium",
        "pattern_tags": ["1-D DP", "String", "Rolling State"],
        "statement": (
            "A message containing letters from `'A'` through `'Z'` can be encoded into digits using the "
            "mapping `'A' -> \"1\"`, `'B' -> \"2\"`, ..., `'Z' -> \"26\"`.\n\n"
            "Given a string `s` containing only digits, return the **number of ways** to decode it.\n\n"
            "Note that groupings like `\"06\"` are invalid because `'6'` cannot have a leading zero."
        ),
        "examples": [
            {
                "input": 's = "12"',
                "output": "2",
                "explanation": '"12" decodes as "AB" (1, 2) or "L" (12).',
            },
            {
                "input": 's = "226"',
                "output": "3",
                "explanation": '"226" decodes as "BZ" (2, 26), "VF" (22, 6), or "BBF" (2, 2, 6).',
            },
            {
                "input": 's = "06"',
                "output": "0",
                "explanation": 'Leading zero "0" has no valid mapping, so no valid decoding exists.',
            },
        ],
        "constraints": [
            "1 <= len(s) <= 100",
            "`s` contains only digits `'0'` through `'9'`.",
            "The answer fits in a 32-bit signed integer.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def numDecodings(self, s: str) -> int:\n"
            "        pass\n"
        ),
        "method_name": "numDecodings",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Two ways", "input": ["12"], "expected": 2},
            {"name": "Three ways", "input": ["226"], "expected": 3},
            {"name": "Leading zero invalid", "input": ["06"], "expected": 0},
        ],
        "hidden_tests": [
            {"name": "Single zero invalid", "input": ["0"], "expected": 0},
            {"name": "Single valid digit", "input": ["7"], "expected": 1},
            {"name": "Forced 10 and 20 decodings", "input": ["1020"], "expected": 1},
            {"name": "Invalid 30 cannot decode", "input": ["1301"], "expected": 0},
            {"name": "Consecutive zeros invalid", "input": ["1001"], "expected": 0},
            {"name": "Boundary 26 valid vs 27 invalid", "input": ["2627"], "expected": 2},
            {"name": "All ones Fibonacci growth", "input": ["111111"], "expected": 13},
        ],
        "hints": [
            "Let `dp[i]` be the number of ways to decode the prefix `s[:i]`, with `dp[0] = 1` (the empty prefix has one way).",
            "When transitioning to `i` (character `s[i - 1]`): add `dp[i - 1]` if `s[i - 1] != '0'`, and add `dp[i - 2]` if `i >= 2` and `10 <= int(s[i - 2:i]) <= 26`.",
            "Only `dp[i - 2]` and `dp[i - 1]` are needed at step `i`, so compress to two rolling variables `prev2, prev1` in O(1) space.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def numDecodings(self, s: str) -> int:\n"
                "        if s[0] == '0':\n"
                "            return 0\n"
                "        prev2, prev1 = 1, 1\n"
                "        for i in range(1, len(s)):\n"
                "            cur = 0\n"
                "            if s[i] != '0':\n"
                "                cur += prev1\n"
                "            two_digit = int(s[i - 1 : i + 1])\n"
                "            if 10 <= two_digit <= 26:\n"
                "                cur += prev2\n"
                "            prev2, prev1 = prev1, cur\n"
                "        return prev1\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(1)",
            "explanation": (
                "Each digit either forms a valid 1-digit code (`'1'..'9'`) extending `prev1` or pairs "
                "with the prior digit to form a valid 2-digit code (`10..26`) extending `prev2`. "
                "Rolling two integers solves the DP in O(n) time and O(1) space."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #106 Coin Change
    # ------------------------------------------------------------------
    {
        "id": 106,
        "slug": "coin-change",
        "title": "Coin Change",
        "act_slug": "1d-dp",
        "order": 8,
        "difficulty": "Medium",
        "pattern_tags": ["1-D DP", "Unbounded Knapsack"],
        "statement": (
            "You are given an integer array `coins` representing coins of different denominations and "
            "an integer `amount` representing a total amount of money.\n\n"
            "Return the **fewest number of coins** that you need to make up that amount. If that amount "
            "cannot be made up by any combination of the coins, return `-1`.\n\n"
            "You may assume you have an infinite supply of each coin denomination."
        ),
        "examples": [
            {
                "input": "coins = [1, 2, 5], amount = 11",
                "output": "3",
                "explanation": "11 = 5 + 5 + 1 uses 3 coins.",
            },
            {
                "input": "coins = [2], amount = 3",
                "output": "-1",
                "explanation": "Odd amount 3 cannot be formed from 2-unit coins.",
            },
            {
                "input": "coins = [1], amount = 0",
                "output": "0",
                "explanation": "Zero amount requires zero coins.",
            },
        ],
        "constraints": [
            "1 <= len(coins) <= 12",
            "1 <= coins[i] <= 2^31 - 1",
            "0 <= amount <= 10^4",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def coinChange(self, coins: list[int], amount: int) -> int:\n"
            "        pass\n"
        ),
        "method_name": "coinChange",
        "runner_type": "function",
        "comparison_mode": "exact",
        "stress_test_code": (
            "def generate_stress_tests():\n"
            "    coins = [1, 3, 7, 13, 29, 53, 97]\n"
            "    amount = 3000\n"
            "    inf = amount + 1\n"
            "    dp = [inf] * (amount + 1)\n"
            "    dp[0] = 0\n"
            "    for c in coins:\n"
            "        for a in range(c, amount + 1):\n"
            "            if dp[a - c] + 1 < dp[a]:\n"
            "                dp[a] = dp[a - c] + 1\n"
            "    return [\n"
            "        {\n"
            "            'name': 'Stress amount=3000 with 7 denominations',\n"
            "            'input': [coins, amount],\n"
            "            'expected': dp[amount],\n"
            "        }\n"
            "    ]\n"
        ),
        "visible_tests": [
            {"name": "Standard denominations", "input": [[1, 2, 5], 11], "expected": 3},
            {"name": "Impossible amount", "input": [[2], 3], "expected": -1},
            {"name": "Zero amount", "input": [[1], 0], "expected": 0},
        ],
        "hidden_tests": [
            {"name": "Greedy counterexample [1,3,4] -> 6", "input": [[1, 3, 4], 6], "expected": 2},
            {"name": "Coin larger than amount", "input": [[5, 10], 3], "expected": -1},
            {"name": "Exact single coin match", "input": [[2, 5, 10], 10], "expected": 1},
            {"name": "Unsorted coins with large gap", "input": [[186, 419, 83, 408], 6249], "expected": 20},
            {"name": "Single unit coin", "input": [[1], 17], "expected": 17},
            {"name": "Only even coins for even amount", "input": [[2, 4, 6], 14], "expected": 3},
        ],
        "hints": [
            "Greedy largest-coin-first fails (e.g., `coins = [1, 3, 4]`, `amount = 6`: greedy picks `4 + 1 + 1` = 3 coins, but `3 + 3` = 2 coins).",
            "Define `dp[a]` as the minimum coins needed to form exact sum `a`, initialized to `amount + 1` (unreachable sentinel) with `dp[0] = 0`.",
            "For each coin `c` in `coins`, sweep `a` from `c` to `amount` and update `dp[a] = min(dp[a], dp[a - c] + 1)`. Return `-1` if `dp[amount] > amount`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def coinChange(self, coins: list[int], amount: int) -> int:\n"
                "        inf = amount + 1\n"
                "        dp = [inf] * (amount + 1)\n"
                "        dp[0] = 0\n"
                "        for c in coins:\n"
                "            if c > amount:\n"
                "                continue\n"
                "            for a in range(c, amount + 1):\n"
                "                cand = dp[a - c] + 1\n"
                "                if cand < dp[a]:\n"
                "                    dp[a] = cand\n"
                "        return -1 if dp[amount] == inf else dp[amount]\n"
            ),
            "time_complexity": "O(amount * len(coins))",
            "space_complexity": "O(amount)",
            "explanation": (
                "Bottom-up unbounded knapsack DP builds the minimum coin count for every sub-amount "
                "`0..amount`. Looping each coin `c` upward from `c` to `amount` permits unlimited reuse "
                "and skips coins exceeding `amount`."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #107 Maximum Product Subarray
    # ------------------------------------------------------------------
    {
        "id": 107,
        "slug": "maximum-product-subarray",
        "title": "Maximum Product Subarray",
        "act_slug": "1d-dp",
        "order": 9,
        "difficulty": "Medium",
        "pattern_tags": ["1-D DP", "Kadane Variant", "Array"],
        "statement": (
            "Given an integer array `nums`, find a contiguous non-empty subarray within the array "
            "that has the **largest product**, and return that product.\n\n"
            "The test cases are generated so that the answer fits in a 32-bit signed integer."
        ),
        "examples": [
            {
                "input": "nums = [2, 3, -2, 4]",
                "output": "6",
                "explanation": "Subarray [2, 3] has the largest product 6.",
            },
            {
                "input": "nums = [-2, 0, -1]",
                "output": "0",
                "explanation": "Subarray [0] gives product 0; [-2, -1] is not contiguous.",
            },
        ],
        "constraints": [
            "1 <= len(nums) <= 2 * 10^4",
            "-10 <= nums[i] <= 10",
            "The product of any prefix or suffix of `nums` fits in a 32-bit signed integer.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def maxProduct(self, nums: list[int]) -> int:\n"
            "        pass\n"
        ),
        "method_name": "maxProduct",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Positive prefix dominates", "input": [[2, 3, -2, 4]], "expected": 6},
            {"name": "Zero beats single negatives", "input": [[-2, 0, -1]], "expected": 0},
        ],
        "hidden_tests": [
            {"name": "Single negative element", "input": [[-5]], "expected": -5},
            {"name": "Two negatives flip positive", "input": [[-2, 3, -4]], "expected": 24},
            {"name": "Three negatives odd count", "input": [[-2, -3, -4]], "expected": 12},
            {"name": "Zeros partition array", "input": [[0, 2, 0, -3, -2, 0, 5]], "expected": 6},
            {"name": "All zeros", "input": [[0, 0, 0]], "expected": 0},
            {"name": "Suffix after negative wins", "input": [[-1, -2, -9, -6]], "expected": 108},
            {"name": "Ones and sign flips", "input": [[1, -1, 1, -1, 1]], "expected": 1},
        ],
        "hints": [
            "Unlike maximum sum, multiplying by a negative integer turns the smallest (most negative) product ending at `i - 1` into the largest positive product ending at `i`.",
            "Maintain both `cur_max` and `cur_min` representing the maximum and minimum subarray products ending at the current index.",
            "For each `x` in `nums[1:]`, compute `candidates = (x, cur_max * x, cur_min * x)`, assign `cur_max = max(candidates)`, `cur_min = min(candidates)`, and update `best = max(best, cur_max)`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def maxProduct(self, nums: list[int]) -> int:\n"
                "        cur_max = cur_min = best = nums[0]\n"
                "        for x in nums[1:]:\n"
                "            if x < 0:\n"
                "                cur_max, cur_min = cur_min, cur_max\n"
                "            cur_max = max(x, cur_max * x)\n"
                "            cur_min = min(x, cur_min * x)\n"
                "            if cur_max > best:\n"
                "                best = cur_max\n"
                "        return best\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(1)",
            "explanation": (
                "Swapping `cur_max` and `cur_min` whenever `x < 0` accounts for sign inversion cleanly, "
                "while `max(x, cur_max * x)` resets after zeros or unfavorable prefixes. This scans "
                "`nums` once in O(n) time and O(1) space."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #108 Word Break
    # ------------------------------------------------------------------
    {
        "id": 108,
        "slug": "word-break",
        "title": "Word Break",
        "act_slug": "1d-dp",
        "order": 10,
        "difficulty": "Medium",
        "pattern_tags": ["1-D DP", "String", "Hash Set"],
        "statement": (
            "Given a string `s` and a dictionary of strings `wordDict`, return `True` if `s` can be "
            "segmented into a space-separated sequence of one or more dictionary words.\n\n"
            "The same word in `wordDict` may be reused multiple times in the segmentation."
        ),
        "examples": [
            {
                "input": 's = "leetcode", wordDict = ["leet", "code"]',
                "output": "True",
                "explanation": '"leetcode" segments as "leet code".',
            },
            {
                "input": 's = "applepenapple", wordDict = ["apple", "pen"]',
                "output": "True",
                "explanation": '"applepenapple" segments as "apple pen apple" reusing "apple".',
            },
            {
                "input": 's = "catsandog", wordDict = ["cats", "dog", "sand", "and", "cat"]',
                "output": "False",
                "explanation": "No complete partition covers all characters without overlap.",
            },
        ],
        "constraints": [
            "1 <= len(s) <= 300",
            "1 <= len(wordDict) <= 1000",
            "1 <= len(wordDict[i]) <= 20",
            "`s` and `wordDict[i]` consist of only lowercase English letters.",
            "All strings in `wordDict` are unique.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def wordBreak(self, s: str, wordDict: list[str]) -> bool:\n"
            "        pass\n"
        ),
        "method_name": "wordBreak",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Basic two-word split", "input": ["leetcode", ["leet", "code"]], "expected": True},
            {"name": "Word reuse", "input": ["applepenapple", ["apple", "pen"]], "expected": True},
            {"name": "Overlapping prefix trap", "input": ["catsandog", ["cats", "dog", "sand", "and", "cat"]], "expected": False},
        ],
        "hidden_tests": [
            {"name": "Single char match", "input": ["a", ["a"]], "expected": True},
            {"name": "Single char mismatch", "input": ["a", ["b"]], "expected": False},
            {"name": "Prefix backtrack required", "input": ["cars", ["car", "ca", "rs"]], "expected": True},
            {"name": "Greedy longest prefix fails", "input": ["aaaaaaa", ["aaaa", "aaa"]], "expected": True},
            {"name": "Exponential backtracking trap (returns False)", "input": ["aaaaaaaaaaaaaaaaaaaab", ["a", "aa", "aaa", "aaaa", "aaaaa"]], "expected": False},
            {"name": "Word longer than s", "input": ["hi", ["hello", "hi"]], "expected": True},
        ],
        "hints": [
            "Define `dp[i]` as `True` if prefix `s[:i]` can be segmented into dictionary words, with base case `dp[0] = True`.",
            "For each position `i` from `1` to `len(s)`, `dp[i]` is `True` if there exists `j < i` with `dp[j]` True and `s[j:i]` in `word_set`.",
            "Bound the lookback length by `max_len = max(len(w) for w in wordDict)` (at most 20), reducing work to O(n * max_len^2).",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def wordBreak(self, s: str, wordDict: list[str]) -> bool:\n"
                "        word_set = set(wordDict)\n"
                "        max_len = max(len(w) for w in word_set)\n"
                "        n = len(s)\n"
                "        dp = [False] * (n + 1)\n"
                "        dp[0] = True\n"
                "        for i in range(1, n + 1):\n"
                "            start = max(0, i - max_len)\n"
                "            for j in range(i - 1, start - 1, -1):\n"
                "                if dp[j] and s[j:i] in word_set:\n"
                "                    dp[i] = True\n"
                "                    break\n"
                "        return dp[n]\n"
            ),
            "time_complexity": "O(n * L^2 + W)",
            "space_complexity": "O(n + W)",
            "explanation": (
                "Converting `wordDict` to a hash set and capping slice lengths by `L = max(len(w))` lets "
                "bottom-up DP evaluate each prefix `s[:i]` once, eliminating exponential re-exploration."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #109 Longest Increasing Subsequence
    # ------------------------------------------------------------------
    {
        "id": 109,
        "slug": "longest-increasing-subsequence",
        "title": "Longest Increasing Subsequence",
        "act_slug": "1d-dp",
        "order": 11,
        "difficulty": "Medium",
        "pattern_tags": ["1-D DP", "Binary Search", "Patience Sorting"],
        "statement": (
            "Given an integer array `nums`, return the length of the **longest strictly increasing "
            "subsequence**.\n\n"
            "A subsequence is derived from an array by deleting zero or more elements without changing "
            "the relative order of the remaining elements."
        ),
        "examples": [
            {
                "input": "nums = [10, 9, 2, 5, 3, 7, 101, 18]",
                "output": "4",
                "explanation": "One longest strictly increasing subsequence is [2, 3, 7, 101] of length 4.",
            },
            {
                "input": "nums = [0, 1, 0, 3, 2, 3]",
                "output": "4",
                "explanation": "Subsequence [0, 1, 2, 3] has length 4.",
            },
            {
                "input": "nums = [7, 7, 7, 7, 7, 7, 7]",
                "output": "1",
                "explanation": "Strict inequality forbids equal elements in the subsequence.",
            },
        ],
        "constraints": [
            "1 <= len(nums) <= 2500",
            "-10^4 <= nums[i] <= 10^4",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def lengthOfLIS(self, nums: list[int]) -> int:\n"
            "        pass\n"
        ),
        "method_name": "lengthOfLIS",
        "runner_type": "function",
        "comparison_mode": "exact",
        "stress_test_code": (
            "def generate_stress_tests():\n"
            "    import bisect\n"
            "    nums = [((i * 197 + 31) % 20001) - 10000 for i in range(2500)]\n"
            "    tails = []\n"
            "    for x in nums:\n"
            "        idx = bisect.bisect_left(tails, x)\n"
            "        if idx == len(tails):\n"
            "            tails.append(x)\n"
            "        else:\n"
            "            tails[idx] = x\n"
            "    return [\n"
            "        {\n"
            "            'name': 'Stress n=2500 (O(n log n) patience sorting)',\n"
            "            'input': [nums],\n"
            "            'expected': len(tails),\n"
            "        }\n"
            "    ]\n"
        ),
        "visible_tests": [
            {"name": "Classic mixed sequence", "input": [[10, 9, 2, 5, 3, 7, 101, 18]], "expected": 4},
            {"name": "Interleaved increasing runs", "input": [[0, 1, 0, 3, 2, 3]], "expected": 4},
            {"name": "All equal elements", "input": [[7, 7, 7, 7, 7, 7, 7]], "expected": 1},
        ],
        "hidden_tests": [
            {"name": "Single element", "input": [[42]], "expected": 1},
            {"name": "Strictly increasing", "input": [[-5, -2, 0, 3, 9]], "expected": 5},
            {"name": "Strictly decreasing", "input": [[9, 6, 3, 0, -4]], "expected": 1},
            {"name": "Negative values with ties", "input": [[-10, -5, -5, -1, 0, -2, 4]], "expected": 5},
            {"name": "Two competing increasing chains", "input": [[4, 10, 4, 3, 8, 9]], "expected": 3},
            {"name": "Tail replacement enables longer chain", "input": [[1, 3, 6, 7, 9, 4, 10, 5, 6]], "expected": 6},
        ],
        "hints": [
            "Standard O(n^2) DP stores `dp[i]` = length of the longest increasing subsequence ending at `i`, scanning all `j < i` with `nums[j] < nums[i]`.",
            "To achieve O(n log n), maintain an array `tails` where `tails[k]` holds the smallest possible tail value of any strictly increasing subsequence of length `k + 1`.",
            "Because `tails` stays strictly sorted, use `bisect.bisect_left(tails, x)` for each `x`: append if `idx == len(tails)`, otherwise overwrite `tails[idx] = x`. Return `len(tails)`.",
        ],
        "solution": {
            "code": (
                "import bisect\n"
                "\n"
                "class Solution:\n"
                "    def lengthOfLIS(self, nums: list[int]) -> int:\n"
                "        tails: list[int] = []\n"
                "        for x in nums:\n"
                "            idx = bisect.bisect_left(tails, x)\n"
                "            if idx == len(tails):\n"
                "                tails.append(x)\n"
                "            else:\n"
                "                tails[idx] = x\n"
                "        return len(tails)\n"
            ),
            "time_complexity": "O(n log n)",
            "space_complexity": "O(n)",
            "explanation": (
                "Patience sorting maintains the minimum possible ending value for every subsequence length. "
                "Using `bisect_left` enforces strict monotonicity (`<`) and finds the replacement slot in "
                "O(log n), yielding O(n log n) total time."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #110 Partition Equal Subset Sum
    # ------------------------------------------------------------------
    {
        "id": 110,
        "slug": "partition-equal-subset-sum",
        "title": "Partition Equal Subset Sum",
        "act_slug": "1d-dp",
        "order": 12,
        "difficulty": "Medium",
        "pattern_tags": ["1-D DP", "0/1 Knapsack", "Subset Sum"],
        "statement": (
            "Given an integer array `nums`, return `True` if you can partition the array into two "
            "subsets such that the sum of the elements in both subsets is **equal**, and `False` otherwise."
        ),
        "examples": [
            {
                "input": "nums = [1, 5, 11, 5]",
                "output": "True",
                "explanation": "The array partitions into [1, 5, 5] and [11], each summing to 11.",
            },
            {
                "input": "nums = [1, 2, 3, 5]",
                "output": "False",
                "explanation": "Total sum is 11 (odd), so equal integer subsets are impossible.",
            },
        ],
        "constraints": [
            "1 <= len(nums) <= 200",
            "1 <= nums[i] <= 100",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def canPartition(self, nums: list[int]) -> bool:\n"
            "        pass\n"
        ),
        "method_name": "canPartition",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Equal partition exists", "input": [[1, 5, 11, 5]], "expected": True},
            {"name": "Odd total sum impossible", "input": [[1, 2, 3, 5]], "expected": False},
        ],
        "hidden_tests": [
            {"name": "Single element cannot split", "input": [[2]], "expected": False},
            {"name": "Two equal elements", "input": [[4, 4]], "expected": True},
            {"name": "Even sum but no valid subset", "input": [[2, 2, 3, 5]], "expected": False},
            {"name": "0/1 reuse trap [1, 2, 5]", "input": [[1, 2, 5]], "expected": False},
            {"name": "Single dominant element equals rest", "input": [[1, 1, 1, 1, 4]], "expected": True},
            {"name": "Non-greedy combination required", "input": [[3, 3, 3, 4, 5]], "expected": True},
            {"name": "Larger even partition", "input": [[14, 9, 8, 4, 3, 2]], "expected": True},
        ],
        "hints": [
            "If `sum(nums)` is odd, return `False` immediately. Otherwise the problem reduces to checking whether any subset sums to `target = sum(nums) // 2`.",
            "Use a 1-D boolean array `dp` of length `target + 1` with `dp[0] = True`, or a Python bitmask `bits = 1` where bit `s` is 1 iff sum `s` is reachable.",
            "If using a boolean array, iterate `s` DOWNWARD from `target` to `x` so each element is used at most once (`dp[s] |= dp[s - x]`). With a bitmask, simply do `bits |= bits << x` and check `(bits >> target) & 1`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def canPartition(self, nums: list[int]) -> bool:\n"
                "        total = sum(nums)\n"
                "        if total % 2 != 0:\n"
                "            return False\n"
                "        target = total // 2\n"
                "        bits = 1\n"
                "        for x in nums:\n"
                "            bits |= bits << x\n"
                "            if (bits >> target) & 1:\n"
                "                return True\n"
                "        return bool((bits >> target) & 1)\n"
            ),
            "time_complexity": "O(n * target / W)",
            "space_complexity": "O(target / W)",
            "explanation": (
                "Bit `s` of integer `bits` tracks whether subset sum `s` is achievable using processed "
                "elements. Shifting `bits << x` and OR-ing transitions all sums simultaneously in word-level "
                "parallelism without ever reusing the same element twice."
            ),
        },
    },
]
