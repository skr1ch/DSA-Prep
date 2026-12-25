from __future__ import annotations

from typing import Any

PROBLEMS: list[dict[str, Any]] = [
    # ------------------------------------------------------------------
    # #144 Single Number
    # ------------------------------------------------------------------
    {
        "id": 144,
        "slug": "single-number",
        "title": "Single Number",
        "act_slug": "bit-manipulation",
        "order": 1,
        "difficulty": "Easy",
        "pattern_tags": ["Bit Manipulation", "XOR"],
        "statement": (
            "Given a non-empty array of integers `nums`, every element appears **twice** except for "
            "one unique element that appears only once.\n\n"
            "Find and return that single element in O(n) time and O(1) extra space."
        ),
        "examples": [
            {
                "input": "nums = [2, 2, 1]",
                "output": "1",
                "explanation": "2 appears twice and cancels out, leaving 1.",
            },
            {
                "input": "nums = [4, 1, 2, 1, 2]",
                "output": "4",
                "explanation": "1 and 2 each appear twice; 4 appears once.",
            },
            {
                "input": "nums = [1]",
                "output": "1",
                "explanation": "Only one element is present.",
            },
        ],
        "constraints": [
            "1 <= len(nums) <= 3 * 10^4",
            "-3 * 10^4 <= nums[i] <= 3 * 10^4",
            "Every element in `nums` appears twice except for one element which appears once.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def singleNumber(self, nums: list[int]) -> int:\n"
            "        pass\n"
        ),
        "method_name": "singleNumber",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Three elements", "input": [[2, 2, 1]], "expected": 1},
            {"name": "Five elements unsorted", "input": [[4, 1, 2, 1, 2]], "expected": 4},
            {"name": "Single element", "input": [[1]], "expected": 1},
        ],
        "hidden_tests": [
            {"name": "Single negative element", "input": [[-7, 3, 3]], "expected": -7},
            {"name": "Zero is unique", "input": [[5, -5, 0, 5, -5]], "expected": 0},
            {"name": "All negative values", "input": [[-1, -2, -3, -1, -3]], "expected": -2},
            {"name": "Boundary magnitude values", "input": [[30000, -30000, 30000]], "expected": -30000},
            {"name": "Unique at very end", "input": [[10, 20, 10, 30, 20, 30, 99]], "expected": 99},
        ],
        "hints": [
            "Recall two properties of bitwise XOR (`^`): `x ^ x == 0` and `x ^ 0 == x`.",
            "XOR is commutative and associative, so the order of elements does not matter.",
            "Initialize `ans = 0` and compute `ans ^= x` for every `x` in `nums`. Every duplicate pair cancels to `0`, leaving the unique value.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def singleNumber(self, nums: list[int]) -> int:\n"
                "        ans = 0\n"
                "        for x in nums:\n"
                "            ans ^= x\n"
                "        return ans\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(1)",
            "explanation": (
                "XORing every integer cancels every identical pair (`x ^ x == 0`), leaving `0 ^ unique == unique` "
                "in a single linear scan with O(1) memory."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #145 Number of 1 Bits
    # ------------------------------------------------------------------
    {
        "id": 145,
        "slug": "number-of-1-bits",
        "title": "Number of 1 Bits",
        "act_slug": "bit-manipulation",
        "order": 2,
        "difficulty": "Easy",
        "pattern_tags": ["Bit Manipulation", "Brian Kernighan"],
        "statement": (
            "Given a non-negative integer `n`, return the number of set bits (`1` bits) in its binary "
            "representation (also known as its **Hamming weight**)."
        ),
        "examples": [
            {
                "input": "n = 11",
                "output": "3",
                "explanation": "Binary 1011 has three set bits.",
            },
            {
                "input": "n = 128",
                "output": "1",
                "explanation": "Binary 10000000 has one set bit.",
            },
            {
                "input": "n = 2147483645",
                "output": "30",
                "explanation": "Binary 1111111111111111111111111111101 has thirty set bits.",
            },
        ],
        "constraints": [
            "0 <= n <= 2^31 - 1",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def hammingWeight(self, n: int) -> int:\n"
            "        pass\n"
        ),
        "method_name": "hammingWeight",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "n = 11 (1011)", "input": [11], "expected": 3},
            {"name": "Power of two 128", "input": [128], "expected": 1},
            {"name": "30 set bits", "input": [2147483645], "expected": 30},
        ],
        "hidden_tests": [
            {"name": "Zero has 0 set bits", "input": [0], "expected": 0},
            {"name": "One has 1 set bit", "input": [1], "expected": 1},
            {"name": "All 31 lower bits set (2^31 - 1)", "input": [2147483647], "expected": 31},
            {"name": "Alternating bits 0x55555555", "input": [0x55555555], "expected": 16},
            {"name": "Highest signed bit 2^30", "input": [1 << 30], "expected": 1},
        ],
        "hints": [
            "You can test the least significant bit with `n & 1` and shift `n >>= 1`, taking up to 31 iterations.",
            "Brian Kernighan's trick is even sharper: `n & (n - 1)` clears the **lowest set 1-bit** of `n` in one step.",
            "Loop `while n: n &= n - 1; count += 1` so the loop executes only `k` times where `k` is the number of 1-bits.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def hammingWeight(self, n: int) -> int:\n"
                "        count = 0\n"
                "        while n:\n"
                "            n &= n - 1\n"
                "            count += 1\n"
                "        return count\n"
            ),
            "time_complexity": "O(k) <= O(32)",
            "space_complexity": "O(1)",
            "explanation": (
                "Subtracting 1 flips the lowest set bit to 0 and all lower 0s to 1, so `n & (n - 1)` "
                "clears exactly one set bit per iteration until `n` reaches zero."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #146 Counting Bits
    # ------------------------------------------------------------------
    {
        "id": 146,
        "slug": "counting-bits",
        "title": "Counting Bits",
        "act_slug": "bit-manipulation",
        "order": 3,
        "difficulty": "Easy",
        "pattern_tags": ["Bit Manipulation", "1-D DP"],
        "statement": (
            "Given an integer `n`, return an array `ans` of length `n + 1` such that for each `i` "
            "(`0 <= i <= n`), `ans[i]` is the **number of `1`s** in the binary representation of `i`.\n\n"
            "Aim for a single O(n) pass without calling a separate popcount loop on each element."
        ),
        "examples": [
            {
                "input": "n = 2",
                "output": "[0, 1, 1]",
                "explanation": "0 -> 0, 1 -> 1, 2 (10) -> 1.",
            },
            {
                "input": "n = 5",
                "output": "[0, 1, 1, 2, 1, 2]",
                "explanation": "Binary counts for 0..5 are [0, 1, 1, 2, 1, 2].",
            },
        ],
        "constraints": [
            "0 <= n <= 10^5",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def countBits(self, n: int) -> list[int]:\n"
            "        pass\n"
        ),
        "method_name": "countBits",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "n = 2", "input": [2], "expected": [0, 1, 1]},
            {"name": "n = 5", "input": [5], "expected": [0, 1, 1, 2, 1, 2]},
        ],
        "hidden_tests": [
            {"name": "n = 0", "input": [0], "expected": [0]},
            {"name": "n = 1", "input": [1], "expected": [0, 1]},
            {"name": "Power of two boundary n = 8", "input": [8], "expected": [0, 1, 1, 2, 1, 2, 2, 3, 1]},
            {"name": "All bits up to 15", "input": [15], "expected": [0, 1, 1, 2, 1, 2, 2, 3, 1, 2, 2, 3, 2, 3, 3, 4]},
            {"name": "n = 16", "input": [16], "expected": [0, 1, 1, 2, 1, 2, 2, 3, 1, 2, 2, 3, 2, 3, 3, 4, 1]},
        ],
        "hints": [
            "Relate the binary representation of `i` to a strictly smaller integer whose popcount you have already computed.",
            "Shifting `i` right by 1 (`i >> 1`) drops only the least significant bit (`i & 1`).",
            "Therefore `ans[i] = ans[i >> 1] + (i & 1)` fills `ans[1..n]` in O(1) per entry for O(n) total time.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def countBits(self, n: int) -> list[int]:\n"
                "        ans = [0] * (n + 1)\n"
                "        for i in range(1, n + 1):\n"
                "            ans[i] = ans[i >> 1] + (i & 1)\n"
                "        return ans\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(n)",
            "explanation": (
                "Right-shifting `i` by 1 maps it to an already-solved index `i >> 1`, and `(i & 1)` adds "
                "back the dropped least significant bit in O(1) per integer."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #147 Reverse Bits
    # ------------------------------------------------------------------
    {
        "id": 147,
        "slug": "reverse-bits",
        "title": "Reverse Bits",
        "act_slug": "bit-manipulation",
        "order": 4,
        "difficulty": "Easy",
        "pattern_tags": ["Bit Manipulation", "Fixed-Width Bits"],
        "statement": (
            "Reverse all **32 bits** of a given 32-bit unsigned integer `n` and return the resulting "
            "unsigned integer."
        ),
        "examples": [
            {
                "input": "n = 43261596",
                "output": "964176192",
                "explanation": "00000010100101000001111010011100 reversed is 00111001011110000010100101000000 = 964176192.",
            },
            {
                "input": "n = 4294967293",
                "output": "3221225471",
                "explanation": "11111111111111111111111111111101 reversed is 10111111111111111111111111111111 = 3221225471.",
            },
        ],
        "constraints": [
            "0 <= n <= 2^32 - 1",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def reverseBits(self, n: int) -> int:\n"
            "        pass\n"
        ),
        "method_name": "reverseBits",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Standard 32-bit pattern", "input": [43261596], "expected": 964176192},
            {"name": "High-bit unsigned integer", "input": [4294967293], "expected": 3221225471},
        ],
        "hidden_tests": [
            {"name": "All zeros", "input": [0], "expected": 0},
            {"name": "All 32 ones", "input": [0xFFFFFFFF], "expected": 0xFFFFFFFF},
            {"name": "LSB 1 becomes MSB 2^31", "input": [1], "expected": 1 << 31},
            {"name": "MSB 2^31 becomes LSB 1", "input": [1 << 31], "expected": 1},
            {"name": "Palindromic bit pattern unchanged", "input": [0x80000001], "expected": 0x80000001},
            {"name": "Alternating bits 0xAAAAAAAA -> 0x55555555", "input": [0xAAAAAAAA], "expected": 0x55555555},
        ],
        "hints": [
            "Do NOT stop early when `n == 0`: leading zeros in `n` become trailing zeros in the reversed 32-bit result.",
            "Run a fixed loop of exactly 32 iterations.",
            "In each iteration, shift `res` left by 1, OR in the current LSB `n & 1` (`res = (res << 1) | (n & 1)`), and shift `n >>= 1`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def reverseBits(self, n: int) -> int:\n"
                "        res = 0\n"
                "        for _ in range(32):\n"
                "            res = (res << 1) | (n & 1)\n"
                "            n >>= 1\n"
                "        return res\n"
            ),
            "time_complexity": "O(1) (32 iterations)",
            "space_complexity": "O(1)",
            "explanation": (
                "Shifting each of the 32 bits from the right end of `n` onto the right end of `res` "
                "reverses the complete 32-bit word including all leading zeros."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #148 Missing Number
    # ------------------------------------------------------------------
    {
        "id": 148,
        "slug": "missing-number",
        "title": "Missing Number",
        "act_slug": "bit-manipulation",
        "order": 5,
        "difficulty": "Easy",
        "pattern_tags": ["Bit Manipulation", "XOR", "Math"],
        "statement": (
            "Given an array `nums` containing `n` distinct integers in the range `[0, n]`, return the "
            "**only number in the range** that is missing from the array.\n\n"
            "Solve it in O(n) time and O(1) extra space."
        ),
        "examples": [
            {
                "input": "nums = [3, 0, 1]",
                "output": "2",
                "explanation": "n = 3, range is [0, 3], and 2 is missing.",
            },
            {
                "input": "nums = [0, 1]",
                "output": "2",
                "explanation": "n = 2, range is [0, 2], and 2 is missing.",
            },
            {
                "input": "nums = [9, 6, 4, 2, 3, 5, 7, 0, 1]",
                "output": "8",
                "explanation": "n = 9, range is [0, 9], and 8 is missing.",
            },
        ],
        "constraints": [
            "1 <= len(nums) <= 10^4",
            "0 <= nums[i] <= len(nums)",
            "All numbers in `nums` are unique.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def missingNumber(self, nums: list[int]) -> int:\n"
            "        pass\n"
        ),
        "method_name": "missingNumber",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Missing middle value", "input": [[3, 0, 1]], "expected": 2},
            {"name": "Missing upper bound n", "input": [[0, 1]], "expected": 2},
            {"name": "Nine elements missing 8", "input": [[9, 6, 4, 2, 3, 5, 7, 0, 1]], "expected": 8},
        ],
        "hidden_tests": [
            {"name": "Single element missing 1", "input": [[0]], "expected": 1},
            {"name": "Single element missing 0", "input": [[1]], "expected": 0},
            {"name": "Missing zero in larger array", "input": [[4, 2, 1, 3]], "expected": 0},
            {"name": "Already sorted missing last", "input": [[0, 1, 2, 3, 4]], "expected": 5},
            {"name": "Reverse sorted missing middle", "input": [[5, 4, 2, 1, 0]], "expected": 3},
        ],
        "hints": [
            "You know the complete set of expected values is `{0, 1, ..., n}` while `nums` has `n` of them.",
            "XORing all indices `0..n` together with every value in `nums` pairs up every present number so it cancels (`x ^ x == 0`), leaving only the missing number.",
            "Initialize `ans = len(nums)` and loop `for i, x in enumerate(nums): ans ^= i ^ x`, returning `ans` (zero risk of integer overflow even in fixed-width languages).",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def missingNumber(self, nums: list[int]) -> int:\n"
                "        ans = len(nums)\n"
                "        for i, x in enumerate(nums):\n"
                "            ans ^= i ^ x\n"
                "        return ans\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(1)",
            "explanation": (
                "Every integer in `[0..n]` except the missing one appears once as an index (or `n`) and "
                "once inside `nums`, cancelling under XOR in O(n) time and O(1) space."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #149 Sum of Two Integers
    # ------------------------------------------------------------------
    {
        "id": 149,
        "slug": "sum-of-two-integers",
        "title": "Sum of Two Integers",
        "act_slug": "bit-manipulation",
        "order": 6,
        "difficulty": "Medium",
        "pattern_tags": ["Bit Manipulation", "Two's Complement", "Half Adder"],
        "statement": (
            "Given two signed integers `a` and `b`, return their **sum** `a + b` **without using the "
            "arithmetic operators `+` or `-`**."
        ),
        "examples": [
            {
                "input": "a = 1, b = 2",
                "output": "3",
                "explanation": "Bitwise addition of 01 and 10 yields 11 (3).",
            },
            {
                "input": "a = 2, b = 3",
                "output": "5",
                "explanation": "Carry propagates across bit 1 to yield 101 (5).",
            },
        ],
        "constraints": [
            "-1000 <= a, b <= 1000",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def getSum(self, a: int, b: int) -> int:\n"
            "        pass\n"
        ),
        "method_name": "getSum",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "No carry 1 + 2", "input": [1, 2], "expected": 3},
            {"name": "With carry 2 + 3", "input": [2, 3], "expected": 5},
        ],
        "hidden_tests": [
            {"name": "Negative cancels positive (-1 + 1)", "input": [-1, 1], "expected": 0},
            {"name": "Negative plus smaller positive (-5 + 2)", "input": [-5, 2], "expected": -3},
            {"name": "Two negative integers (-12 + -8)", "input": [-12, -8], "expected": -20},
            {"name": "Negative plus zero (-7 + 0)", "input": [-7, 0], "expected": -7},
            {"name": "Zero plus zero", "input": [0, 0], "expected": 0},
            {"name": "Constraint extremes (-1000 + 1000)", "input": [-1000, 1000], "expected": 0},
            {"name": "Both negative extremes (-1000 + -1000)", "input": [-1000, -1000], "expected": -2000},
        ],
        "hints": [
            "A binary half-adder separates addition into sum-without-carry (`a ^ b`) and carry (`(a & b) << 1`), repeating until the carry `b` becomes `0`.",
            "Python pitfall: Python integers have arbitrary bit width (negative numbers have infinite leading 1-bits), so an unmasked loop hangs forever on `getSum(-1, 1)`.",
            "Mask both `a` and `b` to 32-bit two's complement using `MASK = 0xFFFFFFFF` at each step. When `b == 0`, return `a` if `a <= 0x7FFFFFFF` else convert back to a negative Python int with `~(a ^ MASK)`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def getSum(self, a: int, b: int) -> int:\n"
                "        MASK = 0xFFFFFFFF\n"
                "        MAX_INT = 0x7FFFFFFF\n"
                "        a &= MASK\n"
                "        b &= MASK\n"
                "        while b != 0:\n"
                "            carry = ((a & b) << 1) & MASK\n"
                "            a = (a ^ b) & MASK\n"
                "            b = carry\n"
                "        return a if a <= MAX_INT else ~(a ^ MASK)\n"
            ),
            "time_complexity": "O(1) (<= 32 iterations)",
            "space_complexity": "O(1)",
            "explanation": (
                "Restricting intermediate values with `& 0xFFFFFFFF` emulates 32-bit two's-complement "
                "hardware addition so carries terminate at bit 32. If the sign bit (bit 31) is set, "
                "`~(a ^ 0xFFFFFFFF)` restores Python's signed negative representation."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #150 Reverse Integer
    # ------------------------------------------------------------------
    {
        "id": 150,
        "slug": "reverse-integer",
        "title": "Reverse Integer",
        "act_slug": "bit-manipulation",
        "order": 7,
        "difficulty": "Medium",
        "pattern_tags": ["Math", "Bit Manipulation", "Overflow Guard"],
        "statement": (
            "Given a signed 32-bit integer `x`, return `x` with its base-10 digits **reversed**.\n\n"
            "If reversing `x` causes the value to fall outside the signed 32-bit integer range "
            "`[-2^31, 2^31 - 1]` (i.e. `[-2147483648, 2147483647]`), return `0`."
        ),
        "examples": [
            {
                "input": "x = 123",
                "output": "321",
                "explanation": "Reversing digits of 123 produces 321.",
            },
            {
                "input": "x = -123",
                "output": "-321",
                "explanation": "Sign is preserved while digits reverse to 321.",
            },
            {
                "input": "x = 120",
                "output": "21",
                "explanation": "Trailing zeros become dropped leading zeros.",
            },
        ],
        "constraints": [
            "-2^31 <= x <= 2^31 - 1",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def reverse(self, x: int) -> int:\n"
            "        pass\n"
        ),
        "method_name": "reverse",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Positive integer", "input": [123], "expected": 321},
            {"name": "Negative integer", "input": [-123], "expected": -321},
            {"name": "Trailing zero dropped", "input": [120], "expected": 21},
        ],
        "hidden_tests": [
            {"name": "Zero", "input": [0], "expected": 0},
            {"name": "Positive overflow 1534236469", "input": [1534236469], "expected": 0},
            {"name": "Negative overflow -2147483648 (-2^31)", "input": [-2147483648], "expected": 0},
            {"name": "Positive max 2147483647 overflows on reverse", "input": [2147483647], "expected": 0},
            {"name": "Positive boundary safe reverse (1463847412)", "input": [1463847412], "expected": 2147483641},
            {"name": "Negative boundary safe reverse (-1463847412)", "input": [-1463847412], "expected": -2147483641},
            {"name": "Negative overflow on last digit (-1563847412)", "input": [-1563847412], "expected": 0},
        ],
        "hints": [
            "Python's `%` and `//` floor toward `-inf` on negative integers (`-123 % 10 == 7`), so separate `sign = -1 if x < 0 else 1` and work on `n = abs(x)` (or use `int(x / 10)`).",
            "The magnitude limit is `2147483647` (`2^31 - 1`) for positive results and `2147483648` (`2^31`) for negative results.",
            "Before appending each digit `d = n % 10`, guard against 32-bit overflow with `if res > (limit - d) // 10: return 0`, then update `res = res * 10 + d`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def reverse(self, x: int) -> int:\n"
                "        sign = -1 if x < 0 else 1\n"
                "        limit = 2147483647 if sign == 1 else 2147483648\n"
                "        n = abs(x)\n"
                "        res = 0\n"
                "        while n:\n"
                "            n, digit = divmod(n, 10)\n"
                "            if res > (limit - digit) // 10:\n"
                "                return 0\n"
                "            res = res * 10 + digit\n"
                "        return sign * res\n"
            ),
            "time_complexity": "O(log10 |x|) <= O(10)",
            "space_complexity": "O(1)",
            "explanation": (
                "Extracting the sign avoids Python's negative-modulo floor semantics. Checking "
                "`res > (limit - digit) // 10` before multiplying by 10 guarantees the reversed integer "
                "never exceeds the 32-bit signed range `[-2^31, 2^31 - 1]`."
            ),
        },
    },
]
