from __future__ import annotations

from typing import Any

PROBLEMS: list[dict[str, Any]] = [
    # ------------------------------------------------------------------
    # #29 Best Time to Buy and Sell Stock
    # ------------------------------------------------------------------
    {
        "id": 29,
        "slug": "best-time-to-buy-and-sell-stock",
        "title": "Best Time to Buy and Sell Stock",
        "act_slug": "sliding-window",
        "order": 1,
        "difficulty": "Easy",
        "pattern_tags": ["Sliding Window", "Greedy", "Array"],
        "statement": (
            "You are given an array `prices` where `prices[i]` is the price of a given stock on the `i`-th day.\n\n"
            "You want to maximize your profit by choosing a **single day** to buy one stock and choosing a "
            "**different day in the future** to sell that stock.\n\n"
            "Return the maximum profit you can achieve from this transaction. If you cannot achieve any "
            "profit, return `0`."
        ),
        "examples": [
            {
                "input": "prices = [7, 1, 5, 3, 6, 4]",
                "output": "5",
                "explanation": "Buy on day 1 (price 1) and sell on day 4 (price 6) for profit 6 - 1 = 5.",
            },
            {
                "input": "prices = [7, 6, 4, 3, 1]",
                "output": "0",
                "explanation": "Prices only decrease, so no profitable transaction exists.",
            },
        ],
        "constraints": [
            "1 <= len(prices) <= 10^5",
            "0 <= prices[i] <= 10^4",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def maxProfit(self, prices: list[int]) -> int:\n"
            "        pass\n"
        ),
        "method_name": "maxProfit",
        "runner_type": "function",
        "comparison_mode": "exact",
        "stress_test_code": (
            "def generate_stress_tests():\n"
            "    n = 20000\n"
            "    # Descending then a sharp spike at the tail\n"
            "    prices = [10000 - (i % 5000) for i in range(n - 2)] + [1, 9999]\n"
            "    return [\n"
            "        {\n"
            "            'name': 'Stress O(n) single pass stock scan (n=20000)',\n"
            "            'input': [prices],\n"
            "            'expected': 9998,\n"
            "        }\n"
            "    ]\n"
        ),
        "visible_tests": [
            {"name": "Standard profit", "input": [[7, 1, 5, 3, 6, 4]], "expected": 5},
            {"name": "Monotonically decreasing", "input": [[7, 6, 4, 3, 1]], "expected": 0},
        ],
        "hidden_tests": [
            {"name": "Single day", "input": [[5]], "expected": 0},
            {"name": "Two days profitable", "input": [[2, 9]], "expected": 7},
            {"name": "Two days loss", "input": [[9, 2]], "expected": 0},
            {"name": "All equal prices", "input": [[4, 4, 4, 4]], "expected": 0},
            {"name": "Global min occurs after best sell", "input": [[3, 10, 1, 4]], "expected": 7},
            {"name": "Zero price buy", "input": [[5, 0, 8]], "expected": 8},
            {"name": "Empty list", "input": [[]], "expected": 0},
        ],
        "hints": [
            "To maximize profit when selling on day `r`, you always want to have bought at the lowest price seen strictly before day `r`.",
            "Maintain a running `min_price` (the left boundary of the best buy window) as you scan forward.",
            "For each `price` in `prices`, if `price < min_price`, update `min_price = price`; otherwise update `best = max(best, price - min_price)`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def maxProfit(self, prices: list[int]) -> int:\n"
                "        if not prices:\n"
                "            return 0\n"
                "        min_price = prices[0]\n"
                "        best = 0\n"
                "        for price in prices:\n"
                "            if price < min_price:\n"
                "                min_price = price\n"
                "            else:\n"
                "                profit = price - min_price\n"
                "                if profit > best:\n"
                "                    best = profit\n"
                "        return best\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(1)",
            "explanation": (
                "Track the lowest purchase price encountered so far while scanning left to right, "
                "updating the maximum achievable profit at each candidate sell day in O(n) time."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #30 Longest Substring Without Repeating Characters
    # ------------------------------------------------------------------
    {
        "id": 30,
        "slug": "longest-substring-without-repeating-characters",
        "title": "Longest Substring Without Repeating Characters",
        "act_slug": "sliding-window",
        "order": 2,
        "difficulty": "Medium",
        "pattern_tags": ["Sliding Window", "Hash Map", "String"],
        "statement": (
            "Given a string `s`, find the length of the **longest substring** without repeating characters."
        ),
        "examples": [
            {
                "input": 's = "abcabcbb"',
                "output": "3",
                "explanation": 'The longest substring without duplicates is "abc" with length 3.',
            },
            {
                "input": 's = "bbbbb"',
                "output": "1",
                "explanation": 'The longest valid substring is "b" with length 1.',
            },
            {
                "input": 's = "pwwkew"',
                "output": "3",
                "explanation": 'The longest valid substring is "wke" with length 3 (not "pwke", which is a subsequence).',
            },
        ],
        "constraints": [
            "0 <= len(s) <= 5 * 10^4",
            "`s` consists of English letters, digits, symbols, and spaces.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def lengthOfLongestSubstring(self, s: str) -> int:\n"
            "        pass\n"
        ),
        "method_name": "lengthOfLongestSubstring",
        "runner_type": "function",
        "comparison_mode": "exact",
        "stress_test_code": (
            "def generate_stress_tests():\n"
            "    # 25000 chars cycling through 60 printable ASCII symbols -> max unique substring is 60.\n"
            "    # Naive O(n^2) checking all pairs times out; O(n) sliding window finishes in <10ms.\n"
            "    alphabet = ''.join(chr(33 + i) for i in range(60))\n"
            "    s = (alphabet * 417)[:25000]\n"
            "    return [\n"
            "        {\n"
            "            'name': 'Stress O(n) sliding window (n=25000)',\n"
            "            'input': [s],\n"
            "            'expected': 60,\n"
            "        }\n"
            "    ]\n"
        ),
        "visible_tests": [
            {"name": "Repeating cycle", "input": ["abcabcbb"], "expected": 3},
            {"name": "All identical characters", "input": ["bbbbb"], "expected": 1},
            {"name": "Substring vs subsequence", "input": ["pwwkew"], "expected": 3},
        ],
        "hidden_tests": [
            {"name": "Empty string", "input": [""], "expected": 0},
            {"name": "Single space", "input": [" "], "expected": 1},
            {"name": "All unique characters", "input": ["abcdefg"], "expected": 7},
            {"name": "Stale index behind left pointer (abba)", "input": ["abba"], "expected": 2},
            {"name": "Overlap starts in middle (dvdf)", "input": ["dvdf"], "expected": 3},
            {"name": "Digits and punctuation", "input": ["a1!b2@c3#a1!"], "expected": 9},
            {"name": "Longest at very end", "input": ["aaabcdef"], "expected": 6},
        ],
        "hints": [
            "Maintain a contiguous window `s[l..r]` containing only distinct characters.",
            "Store the most recent index `last_seen[ch]` of each character so when `s[r]` repeats inside the window, you can jump `l` straight past its prior occurrence.",
            "Guard against moving `l` backward on stale map entries: update `if ch in last_seen and last_seen[ch] >= l: l = last_seen[ch] + 1`, then set `last_seen[ch] = r` and `best = max(best, r - l + 1)`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def lengthOfLongestSubstring(self, s: str) -> int:\n"
                "        last_seen: dict[str, int] = {}\n"
                "        l = 0\n"
                "        best = 0\n"
                "        for r, ch in enumerate(s):\n"
                "            if ch in last_seen and last_seen[ch] >= l:\n"
                "                l = last_seen[ch] + 1\n"
                "            last_seen[ch] = r\n"
                "            length = r - l + 1\n"
                "            if length > best:\n"
                "                best = length\n"
                "        return best\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(min(n, |Sigma|))",
            "explanation": (
                "Tracking each character's last index lets the left boundary jump directly past "
                "duplicates in O(1) while preserving the invariant that `s[l..r]` has all unique characters."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #31 Longest Repeating Character Replacement
    # ------------------------------------------------------------------
    {
        "id": 31,
        "slug": "longest-repeating-character-replacement",
        "title": "Longest Repeating Character Replacement",
        "act_slug": "sliding-window",
        "order": 3,
        "difficulty": "Medium",
        "pattern_tags": ["Sliding Window", "Frequency Count", "String"],
        "statement": (
            "You are given a string `s` consisting of uppercase English letters and an integer `k`. "
            "You can choose any character of the string and change it to any other uppercase English "
            "character. You can perform this operation at most `k` times.\n\n"
            "Return the length of the longest substring containing the same letter you can obtain "
            "after performing the above operations."
        ),
        "examples": [
            {
                "input": 's = "ABAB", k = 2',
                "output": "4",
                "explanation": 'Replace the two "A"s with "B"s (or vice versa) to get "BBBB" of length 4.',
            },
            {
                "input": 's = "AABABBA", k = 1',
                "output": "4",
                "explanation": 'Replace the middle "A" in "AABABBA" to get "AABBBBA", where "BBBB" has length 4.',
            },
        ],
        "constraints": [
            "1 <= len(s) <= 10^5",
            "`s` consists of only uppercase English letters.",
            "0 <= k <= len(s)",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def characterReplacement(self, s: str, k: int) -> int:\n"
            "        pass\n"
        ),
        "method_name": "characterReplacement",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Replace half of string", "input": ["ABAB", 2], "expected": 4},
            {"name": "Single replacement", "input": ["AABABBA", 1], "expected": 4},
        ],
        "hidden_tests": [
            {"name": "Zero replacements allowed", "input": ["AABBBCC", 0], "expected": 3},
            {"name": "k covers entire string", "input": ["ABCDEF", 6], "expected": 6},
            {"name": "Single character string", "input": ["Z", 0], "expected": 1},
            {"name": "All distinct with k = 2", "input": ["ABCDEF", 2], "expected": 3},
            {"name": "Best window at the very end", "input": ["ABCDDDDD", 1], "expected": 6},
            {"name": "Stale max_freq does not overcount", "input": ["AAABBCDEF", 1], "expected": 4},
        ],
        "hints": [
            "For any window `s[l..r]`, the minimum number of replacements needed to make all characters uniform is `(r - l + 1) - max_freq`, where `max_freq` is the frequency of the most common letter in the window.",
            "Expand `r` and increment `counts[s[r]]`, updating `max_freq = max(max_freq, counts[s[r]])`. Whenever `(r - l + 1) - max_freq > k`, shrink `l` by 1 and decrement `counts[s[l]]`.",
            "You never need to recompute `max_freq` downward when shrinking: only a strictly larger `max_freq` can yield a strictly longer valid window than the best seen so far.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def characterReplacement(self, s: str, k: int) -> int:\n"
                "        counts = [0] * 26\n"
                "        base = ord('A')\n"
                "        l = 0\n"
                "        max_freq = 0\n"
                "        best = 0\n"
                "        for r, ch in enumerate(s):\n"
                "            idx = ord(ch) - base\n"
                "            counts[idx] += 1\n"
                "            if counts[idx] > max_freq:\n"
                "                max_freq = counts[idx]\n"
                "            if (r - l + 1) - max_freq > k:\n"
                "                counts[ord(s[l]) - base] -= 1\n"
                "                l += 1\n"
                "            best = r - l + 1\n"
                "        return best\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(1)",
            "explanation": (
                "Maintaining the running historical `max_freq` lets the window size `r - l + 1` grow "
                "monotonically whenever a better frequency supports it, avoiding any O(26) rescan per step."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #32 Permutation in String
    # ------------------------------------------------------------------
    {
        "id": 32,
        "slug": "permutation-in-string",
        "title": "Permutation in String",
        "act_slug": "sliding-window",
        "order": 4,
        "difficulty": "Medium",
        "pattern_tags": ["Sliding Window", "Fixed Window", "Frequency Count"],
        "statement": (
            "Given two strings `s1` and `s2`, return `True` if `s2` contains a **permutation** of `s1`, "
            "or `False` otherwise.\n\n"
            "In other words, return `True` if one of `s1`'s permutations is a contiguous substring of `s2`."
        ),
        "examples": [
            {
                "input": 's1 = "ab", s2 = "eidbaooo"',
                "output": "True",
                "explanation": 's2 contains "ba", which is a permutation of "ab".',
            },
            {
                "input": 's1 = "ab", s2 = "eidboaoo"',
                "output": "False",
                "explanation": 'No contiguous 2-letter substring of s2 is a permutation of "ab".',
            },
        ],
        "constraints": [
            "1 <= len(s1), len(s2) <= 10^4",
            "`s1` and `s2` consist of lowercase English letters.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def checkInclusion(self, s1: str, s2: str) -> bool:\n"
            "        pass\n"
        ),
        "method_name": "checkInclusion",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Permutation present", "input": ["ab", "eidbaooo"], "expected": True},
            {"name": "Permutation absent", "input": ["ab", "eidboaoo"], "expected": False},
        ],
        "hidden_tests": [
            {"name": "s1 longer than s2", "input": ["abcd", "abc"], "expected": False},
            {"name": "Exact equal strings", "input": ["abc", "abc"], "expected": True},
            {"name": "Match at very start of s2", "input": ["adc", "dcda"], "expected": True},
            {"name": "Match at very end of s2", "input": ["xyz", "aaabbbzyx"], "expected": True},
            {"name": "Single character match", "input": ["a", "bbbab"], "expected": True},
            {"name": "Single character miss", "input": ["a", "bbbb"], "expected": False},
            {"name": "Duplicate letter frequencies must match", "input": ["aab", "abbabaa"], "expected": True},
        ],
        "hints": [
            "Any permutation of `s1` inside `s2` must have exact length `len(s1)` and identical 26-letter frequency counts.",
            "Slide a fixed-size window of length `len(s1)` across `s2`, updating only the incoming right character and outgoing left character at each step.",
            "Maintain a `matches` counter (0..26) tracking how many letters currently have `win_count[c] == s1_count[c]`. Return `True` the moment `matches == 26`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def checkInclusion(self, s1: str, s2: str) -> bool:\n"
                "        n1, n2 = len(s1), len(s2)\n"
                "        if n1 > n2:\n"
                "            return False\n"
                "        c1 = [0] * 26\n"
                "        c2 = [0] * 26\n"
                "        base = ord('a')\n"
                "        for i in range(n1):\n"
                "            c1[ord(s1[i]) - base] += 1\n"
                "            c2[ord(s2[i]) - base] += 1\n"
                "        matches = sum(1 for i in range(26) if c1[i] == c2[i])\n"
                "        if matches == 26:\n"
                "            return True\n"
                "        for r in range(n1, n2):\n"
                "            add_idx = ord(s2[r]) - base\n"
                "            if c2[add_idx] == c1[add_idx]:\n"
                "                matches -= 1\n"
                "            c2[add_idx] += 1\n"
                "            if c2[add_idx] == c1[add_idx]:\n"
                "                matches += 1\n"
                "\n"
                "            rem_idx = ord(s2[r - n1]) - base\n"
                "            if c2[rem_idx] == c1[rem_idx]:\n"
                "                matches -= 1\n"
                "            c2[rem_idx] -= 1\n"
                "            if c2[rem_idx] == c1[rem_idx]:\n"
                "                matches += 1\n"
                "\n"
                "            if matches == 26:\n"
                "                return True\n"
                "        return False\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(1)",
            "explanation": (
                "A fixed-size sliding window of length `len(s1)` tracks matching character counts "
                "incrementally via `matches`, achieving O(1) work per step and O(|s2|) total time."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #33 Minimum Window Substring
    # ------------------------------------------------------------------
    {
        "id": 33,
        "slug": "minimum-window-substring",
        "title": "Minimum Window Substring",
        "act_slug": "sliding-window",
        "order": 5,
        "difficulty": "Hard",
        "pattern_tags": ["Sliding Window", "Hash Map", "Two Pointers"],
        "statement": (
            "Given two strings `s` and `t` of lengths `m` and `n` respectively, return the **minimum "
            "window substring** of `s` such that every character in `t` (including duplicates) is "
            "included in the window.\n\n"
            "If there is no such substring, return the empty string `\"\"`. The test cases are "
            "constructed such that the answer is unique."
        ),
        "examples": [
            {
                "input": 's = "ADOBECODEBANC", t = "ABC"',
                "output": '"BANC"',
                "explanation": '"BANC" is the shortest substring containing A, B, and C.',
            },
            {
                "input": 's = "a", t = "a"',
                "output": '"a"',
                "explanation": "The entire string s is the minimum window.",
            },
            {
                "input": 's = "a", t = "aa"',
                "output": '""',
                "explanation": "t requires two 'a's, so no valid window exists in s.",
            },
        ],
        "constraints": [
            "1 <= len(s), len(t) <= 10^5",
            "`s` and `t` consist of uppercase and lowercase English letters.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def minWindow(self, s: str, t: str) -> str:\n"
            "        pass\n"
        ),
        "method_name": "minWindow",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Classic minimum window", "input": ["ADOBECODEBANC", "ABC"], "expected": "BANC"},
            {"name": "Single char match", "input": ["a", "a"], "expected": "a"},
            {"name": "Insufficient duplicates", "input": ["a", "aa"], "expected": ""},
        ],
        "hidden_tests": [
            {"name": "Case sensitivity matters", "input": ["aAbBcC", "ABC"], "expected": "AbBcC"},
            {"name": "Duplicate characters required in t", "input": ["AAABBBCCC", "AAB"], "expected": "AAB"},
            {"name": "Window at very start", "input": ["ABCZZZZZ", "ABC"], "expected": "ABC"},
            {"name": "Window spans entire string", "input": ["AXXXXB", "AB"], "expected": "AXXXXB"},
            {"name": "No matching character at all", "input": ["ABCDEF", "XYZ"], "expected": ""},
            {"name": "Shrink skips non-required and excess chars", "input": ["xxaaxbxxcaab", "aabc"], "expected": "caab"},
        ],
        "hints": [
            "Build `need = Counter(t)` and track two integers: `required = len(need)` (distinct chars to satisfy) and `formed = 0` (distinct chars currently meeting their required count).",
            "Expand `r` to add `s[r]` into `window`. When `s[r]` is in `need` and `window[s[r]] == need[s[r]]`, increment `formed`.",
            "Whenever `formed == required`, record the candidate window `[l, r]` if shorter than `best`, then shrink `l` (decrementing `formed` if a required character drops below `need[ch]`) until validity breaks.",
        ],
        "solution": {
            "code": (
                "from collections import Counter, defaultdict\n"
                "\n"
                "class Solution:\n"
                "    def minWindow(self, s: str, t: str) -> str:\n"
                "        if not s or not t or len(t) > len(s):\n"
                "            return ''\n"
                "        need = Counter(t)\n"
                "        window: defaultdict[str, int] = defaultdict(int)\n"
                "        required = len(need)\n"
                "        formed = 0\n"
                "        l = 0\n"
                "        best_len = float('inf')\n"
                "        best_l = 0\n"
                "        for r, ch in enumerate(s):\n"
                "            window[ch] += 1\n"
                "            if ch in need and window[ch] == need[ch]:\n"
                "                formed += 1\n"
                "            while formed == required:\n"
                "                if r - l + 1 < best_len:\n"
                "                    best_len = r - l + 1\n"
                "                    best_l = l\n"
                "                left_ch = s[l]\n"
                "                window[left_ch] -= 1\n"
                "                if left_ch in need and window[left_ch] < need[left_ch]:\n"
                "                    formed -= 1\n"
                "                l += 1\n"
                "        return '' if best_len == float('inf') else s[best_l : best_l + best_len]\n"
            ),
            "time_complexity": "O(|s| + |t|)",
            "space_complexity": "O(|s| + |t|)",
            "explanation": (
                "Tracking satisfied unique characters via `formed == required` checks window validity in O(1). "
                "Recording the shortest candidate inside the shrink loop finds the global minimum window in linear time."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #34 Sliding Window Maximum
    # ------------------------------------------------------------------
    {
        "id": 34,
        "slug": "sliding-window-maximum",
        "title": "Sliding Window Maximum",
        "act_slug": "sliding-window",
        "order": 6,
        "difficulty": "Hard",
        "pattern_tags": ["Sliding Window", "Monotonic Deque"],
        "statement": (
            "You are given an array of integers `nums` and a sliding window of size `k` which moves "
            "from the very left of the array to the very right. You can only see the `k` numbers inside "
            "the window, and each step the sliding window moves right by one position.\n\n"
            "Return an array containing the maximum element in each window."
        ),
        "examples": [
            {
                "input": "nums = [1, 3, -1, -3, 5, 3, 6, 7], k = 3",
                "output": "[3, 3, 5, 5, 6, 7]",
                "explanation": "Window maximums: [1,3,-1]->3, [3,-1,-3]->3, [-1,-3,5]->5, [-3,5,3]->5, [5,3,6]->6, [3,6,7]->7.",
            },
            {
                "input": "nums = [1], k = 1",
                "output": "[1]",
                "explanation": "A single window of size 1 has maximum 1.",
            },
        ],
        "constraints": [
            "1 <= len(nums) <= 10^5",
            "-10^4 <= nums[i] <= 10^4",
            "1 <= k <= len(nums)",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:\n"
            "        pass\n"
        ),
        "method_name": "maxSlidingWindow",
        "runner_type": "function",
        "comparison_mode": "exact",
        "stress_test_code": (
            "def generate_stress_tests():\n"
            "    n = 20000\n"
            "    k = 5000\n"
            "    # Strictly decreasing array: window [i..i+k-1] always has max = nums[i]\n"
            "    nums = list(range(n, 0, -1))\n"
            "    expected = nums[: n - k + 1]\n"
            "    return [\n"
            "        {\n"
            "            'name': 'Stress O(n) monotonic deque (n=20000, k=5000)',\n"
            "            'input': [nums, k],\n"
            "            'expected': expected,\n"
            "        }\n"
            "    ]\n"
        ),
        "visible_tests": [
            {"name": "Standard sliding window", "input": [[1, 3, -1, -3, 5, 3, 6, 7], 3], "expected": [3, 3, 5, 5, 6, 7]},
            {"name": "Single element", "input": [[1], 1], "expected": [1]},
        ],
        "hidden_tests": [
            {"name": "Window size equals array length", "input": [[4, -2, 9, 1], 4], "expected": [9]},
            {"name": "Window size 1 returns copy", "input": [[5, -3, 2, 0], 1], "expected": [5, -3, 2, 0]},
            {"name": "Strictly decreasing array", "input": [[9, 8, 7, 6, 5], 3], "expected": [9, 8, 7]},
            {"name": "Strictly increasing array", "input": [[1, 2, 3, 4, 5], 3], "expected": [3, 4, 5]},
            {"name": "All negative values", "input": [[-7, -8, -7, -5, -7, -1, -6, 0], 4], "expected": [-5, -5, -1, -1, 0]},
            {"name": "Duplicate maximums leaving window", "input": [[3, 3, 3, 1, 1], 2], "expected": [3, 3, 3, 1]},
        ],
        "hints": [
            "Any earlier element inside the window that is smaller than or equal to a newer incoming element can NEVER become the maximum again.",
            "Maintain a `collections.deque` of indices whose values are strictly decreasing from front to back.",
            "For each index `r`: pop from the back while `nums[dq[-1]] <= nums[r]`, append `r`, pop from the front if `dq[0] <= r - k`, and once `r >= k - 1`, append `nums[dq[0]]` to the result.",
        ],
        "solution": {
            "code": (
                "from collections import deque\n"
                "\n"
                "class Solution:\n"
                "    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:\n"
                "        dq: deque[int] = deque()\n"
                "        res: list[int] = []\n"
                "        for r, val in enumerate(nums):\n"
                "            while dq and nums[dq[-1]] <= val:\n"
                "                dq.pop()\n"
                "            dq.append(r)\n"
                "            if dq[0] <= r - k:\n"
                "                dq.popleft()\n"
                "            if r >= k - 1:\n"
                "                res.append(nums[dq[0]])\n"
                "        return res\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(k)",
            "explanation": (
                "Every index enters the monotonic decreasing deque once and leaves at most once "
                "(either evicted from the right by a larger element or expired from the left), "
                "keeping the current window maximum at `dq[0]` in amortized O(1) per step."
            ),
        },
    },
]
