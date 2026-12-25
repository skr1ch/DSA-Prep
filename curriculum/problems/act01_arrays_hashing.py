from __future__ import annotations

from typing import Any

PROBLEMS: list[dict[str, Any]] = [
    # ------------------------------------------------------------------
    # #1 Contains Duplicate
    # ------------------------------------------------------------------
    {
        "id": 1,
        "slug": "contains-duplicate",
        "title": "Contains Duplicate",
        "act_slug": "arrays-hashing",
        "order": 1,
        "difficulty": "Easy",
        "pattern_tags": ["Hash Set", "Array"],
        "statement": (
            "Given an integer array `nums`, return `True` if any value appears at least twice "
            "in the array, and return `False` if every element is distinct."
        ),
        "examples": [
            {
                "input": "nums = [1, 2, 3, 1]",
                "output": "True",
                "explanation": "The value 1 appears at indices 0 and 3.",
            },
            {
                "input": "nums = [1, 2, 3, 4]",
                "output": "False",
                "explanation": "All elements are distinct.",
            },
            {
                "input": "nums = [1, 1, 1, 3, 3, 4, 3, 2, 4, 2]",
                "output": "True",
                "explanation": "Multiple values repeat, including 1, 2, 3, and 4.",
            },
        ],
        "constraints": [
            "1 <= len(nums) <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def containsDuplicate(self, nums: list[int]) -> bool:\n"
            "        pass\n"
        ),
        "method_name": "containsDuplicate",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Basic duplicate", "input": [[1, 2, 3, 1]], "expected": True},
            {"name": "All distinct", "input": [[1, 2, 3, 4]], "expected": False},
            {"name": "Multiple duplicates", "input": [[1, 1, 1, 3, 3, 4, 3, 2, 4, 2]], "expected": True},
        ],
        "hidden_tests": [
            {"name": "Single element", "input": [[42]], "expected": False},
            {"name": "Two identical elements", "input": [[0, 0]], "expected": True},
            {"name": "Two distinct elements", "input": [[-1, 1]], "expected": False},
            {"name": "Negative duplicates", "input": [[-5, -2, -9, -5]], "expected": True},
            {"name": "Large boundary values distinct", "input": [[-10**9, 0, 10**9]], "expected": False},
            {"name": "Duplicate at very end", "input": [[1, 2, 3, 4, 5, 6, 7, 8, 9, 9]], "expected": True},
            {"name": "Empty array", "input": [[]], "expected": False},
        ],
        "hints": [
            "Instead of comparing every pair of elements in O(n^2) time, think about a data structure that supports O(1) average-time membership checks.",
            "Maintain a hash set of elements seen so far as you iterate left to right.",
            "For each number `x` in `nums`, if `x` is already in `seen`, immediately return `True`; otherwise add `x` to `seen`. If the loop finishes, return `False`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def containsDuplicate(self, nums: list[int]) -> bool:\n"
                "        seen: set[int] = set()\n"
                "        for x in nums:\n"
                "            if x in seen:\n"
                "                return True\n"
                "            seen.add(x)\n"
                "        return False\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(n)",
            "explanation": (
                "Iterate through `nums` once while storing visited values in a hash set. "
                "Each lookup and insertion takes O(1) average time, and returning immediately on "
                "the first collision avoids scanning the remainder of the array."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #2 Valid Anagram
    # ------------------------------------------------------------------
    {
        "id": 2,
        "slug": "valid-anagram",
        "title": "Valid Anagram",
        "act_slug": "arrays-hashing",
        "order": 2,
        "difficulty": "Easy",
        "pattern_tags": ["Hash Map", "Frequency Count", "String"],
        "statement": (
            "Given two strings `s` and `t`, return `True` if `t` is an anagram of `s`, and `False` otherwise.\n\n"
            "An anagram is a string formed by rearranging all characters of another string, using each "
            "original character the exact same number of times."
        ),
        "examples": [
            {
                "input": 's = "anagram", t = "nagaram"',
                "output": "True",
                "explanation": "Both strings contain three 'a's and one each of 'g', 'm', 'n', and 'r'.",
            },
            {
                "input": 's = "rat", t = "car"',
                "output": "False",
                "explanation": "'s' contains 't' while 't' contains 'c'.",
            },
        ],
        "constraints": [
            "1 <= len(s), len(t) <= 5 * 10^4",
            "`s` and `t` consist of lowercase English letters.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def isAnagram(self, s: str, t: str) -> bool:\n"
            "        pass\n"
        ),
        "method_name": "isAnagram",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Valid anagram", "input": ["anagram", "nagaram"], "expected": True},
            {"name": "Not an anagram", "input": ["rat", "car"], "expected": False},
        ],
        "hidden_tests": [
            {"name": "Different lengths", "input": ["ab", "a"], "expected": False},
            {"name": "Single matching char", "input": ["z", "z"], "expected": True},
            {"name": "Single different char", "input": ["a", "b"], "expected": False},
            {"name": "Same characters wrong counts", "input": ["aabb", "abbb"], "expected": False},
            {"name": "Repeated identical chars", "input": ["aaaa", "aaaa"], "expected": True},
            {"name": "Empty strings", "input": ["", ""], "expected": True},
            {"name": "Full alphabet reversed", "input": ["abcdefghijklmnopqrstuvwxyz", "zyxwvutsrqponmlkjihgfedcba"], "expected": True},
        ],
        "hints": [
            "Two strings are anagrams if and only if they have the same length and identical character frequencies.",
            "Use a frequency map (or a fixed 26-element array for lowercase English letters) rather than O(n log n) sorting.",
            "First check `len(s) != len(t)`. Then increment counts for characters in `s` and decrement for characters in `t`; verify all counts return to zero.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def isAnagram(self, s: str, t: str) -> bool:\n"
                "        if len(s) != len(t):\n"
                "            return False\n"
                "        counts = [0] * 26\n"
                "        base = ord('a')\n"
                "        for cs, ct in zip(s, t):\n"
                "            counts[ord(cs) - base] += 1\n"
                "            counts[ord(ct) - base] -= 1\n"
                "        return all(c == 0 for c in counts)\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(1)",
            "explanation": (
                "After verifying equal lengths, accumulate net frequency deltas across a 26-slot "
                "integer table. Every character balances to zero if and only if `t` is an anagram of `s`."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #3 Two Sum
    # ------------------------------------------------------------------
    {
        "id": 3,
        "slug": "two-sum",
        "title": "Two Sum",
        "act_slug": "arrays-hashing",
        "order": 3,
        "difficulty": "Easy",
        "pattern_tags": ["Hash Map", "Array"],
        "statement": (
            "Given an array of integers `nums` and an integer `target`, return the indices of the "
            "two numbers such that they add up to `target`.\n\n"
            "You may assume that each input has **exactly one** valid solution, and you may not use "
            "the same element twice. You can return the answer in any order."
        ),
        "examples": [
            {
                "input": "nums = [2, 7, 11, 15], target = 9",
                "output": "[0, 1]",
                "explanation": "nums[0] + nums[1] == 2 + 7 == 9.",
            },
            {
                "input": "nums = [3, 2, 4], target = 6",
                "output": "[1, 2]",
                "explanation": "nums[1] + nums[2] == 2 + 4 == 6.",
            },
            {
                "input": "nums = [3, 3], target = 6",
                "output": "[0, 1]",
                "explanation": "Both elements are 3 at distinct indices 0 and 1.",
            },
        ],
        "constraints": [
            "2 <= len(nums) <= 10^4",
            "-10^9 <= nums[i] <= 10^9",
            "-10^9 <= target <= 10^9",
            "Exactly one valid answer exists.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def twoSum(self, nums: list[int], target: int) -> list[int]:\n"
            "        pass\n"
        ),
        "method_name": "twoSum",
        "runner_type": "function",
        "comparison_mode": "unordered_list",
        "stress_test_code": (
            "def generate_stress_tests():\n"
            "    n = 25000\n"
            "    nums = [i * 2 for i in range(n)]\n"
            "    nums[-2] = 1_000_000_001\n"
            "    nums[-1] = 1_000_000_003\n"
            "    return [\n"
            "        {\n"
            "            'name': 'Stress O(n) pair at tail (n=25000)',\n"
            "            'input': [nums, 2_000_000_004],\n"
            "            'expected': [n - 2, n - 1],\n"
            "        }\n"
            "    ]\n"
        ),
        "visible_tests": [
            {"name": "Basic example", "input": [[2, 7, 11, 15], 9], "expected": [0, 1]},
            {"name": "Middle pair", "input": [[3, 2, 4], 6], "expected": [1, 2]},
            {"name": "Duplicate values", "input": [[3, 3], 6], "expected": [0, 1]},
        ],
        "hidden_tests": [
            {"name": "Negative numbers", "input": [[-3, 4, 3, 90], 0], "expected": [0, 2]},
            {"name": "All negative target", "input": [[-10, -20, -30, -40], -50], "expected": [1, 2]},
            {"name": "Zeros summing to zero", "input": [[0, 4, 3, 0], 0], "expected": [0, 3]},
            {"name": "First and last indices", "input": [[5, 1, 2, 8, 12], 17], "expected": [0, 4]},
            {"name": "Half target appears once before real pair", "input": [[3, 2, 4], 6], "expected": [1, 2]},
            {"name": "Large magnitude ints", "input": [[10**9, -10**9, 5, 7], 0], "expected": [0, 1]},
        ],
        "hints": [
            "For any element `x`, you know the exact partner value you need: `target - x`.",
            "Store previously visited values in a hash map `seen[value] = index` so checking for `target - x` takes O(1) time.",
            "Loop with `enumerate(nums)`. Check `if (target - x) in seen` BEFORE inserting `seen[x] = i` so an element can never pair with itself.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def twoSum(self, nums: list[int], target: int) -> list[int]:\n"
                "        seen: dict[int, int] = {}\n"
                "        for i, x in enumerate(nums):\n"
                "            need = target - x\n"
                "            if need in seen:\n"
                "                return [seen[need], i]\n"
                "            seen[x] = i\n"
                "        return []\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(n)",
            "explanation": (
                "Maintain a dictionary mapping each prior value to its index. At index `i`, checking "
                "`target - nums[i]` before inserting guarantees distinct indices and finds the pair "
                "in a single O(n) pass."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #4 Group Anagrams
    # ------------------------------------------------------------------
    {
        "id": 4,
        "slug": "group-anagrams",
        "title": "Group Anagrams",
        "act_slug": "arrays-hashing",
        "order": 4,
        "difficulty": "Medium",
        "pattern_tags": ["Hash Map", "Frequency Signature", "String"],
        "statement": (
            "Given an array of strings `strs`, group the anagrams together. You may return the "
            "groups in any order, and the strings within each group may also be in any order."
        ),
        "examples": [
            {
                "input": 'strs = ["eat", "tea", "tan", "ate", "nat", "bat"]',
                "output": '[["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]',
                "explanation": "Strings sharing the same multiset of characters are placed in the same group.",
            },
            {
                "input": 'strs = [""]',
                "output": '[[""]]',
                "explanation": "A single empty string forms its own group.",
            },
            {
                "input": 'strs = ["a"]',
                "output": '[["a"]]',
                "explanation": "A single one-letter string forms its own group.",
            },
        ],
        "constraints": [
            "1 <= len(strs) <= 10^4",
            "0 <= len(strs[i]) <= 100",
            "`strs[i]` consists of lowercase English letters.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:\n"
            "        pass\n"
        ),
        "method_name": "groupAnagrams",
        "runner_type": "function",
        "comparison_mode": "unordered_nested",
        "visible_tests": [
            {
                "name": "Standard anagram groups",
                "input": [["eat", "tea", "tan", "ate", "nat", "bat"]],
                "expected": [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]],
            },
            {"name": "Single empty string", "input": [[""]], "expected": [[""]]},
            {"name": "Single character string", "input": [["a"]], "expected": [["a"]]},
        ],
        "hidden_tests": [
            {
                "name": "Multiple empty strings",
                "input": [["", "", ""]],
                "expected": [["", "", ""]],
            },
            {
                "name": "No anagrams at all",
                "input": [["abc", "def", "ghi"]],
                "expected": [["abc"], ["def"], ["ghi"]],
            },
            {
                "name": "Duplicate identical strings",
                "input": [["ab", "ba", "ab", "cd"]],
                "expected": [["ab", "ba", "ab"], ["cd"]],
            },
            {
                "name": "Same character set different counts",
                "input": [["aab", "abb", "aba", "bab"]],
                "expected": [["aab", "aba"], ["abb", "bab"]],
            },
            {
                "name": "Empty input list",
                "input": [[]],
                "expected": [],
            },
            {
                "name": "Single-letter duplicates and distinct",
                "input": [["a", "b", "a", "c", "b"]],
                "expected": [["a", "a"], ["b", "b"], ["c"]],
            },
        ],
        "hints": [
            "Every equivalence class of anagrams shares a unique canonical key.",
            "For lowercase English letters, a 26-integer frequency tuple builds in O(k) time per word (avoiding the O(k log k) cost of sorting each string).",
            "Map `tuple(counts)` to a list of words in a `defaultdict(list)`, append each string to its signature bucket, and return `list(groups.values())`.",
        ],
        "solution": {
            "code": (
                "from collections import defaultdict\n"
                "\n"
                "class Solution:\n"
                "    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:\n"
                "        groups: defaultdict[tuple[int, ...], list[str]] = defaultdict(list)\n"
                "        base = ord('a')\n"
                "        for s in strs:\n"
                "            counts = [0] * 26\n"
                "            for ch in s:\n"
                "                counts[ord(ch) - base] += 1\n"
                "            groups[tuple(counts)].append(s)\n"
                "        return list(groups.values())\n"
            ),
            "time_complexity": "O(n * k)",
            "space_complexity": "O(n * k)",
            "explanation": (
                "Project each string of length `k` into a 26-element count tuple in O(k) time. "
                "Grouping by that hashable tuple in a `defaultdict(list)` partitions all `n` strings "
                "in O(n * k) total time."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #5 Top K Frequent Elements
    # ------------------------------------------------------------------
    {
        "id": 5,
        "slug": "top-k-frequent-elements",
        "title": "Top K Frequent Elements",
        "act_slug": "arrays-hashing",
        "order": 5,
        "difficulty": "Medium",
        "pattern_tags": ["Hash Map", "Bucket Sort", "Heap"],
        "statement": (
            "Given an integer array `nums` and an integer `k`, return the `k` most frequent elements. "
            "You may return the answer in any order.\n\n"
            "It is guaranteed that the answer is unique. Aim for a time complexity better than O(n log n)."
        ),
        "examples": [
            {
                "input": "nums = [1, 1, 1, 2, 2, 3], k = 2",
                "output": "[1, 2]",
                "explanation": "1 appears 3 times and 2 appears 2 times; 3 appears only once.",
            },
            {
                "input": "nums = [1], k = 1",
                "output": "[1]",
                "explanation": "Only one distinct element exists.",
            },
        ],
        "constraints": [
            "1 <= len(nums) <= 10^5",
            "-10^4 <= nums[i] <= 10^4",
            "1 <= k <= number of distinct elements in `nums`",
            "The answer is guaranteed to be unique.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def topKFrequent(self, nums: list[int], k: int) -> list[int]:\n"
            "        pass\n"
        ),
        "method_name": "topKFrequent",
        "runner_type": "function",
        "comparison_mode": "unordered_list",
        "visible_tests": [
            {"name": "Top 2 of 3 distinct", "input": [[1, 1, 1, 2, 2, 3], 2], "expected": [1, 2]},
            {"name": "Single element", "input": [[1], 1], "expected": [1]},
        ],
        "hidden_tests": [
            {"name": "Negative values", "input": [[-1, -1, -2, -2, -2, 3], 2], "expected": [-2, -1]},
            {"name": "All elements returned (k == distinct)", "input": [[4, 1, -1, 2, -1, 2, 3], 5], "expected": [-1, 2, 4, 1, 3]},
            {"name": "k equals 1 with tie among lower freqs", "input": [[5, 5, 5, 1, 2, 3], 1], "expected": [5]},
            {"name": "All identical values", "input": [[7, 7, 7, 7], 1], "expected": [7]},
            {"name": "Zeros and negatives", "input": [[0, 0, 0, -1, -1, 2], 2], "expected": [0, -1]},
            {"name": "Descending input frequencies", "input": [[10, 20, 20, 30, 30, 30, 40, 40, 40, 40], 2], "expected": [40, 30]},
        ],
        "hints": [
            "First count how many times each value appears using a hash map (`collections.Counter`).",
            "Every frequency lies in the bounded range `1..len(nums)`, which means you can index buckets directly by frequency instead of sorting.",
            "Create `buckets = [[] for _ in range(len(nums) + 1)]`, place each value into `buckets[freq]`, and scan from `len(nums)` down to `1` collecting values until you have `k`.",
        ],
        "solution": {
            "code": (
                "from collections import Counter\n"
                "\n"
                "class Solution:\n"
                "    def topKFrequent(self, nums: list[int], k: int) -> list[int]:\n"
                "        freq = Counter(nums)\n"
                "        buckets: list[list[int]] = [[] for _ in range(len(nums) + 1)]\n"
                "        for val, count in freq.items():\n"
                "            buckets[count].append(val)\n"
                "        res: list[int] = []\n"
                "        for count in range(len(buckets) - 1, 0, -1):\n"
                "            for val in buckets[count]:\n"
                "                res.append(val)\n"
                "                if len(res) == k:\n"
                "                    return res\n"
                "        return res\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(n)",
            "explanation": (
                "Count element frequencies with `Counter`, distribute distinct values into frequency "
                "buckets of size `n + 1`, and collect from highest frequency downward until `k` "
                "elements are gathered. Each element is placed and read once, achieving linear O(n) time."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #6 Encode and Decode Strings
    # ------------------------------------------------------------------
    {
        "id": 6,
        "slug": "encode-and-decode-strings",
        "title": "Encode and Decode Strings",
        "act_slug": "arrays-hashing",
        "order": 6,
        "difficulty": "Medium",
        "pattern_tags": ["String", "Serialization", "Length Prefix"],
        "statement": (
            "Design an algorithm to encode a list of strings into a single string, and decode that "
            "encoded string back into the original list of strings.\n\n"
            "Implement `encode(self, strs: list[str]) -> str` and `decode(self, s: str) -> list[str]` "
            "on `class Solution`. Your encoding must be stateless and work for any possible characters "
            "inside the strings, including delimiters, digits, whitespace, empty strings, and Unicode."
        ),
        "examples": [
            {
                "input": 'strs = ["lint", "code", "love", "you"]',
                "output": '["lint", "code", "love", "you"]',
                "explanation": "Calling decode(encode(strs)) reconstructs the exact input list.",
            },
            {
                "input": 'strs = ["we", "say", ":", "yes", "!@#$%^&*()"]',
                "output": '["we", "say", ":", "yes", "!@#$%^&*()"]',
                "explanation": "Special characters and colons inside strings do not corrupt boundaries.",
            },
        ],
        "constraints": [
            "0 <= len(strs) <= 200",
            "0 <= len(strs[i]) <= 200",
            "`strs[i]` may contain any valid characters, including ASCII symbols and empty strings.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def encode(self, strs: list[str]) -> str:\n"
            "        pass\n"
            "\n"
            "    def decode(self, s: str) -> list[str]:\n"
            "        pass\n"
        ),
        "method_name": None,
        "runner_type": "custom_validator",
        "comparison_mode": "exact",
        "validator_code": (
            "def validate(user_module, test_input, expected):\n"
            "    sol_cls = getattr(user_module, 'Solution', None)\n"
            "    if sol_cls is None:\n"
            "        return False, None, \"Class 'Solution' is not defined.\"\n"
            "    sol = sol_cls()\n"
            "    if not hasattr(sol, 'encode') or not hasattr(sol, 'decode'):\n"
            "        return False, None, \"Solution must define both 'encode' and 'decode' methods.\"\n"
            "    strs = test_input[0]\n"
            "    encoded = sol.encode(list(strs))\n"
            "    if not isinstance(encoded, str):\n"
            "        return False, encoded, f'encode() must return str, got {type(encoded).__name__}'\n"
            "    decoded = sol.decode(encoded)\n"
            "    target = strs if expected is None else expected\n"
            "    if not isinstance(decoded, list):\n"
            "        return False, decoded, f'decode() must return list[str], got {type(decoded).__name__}'\n"
            "    if decoded != target:\n"
            "        return False, decoded, f'Round-trip mismatch: expected {target!r}, got {decoded!r}'\n"
            "    return True, decoded, None\n"
        ),
        "visible_tests": [
            {
                "name": "Basic words",
                "input": [["lint", "code", "love", "you"]],
                "expected": ["lint", "code", "love", "you"],
            },
            {
                "name": "Symbols and punctuation",
                "input": [["we", "say", ":", "yes", "!@#$%^&*()"]],
                "expected": ["we", "say", ":", "yes", "!@#$%^&*()"],
            },
        ],
        "hidden_tests": [
            {"name": "Empty list", "input": [[]], "expected": []},
            {"name": "Single empty string", "input": [[""]], "expected": [""]},
            {"name": "Multiple empty strings", "input": [["", "", ""]], "expected": ["", "", ""]},
            {
                "name": "Strings containing length-prefix lookalikes",
                "input": [["4#abcd", "0#", "12#hello#world", "#"]],
                "expected": ["4#abcd", "0#", "12#hello#world", "#"],
            },
            {
                "name": "Newlines and tabs",
                "input": [["line1\nline2", "\t", "a\r\nb"]],
                "expected": ["line1\nline2", "\t", "a\r\nb"],
            },
            {
                "name": "Unicode characters",
                "input": [["alpha", "beta-gamma", "caf\u00e9", "\u03c0=3.14"]],
                "expected": ["alpha", "beta-gamma", "caf\u00e9", "\u03c0=3.14"],
            },
        ],
        "hints": [
            "A naive delimiter like `','` or `'#'` fails as soon as an input string itself contains that delimiter.",
            "Prefix every string with its exact length followed by a single delimiter (e.g., `f'{len(w)}#{w}'`).",
            "To decode, scan from index `i` to the next `'#'` to parse integer `length`, then slice `s[j + 1 : j + 1 + length]` and advance `i` past the payload.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def encode(self, strs: list[str]) -> str:\n"
                "        return ''.join(f'{len(s)}#{s}' for s in strs)\n"
                "\n"
                "    def decode(self, s: str) -> list[str]:\n"
                "        res: list[str] = []\n"
                "        i = 0\n"
                "        n = len(s)\n"
                "        while i < n:\n"
                "            j = s.index('#', i)\n"
                "            length = int(s[i:j])\n"
                "            start = j + 1\n"
                "            end = start + length\n"
                "            res.append(s[start:end])\n"
                "            i = end\n"
                "        return res\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(n)",
            "explanation": (
                "Length-prefixed framing (`<len>#<payload>`) makes decoding completely unambiguous "
                "because the decoder reads the exact byte/character count and jumps straight over "
                "any `#` or digits inside the payload."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #7 Product of Array Except Self
    # ------------------------------------------------------------------
    {
        "id": 7,
        "slug": "product-of-array-except-self",
        "title": "Product of Array Except Self",
        "act_slug": "arrays-hashing",
        "order": 7,
        "difficulty": "Medium",
        "pattern_tags": ["Prefix/Suffix", "Array"],
        "statement": (
            "Given an integer array `nums`, return an array `answer` such that `answer[i]` is equal "
            "to the product of all elements of `nums` except `nums[i]`.\n\n"
            "You must write an algorithm that runs in **O(n)** time and **without using the division "
            "operation**. The product of any prefix or suffix of `nums` is guaranteed to fit in a "
            "32-bit signed integer."
        ),
        "examples": [
            {
                "input": "nums = [1, 2, 3, 4]",
                "output": "[24, 12, 8, 6]",
                "explanation": "For index 0: 2*3*4=24; index 1: 1*3*4=12; index 2: 1*2*4=8; index 3: 1*2*3=6.",
            },
            {
                "input": "nums = [-1, 1, 0, -3, 3]",
                "output": "[0, 0, 9, 0, 0]",
                "explanation": "Only index 2 (where 0 sits) has a non-zero product of remaining elements: (-1)*1*(-3)*3 = 9.",
            },
        ],
        "constraints": [
            "2 <= len(nums) <= 10^5",
            "-30 <= nums[i] <= 30",
            "The product of any prefix or suffix fits in a 32-bit integer.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def productExceptSelf(self, nums: list[int]) -> list[int]:\n"
            "        pass\n"
        ),
        "method_name": "productExceptSelf",
        "runner_type": "function",
        "comparison_mode": "exact",
        "stress_test_code": (
            "def generate_stress_tests():\n"
            "    n = 16000\n"
            "    nums = [1 if i % 2 == 0 else -1 for i in range(n)]\n"
            "    nums[0] = 2\n"
            "    nums[-1] = 3\n"
            "    # Total product is 2 * 3 * (-1)^(n//2 - 1) = 6 * (-1)^7999 = -6\n"
            "    total = -6\n"
            "    expected = [total // x for x in nums]\n"
            "    return [\n"
            "        {\n"
            "            'name': 'Stress O(n) prefix/suffix (n=16000)',\n"
            "            'input': [nums],\n"
            "            'expected': expected,\n"
            "        }\n"
            "    ]\n"
        ),
        "visible_tests": [
            {"name": "Positive integers", "input": [[1, 2, 3, 4]], "expected": [24, 12, 8, 6]},
            {"name": "Contains single zero", "input": [[-1, 1, 0, -3, 3]], "expected": [0, 0, 9, 0, 0]},
        ],
        "hidden_tests": [
            {"name": "Two elements", "input": [[5, 7]], "expected": [7, 5]},
            {"name": "Two zeros yield all zeros", "input": [[0, 2, 0, 4]], "expected": [0, 0, 0, 0]},
            {"name": "All zeros", "input": [[0, 0, 0]], "expected": [0, 0, 0]},
            {"name": "All negative numbers", "input": [[-1, -2, -3, -4]], "expected": [-24, -12, -8, -6]},
            {"name": "All ones", "input": [[1, 1, 1, 1]], "expected": [1, 1, 1, 1]},
            {"name": "Zero at first index", "input": [[0, 2, 3, 4]], "expected": [24, 0, 0, 0]},
            {"name": "Zero at last index", "input": [[2, 3, 4, 0]], "expected": [0, 0, 0, 24]},
        ],
        "hints": [
            "The product of all elements except `nums[i]` equals `(product of elements strictly left of i) * (product of elements strictly right of i)`.",
            "You can store prefix products directly inside the output array during a left-to-right pass.",
            "Then sweep right-to-left carrying a single scalar `suffix = 1`: multiply `res[i] *= suffix`, then update `suffix *= nums[i]`, giving O(1) extra space beyond the output.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def productExceptSelf(self, nums: list[int]) -> list[int]:\n"
                "        n = len(nums)\n"
                "        res = [1] * n\n"
                "        prefix = 1\n"
                "        for i in range(n):\n"
                "            res[i] = prefix\n"
                "            prefix *= nums[i]\n"
                "        suffix = 1\n"
                "        for i in range(n - 1, -1, -1):\n"
                "            res[i] *= suffix\n"
                "            suffix *= nums[i]\n"
                "        return res\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(1) auxiliary",
            "explanation": (
                "Pass 1 writes the product of `nums[0..i-1]` into `res[i]`. Pass 2 multiplies each "
                "`res[i]` by the running suffix product of `nums[i+1..n-1]`. Division is never used, "
                "so single and multiple zeros are handled naturally."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #8 Valid Sudoku
    # ------------------------------------------------------------------
    {
        "id": 8,
        "slug": "valid-sudoku",
        "title": "Valid Sudoku",
        "act_slug": "arrays-hashing",
        "order": 8,
        "difficulty": "Medium",
        "pattern_tags": ["Hash Set", "Matrix", "Validation"],
        "statement": (
            "Determine if a `9 x 9` Sudoku `board` is valid. Only the filled cells need to be "
            "validated according to the following rules:\n\n"
            "1. Each row must contain the digits `'1'`-`'9'` without repetition.\n"
            "2. Each column must contain the digits `'1'`-`'9'` without repetition.\n"
            "3. Each of the nine `3 x 3` sub-boxes of the grid must contain the digits `'1'`-`'9'` without repetition.\n\n"
            "Empty cells are represented by `'.'`. A partially filled board can be valid even if it "
            "is not necessarily solvable."
        ),
        "examples": [
            {
                "input": "board = standard valid partial 9x9 grid",
                "output": "True",
                "explanation": "No row, column, or 3x3 sub-box contains a duplicate digit.",
            },
            {
                "input": "board = same grid with board[0][0] changed from '5' to '8'",
                "output": "False",
                "explanation": "Two '8's appear in the top-left 3x3 sub-box and first column.",
            },
        ],
        "constraints": [
            "len(board) == 9 and len(board[r]) == 9",
            "board[r][c] is a digit '1'-'9' or '.'.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def isValidSudoku(self, board: list[list[str]]) -> bool:\n"
            "        pass\n"
        ),
        "method_name": "isValidSudoku",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {
                "name": "Valid partial board",
                "input": [
                    [
                        ["5", "3", ".", ".", "7", ".", ".", ".", "."],
                        ["6", ".", ".", "1", "9", "5", ".", ".", "."],
                        [".", "9", "8", ".", ".", ".", ".", "6", "."],
                        ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
                        ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
                        ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
                        [".", "6", ".", ".", ".", ".", "2", "8", "."],
                        [".", ".", ".", "4", "1", "9", ".", ".", "5"],
                        [".", ".", ".", ".", "8", ".", ".", "7", "9"],
                    ]
                ],
                "expected": True,
            },
            {
                "name": "Duplicate in top-left box and column",
                "input": [
                    [
                        ["8", "3", ".", ".", "7", ".", ".", ".", "."],
                        ["6", ".", ".", "1", "9", "5", ".", ".", "."],
                        [".", "9", "8", ".", ".", ".", ".", "6", "."],
                        ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
                        ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
                        ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
                        [".", "6", ".", ".", ".", ".", "2", "8", "."],
                        [".", ".", ".", "4", "1", "9", ".", ".", "5"],
                        [".", ".", ".", ".", "8", ".", ".", "7", "9"],
                    ]
                ],
                "expected": False,
            },
        ],
        "hidden_tests": [
            {
                "name": "Completely empty board",
                "input": [[["." for _ in range(9)] for _ in range(9)]],
                "expected": True,
            },
            {
                "name": "Row duplicate only",
                "input": [
                    [
                        ["1", ".", ".", ".", ".", ".", ".", ".", "1"],
                        [".", ".", ".", ".", ".", ".", ".", ".", "."],
                        [".", ".", ".", ".", ".", ".", ".", ".", "."],
                        [".", ".", ".", ".", ".", ".", ".", ".", "."],
                        [".", ".", ".", ".", ".", ".", ".", ".", "."],
                        [".", ".", ".", ".", ".", ".", ".", ".", "."],
                        [".", ".", ".", ".", ".", ".", ".", ".", "."],
                        [".", ".", ".", ".", ".", ".", ".", ".", "."],
                        [".", ".", ".", ".", ".", ".", ".", ".", "."],
                    ]
                ],
                "expected": False,
            },
            {
                "name": "Column duplicate only",
                "input": [
                    [
                        [".", ".", ".", ".", "5", ".", ".", ".", "."],
                        [".", ".", ".", ".", ".", ".", ".", ".", "."],
                        [".", ".", ".", ".", ".", ".", ".", ".", "."],
                        [".", ".", ".", ".", ".", ".", ".", ".", "."],
                        [".", ".", ".", ".", ".", ".", ".", ".", "."],
                        [".", ".", ".", ".", ".", ".", ".", ".", "."],
                        [".", ".", ".", ".", ".", ".", ".", ".", "."],
                        [".", ".", ".", ".", ".", ".", ".", ".", "."],
                        [".", ".", ".", ".", "5", ".", ".", ".", "."],
                    ]
                ],
                "expected": False,
            },
            {
                "name": "Bottom-right 3x3 box duplicate only",
                "input": [
                    [
                        [".", ".", ".", ".", ".", ".", ".", ".", "."],
                        [".", ".", ".", ".", ".", ".", ".", ".", "."],
                        [".", ".", ".", ".", ".", ".", ".", ".", "."],
                        [".", ".", ".", ".", ".", ".", ".", ".", "."],
                        [".", ".", ".", ".", ".", ".", ".", ".", "."],
                        [".", ".", ".", ".", ".", ".", ".", ".", "."],
                        [".", ".", ".", ".", ".", ".", "9", ".", "."],
                        [".", ".", ".", ".", ".", ".", ".", "9", "."],
                        [".", ".", ".", ".", ".", ".", ".", ".", "."],
                    ]
                ],
                "expected": False,
            },
            {
                "name": "Complete valid solved board",
                "input": [
                    [
                        ["5", "3", "4", "6", "7", "8", "9", "1", "2"],
                        ["6", "7", "2", "1", "9", "5", "3", "4", "8"],
                        ["1", "9", "8", "3", "4", "2", "5", "6", "7"],
                        ["8", "5", "9", "7", "6", "1", "4", "2", "3"],
                        ["4", "2", "6", "8", "5", "3", "7", "9", "1"],
                        ["7", "1", "3", "9", "2", "4", "8", "5", "6"],
                        ["9", "6", "1", "5", "3", "7", "2", "8", "4"],
                        ["2", "8", "7", "4", "1", "9", "6", "3", "5"],
                        ["3", "4", "5", "2", "8", "6", "1", "7", "9"],
                    ]
                ],
                "expected": True,
            },
            {
                "name": "Same digit on main diagonal across distinct boxes",
                "input": [
                    [
                        ["1", ".", ".", ".", ".", ".", ".", ".", "."],
                        [".", ".", ".", "1", ".", ".", ".", ".", "."],
                        [".", ".", ".", ".", ".", ".", "1", ".", "."],
                        [".", "1", ".", ".", ".", ".", ".", ".", "."],
                        [".", ".", ".", ".", "1", ".", ".", ".", "."],
                        [".", ".", ".", ".", ".", ".", ".", "1", "."],
                        [".", ".", "1", ".", ".", ".", ".", ".", "."],
                        [".", ".", ".", ".", ".", "1", ".", ".", "."],
                        [".", ".", ".", ".", ".", ".", ".", ".", "1"],
                    ]
                ],
                "expected": True,
            },
        ],
        "hints": [
            "Every non-empty cell `(r, c)` belongs to exactly one row `r`, one column `c`, and one `3 x 3` sub-box.",
            "You can index the `3 x 3` sub-box by `(r // 3, c // 3)` (or `3 * (r // 3) + c // 3`).",
            "Maintain three collections of sets: `rows[r]`, `cols[c]`, and `boxes[(r // 3, c // 3)]`. In a single pass over all 81 cells, return `False` if the digit already exists in any of the three sets.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def isValidSudoku(self, board: list[list[str]]) -> bool:\n"
                "        rows: list[set[str]] = [set() for _ in range(9)]\n"
                "        cols: list[set[str]] = [set() for _ in range(9)]\n"
                "        boxes: list[set[str]] = [set() for _ in range(9)]\n"
                "        for r in range(9):\n"
                "            for c in range(9):\n"
                "                val = board[r][c]\n"
                "                if val == '.':\n"
                "                    continue\n"
                "                box_id = (r // 3) * 3 + (c // 3)\n"
                "                if val in rows[r] or val in cols[c] or val in boxes[box_id]:\n"
                "                    return False\n"
                "                rows[r].add(val)\n"
                "                cols[c].add(val)\n"
                "                boxes[box_id].add(val)\n"
                "        return True\n"
            ),
            "time_complexity": "O(1) (81 cells)",
            "space_complexity": "O(1) (at most 243 entries)",
            "explanation": (
                "Track seen digits in 9 row sets, 9 column sets, and 9 box sets indexed by "
                "`(r // 3) * 3 + (c // 3)`. A single pass validates all three constraints simultaneously."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #9 Longest Consecutive Sequence
    # ------------------------------------------------------------------
    {
        "id": 9,
        "slug": "longest-consecutive-sequence",
        "title": "Longest Consecutive Sequence",
        "act_slug": "arrays-hashing",
        "order": 9,
        "difficulty": "Medium",
        "pattern_tags": ["Hash Set", "Sequence Detection"],
        "statement": (
            "Given an unsorted array of integers `nums`, return the length of the longest consecutive "
            "elements sequence (integers `x, x + 1, x + 2, ...` appearing anywhere in `nums`).\n\n"
            "You must write an algorithm that runs in **O(n)** time."
        ),
        "examples": [
            {
                "input": "nums = [100, 4, 200, 1, 3, 2]",
                "output": "4",
                "explanation": "The longest consecutive sequence is [1, 2, 3, 4], which has length 4.",
            },
            {
                "input": "nums = [0, 3, 7, 2, 5, 8, 4, 6, 0, 1]",
                "output": "9",
                "explanation": "The sequence [0, 1, 2, 3, 4, 5, 6, 7, 8] has length 9; duplicate 0 does not extend it.",
            },
        ],
        "constraints": [
            "0 <= len(nums) <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def longestConsecutive(self, nums: list[int]) -> int:\n"
            "        pass\n"
        ),
        "method_name": "longestConsecutive",
        "runner_type": "function",
        "comparison_mode": "exact",
        "stress_test_code": (
            "def generate_stress_tests():\n"
            "    # Descending 25000-element sequence: naive scan from every x is O(n^2) -> TLE,\n"
            "    # while starting only when (x - 1) not in set is O(n).\n"
            "    n = 25000\n"
            "    nums = list(range(n, 0, -1))\n"
            "    return [\n"
            "        {\n"
            "            'name': 'Stress O(n) descending run (n=25000)',\n"
            "            'input': [nums],\n"
            "            'expected': n,\n"
            "        }\n"
            "    ]\n"
        ),
        "visible_tests": [
            {"name": "Basic unsorted array", "input": [[100, 4, 200, 1, 3, 2]], "expected": 4},
            {"name": "With duplicates", "input": [[0, 3, 7, 2, 5, 8, 4, 6, 0, 1]], "expected": 9},
        ],
        "hidden_tests": [
            {"name": "Empty array", "input": [[]], "expected": 0},
            {"name": "Single element", "input": [[7]], "expected": 1},
            {"name": "All duplicates", "input": [[2, 2, 2, 2]], "expected": 1},
            {"name": "Negative consecutive run", "input": [[-3, -2, -1, 0, 1, 10]], "expected": 5},
            {"name": "No consecutive elements", "input": [[10, 30, 20, 50, 40]], "expected": 1},
            {"name": "Two competing sequences", "input": [[10, 11, 12, 1, 2, 3, 4, 5]], "expected": 5},
            {"name": "Large boundary gaps", "input": [[-10**9, -10**9 + 1, 10**9 - 1, 10**9]], "expected": 2},
        ],
        "hints": [
            "Sorting takes O(n log n). To hit O(n), put all elements into a hash set for O(1) membership tests.",
            "Avoid recounting the same run from interior elements: a number `x` is the start of a sequence if and only if `x - 1` is NOT in the set.",
            "Iterate over the deduplicated set `num_set`. Whenever `x - 1 not in num_set`, count upward `x + 1, x + 2, ...` while present and update `best`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def longestConsecutive(self, nums: list[int]) -> int:\n"
                "        num_set = set(nums)\n"
                "        best = 0\n"
                "        for x in num_set:\n"
                "            if x - 1 not in num_set:\n"
                "                length = 1\n"
                "                while x + length in num_set:\n"
                "                    length += 1\n"
                "                if length > best:\n"
                "                    best = length\n"
                "        return best\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(n)",
            "explanation": (
                "Iterating over `set(nums)` and expanding upward only from sequence starts (`x - 1` absent) "
                "ensures every distinct number is visited at most twice (once in the outer loop, once in "
                "the inner `while` loop), guaranteeing O(n) total time."
            ),
        },
    },
]
