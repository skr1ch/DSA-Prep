from __future__ import annotations

from typing import Any

PROBLEMS: list[dict[str, Any]] = [
    # ------------------------------------------------------------------
    # #111 Unique Paths
    # ------------------------------------------------------------------
    {
        "id": 111,
        "slug": "unique-paths",
        "title": "Unique Paths",
        "act_slug": "2d-dp",
        "order": 1,
        "difficulty": "Medium",
        "pattern_tags": ["2-D DP", "Grid", "Combinatorics"],
        "statement": (
            "A robot starts at the top-left corner `(0, 0)` of an `m x n` grid and tries to reach the "
            "bottom-right corner `(m - 1, n - 1)`.\n\n"
            "The robot can only move either **down** or **right** at any point in time. Given the "
            "integers `m` and `n`, return the number of possible unique paths to reach the bottom-right corner."
        ),
        "examples": [
            {
                "input": "m = 3, n = 7",
                "output": "28",
                "explanation": "There are C(8, 2) = 28 distinct right/down paths.",
            },
            {
                "input": "m = 3, n = 2",
                "output": "3",
                "explanation": "Three paths: R->D->D, D->R->D, and D->D->R.",
            },
        ],
        "constraints": [
            "1 <= m, n <= 100",
            "Test cases guarantee the answer is at most 2 * 10^9.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def uniquePaths(self, m: int, n: int) -> int:\n"
            "        pass\n"
        ),
        "method_name": "uniquePaths",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "3x7 grid", "input": [3, 7], "expected": 28},
            {"name": "3x2 grid", "input": [3, 2], "expected": 3},
        ],
        "hidden_tests": [
            {"name": "1x1 single cell", "input": [1, 1], "expected": 1},
            {"name": "Single row", "input": [1, 10], "expected": 1},
            {"name": "Single column", "input": [10, 1], "expected": 1},
            {"name": "Square 4x4 grid", "input": [4, 4], "expected": 20},
            {"name": "Asymmetric 7x3 matches 3x7", "input": [7, 3], "expected": 28},
            {"name": "Large grid near bound", "input": [15, 15], "expected": 40116600},
        ],
        "hints": [
            "Every cell `(r, c)` can only be entered from above `(r - 1, c)` or from the left `(r, c - 1)`, so `dp[r][c] = dp[r - 1][c] + dp[r][c - 1]`.",
            "Every cell in the first row and first column has exactly `1` path.",
            "Compress the 2-D table into a single 1-D row `row = [1] * n` and update `row[c] += row[c - 1]` across `m - 1` rows.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def uniquePaths(self, m: int, n: int) -> int:\n"
                "        row = [1] * n\n"
                "        for _ in range(1, m):\n"
                "            for c in range(1, n):\n"
                "                row[c] += row[c - 1]\n"
                "        return row[-1]\n"
            ),
            "time_complexity": "O(m * n)",
            "space_complexity": "O(n)",
            "explanation": (
                "Row-by-row DP updates `row[c]` in place using its previous value (from above) plus "
                "`row[c - 1]` (already updated from the left), computing all grid counts in O(m * n) "
                "time and O(n) space."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #112 Longest Common Subsequence
    # ------------------------------------------------------------------
    {
        "id": 112,
        "slug": "longest-common-subsequence",
        "title": "Longest Common Subsequence",
        "act_slug": "2d-dp",
        "order": 2,
        "difficulty": "Medium",
        "pattern_tags": ["2-D DP", "String", "Subsequence"],
        "statement": (
            "Given two strings `text1` and `text2`, return the length of their **longest common "
            "subsequence**. If there is no common subsequence, return `0`.\n\n"
            "A subsequence of a string is a new string generated from the original string with zero or "
            "more characters deleted without changing the relative order of the remaining characters."
        ),
        "examples": [
            {
                "input": 'text1 = "abcde", text2 = "ace"',
                "output": "3",
                "explanation": 'The longest common subsequence is "ace" of length 3.',
            },
            {
                "input": 'text1 = "abc", text2 = "abc"',
                "output": "3",
                "explanation": 'The entire string "abc" matches.',
            },
            {
                "input": 'text1 = "abc", text2 = "def"',
                "output": "0",
                "explanation": "No characters are shared between the two strings.",
            },
        ],
        "constraints": [
            "1 <= len(text1), len(text2) <= 1000",
            "`text1` and `text2` consist of only lowercase English letters.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def longestCommonSubsequence(self, text1: str, text2: str) -> int:\n"
            "        pass\n"
        ),
        "method_name": "longestCommonSubsequence",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Subsequence ace", "input": ["abcde", "ace"], "expected": 3},
            {"name": "Identical strings", "input": ["abc", "abc"], "expected": 3},
            {"name": "Disjoint alphabets", "input": ["abc", "def"], "expected": 0},
        ],
        "hidden_tests": [
            {"name": "Single matching char", "input": ["a", "a"], "expected": 1},
            {"name": "Single non-matching char", "input": ["a", "b"], "expected": 0},
            {"name": "Reversed strings", "input": ["abcd", "dcba"], "expected": 1},
            {"name": "Repeated characters", "input": ["aaaaa", "aaa"], "expected": 3},
            {"name": "Interleaved optimal match", "input": ["ezupkr", "ubmrapg"], "expected": 2},
            {"name": "Longer classic pair", "input": ["oxcpqrsvwf", "shmtulqrypy"], "expected": 2},
        ],
        "hints": [
            "Define `dp[i][j]` as the LCS length of prefixes `text1[:i]` and `text2[:j]` (with `dp[0][*] = dp[*][0] = 0`).",
            "If `text1[i - 1] == text2[j - 1]`, both characters match: `dp[i][j] = 1 + dp[i - 1][j - 1]`. Otherwise, `dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])`.",
            "Keep only two rows `prev` and `cur` of length `min(m, n) + 1` to reduce space from O(m * n) to O(min(m, n)).",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def longestCommonSubsequence(self, text1: str, text2: str) -> int:\n"
                "        if len(text1) < len(text2):\n"
                "            text1, text2 = text2, text1\n"
                "        n = len(text2)\n"
                "        prev = [0] * (n + 1)\n"
                "        for c1 in text1:\n"
                "            cur = [0] * (n + 1)\n"
                "            for j, c2 in enumerate(text2, 1):\n"
                "                if c1 == c2:\n"
                "                    cur[j] = prev[j - 1] + 1\n"
                "                else:\n"
                "                    cur[j] = prev[j] if prev[j] >= cur[j - 1] else cur[j - 1]\n"
                "            prev = cur\n"
                "        return prev[n]\n"
            ),
            "time_complexity": "O(m * n)",
            "space_complexity": "O(min(m, n))",
            "explanation": (
                "Each DP row depends only on the immediately preceding row. Making `text2` the shorter "
                "string compresses space to O(min(m, n)) while maintaining O(m * n) runtime."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #113 Best Time to Buy and Sell Stock with Cooldown
    # ------------------------------------------------------------------
    {
        "id": 113,
        "slug": "best-time-to-buy-and-sell-stock-with-cooldown",
        "title": "Best Time to Buy and Sell Stock with Cooldown",
        "act_slug": "2d-dp",
        "order": 3,
        "difficulty": "Medium",
        "pattern_tags": ["2-D DP", "State Machine", "Rolling State"],
        "statement": (
            "You are given an array `prices` where `prices[i]` is the price of a given stock on day `i`.\n\n"
            "Find the **maximum profit** you can achieve. You may complete as many transactions as you "
            "like (buy one and sell one share multiple times) subject to two rules:\n"
            "- You cannot engage in multiple transactions simultaneously (you must sell before buying again).\n"
            "- After selling your stock, you cannot buy stock on the very next day (**1-day cooldown**)."
        ),
        "examples": [
            {
                "input": "prices = [1, 2, 3, 0, 2]",
                "output": "3",
                "explanation": "Transactions: buy at 1, sell at 2 (+1), cooldown on day 2, buy at 0, sell at 2 (+2) -> total 3.",
            },
            {
                "input": "prices = [1]",
                "output": "0",
                "explanation": "A single day permits no buy-then-sell transaction.",
            },
        ],
        "constraints": [
            "1 <= len(prices) <= 5000",
            "0 <= prices[i] <= 1000",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def maxProfit(self, prices: list[int]) -> int:\n"
            "        pass\n"
        ),
        "method_name": "maxProfit",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Two transactions with cooldown", "input": [[1, 2, 3, 0, 2]], "expected": 3},
            {"name": "Single day", "input": [[1]], "expected": 0},
        ],
        "hidden_tests": [
            {"name": "Strictly decreasing prices", "input": [[9, 7, 5, 3, 1]], "expected": 0},
            {"name": "Strictly increasing prices", "input": [[1, 2, 3, 4, 5]], "expected": 4},
            {"name": "Sell early to avoid bad cooldown", "input": [[1, 4, 2, 7]], "expected": 6},
            {"name": "Cooldown forces wait between two peaks", "input": [[6, 1, 3, 2, 4, 7]], "expected": 6},
            {"name": "Zero-priced stock", "input": [[0, 5, 0, 5]], "expected": 5},
            {"name": "Multiple waves", "input": [[2, 1, 4, 5, 2, 9, 7]], "expected": 10},
        ],
        "hints": [
            "Model each day with three mutually exclusive states: `held` (holding a share), `sold` (just sold today, entering cooldown tomorrow), and `rest` (not holding and free to buy).",
            "Transitions from day `i - 1` to day `i` with price `p`: `new_held = max(held, rest - p)`, `new_sold = held + p`, `new_rest = max(rest, sold)`.",
            "Initialize `held = -prices[0]`, `sold = 0`, `rest = 0` and return `max(sold, rest)` after processing all days.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def maxProfit(self, prices: list[int]) -> int:\n"
                "        held = -prices[0]\n"
                "        sold = 0\n"
                "        rest = 0\n"
                "        for p in prices[1:]:\n"
                "            prev_held, prev_sold, prev_rest = held, sold, rest\n"
                "            held = max(prev_held, prev_rest - p)\n"
                "            sold = prev_held + p\n"
                "            rest = max(prev_rest, prev_sold)\n"
                "        return max(sold, rest)\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(1)",
            "explanation": (
                "A 3-state finite state machine (`held`, `sold`, `rest`) encodes the cooldown invariant "
                "directly: you can only buy from `rest`, and selling transitions to `sold` before returning "
                "to `rest` one day later."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #114 Coin Change II
    # ------------------------------------------------------------------
    {
        "id": 114,
        "slug": "coin-change-ii",
        "title": "Coin Change II",
        "act_slug": "2d-dp",
        "order": 4,
        "difficulty": "Medium",
        "pattern_tags": ["2-D DP", "Unbounded Knapsack", "Combinations"],
        "statement": (
            "You are given an integer array `coins` representing distinct coin denominations and an "
            "integer `amount` representing a total amount of money.\n\n"
            "Return the **number of combinations** that make up that amount. If that amount cannot be "
            "made up by any combination of the coins, return `0`.\n\n"
            "You may assume you have an infinite number of each kind of coin, and the answer fits in a "
            "signed 32-bit integer."
        ),
        "examples": [
            {
                "input": "amount = 5, coins = [1, 2, 5]",
                "output": "4",
                "explanation": "Four combinations: 5, 2+2+1, 2+1+1+1, and 1+1+1+1+1.",
            },
            {
                "input": "amount = 3, coins = [2]",
                "output": "0",
                "explanation": "No combination of 2s sums to 3.",
            },
            {
                "input": "amount = 10, coins = [10]",
                "output": "1",
                "explanation": "Exactly one combination: a single 10-coin.",
            },
        ],
        "constraints": [
            "1 <= len(coins) <= 300",
            "1 <= coins[i] <= 5000",
            "All values of `coins` are unique.",
            "0 <= amount <= 5000",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def change(self, amount: int, coins: list[int]) -> int:\n"
            "        pass\n"
        ),
        "method_name": "change",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Four combinations for 5", "input": [5, [1, 2, 5]], "expected": 4},
            {"name": "Impossible odd amount", "input": [3, [2]], "expected": 0},
            {"name": "Exact single coin", "input": [10, [10]], "expected": 1},
        ],
        "hidden_tests": [
            {"name": "Zero amount has one empty combination", "input": [0, [1, 2, 5]], "expected": 1},
            {"name": "Order independence check (1+2 == 2+1)", "input": [3, [1, 2]], "expected": 2},
            {"name": "All coins exceed amount", "input": [4, [5, 7, 10]], "expected": 0},
            {"name": "Unsorted coins array", "input": [5, [5, 1, 2]], "expected": 4},
            {"name": "Medium amount with 4 coins", "input": [15, [1, 2, 5, 10]], "expected": 22},
            {"name": "Larger classic case", "input": [100, [1, 5, 10, 25]], "expected": 242},
        ],
        "hints": [
            "Be careful not to count permutations (`1 + 2` and `2 + 1` must be counted once, not twice).",
            "In 2-D DP `dp[i][a]` = combinations using the first `i` coins to make `a`, you either skip coin `i` (`dp[i-1][a]`) or use coin `i` at least once (`dp[i][a - coin]`).",
            "Compress to 1-D `dp = [0] * (amount + 1)` with `dp[0] = 1`: iterate `c` in `coins` as the OUTER loop and `a` from `c` to `amount` as the INNER loop (`dp[a] += dp[a - c]`).",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def change(self, amount: int, coins: list[int]) -> int:\n"
                "        dp = [0] * (amount + 1)\n"
                "        dp[0] = 1\n"
                "        for c in coins:\n"
                "            for a in range(c, amount + 1):\n"
                "                dp[a] += dp[a - c]\n"
                "        return dp[amount]\n"
            ),
            "time_complexity": "O(len(coins) * amount)",
            "space_complexity": "O(amount)",
            "explanation": (
                "Iterating coins in the outer loop enforces a canonical coin ordering so each multiset is "
                "counted once, while sweeping `a` upward permits unlimited copies of each coin."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #115 Target Sum
    # ------------------------------------------------------------------
    {
        "id": 115,
        "slug": "target-sum",
        "title": "Target Sum",
        "act_slug": "2d-dp",
        "order": 5,
        "difficulty": "Medium",
        "pattern_tags": ["2-D DP", "0/1 Knapsack", "Subset Sum"],
        "statement": (
            "You are given an integer array `nums` and an integer `target`.\n\n"
            "You want to build an expression out of `nums` by adding one of the symbols `'+'` or `'-'` "
            "before each integer in `nums` and then concatenating all integers.\n\n"
            "Return the number of different expressions that evaluate to `target`."
        ),
        "examples": [
            {
                "input": "nums = [1, 1, 1, 1, 1], target = 3",
                "output": "5",
                "explanation": "Choose any 1 of the 5 ones to be negative and the remaining 4 positive -> 5 ways.",
            },
            {
                "input": "nums = [1], target = 1",
                "output": "1",
                "explanation": "Only '+1' evaluates to 1.",
            },
        ],
        "constraints": [
            "1 <= len(nums) <= 20",
            "0 <= nums[i] <= 1000",
            "0 <= sum(nums) <= 1000",
            "-1000 <= target <= 1000",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def findTargetSumWays(self, nums: list[int], target: int) -> int:\n"
            "        pass\n"
        ),
        "method_name": "findTargetSumWays",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Five ones summing to 3", "input": [[1, 1, 1, 1, 1], 3], "expected": 5},
            {"name": "Single matching element", "input": [[1], 1], "expected": 1},
        ],
        "hidden_tests": [
            {"name": "Single zero has +0 and -0", "input": [[0], 0], "expected": 2},
            {"name": "Multiple zeros double count", "input": [[0, 0, 0, 1], 1], "expected": 8},
            {"name": "Negative target achievable", "input": [[1, 2, 3], -6], "expected": 1},
            {"name": "Parity mismatch impossible", "input": [[1, 2, 3], 1], "expected": 0},
            {"name": "Target exceeds total sum", "input": [[2, 3, 5], 12], "expected": 0},
            {"name": "Mixed integers with multiple solutions", "input": [[1, 2, 1, 2, 1], 3], "expected": 5},
        ],
        "hints": [
            "Partition `nums` into positive-signed subset `P` and negative-signed subset `N`: `sum(P) - sum(N) = target` and `sum(P) + sum(N) = total`.",
            "Adding those two equations yields `sum(P) = (total + target) / 2`. If `abs(target) > total` or `(total + target)` is odd, no valid assignment exists.",
            "Count subsets of `nums` summing to `pos = (total + target) // 2` using 0/1 subset-sum DP (`s` iterating DOWNWARD from `pos` to `x`, which also handles `x == 0` automatically by doubling `dp[s]`).",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def findTargetSumWays(self, nums: list[int], target: int) -> int:\n"
                "        total = sum(nums)\n"
                "        if abs(target) > total or (total + target) % 2 != 0:\n"
                "            return 0\n"
                "        pos = (total + target) // 2\n"
                "        dp = [0] * (pos + 1)\n"
                "        dp[0] = 1\n"
                "        for x in nums:\n"
                "            for s in range(pos, x - 1, -1):\n"
                "                dp[s] += dp[s - x]\n"
                "        return dp[pos]\n"
            ),
            "time_complexity": "O(n * sum(nums))",
            "space_complexity": "O(sum(nums))",
            "explanation": (
                "Algebraically reducing `sum(P) - sum(N) = target` to `sum(P) = (total + target) // 2` "
                "transforms Target Sum into a standard 0/1 subset-sum count. Iterating `s` downward handles "
                "zero entries naturally because `dp[s] += dp[s]` doubles counts for `+0` and `-0`."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #116 Interleaving String
    # ------------------------------------------------------------------
    {
        "id": 116,
        "slug": "interleaving-string",
        "title": "Interleaving String",
        "act_slug": "2d-dp",
        "order": 6,
        "difficulty": "Medium",
        "pattern_tags": ["2-D DP", "String"],
        "statement": (
            "Given strings `s1`, `s2`, and `s3`, determine whether `s3` is formed by an **interleaving** "
            "of `s1` and `s2`.\n\n"
            "An interleaving of two strings preserves the left-to-right relative order of characters "
            "from `s1` and from `s2`, alternating chunks from each string to produce `s3`."
        ),
        "examples": [
            {
                "input": 's1 = "aabcc", s2 = "dbbca", s3 = "aadbbcbcac"',
                "output": "True",
                "explanation": 'Interleaving "aa"+"bc"+"c" with "dbbc"+"a" produces "aadbbcbcac".',
            },
            {
                "input": 's1 = "aabcc", s2 = "dbbca", s3 = "aadbbbaccc"',
                "output": "False",
                "explanation": "No order-preserving interleaving matches s3.",
            },
            {
                "input": 's1 = "", s2 = "", s3 = ""',
                "output": "True",
                "explanation": "Empty strings interleave trivially into the empty string.",
            },
        ],
        "constraints": [
            "0 <= len(s1), len(s2) <= 100",
            "0 <= len(s3) <= 200",
            "`s1`, `s2`, and `s3` consist of lowercase English letters.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:\n"
            "        pass\n"
        ),
        "method_name": "isInterleave",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Valid interleaving", "input": ["aabcc", "dbbca", "aadbbcbcac"], "expected": True},
            {"name": "Invalid interleaving", "input": ["aabcc", "dbbca", "aadbbbaccc"], "expected": False},
            {"name": "All empty", "input": ["", "", ""], "expected": True},
        ],
        "hidden_tests": [
            {"name": "Length mismatch", "input": ["ab", "cd", "abc"], "expected": False},
            {"name": "One empty string matches", "input": ["", "abc", "abc"], "expected": True},
            {"name": "One empty string mismatch", "input": ["abc", "", "abd"], "expected": False},
            {"name": "Alternating identical chars", "input": ["aa", "ab", "aaba"], "expected": True},
            {"name": "Ambiguous choice requires DP", "input": ["aabc", "abad", "aabadabc"], "expected": True},
            {"name": "Character frequency matches but order fails", "input": ["ab", "cd", "badc"], "expected": False},
        ],
        "hints": [
            "First check `len(s1) + len(s2) == len(s3)`; if not, immediately return `False`.",
            "Define `dp[i][j]` as whether `s1[:i]` and `s2[:j]` can interleave to form `s3[:i + j]`.",
            "Transition: `dp[i][j]` is True if `(i > 0 and dp[i - 1][j] and s1[i - 1] == s3[i + j - 1])` or `(j > 0 and dp[i][j - 1] and s2[j - 1] == s3[i + j - 1])`. Compress rows to O(len(s2)) space.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:\n"
                "        m, n = len(s1), len(s2)\n"
                "        if m + n != len(s3):\n"
                "            return False\n"
                "        dp = [False] * (n + 1)\n"
                "        dp[0] = True\n"
                "        for j in range(1, n + 1):\n"
                "            dp[j] = dp[j - 1] and s2[j - 1] == s3[j - 1]\n"
                "        for i in range(1, m + 1):\n"
                "            dp[0] = dp[0] and s1[i - 1] == s3[i - 1]\n"
                "            for j in range(1, n + 1):\n"
                "                ch = s3[i + j - 1]\n"
                "                dp[j] = (dp[j] and s1[i - 1] == ch) or (dp[j - 1] and s2[j - 1] == ch)\n"
                "        return dp[n]\n"
            ),
            "time_complexity": "O(m * n)",
            "space_complexity": "O(n)",
            "explanation": (
                "The index into `s3` is uniquely determined as `i + j - 1`, leaving a 2-D reachability "
                "grid over `(i, j)`. Updating row `dp` in place uses O(n) space and O(m * n) time."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #117 Longest Increasing Path in a Matrix
    # ------------------------------------------------------------------
    {
        "id": 117,
        "slug": "longest-increasing-path-in-a-matrix",
        "title": "Longest Increasing Path in a Matrix",
        "act_slug": "2d-dp",
        "order": 7,
        "difficulty": "Hard",
        "pattern_tags": ["2-D DP", "Memoized DFS", "Grid DAG"],
        "statement": (
            "Given an `m x n` integer `matrix`, return the length of the **longest strictly increasing "
            "path** in `matrix`.\n\n"
            "From each cell, you may move in four directions: left, right, up, or down. You may not "
            "move diagonally or outside the grid boundaries."
        ),
        "examples": [
            {
                "input": "matrix = [[9,9,4],[6,6,8],[2,1,1]]",
                "output": "4",
                "explanation": "The longest strictly increasing path is 1 -> 2 -> 6 -> 9 (length 4).",
            },
            {
                "input": "matrix = [[3,4,5],[3,2,6],[2,2,1]]",
                "output": "4",
                "explanation": "The longest strictly increasing path is 3 -> 4 -> 5 -> 6 (length 4).",
            },
            {
                "input": "matrix = [[1]]",
                "output": "1",
                "explanation": "A single cell forms a path of length 1.",
            },
        ],
        "constraints": [
            "1 <= m, n <= 200",
            "0 <= matrix[i][j] <= 2^31 - 1",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def longestIncreasingPath(self, matrix: list[list[int]]) -> int:\n"
            "        pass\n"
        ),
        "method_name": "longestIncreasingPath",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "3x3 matrix example 1", "input": [[[9, 9, 4], [6, 6, 8], [2, 1, 1]]], "expected": 4},
            {"name": "3x3 matrix example 2", "input": [[[3, 4, 5], [3, 2, 6], [2, 2, 1]]], "expected": 4},
            {"name": "1x1 single cell", "input": [[[1]]], "expected": 1},
        ],
        "hidden_tests": [
            {"name": "All equal cells", "input": [[[5, 5], [5, 5]]], "expected": 1},
            {"name": "Single row snake", "input": [[[1, 2, 3, 2, 1]]], "expected": 3},
            {"name": "Single column increasing", "input": [[[0], [2], [4], [6]]], "expected": 4},
            {"name": "Full 3x3 snake visits all 9 cells", "input": [[[1, 2, 3], [6, 5, 4], [7, 8, 9]]], "expected": 9},
            {"name": "Peak in center", "input": [[[1, 2, 1], [2, 9, 2], [1, 2, 1]]], "expected": 3},
            {"name": "Large boundary values", "input": [[[0, 2147483647], [1, 2]]], "expected": 4},
        ],
        "hints": [
            "Because edges only move to strictly larger values (`matrix[nr][nc] > matrix[r][c]`), the grid graph is acyclic (a DAG) and needs no visited set to prevent cycles.",
            "Define `dfs(r, c)` as the longest strictly increasing path starting at `(r, c)`. Cache each cell's result in an `m x n` memo table.",
            "For each cell, `memo[r][c] = 1 + max((dfs(nr, nc) for valid strictly larger neighbors), default=0)`. Return `max` across all `(r, c)`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def longestIncreasingPath(self, matrix: list[list[int]]) -> int:\n"
                "        rows, cols = len(matrix), len(matrix[0])\n"
                "        memo = [[0] * cols for _ in range(rows)]\n"
                "\n"
                "        def dfs(r: int, c: int) -> int:\n"
                "            if memo[r][c]:\n"
                "                return memo[r][c]\n"
                "            val = matrix[r][c]\n"
                "            best = 1\n"
                "            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):\n"
                "                nr, nc = r + dr, c + dc\n"
                "                if 0 <= nr < rows and 0 <= nc < cols and matrix[nr][nc] > val:\n"
                "                    cand = 1 + dfs(nr, nc)\n"
                "                    if cand > best:\n"
                "                        best = cand\n"
                "            memo[r][c] = best\n"
                "            return best\n"
                "\n"
                "        return max(dfs(r, c) for r in range(rows) for c in range(cols))\n"
            ),
            "time_complexity": "O(m * n)",
            "space_complexity": "O(m * n)",
            "explanation": (
                "Strict value monotonicity makes directed edges acyclic. Memoized DFS computes every "
                "cell's longest outgoing path at most once, examining at most 4 neighbors per cell for "
                "O(m * n) time and space."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #118 Distinct Subsequences
    # ------------------------------------------------------------------
    {
        "id": 118,
        "slug": "distinct-subsequences",
        "title": "Distinct Subsequences",
        "act_slug": "2d-dp",
        "order": 8,
        "difficulty": "Hard",
        "pattern_tags": ["2-D DP", "String", "Subsequence"],
        "statement": (
            "Given two strings `s` and `t`, return the number of **distinct subsequences** of `s` "
            "that equal `t`.\n\n"
            "Two subsequences are considered distinct if they use different sets of index positions in `s`. "
            "Test cases are generated so the answer fits in a 32-bit signed integer."
        ),
        "examples": [
            {
                "input": 's = "rabbbit", t = "rabbit"',
                "output": "3",
                "explanation": "There are 3 ways to choose two of the three 'b's in \"rabbbit\".",
            },
            {
                "input": 's = "babgbag", t = "bag"',
                "output": "5",
                "explanation": "Five index triples in \"babgbag\" spell \"bag\".",
            },
        ],
        "constraints": [
            "1 <= len(s), len(t) <= 1000",
            "`s` and `t` consist of English letters.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def numDistinct(self, s: str, t: str) -> int:\n"
            "        pass\n"
        ),
        "method_name": "numDistinct",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Three b choices", "input": ["rabbbit", "rabbit"], "expected": 3},
            {"name": "Five ways to form bag", "input": ["babgbag", "bag"], "expected": 5},
        ],
        "hidden_tests": [
            {"name": "Target longer than source", "input": ["ab", "abc"], "expected": 0},
            {"name": "Identical strings", "input": ["code", "code"], "expected": 1},
            {"name": "No match", "input": ["abcdef", "xyz"], "expected": 0},
            {"name": "Combinatorial binomial C(6, 3)", "input": ["aaaaaa", "aaa"], "expected": 20},
            {"name": "Case sensitivity check", "input": ["AaAa", "Aa"], "expected": 3},
            {"name": "Single char multiple occurrences", "input": ["abacada", "a"], "expected": 4},
        ],
        "hints": [
            "Let `dp[i][j]` be the number of subsequences of `s[:i]` equal to `t[:j]`. Base cases: `dp[i][0] = 1` (empty `t` matches in 1 way) and `dp[0][j] = 0` for `j > 0`.",
            "You can always skip `s[i - 1]` (`dp[i - 1][j]`), and when `s[i - 1] == t[j - 1]` you can also match them (`+ dp[i - 1][j - 1]`).",
            "Compress to a 1-D array `dp` of length `len(t) + 1` with `dp[0] = 1`, iterating `j` DOWNWARD from `len(t)` to `1` so `dp[j - 1]` still holds the previous row's value.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def numDistinct(self, s: str, t: str) -> int:\n"
                "        m, n = len(s), len(t)\n"
                "        if m < n:\n"
                "            return 0\n"
                "        dp = [0] * (n + 1)\n"
                "        dp[0] = 1\n"
                "        for ch in s:\n"
                "            for j in range(n, 0, -1):\n"
                "                if ch == t[j - 1]:\n"
                "                    dp[j] += dp[j - 1]\n"
                "        return dp[n]\n"
            ),
            "time_complexity": "O(m * n)",
            "space_complexity": "O(n)",
            "explanation": (
                "Processing `s` left-to-right while updating `dp[j]` right-to-left ensures each character "
                "of `s` is used at most once per subsequence, computing the exact count in O(m * n) time "
                "and O(n) space."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #119 Edit Distance
    # ------------------------------------------------------------------
    {
        "id": 119,
        "slug": "edit-distance",
        "title": "Edit Distance",
        "act_slug": "2d-dp",
        "order": 9,
        "difficulty": "Medium",
        "pattern_tags": ["2-D DP", "String", "Levenshtein"],
        "statement": (
            "Given two strings `word1` and `word2`, return the **minimum number of operations** "
            "required to convert `word1` to `word2`.\n\n"
            "You have three allowed operations on a word:\n"
            "- Insert a character\n"
            "- Delete a character\n"
            "- Replace a character"
        ),
        "examples": [
            {
                "input": 'word1 = "horse", word2 = "ros"',
                "output": "3",
                "explanation": "horse -> rorse (replace 'h' with 'r') -> rose (delete 'r') -> ros (delete 'e').",
            },
            {
                "input": 'word1 = "intention", word2 = "execution"',
                "output": "5",
                "explanation": "Five single-character edits transform intention into execution.",
            },
        ],
        "constraints": [
            "0 <= len(word1), len(word2) <= 500",
            "`word1` and `word2` consist of lowercase English letters.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def minDistance(self, word1: str, word2: str) -> int:\n"
            "        pass\n"
        ),
        "method_name": "minDistance",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "horse to ros", "input": ["horse", "ros"], "expected": 3},
            {"name": "intention to execution", "input": ["intention", "execution"], "expected": 5},
        ],
        "hidden_tests": [
            {"name": "Both empty", "input": ["", ""], "expected": 0},
            {"name": "Empty to non-empty", "input": ["", "abc"], "expected": 3},
            {"name": "Non-empty to empty", "input": ["abcd", ""], "expected": 4},
            {"name": "Identical strings", "input": ["algorithm", "algorithm"], "expected": 0},
            {"name": "Complete replacement", "input": ["abc", "xyz"], "expected": 3},
            {"name": "Single insertion in middle", "input": ["helo", "hello"], "expected": 1},
            {"name": "Transposition costs 2 edits", "input": ["ab", "ba"], "expected": 2},
        ],
        "hints": [
            "Define `dp[i][j]` as the minimum edit distance between `word1[:i]` and `word2[:j]`, with base cases `dp[i][0] = i` (delete all) and `dp[0][j] = j` (insert all).",
            "If `word1[i - 1] == word2[j - 1]`, no edit is needed: `dp[i][j] = dp[i - 1][j - 1]`. Otherwise, take `1 + min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1])` for delete, insert, or replace.",
            "Keep only the previous and current rows of length `len(word2) + 1` to reduce auxiliary memory to O(len(word2)).",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def minDistance(self, word1: str, word2: str) -> int:\n"
                "        m, n = len(word1), len(word2)\n"
                "        prev = list(range(n + 1))\n"
                "        for i in range(1, m + 1):\n"
                "            cur = [i] + [0] * n\n"
                "            c1 = word1[i - 1]\n"
                "            for j in range(1, n + 1):\n"
                "                if c1 == word2[j - 1]:\n"
                "                    cur[j] = prev[j - 1]\n"
                "                else:\n"
                "                    cur[j] = 1 + min(prev[j], cur[j - 1], prev[j - 1])\n"
                "            prev = cur\n"
                "        return prev[n]\n"
            ),
            "time_complexity": "O(m * n)",
            "space_complexity": "O(n)",
            "explanation": (
                "Levenshtein DP aligns prefixes of `word1` and `word2`. Matching characters inherit the "
                "diagonal cost for free, while mismatches take 1 plus the minimum of delete (`prev[j]`), "
                "insert (`cur[j - 1]`), and replace (`prev[j - 1]`)."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #120 Burst Balloons
    # ------------------------------------------------------------------
    {
        "id": 120,
        "slug": "burst-balloons",
        "title": "Burst Balloons",
        "act_slug": "2d-dp",
        "order": 10,
        "difficulty": "Hard",
        "pattern_tags": ["2-D DP", "Interval DP"],
        "statement": (
            "You are given `n` balloons indexed from `0` to `n - 1`, where each balloon displays a "
            "number from `nums`.\n\n"
            "If you burst balloon `i`, you gain `nums[i - 1] * nums[i] * nums[i + 1]` coins (treating "
            "out-of-bounds indices as virtual balloons with value `1`), and the remaining adjacent "
            "balloons become neighbors.\n\n"
            "Return the **maximum coins** you can collect by bursting all balloons wisely."
        ),
        "examples": [
            {
                "input": "nums = [3, 1, 5, 8]",
                "output": "167",
                "explanation": "Burst 1 (+15) -> 5 (+120) -> 3 (+24) -> 8 (+8) = 167 coins.",
            },
            {
                "input": "nums = [1, 5]",
                "output": "10",
                "explanation": "Burst 1 (+5) then 5 (+5) = 10 coins.",
            },
        ],
        "constraints": [
            "1 <= len(nums) <= 300",
            "0 <= nums[i] <= 100",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def maxCoins(self, nums: list[int]) -> int:\n"
            "        pass\n"
        ),
        "method_name": "maxCoins",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Four balloons classic", "input": [[3, 1, 5, 8]], "expected": 167},
            {"name": "Two balloons", "input": [[1, 5]], "expected": 10},
        ],
        "hidden_tests": [
            {"name": "Single balloon", "input": [[7]], "expected": 7},
            {"name": "Contains zero balloon", "input": [[3, 0, 5]], "expected": 20},
            {"name": "All zeros", "input": [[0, 0, 0]], "expected": 0},
            {"name": "All equal balloons", "input": [[4, 4, 4, 4]], "expected": 148},
            {"name": "Ascending sequence", "input": [[1, 2, 3, 4, 5]], "expected": 110},
            {"name": "Six balloons mixed", "input": [[8, 2, 6, 8, 9, 8]], "expected": 1704},
        ],
        "hints": [
            "Choosing which balloon bursts FIRST couples the left and right subarrays because their boundary neighbors change. Instead, choose which balloon `k` bursts **LAST** inside an open interval `(l, r)`.",
            "Pad `arr = [1] + nums + [1]` (optionally stripping zeros since bursting a 0 yields 0 coins). Define `dp[l][r]` = maximum coins from bursting all balloons strictly between `l` and `r`.",
            "Iterate interval span `length` from `2` to `len(arr) - 1`: for each `(l, r = l + length)`, try every `k` in `range(l + 1, r)` and maximize `dp[l][k] + arr[l] * arr[k] * arr[r] + dp[k][r]`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def maxCoins(self, nums: list[int]) -> int:\n"
                "        arr = [1] + [x for x in nums if x > 0] + [1]\n"
                "        n = len(arr)\n"
                "        dp = [[0] * n for _ in range(n)]\n"
                "        for span in range(2, n):\n"
                "            for l in range(0, n - span):\n"
                "                r = l + span\n"
                "                edge = arr[l] * arr[r]\n"
                "                best = 0\n"
                "                for k in range(l + 1, r):\n"
                "                    val = dp[l][k] + edge * arr[k] + dp[k][r]\n"
                "                    if val > best:\n"
                "                        best = val\n"
                "                dp[l][r] = best\n"
                "        return dp[0][n - 1]\n"
            ),
            "time_complexity": "O(n^3)",
            "space_complexity": "O(n^2)",
            "explanation": (
                "Padding with boundary `1`s and picking the LAST balloon `k` to burst inside open interval "
                "`(l, r)` ensures its neighbors are fixed as `arr[l]` and `arr[r]`, cleanly decoupling "
                "subproblems `(l, k)` and `(k, r)`."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #121 Regular Expression Matching
    # ------------------------------------------------------------------
    {
        "id": 121,
        "slug": "regular-expression-matching",
        "title": "Regular Expression Matching",
        "act_slug": "2d-dp",
        "order": 11,
        "difficulty": "Hard",
        "pattern_tags": ["2-D DP", "String", "Pattern Matching"],
        "statement": (
            "Given an input string `s` and a pattern `p`, implement regular expression matching with "
            "support for `'.'` and `'*'` where:\n"
            "- `'.'` matches any single character.\n"
            "- `'*'` matches **zero or more** of the preceding element.\n\n"
            "The matching must cover the **entire** input string (not partial)."
        ),
        "examples": [
            {
                "input": 's = "aa", p = "a"',
                "output": "False",
                "explanation": 'Pattern "a" does not cover the full string "aa".',
            },
            {
                "input": 's = "aa", p = "a*"',
                "output": "True",
                "explanation": "'*' repeats the preceding 'a' twice to match \"aa\".",
            },
            {
                "input": 's = "ab", p = ".*"',
                "output": "True",
                "explanation": '".*" means zero or more occurrences of any character.',
            },
        ],
        "constraints": [
            "1 <= len(s) <= 20",
            "1 <= len(p) <= 20",
            "`s` contains only lowercase English letters.",
            "`p` contains only lowercase English letters, `'.'`, and `'*'`.",
            "Every `'*'` is guaranteed to have a valid preceding character.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def isMatch(self, s: str, p: str) -> bool:\n"
            "        pass\n"
        ),
        "method_name": "isMatch",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Literal mismatch length", "input": ["aa", "a"], "expected": False},
            {"name": "Star repeats char", "input": ["aa", "a*"], "expected": True},
            {"name": "Dot star matches anything", "input": ["ab", ".*"], "expected": True},
        ],
        "hidden_tests": [
            {"name": "Zero occurrences of star prefix", "input": ["aab", "c*a*b"], "expected": True},
            {"name": "Trailing mismatch after dot star", "input": ["ab", ".*c"], "expected": False},
            {"name": "Complex backtracking pattern", "input": ["mississippi", "mis*is*p*."], "expected": False},
            {"name": "Complex matching pattern", "input": ["mississippi", "mis*is*ip*."], "expected": True},
            {"name": "Multiple optional star pairs at end", "input": ["a", "ab*c*"], "expected": True},
            {"name": "Exact dot match", "input": ["abc", "a.c"], "expected": True},
            {"name": "Exponential star trap", "input": ["aaaaaaaaaaaaab", "a*a*a*a*a*a*c"], "expected": False},
        ],
        "hints": [
            "Define `dp(i, j)` as whether suffix `s[i:]` matches pattern suffix `p[j:]`.",
            "First check if `j + 1 < len(p)` and `p[j + 1] == '*'`. If so, you can either skip the `x*` pair (`dp(i, j + 2)`) OR, if `i < len(s)` and `p[j] in (s[i], '.')`, consume one character from `s` (`dp(i + 1, j)`).",
            "Otherwise (no trailing `*`), match requires `i < len(s)` and `p[j] in (s[i], '.')` followed by `dp(i + 1, j + 1)`. Memoize `(i, j)` with `@lru_cache(maxsize=None)`.",
        ],
        "solution": {
            "code": (
                "from functools import lru_cache\n"
                "\n"
                "class Solution:\n"
                "    def isMatch(self, s: str, p: str) -> bool:\n"
                "        m, n = len(s), len(p)\n"
                "\n"
                "        @lru_cache(maxsize=None)\n"
                "        def dp(i: int, j: int) -> bool:\n"
                "            if j == n:\n"
                "                return i == m\n"
                "            first_match = i < m and (p[j] == s[i] or p[j] == '.')\n"
                "            if j + 1 < n and p[j + 1] == '*':\n"
                "                return dp(i, j + 2) or (first_match and dp(i + 1, j))\n"
                "            return first_match and dp(i + 1, j + 1)\n"
                "\n"
                "        return dp(0, 0)\n"
            ),
            "time_complexity": "O(m * n)",
            "space_complexity": "O(m * n)",
            "explanation": (
                "Memoizing `(i, j)` evaluates each string/pattern suffix pair at most once. Lookahead "
                "for `p[j + 1] == '*'` cleanly splits zero-repetition (`j + 2`) from one-or-more "
                "repetition (`i + 1, j`), even when `i == m`."
            ),
        },
    },
]
