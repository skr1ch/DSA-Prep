from __future__ import annotations

from typing import Any

PROBLEMS: list[dict[str, Any]] = [
    # ------------------------------------------------------------------
    # #10 Valid Palindrome
    # ------------------------------------------------------------------
    {
        "id": 10,
        "slug": "valid-palindrome",
        "title": "Valid Palindrome",
        "act_slug": "two-pointers",
        "order": 1,
        "difficulty": "Easy",
        "pattern_tags": ["Two Pointers", "String"],
        "statement": (
            "A phrase is a **palindrome** if, after converting all uppercase letters into lowercase "
            "letters and removing all non-alphanumeric characters, it reads the same forward and backward. "
            "Alphanumeric characters include letters and digits.\n\n"
            "Given a string `s`, return `True` if it is a palindrome, or `False` otherwise."
        ),
        "examples": [
            {
                "input": 's = "A man, a plan, a canal: Panama"',
                "output": "True",
                "explanation": 'After filtering and lowercasing, "amanaplanacanalpanama" is a palindrome.',
            },
            {
                "input": 's = "race a car"',
                "output": "False",
                "explanation": '"raceacar" is not a palindrome.',
            },
            {
                "input": 's = " "',
                "output": "True",
                "explanation": "After removing non-alphanumeric characters, the string is empty, which is a palindrome.",
            },
        ],
        "constraints": [
            "1 <= len(s) <= 2 * 10^5",
            "`s` consists only of printable ASCII characters.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def isPalindrome(self, s: str) -> bool:\n"
            "        pass\n"
        ),
        "method_name": "isPalindrome",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Classic phrase", "input": ["A man, a plan, a canal: Panama"], "expected": True},
            {"name": "Non-palindrome phrase", "input": ["race a car"], "expected": False},
            {"name": "Whitespace only", "input": [" "], "expected": True},
        ],
        "hidden_tests": [
            {"name": "Empty string", "input": [""], "expected": True},
            {"name": "Punctuation only", "input": [".,!@#$$%^&*()"], "expected": True},
            {"name": "Single alphanumeric char", "input": ["a"], "expected": True},
            {"name": "Digits matter (0P)", "input": ["0P"], "expected": False},
            {"name": "Alphanumeric palindrome with digits", "input": ["1a2b2a1"], "expected": True},
            {"name": "Mixed case even length", "input": ["AbBa"], "expected": True},
            {"name": "Mismatch near center", "input": ["ab_ca"], "expected": False},
        ],
        "hints": [
            "You can verify symmetry in O(1) extra space without allocating a filtered copy of the string.",
            "Place two pointers `l = 0` and `r = len(s) - 1` and advance them inward, skipping characters where `not ch.isalnum()`.",
            "Inside `while l < r`, skip non-alphanumeric chars (guarding with `l < r`), compare `s[l].lower() != s[r].lower()`, and move both pointers inward.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def isPalindrome(self, s: str) -> bool:\n"
                "        l, r = 0, len(s) - 1\n"
                "        while l < r:\n"
                "            while l < r and not s[l].isalnum():\n"
                "                l += 1\n"
                "            while l < r and not s[r].isalnum():\n"
                "                r -= 1\n"
                "            if s[l].lower() != s[r].lower():\n"
                "                return False\n"
                "            l += 1\n"
                "            r -= 1\n"
                "        return True\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(1)",
            "explanation": (
                "Converging pointers `l` and `r` skip non-alphanumeric characters in place and compare "
                "lowercased alphanumeric pairs until they meet, achieving O(n) time and O(1) extra space."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #11 Two Sum II - Input Array Is Sorted
    # ------------------------------------------------------------------
    {
        "id": 11,
        "slug": "two-sum-ii-input-array-is-sorted",
        "title": "Two Sum II - Input Array Is Sorted",
        "act_slug": "two-pointers",
        "order": 2,
        "difficulty": "Medium",
        "pattern_tags": ["Two Pointers", "Sorted Array"],
        "statement": (
            "Given a **1-indexed** array of integers `numbers` that is already sorted in "
            "non-decreasing order, find two numbers such that they add up to a specific `target` number.\n\n"
            "Return the indices of the two numbers `[index1, index2]` (1-indexed, with `1 <= index1 < index2 <= len(numbers)`). "
            "There is **exactly one** valid solution, and you may not use the same element twice. "
            "Your solution must use only **O(1)** extra space."
        ),
        "examples": [
            {
                "input": "numbers = [2, 7, 11, 15], target = 9",
                "output": "[1, 2]",
                "explanation": "2 + 7 = 9, so 1-indexed positions are 1 and 2.",
            },
            {
                "input": "numbers = [2, 3, 4], target = 6",
                "output": "[1, 3]",
                "explanation": "2 + 4 = 6, so 1-indexed positions are 1 and 3.",
            },
            {
                "input": "numbers = [-1, 0], target = -1",
                "output": "[1, 2]",
                "explanation": "-1 + 0 = -1, so 1-indexed positions are 1 and 2.",
            },
        ],
        "constraints": [
            "2 <= len(numbers) <= 3 * 10^4",
            "-1000 <= numbers[i] <= 1000",
            "`numbers` is sorted in non-decreasing order.",
            "-1000 <= target <= 1000",
            "Exactly one solution exists.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def twoSum(self, numbers: list[int], target: int) -> list[int]:\n"
            "        pass\n"
        ),
        "method_name": "twoSum",
        "runner_type": "function",
        "comparison_mode": "exact",
        "stress_test_code": (
            "def generate_stress_tests():\n"
            "    n = 24000\n"
            "    nums = [-1000] * (n // 2 - 1) + [1, 2] + [1000] * (n // 2 - 1)\n"
            "    # Unique pair summing to 3 is at 0-indexed (n//2 - 1, n//2) -> 1-indexed (n//2, n//2 + 1)\n"
            "    return [\n"
            "        {\n"
            "            'name': 'Stress O(n) converging pointers (n=24000)',\n"
            "            'input': [nums, 3],\n"
            "            'expected': [n // 2, n // 2 + 1],\n"
            "        }\n"
            "    ]\n"
        ),
        "visible_tests": [
            {"name": "Basic sorted pair", "input": [[2, 7, 11, 15], 9], "expected": [1, 2]},
            {"name": "Outer endpoints", "input": [[2, 3, 4], 6], "expected": [1, 3]},
            {"name": "Negative and zero", "input": [[-1, 0], -1], "expected": [1, 2]},
        ],
        "hidden_tests": [
            {"name": "Duplicate values forming target", "input": [[1, 3, 3, 8], 6], "expected": [2, 3]},
            {"name": "All negative numbers", "input": [[-10, -5, -3, -1], -8], "expected": [2, 3]},
            {"name": "Adjacent pair at end", "input": [[1, 2, 3, 4, 4, 9, 56, 90], 8], "expected": [4, 5]},
            {"name": "Zero target with opposites", "input": [[-5, -2, 0, 2, 7], 0], "expected": [2, 4]},
            {"name": "Minimum length array", "input": [[5, 25], 30], "expected": [1, 2]},
        ],
        "hints": [
            "Because the array is sorted, you can decide deterministically whether the current sum is too small or too large.",
            "Start with `l = 0` and `r = len(numbers) - 1`. If `numbers[l] + numbers[r] < target`, increasing `l` is the only way to increase the sum; if `> target`, decreasing `r` is the only way to decrease it.",
            "Loop while `l < r`; when `numbers[l] + numbers[r] == target`, return `[l + 1, r + 1]` for 1-based indexing.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def twoSum(self, numbers: list[int], target: int) -> list[int]:\n"
                "        l, r = 0, len(numbers) - 1\n"
                "        while l < r:\n"
                "            total = numbers[l] + numbers[r]\n"
                "            if total < target:\n"
                "                l += 1\n"
                "            elif total > target:\n"
                "                r -= 1\n"
                "            else:\n"
                "                return [l + 1, r + 1]\n"
                "        return []\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(1)",
            "explanation": (
                "Sorted order ensures that when `numbers[l] + numbers[r] < target`, `numbers[l]` "
                "cannot pair with any element `<= r`, so incrementing `l` safely discards it. "
                "Symmetrically, decrementing `r` discards `numbers[r]` when the sum is too large."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #12 3Sum
    # ------------------------------------------------------------------
    {
        "id": 12,
        "slug": "3sum",
        "title": "3Sum",
        "act_slug": "two-pointers",
        "order": 3,
        "difficulty": "Medium",
        "pattern_tags": ["Two Pointers", "Sorting", "Deduplication"],
        "statement": (
            "Given an integer array `nums`, return all the triplets `[nums[i], nums[j], nums[k]]` "
            "such that `i != j`, `i != k`, `j != k`, and `nums[i] + nums[j] + nums[k] == 0`.\n\n"
            "The solution set must not contain duplicate triplets. Triplets and the outer list may be "
            "returned in any order."
        ),
        "examples": [
            {
                "input": "nums = [-1, 0, 1, 2, -1, -4]",
                "output": "[[-1, -1, 2], [-1, 0, 1]]",
                "explanation": "Distinct zero-sum triplets are [-1, -1, 2] and [-1, 0, 1].",
            },
            {
                "input": "nums = [0, 1, 1]",
                "output": "[]",
                "explanation": "The only triplet sums to 2 != 0.",
            },
            {
                "input": "nums = [0, 0, 0]",
                "output": "[[0, 0, 0]]",
                "explanation": "The single triplet sums to 0.",
            },
        ],
        "constraints": [
            "3 <= len(nums) <= 3000",
            "-10^5 <= nums[i] <= 10^5",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def threeSum(self, nums: list[int]) -> list[list[int]]:\n"
            "        pass\n"
        ),
        "method_name": "threeSum",
        "runner_type": "function",
        "comparison_mode": "unordered_nested",
        "visible_tests": [
            {
                "name": "Standard mixed array",
                "input": [[-1, 0, 1, 2, -1, -4]],
                "expected": [[-1, -1, 2], [-1, 0, 1]],
            },
            {"name": "No valid triplet", "input": [[0, 1, 1]], "expected": []},
            {"name": "Three zeros", "input": [[0, 0, 0]], "expected": [[0, 0, 0]]},
        ],
        "hidden_tests": [
            {"name": "Many zeros deduplicated", "input": [[0, 0, 0, 0, 0]], "expected": [[0, 0, 0]]},
            {"name": "All positive", "input": [[1, 2, 3, 4, 5]], "expected": []},
            {"name": "All negative", "input": [[-5, -4, -3, -2, -1]], "expected": []},
            {
                "name": "Multiple pairs for same anchor",
                "input": [[-2, 0, 1, 1, 2]],
                "expected": [[-2, 0, 2], [-2, 1, 1]],
            },
            {
                "name": "Heavy duplicates across all positions",
                "input": [[-2, -2, -2, 0, 0, 0, 2, 2, 2]],
                "expected": [[-2, 0, 2], [0, 0, 0]],
            },
            {
                "name": "Fewer than 3 elements",
                "input": [[0, 0]],
                "expected": [],
            },
        ],
        "hints": [
            "Sort the array first so equal values sit adjacent and you can reduce 3Sum to sorted Two Sum for each anchor `nums[i]`.",
            "After fixing `nums[i]`, run converging two pointers `l = i + 1` and `r = len(nums) - 1` seeking `-nums[i]`. Stop early if `nums[i] > 0`.",
            "Skip duplicate anchors (`if i > 0 and nums[i] == nums[i - 1]: continue`) and after recording a match advance `l` past any duplicate `nums[l]` values.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def threeSum(self, nums: list[int]) -> list[list[int]]:\n"
                "        nums.sort()\n"
                "        n = len(nums)\n"
                "        res: list[list[int]] = []\n"
                "        for i in range(n - 2):\n"
                "            if nums[i] > 0:\n"
                "                break\n"
                "            if i > 0 and nums[i] == nums[i - 1]:\n"
                "                continue\n"
                "            l, r = i + 1, n - 1\n"
                "            while l < r:\n"
                "                total = nums[i] + nums[l] + nums[r]\n"
                "                if total < 0:\n"
                "                    l += 1\n"
                "                elif total > 0:\n"
                "                    r -= 1\n"
                "                else:\n"
                "                    res.append([nums[i], nums[l], nums[r]])\n"
                "                    l += 1\n"
                "                    r -= 1\n"
                "                    while l < r and nums[l] == nums[l - 1]:\n"
                "                        l += 1\n"
                "                    while l < r and nums[r] == nums[r + 1]:\n"
                "                        r -= 1\n"
                "        return res\n"
            ),
            "time_complexity": "O(n^2)",
            "space_complexity": "O(1) auxiliary (ignoring sort/output)",
            "explanation": (
                "Sorting groups duplicates together and enables O(n) two-pointer scans for each anchor. "
                "Skipping identical anchor values and identical matched `l`/`r` values eliminates duplicate "
                "triplets without hashing."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #13 Container With Most Water
    # ------------------------------------------------------------------
    {
        "id": 13,
        "slug": "container-with-most-water",
        "title": "Container With Most Water",
        "act_slug": "two-pointers",
        "order": 4,
        "difficulty": "Medium",
        "pattern_tags": ["Two Pointers", "Greedy"],
        "statement": (
            "You are given an integer array `height` of length `n`. There are `n` vertical lines "
            "drawn such that the two endpoints of the `i`-th line are `(i, 0)` and `(i, height[i])`.\n\n"
            "Find two lines that together with the x-axis form a container holding the maximum amount "
            "of water, and return that maximum area. You may not slant the container."
        ),
        "examples": [
            {
                "input": "height = [1, 8, 6, 2, 5, 4, 8, 3, 7]",
                "output": "49",
                "explanation": "Lines at index 1 (height 8) and index 8 (height 7) hold min(8, 7) * (8 - 1) = 49.",
            },
            {
                "input": "height = [1, 1]",
                "output": "1",
                "explanation": "Only two lines exist: min(1, 1) * 1 = 1.",
            },
        ],
        "constraints": [
            "2 <= len(height) <= 10^5",
            "0 <= height[i] <= 10^4",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def maxArea(self, height: list[int]) -> int:\n"
            "        pass\n"
        ),
        "method_name": "maxArea",
        "runner_type": "function",
        "comparison_mode": "exact",
        "stress_test_code": (
            "def generate_stress_tests():\n"
            "    n = 20000\n"
            "    # Ramp up then down: optimal pair is around symmetric tall walls\n"
            "    height = [i % 1000 for i in range(n)]\n"
            "    height[100] = 10000\n"
            "    height[n - 101] = 10000\n"
            "    return [\n"
            "        {\n"
            "            'name': 'Stress O(n) wide container (n=20000)',\n"
            "            'input': [height],\n"
            "            'expected': 10000 * (n - 201),\n"
            "        }\n"
            "    ]\n"
        ),
        "visible_tests": [
            {"name": "Standard example", "input": [[1, 8, 6, 2, 5, 4, 8, 3, 7]], "expected": 49},
            {"name": "Minimum two lines", "input": [[1, 1]], "expected": 1},
        ],
        "hidden_tests": [
            {"name": "Zeros present", "input": [[0, 2, 0, 4, 0]], "expected": 4},
            {"name": "All zeros", "input": [[0, 0, 0, 0]], "expected": 0},
            {"name": "Strictly increasing", "input": [[1, 2, 3, 4, 5, 6]], "expected": 9},
            {"name": "Strictly decreasing", "input": [[6, 5, 4, 3, 2, 1]], "expected": 9},
            {"name": "Tall narrow center beats wide short outer", "input": [[1, 1, 100, 100, 1, 1]], "expected": 100},
            {"name": "Equal heights everywhere", "input": [[5, 5, 5, 5, 5]], "expected": 20},
        ],
        "hints": [
            "Area is `(r - l) * min(height[l], height[r])`. Start with the widest possible container: `l = 0`, `r = n - 1`.",
            "Every step inward reduces width by 1. Moving the taller wall can never increase `min(height[l], height[r])`, so it can never improve the area.",
            "At each step update `best = max(best, (r - l) * min(height[l], height[r]))`, then advance whichever pointer has the smaller height.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def maxArea(self, height: list[int]) -> int:\n"
                "        l, r = 0, len(height) - 1\n"
                "        best = 0\n"
                "        while l < r:\n"
                "            if height[l] < height[r]:\n"
                "                area = height[l] * (r - l)\n"
                "                l += 1\n"
                "            else:\n"
                "                area = height[r] * (r - l)\n"
                "                r -= 1\n"
                "            if area > best:\n"
                "                best = area\n"
                "        return best\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(1)",
            "explanation": (
                "The shorter wall bottlenecks the current container and has already achieved its "
                "maximum possible width against the opposite wall. Discarding the shorter wall each "
                "iteration eliminates all dominated pairs in O(n) time."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #14 Trapping Rain Water
    # ------------------------------------------------------------------
    {
        "id": 14,
        "slug": "trapping-rain-water",
        "title": "Trapping Rain Water",
        "act_slug": "two-pointers",
        "order": 5,
        "difficulty": "Hard",
        "pattern_tags": ["Two Pointers", "Prefix/Suffix Max"],
        "statement": (
            "Given `n` non-negative integers representing an elevation map where the width of each "
            "bar is `1`, compute how much water it can trap after raining."
        ),
        "examples": [
            {
                "input": "height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]",
                "output": "6",
                "explanation": "Water pools at indices 2 (1), 4 (1), 5 (2), 6 (1), and 9 (1) for a total of 6 units.",
            },
            {
                "input": "height = [4, 2, 0, 3, 2, 5]",
                "output": "9",
                "explanation": "Between heights 4 and 5, trapped water is 2 + 4 + 1 + 2 = 9 units.",
            },
        ],
        "constraints": [
            "0 <= len(height) <= 2 * 10^4",
            "0 <= height[i] <= 10^5",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def trap(self, height: list[int]) -> int:\n"
            "        pass\n"
        ),
        "method_name": "trap",
        "runner_type": "function",
        "comparison_mode": "exact",
        "stress_test_code": (
            "def generate_stress_tests():\n"
            "    n = 20000\n"
            "    # Bowl of height 1000 at ends, 0 in middle -> traps 1000 * (n - 2)\n"
            "    height = [1000] + [0] * (n - 2) + [1000]\n"
            "    return [\n"
            "        {\n"
            "            'name': 'Stress O(n) wide basin (n=20000)',\n"
            "            'input': [height],\n"
            "            'expected': 1000 * (n - 2),\n"
            "        }\n"
            "    ]\n"
        ),
        "visible_tests": [
            {"name": "Classic elevation map", "input": [[0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]], "expected": 6},
            {"name": "Deep basin", "input": [[4, 2, 0, 3, 2, 5]], "expected": 9},
        ],
        "hidden_tests": [
            {"name": "Empty elevation map", "input": [[]], "expected": 0},
            {"name": "Single bar", "input": [[5]], "expected": 0},
            {"name": "Two bars cannot trap water", "input": [[5, 3]], "expected": 0},
            {"name": "Monotonically increasing", "input": [[1, 2, 3, 4, 5]], "expected": 0},
            {"name": "Monotonically decreasing", "input": [[5, 4, 3, 2, 1]], "expected": 0},
            {"name": "Flat plateau", "input": [[3, 3, 3, 3]], "expected": 0},
            {"name": "Simple V-shaped trough", "input": [[5, 0, 5]], "expected": 5},
            {"name": "Multiple separated valleys", "input": [[3, 0, 2, 0, 4, 0, 2]], "expected": 9},
        ],
        "hints": [
            "At any index `i`, the water standing above bar `i` is `max(0, min(max_left[i], max_right[i]) - height[i])`.",
            "To eliminate the O(n) prefix/suffix max arrays, converge two pointers `l` and `r` while maintaining running `left_max` and `right_max`.",
            "Whenever `left_max <= right_max`, the water at `l` is guaranteed to be bounded by `left_max` regardless of unseen bars in the middle. Advance `l`, update `left_max`, and add `left_max - height[l]`; do the mirror for `r`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def trap(self, height: list[int]) -> int:\n"
                "        if len(height) < 3:\n"
                "            return 0\n"
                "        l, r = 0, len(height) - 1\n"
                "        left_max, right_max = height[l], height[r]\n"
                "        water = 0\n"
                "        while l < r:\n"
                "            if left_max <= right_max:\n"
                "                l += 1\n"
                "                if height[l] > left_max:\n"
                "                    left_max = height[l]\n"
                "                else:\n"
                "                    water += left_max - height[l]\n"
                "            else:\n"
                "                r -= 1\n"
                "                if height[r] > right_max:\n"
                "                    right_max = height[r]\n"
                "                else:\n"
                "                    water += right_max - height[r]\n"
                "        return water\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(1)",
            "explanation": (
                "Because `min(left_max, true_right_max)` equals `left_max` whenever `left_max <= right_max`, "
                "advancing the side with the smaller running maximum computes exact trapped water per bar "
                "in a single O(n) pass with O(1) space."
            ),
        },
    },
]
