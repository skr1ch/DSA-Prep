from __future__ import annotations

from typing import Any

PROBLEMS: list[dict[str, Any]] = [
    # ------------------------------------------------------------------
    # #136 Rotate Image
    # ------------------------------------------------------------------
    {
        "id": 136,
        "slug": "rotate-image",
        "title": "Rotate Image",
        "act_slug": "math-geometry",
        "order": 1,
        "difficulty": "Medium",
        "pattern_tags": ["Matrix", "In-Place", "Geometry"],
        "statement": (
            "You are given an `n x n` 2-D `matrix` representing an image. Rotate the image by "
            "**90 degrees clockwise**.\n\n"
            "You must rotate the image **in-place**, modifying the input 2-D matrix directly without "
            "allocating another 2-D matrix."
        ),
        "examples": [
            {
                "input": "matrix = [[1,2,3],[4,5,6],[7,8,9]]",
                "output": "[[7,4,1],[8,5,2],[9,6,3]]",
                "explanation": "Each row becomes the corresponding column from right to left.",
            },
            {
                "input": "matrix = [[5,1,9,11],[2,4,8,10],[13,3,6,7],[15,14,12,16]]",
                "output": "[[15,13,2,5],[14,3,4,1],[12,6,8,9],[16,7,10,11]]",
                "explanation": "Rotating the 4x4 matrix 90 degrees clockwise moves outer and inner rings together.",
            },
        ],
        "constraints": [
            "1 <= n <= 20",
            "len(matrix) == len(matrix[i]) == n",
            "-1000 <= matrix[i][j] <= 1000",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def rotate(self, matrix: list[list[int]]) -> None:\n"
            "        pass\n"
        ),
        "method_name": "rotate",
        "runner_type": "in_place",
        "in_place_arg_index": 0,
        "comparison_mode": "exact",
        "visible_tests": [
            {
                "name": "3x3 matrix",
                "input": [[[1, 2, 3], [4, 5, 6], [7, 8, 9]]],
                "expected": [[7, 4, 1], [8, 5, 2], [9, 6, 3]],
            },
            {
                "name": "4x4 matrix",
                "input": [[[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]]],
                "expected": [[15, 13, 2, 5], [14, 3, 4, 1], [12, 6, 8, 9], [16, 7, 10, 11]],
            },
        ],
        "hidden_tests": [
            {"name": "1x1 matrix", "input": [[[42]]], "expected": [[42]]},
            {"name": "2x2 matrix", "input": [[[1, 2], [3, 4]]], "expected": [[3, 1], [4, 2]]},
            {
                "name": "Negative and duplicate entries",
                "input": [[[-1, 0, 1], [-2, 0, 2], [-3, 0, 3]]],
                "expected": [[-3, -2, -1], [0, 0, 0], [3, 2, 1]],
            },
            {
                "name": "Symmetric matrix",
                "input": [[[1, 2, 3], [2, 5, 6], [3, 6, 9]]],
                "expected": [[3, 2, 1], [6, 5, 2], [9, 6, 3]],
            },
            {
                "name": "Identity matrix rotates to anti-diagonal",
                "input": [[[1, 0, 0], [0, 1, 0], [0, 0, 1]]],
                "expected": [[0, 0, 1], [0, 1, 0], [1, 0, 0]],
            },
        ],
        "hints": [
            "A 90-degree clockwise rotation maps `(r, c) -> (c, n - 1 - r)`.",
            "That mapping decomposes into two trivial O(1)-space operations: (1) transpose across the main diagonal `(r, c) -> (c, r)`, then (2) reverse every row `(c, r) -> (c, n - 1 - r)`.",
            "Swap `matrix[r][c]` and `matrix[c][r]` only for `c > r` (upper triangle) so each pair swaps once, then call `row.reverse()` on every row.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def rotate(self, matrix: list[list[int]]) -> None:\n"
                "        n = len(matrix)\n"
                "        for r in range(n):\n"
                "            for c in range(r + 1, n):\n"
                "                matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]\n"
                "        for row in matrix:\n"
                "            row.reverse()\n"
            ),
            "time_complexity": "O(n^2)",
            "space_complexity": "O(1)",
            "explanation": (
                "Transposing the matrix flips `(r, c)` to `(c, r)`, and reversing each row flips `(c, r)` "
                "to `(c, n - 1 - r)`, achieving an exact 90-degree clockwise rotation in place."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #137 Spiral Matrix
    # ------------------------------------------------------------------
    {
        "id": 137,
        "slug": "spiral-matrix",
        "title": "Spiral Matrix",
        "act_slug": "math-geometry",
        "order": 2,
        "difficulty": "Medium",
        "pattern_tags": ["Matrix", "Simulation", "Boundaries"],
        "statement": (
            "Given an `m x n` `matrix`, return all elements of the matrix in **clockwise spiral order** "
            "starting from the top-left corner."
        ),
        "examples": [
            {
                "input": "matrix = [[1,2,3],[4,5,6],[7,8,9]]",
                "output": "[1, 2, 3, 6, 9, 8, 7, 4, 5]",
                "explanation": "Traverse top row, right column, bottom row, left column, then center 5.",
            },
            {
                "input": "matrix = [[1,2,3,4],[5,6,7,8],[9,10,11,12]]",
                "output": "[1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]",
                "explanation": "Rectangular 3x4 spiral ends moving right across the inner row [6, 7].",
            },
        ],
        "constraints": [
            "1 <= m, n <= 10",
            "-100 <= matrix[i][j] <= 100",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:\n"
            "        pass\n"
        ),
        "method_name": "spiralOrder",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {
                "name": "3x3 square spiral",
                "input": [[[1, 2, 3], [4, 5, 6], [7, 8, 9]]],
                "expected": [1, 2, 3, 6, 9, 8, 7, 4, 5],
            },
            {
                "name": "3x4 wide rectangle",
                "input": [[[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]],
                "expected": [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7],
            },
        ],
        "hidden_tests": [
            {"name": "Single cell 1x1", "input": [[[7]]], "expected": [7]},
            {"name": "Single row 1x5", "input": [[[1, 2, 3, 4, 5]]], "expected": [1, 2, 3, 4, 5]},
            {"name": "Single column 4x1", "input": [[[1], [2], [3], [4]]], "expected": [1, 2, 3, 4]},
            {"name": "2x2 square", "input": [[[1, 2], [3, 4]]], "expected": [1, 2, 4, 3]},
            {
                "name": "4x3 tall rectangle",
                "input": [[[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]]],
                "expected": [1, 2, 3, 6, 9, 12, 11, 10, 7, 4, 5, 8],
            },
            {
                "name": "2x4 even-row rectangle",
                "input": [[[-1, -2, -3, -4], [5, 6, 7, 8]]],
                "expected": [-1, -2, -3, -4, 8, 7, 6, 5],
            },
        ],
        "hints": [
            "Maintain four closed boundaries `top = 0`, `bottom = m - 1`, `left = 0`, `right = n - 1`.",
            "In each loop iteration while `top <= bottom and left <= right`: sweep right along `top` (`top += 1`), then sweep down along `right` (`right -= 1`).",
            "Before sweeping left along `bottom`, check `if top <= bottom:`, and before sweeping up along `left`, check `if left <= right:` so single-row or single-column inner cores are not double-visited.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:\n"
                "        res: list[int] = []\n"
                "        top, bottom = 0, len(matrix) - 1\n"
                "        left, right = 0, len(matrix[0]) - 1\n"
                "\n"
                "        while top <= bottom and left <= right:\n"
                "            for c in range(left, right + 1):\n"
                "                res.append(matrix[top][c])\n"
                "            top += 1\n"
                "\n"
                "            for r in range(top, bottom + 1):\n"
                "                res.append(matrix[r][right])\n"
                "            right -= 1\n"
                "\n"
                "            if top <= bottom:\n"
                "                for c in range(right, left - 1, -1):\n"
                "                    res.append(matrix[bottom][c])\n"
                "                bottom -= 1\n"
                "\n"
                "            if left <= right:\n"
                "                for r in range(bottom, top - 1, -1):\n"
                "                    res.append(matrix[r][left])\n"
                "                left += 1\n"
                "\n"
                "        return res\n"
            ),
            "time_complexity": "O(m * n)",
            "space_complexity": "O(1) aux",
            "explanation": (
                "Shrinking four closed boundary pointers layer-by-layer visits every cell once in spiral "
                "order. Re-checking `top <= bottom` and `left <= right` before the reverse legs prevents "
                "duplicate reads on rectangular matrices."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #138 Set Matrix Zeroes
    # ------------------------------------------------------------------
    {
        "id": 138,
        "slug": "set-matrix-zeroes",
        "title": "Set Matrix Zeroes",
        "act_slug": "math-geometry",
        "order": 3,
        "difficulty": "Medium",
        "pattern_tags": ["Matrix", "In-Place", "Bit/Marker Reuse"],
        "statement": (
            "Given an `m x n` integer `matrix`, if an element is `0`, set its entire **row and column** "
            "to `0`.\n\n"
            "You must perform the modification **in-place** using O(1) extra space."
        ),
        "examples": [
            {
                "input": "matrix = [[1,1,1],[1,0,1],[1,1,1]]",
                "output": "[[1,0,1],[0,0,0],[1,0,1]]",
                "explanation": "Zero at (1, 1) zeroes row 1 and column 1.",
            },
            {
                "input": "matrix = [[0,1,2,0],[3,4,5,2],[1,3,1,5]]",
                "output": "[[0,0,0,0],[0,4,5,0],[0,3,1,0]]",
                "explanation": "Zeros at (0, 0) and (0, 3) zero row 0, column 0, and column 3.",
            },
        ],
        "constraints": [
            "1 <= m, n <= 200",
            "-2^31 <= matrix[i][j] <= 2^31 - 1",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def setZeroes(self, matrix: list[list[int]]) -> None:\n"
            "        pass\n"
        ),
        "method_name": "setZeroes",
        "runner_type": "in_place",
        "in_place_arg_index": 0,
        "comparison_mode": "exact",
        "visible_tests": [
            {
                "name": "Center zero",
                "input": [[[1, 1, 1], [1, 0, 1], [1, 1, 1]]],
                "expected": [[1, 0, 1], [0, 0, 0], [1, 0, 1]],
            },
            {
                "name": "First-row corner zeros",
                "input": [[[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]],
                "expected": [[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]],
            },
        ],
        "hidden_tests": [
            {"name": "Single zero cell", "input": [[[0]]], "expected": [[0]]},
            {"name": "No zeros untouched", "input": [[[1, 2], [3, 4]]], "expected": [[1, 2], [3, 4]]},
            {
                "name": "Zero in col 0 only (must not zero row 0)",
                "input": [[[1, 2, 3], [0, 5, 6], [7, 8, 9]]],
                "expected": [[0, 2, 3], [0, 0, 0], [0, 8, 9]],
            },
            {
                "name": "Zero in row 0 only (must not zero col 0)",
                "input": [[[1, 0, 3], [4, 5, 6], [7, 8, 9]]],
                "expected": [[0, 0, 0], [4, 0, 6], [7, 0, 9]],
            },
            {
                "name": "Single row with zero",
                "input": [[[5, 0, 7, 8]]],
                "expected": [[0, 0, 0, 0]],
            },
            {
                "name": "Single column with zero",
                "input": [[[5], [0], [7]]],
                "expected": [[0], [0], [0]],
            },
        ],
        "hints": [
            "Never zero rows/columns immediately while scanning, or newly written zeros will falsely trigger cascading zeros.",
            "Reuse row 0 and column 0 of `matrix` itself as marker arrays! Because `matrix[0][0]` overlaps both row 0 and column 0, record `first_row_zero` and `first_col_zero` as two separate booleans first.",
            "Mark `matrix[r][0] = matrix[0][c] = 0` for every interior zero `(r, c)`. Then zero interior cells `(r >= 1, c >= 1)` based on those markers, and finally zero row 0 and column 0 according to the two booleans.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def setZeroes(self, matrix: list[list[int]]) -> None:\n"
                "        rows, cols = len(matrix), len(matrix[0])\n"
                "        first_row_zero = any(matrix[0][c] == 0 for c in range(cols))\n"
                "        first_col_zero = any(matrix[r][0] == 0 for r in range(rows))\n"
                "\n"
                "        for r in range(1, rows):\n"
                "            for c in range(1, cols):\n"
                "                if matrix[r][c] == 0:\n"
                "                    matrix[r][0] = 0\n"
                "                    matrix[0][c] = 0\n"
                "\n"
                "        for r in range(1, rows):\n"
                "            for c in range(1, cols):\n"
                "                if matrix[r][0] == 0 or matrix[0][c] == 0:\n"
                "                    matrix[r][c] = 0\n"
                "\n"
                "        if first_row_zero:\n"
                "            for c in range(cols):\n"
                "                matrix[0][c] = 0\n"
                "        if first_col_zero:\n"
                "            for r in range(rows):\n"
                "                matrix[r][0] = 0\n"
            ),
            "time_complexity": "O(m * n)",
            "space_complexity": "O(1)",
            "explanation": (
                "Capturing `first_row_zero` and `first_col_zero` up front frees row 0 and column 0 to act "
                "as in-place marker arrays for all interior rows and columns, yielding O(1) extra space."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #139 Happy Number
    # ------------------------------------------------------------------
    {
        "id": 139,
        "slug": "happy-number",
        "title": "Happy Number",
        "act_slug": "math-geometry",
        "order": 4,
        "difficulty": "Easy",
        "pattern_tags": ["Math", "Cycle Detection", "Floyd's Algorithm"],
        "statement": (
            "Write an algorithm to determine if a positive integer `n` is **happy**.\n\n"
            "Starting with `n`, repeatedly replace the number by the **sum of the squares of its "
            "base-10 digits** until either:\n"
            "- the process reaches `1` (in which case `n` is happy), or\n"
            "- it loops endlessly in a cycle that does not include `1` (in which case `n` is not happy).\n\n"
            "Return `True` if `n` is a happy number, and `False` otherwise."
        ),
        "examples": [
            {
                "input": "n = 19",
                "output": "True",
                "explanation": "1^2 + 9^2 = 82 -> 68 -> 100 -> 1.",
            },
            {
                "input": "n = 2",
                "output": "False",
                "explanation": "2 -> 4 -> 16 -> 37 -> 58 -> 89 -> 145 -> 42 -> 20 -> 4 (enters cycle).",
            },
        ],
        "constraints": [
            "1 <= n <= 2^31 - 1",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def isHappy(self, n: int) -> bool:\n"
            "        pass\n"
        ),
        "method_name": "isHappy",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Happy number 19", "input": [19], "expected": True},
            {"name": "Unhappy number 2", "input": [2], "expected": False},
        ],
        "hidden_tests": [
            {"name": "Base happy number 1", "input": [1], "expected": True},
            {"name": "Happy number 7", "input": [7], "expected": True},
            {"name": "Unhappy cycle entry 4", "input": [4], "expected": False},
            {"name": "Power of ten 100", "input": [100], "expected": True},
            {"name": "Large happy number 1111111", "input": [1111111], "expected": True},
            {"name": "Large unhappy max int 2147483647", "input": [2147483647], "expected": False},
        ],
        "hints": [
            "For any 32-bit integer (at most 10 digits), the digit-square sum is at most `10 * 9^2 = 810`, so the sequence is bounded and MUST either reach `1` or repeat a previously visited value.",
            "Write a helper `next_num(x)` that sums `(x % 10) ** 2` while `x > 0`.",
            "Apply Floyd's Tortoise and Hare cycle detection (`slow = next_num(slow)`, `fast = next_num(next_num(fast))`) until `fast == 1` or `slow == fast`, solving it in O(1) space.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def isHappy(self, n: int) -> bool:\n"
                "        def next_num(x: int) -> int:\n"
                "            total = 0\n"
                "            while x:\n"
                "                x, d = divmod(x, 10)\n"
                "                total += d * d\n"
                "            return total\n"
                "\n"
                "        slow = n\n"
                "        fast = next_num(n)\n"
                "        while fast != 1 and slow != fast:\n"
                "            slow = next_num(slow)\n"
                "            fast = next_num(next_num(fast))\n"
                "        return fast == 1\n"
            ),
            "time_complexity": "O(log n)",
            "space_complexity": "O(1)",
            "explanation": (
                "The digit-square transform maps every 32-bit number into `[1..810]` in one step, making "
                "the state space tiny and finite. Floyd's slow/fast pointers detect arrival at `1` or a "
                "cycle in O(log n) time and O(1) memory."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #140 Plus One
    # ------------------------------------------------------------------
    {
        "id": 140,
        "slug": "plus-one",
        "title": "Plus One",
        "act_slug": "math-geometry",
        "order": 5,
        "difficulty": "Easy",
        "pattern_tags": ["Math", "Array", "Carry Propagation"],
        "statement": (
            "You are given a **large integer** represented as an integer array `digits`, where each "
            "`digits[i]` is the `i`-th digit of the integer ordered from most significant to least "
            "significant (left-to-right), with no leading zeros.\n\n"
            "Increment the large integer by `1` and return the resulting array of digits."
        ),
        "examples": [
            {
                "input": "digits = [1, 2, 3]",
                "output": "[1, 2, 4]",
                "explanation": "123 + 1 = 124.",
            },
            {
                "input": "digits = [4, 3, 2, 1]",
                "output": "[4, 3, 2, 2]",
                "explanation": "4321 + 1 = 4322.",
            },
            {
                "input": "digits = [9]",
                "output": "[1, 0]",
                "explanation": "9 + 1 = 10 requires prepending a carry digit 1.",
            },
        ],
        "constraints": [
            "1 <= len(digits) <= 100",
            "0 <= digits[i] <= 9",
            "`digits` does not contain leading zeros (except `[0]` itself).",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def plusOne(self, digits: list[int]) -> list[int]:\n"
            "        pass\n"
        ),
        "method_name": "plusOne",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "No carry", "input": [[1, 2, 3]], "expected": [1, 2, 4]},
            {"name": "Four digits no carry", "input": [[4, 3, 2, 1]], "expected": [4, 3, 2, 2]},
            {"name": "Single nine overflow", "input": [[9]], "expected": [1, 0]},
        ],
        "hidden_tests": [
            {"name": "Zero becomes one", "input": [[0]], "expected": [1]},
            {"name": "Trailing nine carry", "input": [[1, 9]], "expected": [2, 0]},
            {"name": "Multiple trailing nines", "input": [[2, 9, 9, 9]], "expected": [3, 0, 0, 0]},
            {"name": "All nines grows array length", "input": [[9, 9, 9, 9]], "expected": [1, 0, 0, 0, 0]},
            {"name": "Very large integer 25 digits", "input": [[9] * 25], "expected": [1] + [0] * 25},
        ],
        "hints": [
            "Simulate schoolbook addition from the rightmost digit `len(digits) - 1` down to `0`.",
            "If `digits[i] < 9`, increment `digits[i]` by 1 and immediately return `digits` (no further carry).",
            "If `digits[i] == 9`, set `digits[i] = 0` and keep carrying left. If the loop finishes (all digits were 9), return `[1] + digits`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def plusOne(self, digits: list[int]) -> list[int]:\n"
                "        for i in range(len(digits) - 1, -1, -1):\n"
                "            if digits[i] < 9:\n"
                "                digits[i] += 1\n"
                "                return digits\n"
                "            digits[i] = 0\n"
                "        return [1] + digits\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(1) aux (O(n) if all 9s)",
            "explanation": (
                "Walking right-to-left stops on the first non-9 digit in O(1) extra space; only an "
                "all-9 input propagates a carry past index 0 to produce `[1, 0, ..., 0]`."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #141 Pow(x, n)
    # ------------------------------------------------------------------
    {
        "id": 141,
        "slug": "powx-n",
        "title": "Pow(x, n)",
        "act_slug": "math-geometry",
        "order": 6,
        "difficulty": "Medium",
        "pattern_tags": ["Math", "Binary Exponentiation", "Bit Manipulation"],
        "statement": (
            "Implement `myPow(x, n)`, which calculates `x` raised to the integer power `n` (i.e., `x^n`), "
            "without relying on linear multiplication loops."
        ),
        "examples": [
            {
                "input": "x = 2.0, n = 10",
                "output": "1024.0",
                "explanation": "2^10 = 1024.",
            },
            {
                "input": "x = 2.1, n = 3",
                "output": "9.261",
                "explanation": "2.1^3 = 9.261.",
            },
            {
                "input": "x = 2.0, n = -2",
                "output": "0.25",
                "explanation": "2^(-2) = 1 / 4 = 0.25.",
            },
        ],
        "constraints": [
            "-100.0 < x < 100.0",
            "-2^31 <= n <= 2^31 - 1",
            "`n` is an integer, and either `x != 0` or `n > 0`.",
            "-10^4 <= x^n <= 10^4",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def myPow(self, x: float, n: int) -> float:\n"
            "        pass\n"
        ),
        "method_name": "myPow",
        "runner_type": "function",
        "comparison_mode": "float_tol",
        "visible_tests": [
            {"name": "Positive integer power", "input": [2.0, 10], "expected": 1024.0},
            {"name": "Fractional base cubed", "input": [2.1, 3], "expected": 9.261},
            {"name": "Negative exponent", "input": [2.0, -2], "expected": 0.25},
        ],
        "hidden_tests": [
            {"name": "Zero exponent returns 1", "input": [5.5, 0], "expected": 1.0},
            {"name": "Negative base even exponent", "input": [-2.0, 4], "expected": 16.0},
            {"name": "Negative base odd exponent", "input": [-2.0, 5], "expected": -32.0},
            {"name": "Extreme negative exponent n = -2^31", "input": [2.0, -2147483648], "expected": 0.0},
            {"name": "Unit base with max exponent", "input": [1.0, 2147483647], "expected": 1.0},
            {"name": "Minus one with -2^31 (even)", "input": [-1.0, -2147483648], "expected": 1.0},
            {"name": "Minus one with 2^31 - 1 (odd)", "input": [-1.0, 2147483647], "expected": -1.0},
        ],
        "hints": [
            "Multiplying `x` by itself `|n|` times is O(|n|), which times out when `|n| = 2^31`.",
            "Use binary exponentiation: `x^(2k) = (x^2)^k`, halving the exponent every iteration for O(log |n|) time.",
            "If `n < 0`, replace `x = 1.0 / x` and `n = -n`. Loop while `n > 0`: if `n & 1`, multiply `res *= base`; then square `base *= base` and shift `n >>= 1`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def myPow(self, x: float, n: int) -> float:\n"
                "        if n < 0:\n"
                "            x = 1.0 / x\n"
                "            n = -n\n"
                "        res = 1.0\n"
                "        base = float(x)\n"
                "        while n > 0:\n"
                "            if n & 1:\n"
                "                res *= base\n"
                "            base *= base\n"
                "            n >>= 1\n"
                "        return res\n"
            ),
            "time_complexity": "O(log |n|)",
            "space_complexity": "O(1)",
            "explanation": (
                "Iterative exponentiation by squaring decomposes `n` in binary. Because Python integers "
                "do not overflow on `n = -(-2^31)`, inverting `x` once handles all negative exponents cleanly."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #142 Multiply Strings
    # ------------------------------------------------------------------
    {
        "id": 142,
        "slug": "multiply-strings",
        "title": "Multiply Strings",
        "act_slug": "math-geometry",
        "order": 7,
        "difficulty": "Medium",
        "pattern_tags": ["Math", "String", "Simulation"],
        "statement": (
            "Given two non-negative integers `num1` and `num2` represented as decimal strings, return "
            "the **product** of `num1` and `num2`, also represented as a decimal string.\n\n"
            "Note: You must **not** convert the inputs directly into arbitrary-precision integers "
            "(such as `int(num1) * int(num2)`); implement grade-school digit-by-digit multiplication."
        ),
        "examples": [
            {
                "input": 'num1 = "2", num2 = "3"',
                "output": '"6"',
                "explanation": "2 * 3 = 6.",
            },
            {
                "input": 'num1 = "123", num2 = "456"',
                "output": '"56088"',
                "explanation": "123 * 456 = 56088.",
            },
        ],
        "constraints": [
            "1 <= len(num1), len(num2) <= 200",
            "`num1` and `num2` consist of digits `'0'` through `'9'` only.",
            "Neither `num1` nor `num2` has leading zeros, except the number `\"0\"` itself.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def multiply(self, num1: str, num2: str) -> str:\n"
            "        pass\n"
        ),
        "method_name": "multiply",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Single digits", "input": ["2", "3"], "expected": "6"},
            {"name": "Three-digit product", "input": ["123", "456"], "expected": "56088"},
        ],
        "hidden_tests": [
            {"name": "Multiply by zero left", "input": ["0", "98765"], "expected": "0"},
            {"name": "Multiply by zero right", "input": ["12345", "0"], "expected": "0"},
            {"name": "Carry chain 999 * 999", "input": ["999", "999"], "expected": "998001"},
            {"name": "Asymmetric lengths", "input": ["9", "999999"], "expected": "8999991"},
            {"name": "Powers of ten", "input": ["1000", "2000"], "expected": "2000000"},
            {
                "name": "Very large 20-digit product",
                "input": ["12345678901234567890", "98765432109876543210"],
                "expected": "1219326311370217952237463801111263526900",
            },
        ],
        "hints": [
            "The product of an `m`-digit number and an `n`-digit number has at most `m + n` digits, so allocate `pos = [0] * (m + n)`.",
            "The product of `num1[i]` and `num2[j]` contributes its ones digit to `pos[i + j + 1]` and its carry to `pos[i + j]`.",
            "Iterate `i` from `m - 1` down to `0` and `j` from `n - 1` down to `0`, propagating `total = d1 * d2 + pos[i + j + 1]` into `pos[i + j + 1] = total % 10` and `pos[i + j] += total // 10`. Strip leading zeros at the end.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def multiply(self, num1: str, num2: str) -> str:\n"
                "        if num1 == '0' or num2 == '0':\n"
                "            return '0'\n"
                "        m, n = len(num1), len(num2)\n"
                "        pos = [0] * (m + n)\n"
                "        zero = ord('0')\n"
                "        for i in range(m - 1, -1, -1):\n"
                "            d1 = ord(num1[i]) - zero\n"
                "            for j in range(n - 1, -1, -1):\n"
                "                d2 = ord(num2[j]) - zero\n"
                "                total = d1 * d2 + pos[i + j + 1]\n"
                "                pos[i + j + 1] = total % 10\n"
                "                pos[i + j] += total // 10\n"
                "        start = 0\n"
                "        while start < len(pos) - 1 and pos[start] == 0:\n"
                "            start += 1\n"
                "        return ''.join(str(d) for d in pos[start:])\n"
            ),
            "time_complexity": "O(m * n)",
            "space_complexity": "O(m + n)",
            "explanation": (
                "Accumulating digit products directly into slots `i + j + 1` (remainder) and `i + j` "
                "(carry) mirrors grade-school multiplication without converting input strings to big ints."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #143 Detect Squares
    # ------------------------------------------------------------------
    {
        "id": 143,
        "slug": "detect-squares",
        "title": "Detect Squares",
        "act_slug": "math-geometry",
        "order": 8,
        "difficulty": "Medium",
        "pattern_tags": ["Geometry", "Hash Map", "Design"],
        "statement": (
            "You are given a stream of points on the 2-D Cartesian plane. Design a data structure "
            "`DetectSquares` that supports:\n"
            "- `DetectSquares()` initializes an empty structure.\n"
            "- `add(point: list[int]) -> None` adds a new point `point = [x, y]` to the stream "
            "(duplicate points are allowed and treated as distinct instances).\n"
            "- `count(point: list[int]) -> int` counts the number of ways to choose three previously "
            "added points such that, together with the query `point`, they form an **axis-aligned "
            "square with positive area**."
        ),
        "examples": [
            {
                "input": '["DetectSquares","add","add","add","count","count","add","count"], [[],[[3,10]],[[11,2]],[[3,2]],[[11,10]],[[14,8]],[[11,2]],[[11,10]]]',
                "output": "[None, None, None, None, 1, 0, None, 2]",
                "explanation": "Adding a second copy of [11, 2] doubles the number of valid squares for query [11, 10] from 1 to 2.",
            },
            {
                "input": '["DetectSquares","add","add","add","count"], [[],[[0,0]],[[0,0]],[[0,0]],[[0,0]]]',
                "output": "[None, None, None, None, 0]",
                "explanation": "Zero-area degenerate squares must not be counted.",
            },
        ],
        "constraints": [
            "len(point) == 2",
            "0 <= x, y <= 1000",
            "At most 3000 total calls will be made to `add` and `count`.",
        ],
        "starter_code": (
            "class DetectSquares:\n"
            "    def __init__(self) -> None:\n"
            "        pass\n"
            "\n"
            "    def add(self, point: list[int]) -> None:\n"
            "        pass\n"
            "\n"
            "    def count(self, point: list[int]) -> int:\n"
            "        pass\n"
        ),
        "method_name": None,
        "runner_type": "design_class",
        "comparison_mode": "exact",
        "visible_tests": [
            {
                "name": "Standard sequence with duplicate corner",
                "input": [
                    ["DetectSquares", "add", "add", "add", "count", "count", "add", "count"],
                    [[], [[3, 10]], [[11, 2]], [[3, 2]], [[11, 10]], [[14, 8]], [[11, 2]], [[11, 10]]],
                ],
                "expected": [None, None, None, None, 1, 0, None, 2],
            },
            {
                "name": "Zero-area degenerate square ignored",
                "input": [
                    ["DetectSquares", "add", "add", "add", "count"],
                    [[], [[0, 0]], [[0, 0]], [[0, 0]], [[0, 0]]],
                ],
                "expected": [None, None, None, None, 0],
            },
        ],
        "hidden_tests": [
            {
                "name": "Empty structure returns 0",
                "input": [["DetectSquares", "count"], [[], [[5, 5]]]],
                "expected": [None, 0],
            },
            {
                "name": "Non-square rectangle rejected",
                "input": [
                    ["DetectSquares", "add", "add", "add", "count"],
                    [[], [[0, 0]], [[4, 0]], [[4, 2]], [[0, 2]]],
                ],
                "expected": [None, None, None, None, 0],
            },
            {
                "name": "Multiplicities multiply across all three corners",
                "input": [
                    ["DetectSquares", "add", "add", "add", "add", "add", "add", "count"],
                    [[], [[0, 0]], [[0, 0]], [[2, 0]], [[2, 0]], [[2, 2]], [[2, 2]], [[0, 2]]],
                ],
                "expected": [None, None, None, None, None, None, None, 8],
            },
            {
                "name": "Squares in multiple quadrants around query",
                "input": [
                    ["DetectSquares", "add", "add", "add", "add", "add", "add", "count"],
                    [[], [[5, 3]], [[3, 5]], [[3, 3]], [[7, 5]], [[5, 7]], [[7, 7]], [[5, 5]]],
                ],
                "expected": [None, None, None, None, None, None, None, 2],
            },
            {
                "name": "Different side lengths sharing a query corner",
                "input": [
                    ["DetectSquares", "add", "add", "add", "add", "add", "add", "count"],
                    [[], [[1, 0]], [[0, 1]], [[1, 1]], [[3, 0]], [[0, 3]], [[3, 3]], [[0, 0]]],
                ],
                "expected": [None, None, None, None, None, None, None, 2],
            },
        ],
        "hints": [
            "Given query corner `(qx, qy)`, fixing the **opposite diagonal corner** `(px, py)` uniquely determines the other two corners: `(px, qy)` and `(qx, py)`.",
            "A stored point `(px, py)` is a valid opposite corner of an axis-aligned positive-area square iff `px != qx` and `abs(px - qx) == abs(py - qy)`.",
            "Store point frequencies in `Counter` (or `defaultdict(Counter)` grouped by `x`). On `count([qx, qy])`, iterate candidate points `(px, py)` and sum `freq[(px, py)] * freq[(px, qy)] * freq[(qx, py)]`.",
        ],
        "solution": {
            "code": (
                "from collections import defaultdict\n"
                "\n"
                "class DetectSquares:\n"
                "    def __init__(self) -> None:\n"
                "        self.counts: defaultdict[tuple[int, int], int] = defaultdict(int)\n"
                "        self.by_x: defaultdict[int, list[int]] = defaultdict(list)\n"
                "\n"
                "    def add(self, point: list[int]) -> None:\n"
                "        x, y = point\n"
                "        if self.counts[(x, y)] == 0:\n"
                "            self.by_x[x].append(y)\n"
                "        self.counts[(x, y)] += 1\n"
                "\n"
                "    def count(self, point: list[int]) -> int:\n"
                "        qx, qy = point\n"
                "        total = 0\n"
                "        for py in self.by_x.get(qx, ()):\n"
                "            side = abs(py - qy)\n"
                "            if side == 0:\n"
                "                continue\n"
                "            c_same_x = self.counts[(qx, py)]\n"
                "            total += c_same_x * self.counts[(qx + side, qy)] * self.counts[(qx + side, py)]\n"
                "            total += c_same_x * self.counts[(qx - side, qy)] * self.counts[(qx - side, py)]\n"
                "        return total\n"
            ),
            "time_complexity": "O(1) add, O(K) count (K = distinct y at qx)",
            "space_complexity": "O(N)",
            "explanation": (
                "Indexing distinct `y`-coordinates by `x` lets `count([qx, qy])` inspect only points "
                "sharing vertical line `x == qx`. Each distinct `py != qy` fixes `side = |py - qy|` and "
                "checks both left (`qx - side`) and right (`qx + side`) squares in O(1) dictionary lookups."
            ),
        },
    },
]
