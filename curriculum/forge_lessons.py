from __future__ import annotations

from typing import Any

FORGE_LESSONS: list[dict[str, Any]] = [
    {
        "order": 1,
        "slug": "python-basics-variables",
        "title": "Python Basics: Variables, Types & Operators",
        "summary": "Indentation rules, dynamic variables, int/float/str/bool/None, arithmetic operators, and f-strings.",
        "monograph": (
            "Python uses **indentation (4 spaces)** instead of curly braces to group code blocks, and no semicolons "
            "at the end of lines. A variable is created the moment you assign a value with `=`, with no type keyword "
            "required: `age = 24`, `name = \"Ada\"`, `ready = True`, `empty = None`.\n\n"
            "The core primitive types are `int` (arbitrary-precision integers), `float` (decimals), `str` (text in "
            "single or double quotes), `bool` (`True` / `False`, capitalized), and `None` (represents no value).\n\n"
            "Standard math operators work as expected: `+`, `-`, `*`, `/` (always produces a `float`, e.g., `6 / 2 == 3.0`), "
            "`//` (integer floor division, `7 // 2 == 3`), `%` (remainder/modulo, `7 % 2 == 1`), and `**` (exponentiation, "
            "`2 ** 3 == 8`). Use **f-strings** (`f\"Hello, {name}!\"`) to embed expressions cleanly inside text, and `#` "
            "for single-line comments."
        ),
        "comparison_note": (
            "Key syntax mental model: `=` assigns a value to a variable name, while `==` checks equality. Booleans are "
            "capitalized (`True`, `False`) and null is `None`. Indentation is part of the syntax—every line inside a "
            "function or block must align cleanly with 4 spaces."
        ),
        "syntax_reference": (
            "# Variables & primitive types (no type keyword needed)\n"
            "count = 10                 # int\n"
            "price = 19.5               # float\n"
            'label = "codex"            # str\n'
            "active = True              # bool (capitalized)\n"
            "result = None              # absence of value\n"
            "\n"
            "# Arithmetic operators\n"
            "q_float = 7 / 2            # 3.5\n"
            "q_int = 7 // 2             # 3\n"
            "rem = 7 % 2                # 1\n"
            "power = 2 ** 5             # 32\n"
            "\n"
            "# String formatting with f-strings\n"
            'msg = f"{label}: {count} items"\n'
        ),
        "xp": 40,
        "starter_code": (
            "def greet(name: str) -> str:\n"
            '    """Return the greeting "Hello, <name>!" using an f-string."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def rectangle_area(width: int, height: int) -> int:\n"
            '    """Return the area of a rectangle (width * height)."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def is_even(n: int) -> bool:\n"
            '    """Return True if n is evenly divisible by 2, else False."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def split_minutes(total_minutes: int) -> tuple[int, int]:\n"
            '    """Return (hours, remaining_minutes) using // and %."""\n'
            "    pass\n"
        ),
        "solution_code": (
            "def greet(name: str) -> str:\n"
            '    return f"Hello, {name}!"\n'
            "\n"
            "\n"
            "def rectangle_area(width: int, height: int) -> int:\n"
            "    return width * height\n"
            "\n"
            "\n"
            "def is_even(n: int) -> bool:\n"
            "    return n % 2 == 0\n"
            "\n"
            "\n"
            "def split_minutes(total_minutes: int) -> tuple[int, int]:\n"
            "    return (total_minutes // 60, total_minutes % 60)\n"
        ),
        "tests": [
            {
                "name": "greet builds an f-string greeting",
                "description": "Formats name into Hello, <name>!.",
                "code": (
                    'assert greet("Ada") == "Hello, Ada!"\n'
                    'assert greet("Python") == "Hello, Python!"\n'
                ),
            },
            {
                "name": "rectangle_area multiplies dimensions",
                "description": "Computes width * height including zero.",
                "code": (
                    "assert rectangle_area(4, 5) == 20\n"
                    "assert rectangle_area(0, 9) == 0\n"
                ),
            },
            {
                "name": "is_even checks modulo 2",
                "description": "Handles positive, zero, and negative integers.",
                "code": (
                    "assert is_even(4) is True\n"
                    "assert is_even(7) is False\n"
                    "assert is_even(0) is True\n"
                    "assert is_even(-6) is True\n"
                ),
            },
            {
                "name": "split_minutes uses // and %",
                "description": "Splits total minutes into (hours, minutes).",
                "code": (
                    "assert split_minutes(135) == (2, 15)\n"
                    "assert split_minutes(60) == (1, 0)\n"
                    "assert split_minutes(45) == (0, 45)\n"
                ),
            },
        ],
    },
    {
        "order": 2,
        "slug": "control-flow-conditionals",
        "title": "Control Flow: if, elif, else & Booleans",
        "summary": "Branching with if/elif/else, comparison chaining, logical words (and/or/not), and inline expressions.",
        "monograph": (
            "Conditionals branch execution using `if`, `elif` (short for \"else if\"), and `else`, each followed by a "
            "colon `:` and an indented 4-space block. Parentheses around the condition are unnecessary.\n\n"
            "Python uses plain English words for boolean logic: `and`, `or`, and `not` (never `&&`, `||`, or `!`). "
            "Comparison operators (`==`, `!=`, `<`, `<=`, `>`, `>=`) can be **chained naturally**: `0 <= score <= 100` "
            "evaluates both bounds in one readable expression.\n\n"
            "Every Python value also has a truth value in an `if` check: `0`, `0.0`, `\"\"`, `[]`, `{}`, `set()`, and "
            "`None` are **falsy**; almost everything else is **truthy**. For short two-branch values, Python offers a "
            "single-line conditional expression: `result = a if condition else b`."
        ),
        "comparison_note": (
            "Key syntax mental model: Don't forget the colon `:` at the end of `if`, `elif`, and `else` lines. Always "
            "check `is None` / `is not None` when testing for `None`, and remember `elif` stops checking the rest of "
            "the chain as soon as one branch matches."
        ),
        "syntax_reference": (
            "score = 84\n"
            "if score >= 90:\n"
            '    grade = "A"\n'
            "elif score >= 80:\n"
            '    grade = "B"\n'
            "else:\n"
            '    grade = "C"\n'
            "\n"
            "# Chained comparisons & plain-English logic\n"
            "valid = 0 <= score <= 100 and not False\n"
            "\n"
            "# Inline conditional expression\n"
            'status = "pass" if score >= 60 else "fail"\n'
        ),
        "xp": 40,
        "starter_code": (
            "def classify_number(n: int) -> str:\n"
            '    """Return "positive" if n > 0, "negative" if n < 0, or "zero" if n == 0."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def grade_letter(score: int) -> str:\n"
            '    """Return "A" (>=90), "B" (>=80), "C" (>=70), "D" (>=60), or "F" (<60)."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def in_bounds(x: int, low: int, high: int) -> bool:\n"
            '    """Return True if low <= x <= high (inclusive on both ends)."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def safe_divide(a: float, b: float) -> float | None:\n"
            '    """Return a / b if b != 0, otherwise return None."""\n'
            "    pass\n"
        ),
        "solution_code": (
            "def classify_number(n: int) -> str:\n"
            "    if n > 0:\n"
            '        return "positive"\n'
            "    elif n < 0:\n"
            '        return "negative"\n'
            '    return "zero"\n'
            "\n"
            "\n"
            "def grade_letter(score: int) -> str:\n"
            "    if score >= 90:\n"
            '        return "A"\n'
            "    elif score >= 80:\n"
            '        return "B"\n'
            "    elif score >= 70:\n"
            '        return "C"\n'
            "    elif score >= 60:\n"
            '        return "D"\n'
            '    return "F"\n'
            "\n"
            "\n"
            "def in_bounds(x: int, low: int, high: int) -> bool:\n"
            "    return low <= x <= high\n"
            "\n"
            "\n"
            "def safe_divide(a: float, b: float) -> float | None:\n"
            "    return None if b == 0 else a / b\n"
        ),
        "tests": [
            {
                "name": "classify_number distinguishes sign",
                "description": "Returns positive, negative, or zero.",
                "code": (
                    'assert classify_number(5) == "positive"\n'
                    'assert classify_number(-3) == "negative"\n'
                    'assert classify_number(0) == "zero"\n'
                ),
            },
            {
                "name": "grade_letter maps score thresholds",
                "description": "Verifies exact boundary values 90, 80, 70, 60, and below.",
                "code": (
                    'assert grade_letter(95) == "A"\n'
                    'assert grade_letter(90) == "A"\n'
                    'assert grade_letter(80) == "B"\n'
                    'assert grade_letter(70) == "C"\n'
                    'assert grade_letter(60) == "D"\n'
                    'assert grade_letter(59) == "F"\n'
                ),
            },
            {
                "name": "in_bounds checks inclusive range",
                "description": "Tests inside, boundary, and outside values.",
                "code": (
                    "assert in_bounds(5, 1, 10) is True\n"
                    "assert in_bounds(1, 1, 10) is True\n"
                    "assert in_bounds(10, 1, 10) is True\n"
                    "assert in_bounds(0, 1, 10) is False\n"
                    "assert in_bounds(11, 1, 10) is False\n"
                ),
            },
            {
                "name": "safe_divide guards zero denominator",
                "description": "Returns None on zero and float quotient otherwise.",
                "code": (
                    "assert safe_divide(10, 2) == 5.0\n"
                    "assert safe_divide(7, 0) is None\n"
                    "assert safe_divide(0, 5) == 0.0\n"
                ),
            },
        ],
    },
    {
        "order": 3,
        "slug": "loops-range-iteration",
        "title": "Loops: for, while, range & Accumulation",
        "summary": "Iterating directly over elements, generating numeric sequences with range(), while loops, break, and continue.",
        "monograph": (
            "Python `for` loops iterate **directly over items** in a sequence (`for x in nums:`) rather than requiring "
            "manual index counters. When you do need a sequence of integers, use `range()`:\n\n"
            "- `range(5)` yields `0, 1, 2, 3, 4` (always stops **before** the end value)\n"
            "- `range(1, 6)` yields `1, 2, 3, 4, 5`\n"
            "- `range(5, 0, -1)` yields `5, 4, 3, 2, 1` (negative step counts down)\n\n"
            "Use a `while condition:` loop when you don't know the iteration count upfront (like advancing pointers or "
            "shrinking a value until it reaches zero). Inside either loop, `break` exits the loop immediately and "
            "`continue` skips straight to the next iteration. A core DSA habit is the **accumulator pattern**: initialize "
            "a result (`total = 0`, `out = []`) before the loop and update it on each step."
        ),
        "comparison_note": (
            "Key syntax mental model: `range(start, stop)` is half-open `[start, stop)`—it includes `start` and excludes "
            "`stop`. So looping from `1` through `n` inclusive requires `range(1, n + 1)`. In `while` loops, always make "
            "sure your loop variable moves toward the exit condition to avoid infinite loops."
        ),
        "syntax_reference": (
            "# Loop directly over elements\n"
            "total = 0\n"
            "for x in [3, 5, 2]:\n"
            "    total += x             # 10\n"
            "\n"
            "# Loop with range(start, stop, step)\n"
            "for i in range(1, 5):      # 1, 2, 3, 4\n"
            "    pass\n"
            "\n"
            "# While loop with early exit\n"
            "n = 3\n"
            "while n > 0:\n"
            "    n -= 1\n"
        ),
        "xp": 40,
        "starter_code": (
            "def sum_to_n(n: int) -> int:\n"
            '    """Return the sum of integers from 1 through n inclusive (0 if n <= 0)."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def count_positives(nums: list[int]) -> int:\n"
            '    """Count how many elements in nums are strictly greater than 0."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def countdown(start: int) -> list[int]:\n"
            '    """Return a list counting down from start to 1 (empty list if start <= 0)."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def first_multiple(nums: list[int], k: int) -> int | None:\n"
            '    """Return the first number in nums divisible by k, or None if none exists."""\n'
            "    pass\n"
        ),
        "solution_code": (
            "def sum_to_n(n: int) -> int:\n"
            "    total = 0\n"
            "    for i in range(1, n + 1):\n"
            "        total += i\n"
            "    return total\n"
            "\n"
            "\n"
            "def count_positives(nums: list[int]) -> int:\n"
            "    count = 0\n"
            "    for x in nums:\n"
            "        if x > 0:\n"
            "            count += 1\n"
            "    return count\n"
            "\n"
            "\n"
            "def countdown(start: int) -> list[int]:\n"
            "    res = []\n"
            "    curr = start\n"
            "    while curr > 0:\n"
            "        res.append(curr)\n"
            "        curr -= 1\n"
            "    return res\n"
            "\n"
            "\n"
            "def first_multiple(nums: list[int], k: int) -> int | None:\n"
            "    for x in nums:\n"
            "        if x % k == 0:\n"
            "            return x\n"
            "    return None\n"
        ),
        "tests": [
            {
                "name": "sum_to_n sums 1..n inclusive",
                "description": "Handles positive n, 1, and non-positive n.",
                "code": (
                    "assert sum_to_n(5) == 15\n"
                    "assert sum_to_n(1) == 1\n"
                    "assert sum_to_n(0) == 0\n"
                    "assert sum_to_n(-3) == 0\n"
                ),
            },
            {
                "name": "count_positives counts strictly > 0",
                "description": "Ignores zero and negative values.",
                "code": (
                    "assert count_positives([-2, 0, 3, 5, -1, 8]) == 3\n"
                    "assert count_positives([]) == 0\n"
                    "assert count_positives([0, -5]) == 0\n"
                ),
            },
            {
                "name": "countdown builds descending list to 1",
                "description": "Counts down cleanly and handles <= 0.",
                "code": (
                    "assert countdown(4) == [4, 3, 2, 1]\n"
                    "assert countdown(1) == [1]\n"
                    "assert countdown(0) == []\n"
                ),
            },
            {
                "name": "first_multiple returns first match or None",
                "description": "Stops at first element divisible by k.",
                "code": (
                    "assert first_multiple([5, 7, 12, 18], 3) == 12\n"
                    "assert first_multiple([1, 2, 4], 5) is None\n"
                    "assert first_multiple([], 2) is None\n"
                ),
            },
        ],
    },
    {
        "order": 4,
        "slug": "functions-scope-return",
        "title": "Functions: def, Defaults & Return Values",
        "summary": "Defining reusable functions with def, default arguments, returning multiple values as tuples, and return vs print.",
        "monograph": (
            "Define a function with `def name(param1, param2):` followed by an indented body. Type hints like "
            "`def add(a: int, b: int) -> int:` document expected types cleanly without enforcing runtime boilerplate.\n\n"
            "**`return` vs `print`:** `print()` writes text to the console for debugging, while `return` sends a value "
            "back to the caller (and exits the function immediately). Every DSA problem expects you to `return` the "
            "answer—a function without a `return` statement automatically returns `None`.\n\n"
            "Parameters can have **default values** (`def clamp(x, low=0, high=100):`) so callers may omit them. Python "
            "functions can also return **multiple values** in one line (`return lo, hi`), which packs them into a tuple "
            "that callers unpack with `lo, hi = min_and_max(nums)`."
        ),
        "comparison_note": (
            "Key syntax mental model: Every NeetCode problem puts your function inside `class Solution:` with `self` as "
            "the first parameter (`def twoSum(self, nums, target):`). Outside a class, standalone functions omit `self`. "
            "Keep helper functions small and pure so your main algorithm stays easy to trace."
        ),
        "syntax_reference": (
            "def clamp(val: int, low: int = 0, high: int = 100) -> int:\n"
            "    if val < low:\n"
            "        return low\n"
            "    if val > high:\n"
            "        return high\n"
            "    return val\n"
            "\n"
            "clamp(120)          # 100 (uses defaults)\n"
            "clamp(5, 10, 20)    # 10\n"
            "\n"
            "# Returning multiple values via tuple packing\n"
            "def div_mod(a: int, b: int) -> tuple[int, int]:\n"
            "    return a // b, a % b\n"
            "\n"
            "q, r = div_mod(17, 5)  # q=3, r=2\n"
        ),
        "xp": 40,
        "starter_code": (
            "def clamp(val: int, low: int = 0, high: int = 100) -> int:\n"
            '    """Restrict val to the inclusive range [low, high]."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def min_and_max(nums: list[int]) -> tuple[int, int]:\n"
            '    """Return (smallest, largest) from non-empty list nums in a single pass."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def apply_discount(price: float, pct: float = 10.0) -> float:\n"
            '    """Return price reduced by pct percent (e.g., 100.0 with pct=10.0 -> 90.0)."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def is_palindrome_basic(s: str) -> bool:\n"
            '    """Return True if string s reads the same forward and backward (case-sensitive)."""\n'
            "    pass\n"
        ),
        "solution_code": (
            "def clamp(val: int, low: int = 0, high: int = 100) -> int:\n"
            "    if val < low:\n"
            "        return low\n"
            "    if val > high:\n"
            "        return high\n"
            "    return val\n"
            "\n"
            "\n"
            "def min_and_max(nums: list[int]) -> tuple[int, int]:\n"
            "    lo = hi = nums[0]\n"
            "    for x in nums[1:]:\n"
            "        if x < lo:\n"
            "            lo = x\n"
            "        if x > hi:\n"
            "            hi = x\n"
            "    return lo, hi\n"
            "\n"
            "\n"
            "def apply_discount(price: float, pct: float = 10.0) -> float:\n"
            "    return price * (1.0 - pct / 100.0)\n"
            "\n"
            "\n"
            "def is_palindrome_basic(s: str) -> bool:\n"
            "    left, right = 0, len(s) - 1\n"
            "    while left < right:\n"
            "        if s[left] != s[right]:\n"
            "            return False\n"
            "        left += 1\n"
            "        right -= 1\n"
            "    return True\n"
        ),
        "tests": [
            {
                "name": "clamp respects defaults and custom bounds",
                "description": "Tests default [0, 100] and explicit bounds.",
                "code": (
                    "assert clamp(50) == 50\n"
                    "assert clamp(-5) == 0\n"
                    "assert clamp(150) == 100\n"
                    "assert clamp(5, 10, 20) == 10\n"
                ),
            },
            {
                "name": "min_and_max returns (min, max) tuple",
                "description": "Handles single-element and negative lists.",
                "code": (
                    "assert min_and_max([3, 1, 9, -4, 7]) == (-4, 9)\n"
                    "assert min_and_max([42]) == (42, 42)\n"
                ),
            },
            {
                "name": "apply_discount uses default 10% and custom pct",
                "description": "Applies percentage discount accurately.",
                "code": (
                    "assert abs(apply_discount(100.0) - 90.0) < 1e-9\n"
                    "assert abs(apply_discount(200.0, 25.0) - 150.0) < 1e-9\n"
                    "assert abs(apply_discount(50.0, 0.0) - 50.0) < 1e-9\n"
                ),
            },
            {
                "name": "is_palindrome_basic checks symmetry",
                "description": "Handles even, odd, single-char, and empty strings.",
                "code": (
                    'assert is_palindrome_basic("racecar") is True\n'
                    'assert is_palindrome_basic("abba") is True\n'
                    'assert is_palindrome_basic("hello") is False\n'
                    'assert is_palindrome_basic("") is True\n'
                ),
            },
        ],
    },
    {
        "order": 5,
        "slug": "lists-tuples-dicts-intro",
        "title": "Core Containers: Lists, Tuples, Dicts & Sets",
        "summary": "Building and querying Python's four workhorse collections: list, tuple, dict, and set.",
        "monograph": (
            "Nearly every DSA problem is built on Python's four built-in containers:\n\n"
            "- **`list`** (`[1, 2, 3]`): ordered, mutable dynamic array. Read/write by 0-based index (`arr[0]`), grow at "
            "the end with `arr.append(x)`, remove from the end with `arr.pop()`, measure length with `len(arr)`.\n"
            "- **`tuple`** (`(1, 2)`): ordered, **immutable** sequence. Great for fixed pairs `(row, col)` and dictionary keys.\n"
            "- **`dict`** (`{\"a\": 1}`): hash map storing `key -> value` pairs in O(1) average time. Read safely with "
            "`d.get(k, 0)`, iterate pairs with `for k, v in d.items():`.\n"
            "- **`set`** (`{1, 2, 3}` or `set()`): unordered unique collection with O(1) average membership checks (`x in seen`). "
            "Note: `{}` creates an empty **dict**, never an empty set—always write `set()` for an empty set."
        ),
        "comparison_note": (
            "Key syntax mental model: Watch the empty-brace trap—`{}` is an empty `dict`, while `set()` is an empty `set`. "
            "Prefer `x in seen_set` (O(1)) over `x in my_list` (O(n)) whenever checking membership inside a loop. "
            "Once you clear this lesson, Lessons 6–15 level up into Python's high-speed DSA toolkit."
        ),
        "syntax_reference": (
            "# List (mutable dynamic array)\n"
            "nums = [10, 20]\n"
            "nums.append(30)            # [10, 20, 30]\n"
            "top = nums.pop()           # 30\n"
            "\n"
            "# Tuple (immutable pair)\n"
            "coord = (2, 5)\n"
            "\n"
            "# Dict (hash map)\n"
            "counts = {}\n"
            'counts["a"] = counts.get("a", 0) + 1\n'
            "\n"
            "# Set (unique items, O(1) lookup)\n"
            "seen = set()\n"
            "seen.add(10)\n"
            "has_ten = 10 in seen       # True\n"
        ),
        "xp": 40,
        "starter_code": (
            "def word_lengths(words: list[str]) -> dict[str, int]:\n"
            '    """Return a dict mapping each word to its length."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def unique_sorted(nums: list[int]) -> list[int]:\n"
            '    """Return a sorted list of the distinct integers in nums."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def invert_dict(mapping: dict[str, int]) -> dict[int, str]:\n"
            '    """Swap keys and values (assume all values in mapping are unique)."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def common_elements(a: list[int], b: list[int]) -> list[int]:\n"
            '    """Return a sorted list of distinct elements present in both a and b."""\n'
            "    pass\n"
        ),
        "solution_code": (
            "def word_lengths(words: list[str]) -> dict[str, int]:\n"
            "    out: dict[str, int] = {}\n"
            "    for w in words:\n"
            "        out[w] = len(w)\n"
            "    return out\n"
            "\n"
            "\n"
            "def unique_sorted(nums: list[int]) -> list[int]:\n"
            "    return sorted(set(nums))\n"
            "\n"
            "\n"
            "def invert_dict(mapping: dict[str, int]) -> dict[int, str]:\n"
            "    out: dict[int, str] = {}\n"
            "    for k, v in mapping.items():\n"
            "        out[v] = k\n"
            "    return out\n"
            "\n"
            "\n"
            "def common_elements(a: list[int], b: list[int]) -> list[int]:\n"
            "    return sorted(set(a) & set(b))\n"
        ),
        "tests": [
            {
                "name": "word_lengths maps each word to len(word)",
                "description": "Builds dictionary from word list including empty list.",
                "code": (
                    'assert word_lengths(["cat", "tree", ""]) == {"cat": 3, "tree": 4, "": 0}\n'
                    "assert word_lengths([]) == {}\n"
                ),
            },
            {
                "name": "unique_sorted deduplicates and sorts",
                "description": "Uses set deduplication plus sorted order.",
                "code": (
                    "assert unique_sorted([4, 2, 4, 1, 2, 3]) == [1, 2, 3, 4]\n"
                    "assert unique_sorted([]) == []\n"
                ),
            },
            {
                "name": "invert_dict swaps keys and values",
                "description": "Iterates .items() cleanly.",
                "code": (
                    'assert invert_dict({"a": 1, "b": 2}) == {1: "a", 2: "b"}\n'
                    "assert invert_dict({}) == {}\n"
                ),
            },
            {
                "name": "common_elements intersects two lists",
                "description": "Returns sorted unique intersection.",
                "code": (
                    "assert common_elements([1, 2, 2, 3], [2, 3, 4]) == [2, 3]\n"
                    "assert common_elements([1, 2], [3, 4]) == []\n"
                ),
            },
        ],
    },
    {
        "order": 6,
        "slug": "pythonic-core-slicing",
        "title": "Pythonic Core & Slicing",
        "summary": "Negative indexing, step slicing, tuple unpacking, floor division semantics, and sentinel infinities.",
        "monograph": (
            "Python lists support O(1) indexing from both ends: `arr[-1]` reads the tail without computing "
            "`len(arr) - 1`. Slicing `arr[l:r:step]` always returns a new shallow list in O(k) time, where "
            "k is the slice length; `arr[::-1]` reverses a copy, whereas `arr.reverse()` reverses in place "
            "in O(n) time and O(1) extra space.\n\n"
            "Simultaneous tuple unpacking (`a, b = b, a`) evaluates the entire right-hand side before binding, "
            "eliminating temporary swap variables in pointer and DP transitions. Prefer `enumerate(seq)` over "
            "`range(len(seq))` when you need both index and value, and `zip(a, b)` for lockstep traversal.\n\n"
            "Watch numeric division: `/` always returns a `float`, while `//` performs **floor division** toward "
            "negative infinity (`-3 // 2 == -2`, not `-1`). For truncation toward zero (C++/Java semantics), "
            "use `int(a / b)`. Use `float('inf')` and `float('-inf')` (or `math.inf`) as comparison sentinels "
            "in DP tables and shortest-path relaxations, and remember that empty containers `[]`, `{}`, `set()`, "
            "`\"\"`, `0`, and `None` are falsy."
        ),
        "comparison_note": (
            "Coming from C++/Java/JS: `-7 / 2` truncates to `-3` in C++ and Java, but `-7 // 2` floors to `-4` in "
            "Python. Use `int(a / b)` when a problem specifies truncation toward zero (such as Evaluate Reverse Polish "
            "Notation). Also, `arr[l:r]` allocates a new list; never slice inside a recursive binary search or you turn "
            "O(log n) into O(n)."
        ),
        "syntax_reference": (
            "nums = [10, 20, 30, 40, 50]\n"
            "last = nums[-1]                 # 50\n"
            "rev_copy = nums[::-1]           # [50, 40, 30, 20, 10] (O(n) copy)\n"
            "nums[0], nums[-1] = nums[-1], nums[0]  # simultaneous swap\n"
            "\n"
            "for i, val in enumerate(nums):\n"
            "    pass\n"
            "\n"
            "pairs = list(zip([1, 2], ['a', 'b']))  # [(1, 'a'), (2, 'b')]\n"
            "floor_neg = -3 // 2             # -2 (floors toward -inf)\n"
            "trunc_neg = int(-3 / 2)         # -1 (truncates toward 0)\n"
            "best = float('inf')\n"
        ),
        "xp": 40,
        "starter_code": (
            "def rotate_right(nums: list[int], k: int) -> list[int]:\n"
            '    """Return a new list rotated right by k positions (handle k > len(nums) and empty list)."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def trunc_div(a: int, b: int) -> int:\n"
            '    """Divide a by b with truncation toward zero (matching C++/Java integer division)."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def running_min_pairs(a: list[int], b: list[int]) -> list[tuple[int, int]]:\n"
            '    """Pair elements of a and b by index; return list of (index, min(x, y)) using enumerate and zip."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def min_positive_gap(nums: list[int]) -> int | None:\n"
            '    """Return the smallest strictly positive difference nums[j] - nums[i] for adjacent pairs (j = i + 1),\n'
            '    or None if no adjacent pair increases. Use float("inf") as the initial sentinel.\n'
            '    """\n'
            "    pass\n"
        ),
        "solution_code": (
            "def rotate_right(nums: list[int], k: int) -> list[int]:\n"
            "    if not nums:\n"
            "        return []\n"
            "    k %= len(nums)\n"
            "    if k == 0:\n"
            "        return nums[:]\n"
            "    return nums[-k:] + nums[:-k]\n"
            "\n"
            "\n"
            "def trunc_div(a: int, b: int) -> int:\n"
            "    return int(a / b)\n"
            "\n"
            "\n"
            "def running_min_pairs(a: list[int], b: list[int]) -> list[tuple[int, int]]:\n"
            "    return [(i, min(x, y)) for i, (x, y) in enumerate(zip(a, b))]\n"
            "\n"
            "\n"
            "def min_positive_gap(nums: list[int]) -> int | None:\n"
            "    best = float('inf')\n"
            "    for prev, curr in zip(nums, nums[1:]):\n"
            "        diff = curr - prev\n"
            "        if diff > 0 and diff < best:\n"
            "            best = diff\n"
            "    return None if best == float('inf') else int(best)\n"
        ),
        "tests": [
            {
                "name": "rotate_right handles k > n, k == 0, and empty",
                "description": "Verifies slicing rotation without mutating the input list.",
                "code": (
                    "src = [1, 2, 3, 4, 5]\n"
                    "assert rotate_right(src, 2) == [4, 5, 1, 2, 3]\n"
                    "assert src == [1, 2, 3, 4, 5]\n"
                    "assert rotate_right([1, 2, 3], 7) == [3, 1, 2]\n"
                    "assert rotate_right([1, 2, 3], 0) == [1, 2, 3]\n"
                    "assert rotate_right([], 5) == []\n"
                ),
            },
            {
                "name": "trunc_div truncates negative quotients toward zero",
                "description": "Distinguishes C++/Java truncation from Python // floor division.",
                "code": (
                    "assert trunc_div(7, 2) == 3\n"
                    "assert trunc_div(-7, 2) == -3\n"
                    "assert trunc_div(7, -2) == -3\n"
                    "assert trunc_div(-7, -2) == 3\n"
                    "assert trunc_div(-1, 2) == 0\n"
                ),
            },
            {
                "name": "running_min_pairs combines enumerate and zip",
                "description": "Locks two sequences by index and stops at the shorter sequence.",
                "code": (
                    "assert running_min_pairs([5, 1, 9], [3, 4, 2, 10]) == [(0, 3), (1, 1), (2, 2)]\n"
                    "assert running_min_pairs([], [1, 2]) == []\n"
                ),
            },
            {
                "name": "min_positive_gap uses infinity sentinel cleanly",
                "description": "Finds minimal positive adjacent jump or returns None.",
                "code": (
                    "assert min_positive_gap([10, 4, 7, 7, 9, 1]) == 2\n"
                    "assert min_positive_gap([5, 4, 3, 3, 1]) is None\n"
                    "assert min_positive_gap([42]) is None\n"
                ),
            },
        ],
    },
    {
        "order": 7,
        "slug": "comprehensions-iteration",
        "title": "Comprehensions & Iteration",
        "summary": "List/dict/set comprehensions, lazy generators with any/all/sum, and avoiding the 2-D shallow-copy trap.",
        "monograph": (
            "Comprehensions execute their loop inside CPython bytecode without repeated `.append()` attribute "
            "lookups, making them both shorter and faster than manual loops. Use `[expr for x in xs if cond]` "
            "for lists, `{k: v for ...}` for dicts, and `{expr for ...}` for sets.\n\n"
            "When you only need a single scalar result, drop the brackets to pass a **generator expression** "
            "directly into `sum()`, `any()`, `all()`, `min()`, or `max()`. Generators consume O(1) memory and "
            "short-circuit on `any()`/`all()`.\n\n"
            "The #1 Python 2-D DP bug is allocating a matrix with `grid = [[0] * cols] * rows`. That repeats the "
            "same inner list reference `rows` times: writing `grid[0][0] = 1` mutates every row simultaneously. "
            "Always build 2-D grids with `[[0] * cols for _ in range(rows)]`, where each iteration allocates a "
            "distinct inner list. For flattening 2-D data, outer-to-inner nesting mirrors standard nested `for` "
            "loops: `[cell for row in grid for cell in row]`."
        ),
        "comparison_note": (
            "Coming from C++/Java/JS: `new int[m][n]` or `vector<vector<int>>(m, vector<int>(n, 0))` allocates "
            "independent rows. Python's `[[0] * n] * m` copies pointers, not rows. Treat `[[val] * n for _ in range(m)]` "
            "as non-negotiable muscle memory for every DP table and grid."
        ),
        "syntax_reference": (
            "rows, cols = 3, 4\n"
            "# SAFE: 3 independent row lists\n"
            "dp = [[0] * cols for _ in range(rows)]\n"
            "dp[0][0] = 99  # dp[1][0] remains 0\n"
            "\n"
            "flat = [x for row in dp for x in row]\n"
            "squares = {x: x * x for x in range(5) if x % 2 == 1}\n"
            "has_neg = any(x < 0 for x in flat)        # O(1) extra space, short-circuits\n"
            "all_pos = all(x >= 0 for x in flat)\n"
        ),
        "xp": 40,
        "starter_code": (
            "def make_grid(rows: int, cols: int, fill: int = 0) -> list[list[int]]:\n"
            '    """Return an independent rows x cols 2-D list filled with `fill` (no shared row references)."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def flatten_positives(matrix: list[list[int]]) -> list[int]:\n"
            '    """Return a flat list of strictly positive integers in row-major order."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def invert_unique_map(mapping: dict[str, int]) -> dict[int, str]:\n"
            '    """Invert a dict with unique values using a dict comprehension."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def all_rows_have_target(matrix: list[list[int]], target: int) -> bool:\n"
            '    """Return True iff every row in matrix contains target (True for empty matrix)."""\n'
            "    pass\n"
        ),
        "solution_code": (
            "def make_grid(rows: int, cols: int, fill: int = 0) -> list[list[int]]:\n"
            "    return [[fill] * cols for _ in range(rows)]\n"
            "\n"
            "\n"
            "def flatten_positives(matrix: list[list[int]]) -> list[int]:\n"
            "    return [val for row in matrix for val in row if val > 0]\n"
            "\n"
            "\n"
            "def invert_unique_map(mapping: dict[str, int]) -> dict[int, str]:\n"
            "    return {v: k for k, v in mapping.items()}\n"
            "\n"
            "\n"
            "def all_rows_have_target(matrix: list[list[int]], target: int) -> bool:\n"
            "    return all(any(x == target for x in row) for row in matrix)\n"
        ),
        "tests": [
            {
                "name": "make_grid allocates independent rows",
                "description": "Mutating grid[0][0] must not alias into grid[1][0].",
                "code": (
                    "g = make_grid(3, 4, -1)\n"
                    "assert g == [[-1, -1, -1, -1], [-1, -1, -1, -1], [-1, -1, -1, -1]]\n"
                    "g[0][0] = 7\n"
                    "assert g[1][0] == -1 and g[2][0] == -1\n"
                    "assert g[0] is not g[1]\n"
                ),
            },
            {
                "name": "flatten_positives preserves row-major order",
                "description": "Flattens 2-D matrix keeping only values > 0.",
                "code": (
                    "assert flatten_positives([[0, -2, 3], [4, 0], [-1, 5, 6]]) == [3, 4, 5, 6]\n"
                    "assert flatten_positives([[], [-3, 0]]) == []\n"
                ),
            },
            {
                "name": "invert_unique_map swaps keys and values",
                "description": "Rebuilds dictionary mapping value -> key.",
                "code": (
                    "assert invert_unique_map({'a': 1, 'b': 2, 'c': 3}) == {1: 'a', 2: 'b', 3: 'c'}\n"
                    "assert invert_unique_map({}) == {}\n"
                ),
            },
            {
                "name": "all_rows_have_target checks every row",
                "description": "Verifies nested all/any logic including empty edge cases.",
                "code": (
                    "assert all_rows_have_target([[1, 2], [2, 3], [0, 2]], 2) is True\n"
                    "assert all_rows_have_target([[1, 2], [3, 4]], 2) is False\n"
                    "assert all_rows_have_target([], 2) is True\n"
                ),
            },
        ],
    },
    {
        "order": 8,
        "slug": "strings-chars-ascii",
        "title": "Strings, Chars & ASCII",
        "summary": "String immutability, O(n) buffer joining, ord()/chr() arithmetic, and 26-slot frequency signatures.",
        "monograph": (
            "Python strings are **immutable**. Repeated concatenation `s += ch` inside a loop risks copying the "
            "prefix on every iteration, degrading an O(n) algorithm to O(n^2). Collect pieces in a `list[str]` "
            "and finalize once with `\"\".join(parts)` in guaranteed O(n) time.\n\n"
            "There is no separate `char` primitive; indexing `s[i]` returns a length-1 `str`. Convert between "
            "characters and integer code points with `ord(ch)` and `chr(code)`. For lowercase English letters, "
            "`ord(ch) - ord('a')` maps `'a'..'z'` to `0..25`, enabling a fixed `[0] * 26` frequency vector that "
            "becomes hashable as `tuple(counts)` for anagram grouping in O(n) per word (beating O(n log n) sorting).\n\n"
            "Built-in predicates `ch.isalnum()`, `ch.isalpha()`, `ch.isdigit()`, and `ch.lower()` handle Unicode "
            "and ASCII cleanly for palindrome and parser problems. Use `s.split()` (no argument) to collapse "
            "arbitrary whitespace, and `s.split(',')` when exact delimiter positions matter."
        ),
        "comparison_note": (
            "Coming from C++/Java/JS: unlike `std::string` in C++, you cannot write `s[i] = 'x'`. Convert to "
            "`chars = list(s)`, mutate in place, and finish with `\"\".join(chars)` (Python's equivalent of "
            "`StringBuilder`). Also note `'b' - 'a'` raises `TypeError`; always write `ord('b') - ord('a')`."
        ),
        "syntax_reference": (
            "parts = []\n"
            "for ch in 'Ab-12!':\n"
            "    if ch.isalnum():\n"
            "        parts.append(ch.lower())\n"
            "cleaned = ''.join(parts)  # 'ab12'\n"
            "\n"
            "counts = [0] * 26\n"
            "for ch in 'banana':\n"
            "    counts[ord(ch) - ord('a')] += 1\n"
            "sig = tuple(counts)       # hashable dict key\n"
            "shifted = chr((ord('z') - ord('a') + 1) % 26 + ord('a'))  # 'a'\n"
        ),
        "xp": 40,
        "starter_code": (
            "def normalize_alnum(s: str) -> str:\n"
            '    """Return lowercase string containing only alphanumeric characters from s, built in O(n)."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def letter_signature(word: str) -> tuple[int, ...]:\n"
            '    """Return a 26-element tuple counting lowercase a-z occurrences in word."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def caesar_shift(s: str, k: int) -> str:\n"
            '    """Shift lowercase a-z letters forward by k (wrapping mod 26); leave other chars unchanged."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def encode_length_prefixed(words: list[str]) -> str:\n"
            '    """Encode list of strings as `<len>#<word>` concatenated together in O(total chars)."""\n'
            "    pass\n"
        ),
        "solution_code": (
            "def normalize_alnum(s: str) -> str:\n"
            "    return ''.join(ch.lower() for ch in s if ch.isalnum())\n"
            "\n"
            "\n"
            "def letter_signature(word: str) -> tuple[int, ...]:\n"
            "    counts = [0] * 26\n"
            "    base = ord('a')\n"
            "    for ch in word:\n"
            "        counts[ord(ch) - base] += 1\n"
            "    return tuple(counts)\n"
            "\n"
            "\n"
            "def caesar_shift(s: str, k: int) -> str:\n"
            "    base = ord('a')\n"
            "    out = []\n"
            "    for ch in s:\n"
            "        if 'a' <= ch <= 'z':\n"
            "            out.append(chr((ord(ch) - base + k) % 26 + base))\n"
            "        else:\n"
            "            out.append(ch)\n"
            "    return ''.join(out)\n"
            "\n"
            "\n"
            "def encode_length_prefixed(words: list[str]) -> str:\n"
            "    return ''.join(f'{len(w)}#{w}' for w in words)\n"
        ),
        "tests": [
            {
                "name": "normalize_alnum strips punctuation and lowercases",
                "description": "Filters non-alphanumeric chars and lowercases letters.",
                "code": (
                    "assert normalize_alnum('A man, a plan, a canal: Panama!') == 'amanaplanacanalpanama'\n"
                    "assert normalize_alnum('0P') == '0p'\n"
                    "assert normalize_alnum('---') == ''\n"
                ),
            },
            {
                "name": "letter_signature produces hashable 26-tuple",
                "description": "Anagrams produce identical 26-element frequency tuples.",
                "code": (
                    "sig1 = letter_signature('listen')\n"
                    "sig2 = letter_signature('silent')\n"
                    "assert isinstance(sig1, tuple) and len(sig1) == 26\n"
                    "assert sig1 == sig2\n"
                    "assert sig1[ord('l') - ord('a')] == 1\n"
                    "assert hash(sig1) == hash(sig2)\n"
                ),
            },
            {
                "name": "caesar_shift wraps around z and negative shifts",
                "description": "Applies mod-26 shift to lowercase letters while preserving punctuation.",
                "code": (
                    "assert caesar_shift('xyz-1!', 3) == 'abc-1!'\n"
                    "assert caesar_shift('abc', -1) == 'zab'\n"
                    "assert caesar_shift('hello world', 26) == 'hello world'\n"
                ),
            },
            {
                "name": "encode_length_prefixed handles empty strings and #",
                "description": "Encodes strings unambiguously with length#payload framing.",
                "code": (
                    "assert encode_length_prefixed(['lint', 'co#de', '']) == '4#lint5#co#de0#'\n"
                    "assert encode_length_prefixed([]) == ''\n"
                ),
            },
        ],
    },
    {
        "order": 9,
        "slug": "hash-maps-sets",
        "title": "Hash Maps & Sets (`collections`)",
        "summary": "O(1) lookups with dict.get, defaultdict, Counter, set algebra, and hashable tuple keys.",
        "monograph": (
            "Python `dict` and `set` are open-addressed hash tables with amortized O(1) insert, lookup, and "
            "delete; `dict` also preserves insertion order (guaranteed since Python 3.7). Never use `if k in d:` "
            "boilerplate when `d.get(k, 0)` or `collections.defaultdict` expresses the intent directly.\n\n"
            "`defaultdict(list)` is the standard tool for adjacency lists and grouping keys; `defaultdict(int)` "
            "eliminates key-missing checks in sliding-window counters. Beware one subtlety: reading `dd[missing]` "
            "inserts the default key into `dd`, which changes `len(dd)` during iteration. Use `dd.get(k, 0)` "
            "when probing without mutating.\n\n"
            "`collections.Counter(iterable)` builds a frequency map in O(n), supports `most_common(k)`, and "
            "returns `0` on missing keys without inserting them. Sets support clean algebra: union `a | b`, "
            "intersection `a & b`, and difference `a - b`. Only immutable objects are hashable: wrap coordinates "
            "or frequency arrays as `tuple`, never `list`, before placing them into a `set` or `dict`."
        ),
        "comparison_note": (
            "Coming from C++/Java/JS: `dict` combines C++ `unordered_map` performance with Java `LinkedHashMap` "
            "insertion order. `collections.OrderedDict` is rarely needed except when you need `move_to_end()` "
            "and `popitem(last=False)` for an O(1) LRU Cache. Remember `{}` creates an empty dict, not a set; "
            "use `set()` for an empty set."
        ),
        "syntax_reference": (
            "from collections import Counter, defaultdict\n"
            "\n"
            "adj = defaultdict(list)\n"
            "for u, v in [(0, 1), (0, 2)]:\n"
            "    adj[u].append(v)\n"
            "\n"
            "freq = Counter('abracadabra')\n"
            "top2 = freq.most_common(2)          # [('a', 5), ('b', 2)]\n"
            "missing = freq['z']                 # 0 (does not insert 'z')\n"
            "\n"
            "visited = {(0, 0)}\n"
            "common = {1, 2, 3} & {2, 3, 4}      # {2, 3}\n"
        ),
        "xp": 40,
        "starter_code": (
            "from collections import Counter, defaultdict\n"
            "\n"
            "\n"
            "def group_by_length(words: list[str]) -> dict[int, list[str]]:\n"
            '    """Group words into a dict mapping length -> list of words preserving order."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def top_k_elements(nums: list[int], k: int) -> set[int]:\n"
            '    """Return a set of the k most frequent elements in nums using Counter."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def common_and_only_first(a: list[int], b: list[int]) -> tuple[set[int], set[int]]:\n"
            '    """Return (intersection_set, only_in_a_set) using set operators."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def count_unique_coords(points: list[list[int]]) -> int:\n"
            '    """Count distinct [x, y] points by converting each coordinate to a hashable tuple."""\n'
            "    pass\n"
        ),
        "solution_code": (
            "from collections import Counter, defaultdict\n"
            "\n"
            "\n"
            "def group_by_length(words: list[str]) -> dict[int, list[str]]:\n"
            "    groups: defaultdict[int, list[str]] = defaultdict(list)\n"
            "    for w in words:\n"
            "        groups[len(w)].append(w)\n"
            "    return dict(groups)\n"
            "\n"
            "\n"
            "def top_k_elements(nums: list[int], k: int) -> set[int]:\n"
            "    counts = Counter(nums)\n"
            "    return {val for val, _ in counts.most_common(k)}\n"
            "\n"
            "\n"
            "def common_and_only_first(a: list[int], b: list[int]) -> tuple[set[int], set[int]]:\n"
            "    sa, sb = set(a), set(b)\n"
            "    return sa & sb, sa - sb\n"
            "\n"
            "\n"
            "def count_unique_coords(points: list[list[int]]) -> int:\n"
            "    return len({(x, y) for x, y in points})\n"
        ),
        "tests": [
            {
                "name": "group_by_length preserves insertion order",
                "description": "Groups strings by length using defaultdict(list).",
                "code": (
                    "assert group_by_length(['a', 'to', 'cat', 'be', 'dog']) == {\n"
                    "    1: ['a'], 2: ['to', 'be'], 3: ['cat', 'dog']\n"
                    "}\n"
                    "assert group_by_length([]) == {}\n"
                ),
            },
            {
                "name": "top_k_elements selects k highest frequencies",
                "description": "Uses Counter.most_common to extract top k items.",
                "code": (
                    "assert top_k_elements([1, 1, 1, 2, 2, 3], 2) == {1, 2}\n"
                    "assert top_k_elements([4, 4, 4], 1) == {4}\n"
                ),
            },
            {
                "name": "common_and_only_first computes set intersection and difference",
                "description": "Returns (a & b, a - b).",
                "code": (
                    "common, only_a = common_and_only_first([1, 2, 2, 3], [2, 3, 4])\n"
                    "assert common == {2, 3}\n"
                    "assert only_a == {1}\n"
                ),
            },
            {
                "name": "count_unique_coords hashes tuple coordinates",
                "description": "Deduplicates unhashable list coordinates via tuple conversion.",
                "code": (
                    "assert count_unique_coords([[0, 1], [1, 0], [0, 1], [2, 2]]) == 3\n"
                    "assert count_unique_coords([]) == 0\n"
                ),
            },
        ],
    },
    {
        "order": 10,
        "slug": "stacks-queues-deque",
        "title": "Stacks & Queues (`deque`)",
        "summary": "Using list as an O(1) stack, collections.deque for O(1) BFS queues, and monotonic stack patterns.",
        "monograph": (
            "Use a plain Python `list` for stacks: `stack.append(x)` pushes and `stack.pop()` pops from the "
            "right end in amortized O(1), with `stack[-1]` peeking the top. Never use `list.pop(0)` for a queue: "
            "removing index 0 shifts every remaining element left in O(n), turning an O(V + E) BFS into O(V^2).\n\n"
            "Always use `collections.deque` for queues and double-ended sliding windows. `deque` is implemented "
            "as a doubly linked list of fixed blocks in C, giving O(1) `append`, `appendleft`, `pop`, and "
            "`popleft`. Passing a single string to `deque('abc')` splits it into characters; wrap single items "
            "in a list: `deque(['abc'])` or `deque([(r, c)])`.\n\n"
            "For next-greater-element and histogram problems, keep a **monotonic stack** storing indices rather "
            "than raw values. Storing indices lets you read both the value (`nums[stack[-1]]`) and exact span "
            "distance (`i - stack[-1]`) in O(1), with each index pushed and popped at most once for O(n) total time."
        ),
        "comparison_note": (
            "Coming from C++/Java/JS: Python's `list` is `std::vector` / `ArrayList` (great stack, terrible queue), "
            "and `collections.deque` is `std::deque` / `ArrayDeque` (use it for every BFS and sliding-window max). "
            "Avoid `queue.Queue` in DSA code: it adds thread-locking overhead you never want."
        ),
        "syntax_reference": (
            "from collections import deque\n"
            "\n"
            "# Stack via list\n"
            "stack: list[int] = []\n"
            "stack.append(10)\n"
            "top = stack[-1]\n"
            "val = stack.pop()\n"
            "\n"
            "# Queue via deque (wrap single tuple/string in a list!)\n"
            "q = deque([(0, 0)])\n"
            "r, c = q.popleft()\n"
            "q.append((r, c + 1))\n"
        ),
        "xp": 40,
        "starter_code": (
            "from collections import deque\n"
            "\n"
            "\n"
            "def is_balanced_brackets(s: str) -> bool:\n"
            '    """Return True iff (), [], {} brackets in s are properly matched and nested."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def bfs_levels(adj: dict[int, list[int]], start: int) -> list[list[int]]:\n"
            '    """Return BFS traversal grouped by distance level from start using collections.deque."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def next_greater_distances(temps: list[int]) -> list[int]:\n"
            '    """For each index i, return days until a strictly warmer temperature (0 if none) in O(n)."""\n'
            "    pass\n"
        ),
        "solution_code": (
            "from collections import deque\n"
            "\n"
            "\n"
            "def is_balanced_brackets(s: str) -> bool:\n"
            "    close_to_open = {')': '(', ']': '[', '}': '{'}\n"
            "    stack: list[str] = []\n"
            "    for ch in s:\n"
            "        if ch in close_to_open:\n"
            "            if not stack or stack[-1] != close_to_open[ch]:\n"
            "                return False\n"
            "            stack.pop()\n"
            "        elif ch in '([{':\n"
            "            stack.append(ch)\n"
            "    return not stack\n"
            "\n"
            "\n"
            "def bfs_levels(adj: dict[int, list[int]], start: int) -> list[list[int]]:\n"
            "    q = deque([start])\n"
            "    visited = {start}\n"
            "    levels: list[list[int]] = []\n"
            "    while q:\n"
            "        level: list[int] = []\n"
            "        for _ in range(len(q)):\n"
            "            node = q.popleft()\n"
            "            level.append(node)\n"
            "            for nxt in adj.get(node, []):\n"
            "                if nxt not in visited:\n"
            "                    visited.add(nxt)\n"
            "                    q.append(nxt)\n"
            "        levels.append(level)\n"
            "    return levels\n"
            "\n"
            "\n"
            "def next_greater_distances(temps: list[int]) -> list[int]:\n"
            "    ans = [0] * len(temps)\n"
            "    stack: list[int] = []\n"
            "    for i, t in enumerate(temps):\n"
            "        while stack and temps[stack[-1]] < t:\n"
            "            prev = stack.pop()\n"
            "            ans[prev] = i - prev\n"
            "        stack.append(i)\n"
            "    return ans\n"
        ),
        "tests": [
            {
                "name": "is_balanced_brackets validates nesting and leftover opens",
                "description": "Checks valid/invalid bracket strings and empty input.",
                "code": (
                    "assert is_balanced_brackets('([{}])') is True\n"
                    "assert is_balanced_brackets('([)]') is False\n"
                    "assert is_balanced_brackets('(((') is False\n"
                    "assert is_balanced_brackets(']') is False\n"
                    "assert is_balanced_brackets('') is True\n"
                ),
            },
            {
                "name": "bfs_levels groups graph nodes by shortest hop distance",
                "description": "Verifies level-order BFS with cycle handling via visited set.",
                "code": (
                    "graph = {0: [1, 2], 1: [0, 3], 2: [3, 4], 3: [4], 4: []}\n"
                    "assert bfs_levels(graph, 0) == [[0], [1, 2], [3, 4]]\n"
                    "assert bfs_levels({5: []}, 5) == [[5]]\n"
                ),
            },
            {
                "name": "next_greater_distances runs in O(n) via monotonic stack",
                "description": "Computes wait distances for daily temperatures including large input.",
                "code": (
                    "assert next_greater_distances([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]\n"
                    "assert next_greater_distances([30, 30, 30]) == [0, 0, 0]\n"
                    "big = list(range(20000, 0, -1)) + [20001]\n"
                    "res = next_greater_distances(big)\n"
                    "assert res[0] == 20000 and res[-1] == 0\n"
                ),
            },
        ],
    },
    {
        "order": 11,
        "slug": "heaps-priority-queues",
        "title": "Heaps & Priority Queues (`heapq`)",
        "summary": "Min-heaps via heapq, max-heap negation, O(n) heapify, and safe tuple tie-breaking.",
        "monograph": (
            "Python's `heapq` module operates on a plain `list` and provides a **min-heap only** (`heap[0]` is "
            "always the smallest element). `heapq.heappush(h, x)` and `heapq.heappop(h)` run in O(log n), while "
            "`heapq.heapify(arr)` converts an existing list into a valid heap in place in **O(n)** time (faster "
            "than n pushes at O(n log n)).\n\n"
            "Because there is no max-heap class, simulate a max-heap by negating numeric priorities on push "
            "(`heappush(h, -val)`) and negating back on pop (`-heappop(h)`). When storing tuples `(priority, payload)`, "
            "Python compares elements left-to-right on ties. If `priority` ties and `payload` is an uncomparable "
            "object like `ListNode` or `dict`, Python raises `TypeError: '<' not supported`.\n\n"
            "Fix tie-breaking permanently by inserting a unique monotonic counter in the middle: "
            "`(priority, tie_id, payload)`. For k-th largest streaming queries, maintain a size-k min-heap where "
            "`heap[0]` holds the k-th largest element in O(log k) per update."
        ),
        "comparison_note": (
            "Coming from C++/Java/JS: C++ `std::priority_queue` is a max-heap by default; Python `heapq` is a "
            "min-heap by default and is a module of functions (`heapq.heappop(h)`), not methods on a heap object. "
            "Never forget the tie-breaker index when pushing custom node objects into a heap."
        ),
        "syntax_reference": (
            "import heapq\n"
            "\n"
            "nums = [5, 1, 8, 3]\n"
            "heapq.heapify(nums)            # O(n) in-place min-heap\n"
            "smallest = heapq.heappop(nums) # 1\n"
            "\n"
            "# Max-heap via negation\n"
            "max_h = [-x for x in [5, 1, 8]]\n"
            "heapq.heapify(max_h)\n"
            "largest = -heapq.heappop(max_h)  # 8\n"
            "\n"
            "# Tie-breaker prevents TypeError on uncomparable payloads\n"
            "pq = []\n"
            "heapq.heappush(pq, (priority := 1, tie := 0, {'task': 'a'}))\n"
        ),
        "xp": 40,
        "starter_code": (
            "import heapq\n"
            "\n"
            "\n"
            "def kth_largest(nums: list[int], k: int) -> int:\n"
            '    """Return the k-th largest element (1-indexed) using a size-k min-heap."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def last_stone_weight(stones: list[int]) -> int:\n"
            '    """Repeatedly smash the two heaviest stones using a negated max-heap; return remaining weight or 0."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def drain_by_priority(items: list[tuple[int, dict]]) -> list[dict]:\n"
            '    """Return dicts sorted by ascending priority; preserve original input order on equal priority\n'
            '    using a heap with a monotonic tie-breaker (dicts cannot be compared with <).\n'
            '    """\n'
            "    pass\n"
        ),
        "solution_code": (
            "import heapq\n"
            "\n"
            "\n"
            "def kth_largest(nums: list[int], k: int) -> int:\n"
            "    heap: list[int] = []\n"
            "    for x in nums:\n"
            "        if len(heap) < k:\n"
            "            heapq.heappush(heap, x)\n"
            "        elif x > heap[0]:\n"
            "            heapq.heapreplace(heap, x)\n"
            "    return heap[0]\n"
            "\n"
            "\n"
            "def last_stone_weight(stones: list[int]) -> int:\n"
            "    max_heap = [-s for s in stones]\n"
            "    heapq.heapify(max_heap)\n"
            "    while len(max_heap) > 1:\n"
            "        y = -heapq.heappop(max_heap)\n"
            "        x = -heapq.heappop(max_heap)\n"
            "        if y != x:\n"
            "            heapq.heappush(max_heap, -(y - x))\n"
            "    return -max_heap[0] if max_heap else 0\n"
            "\n"
            "\n"
            "def drain_by_priority(items: list[tuple[int, dict]]) -> list[dict]:\n"
            "    heap: list[tuple[int, int, dict]] = []\n"
            "    for idx, (prio, payload) in enumerate(items):\n"
            "        heapq.heappush(heap, (prio, idx, payload))\n"
            "    out: list[dict] = []\n"
            "    while heap:\n"
            "        _, _, payload = heapq.heappop(heap)\n"
            "        out.append(payload)\n"
            "    return out\n"
        ),
        "tests": [
            {
                "name": "kth_largest handles duplicates and negatives",
                "description": "Maintains a bounded size-k min-heap.",
                "code": (
                    "assert kth_largest([3, 2, 1, 5, 6, 4], 2) == 5\n"
                    "assert kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4\n"
                    "assert kth_largest([-5, -1, -3], 1) == -1\n"
                ),
            },
            {
                "name": "last_stone_weight simulates max-heap smashing",
                "description": "Handles odd/even destruction and single-stone inputs.",
                "code": (
                    "assert last_stone_weight([2, 7, 4, 1, 8, 1]) == 1\n"
                    "assert last_stone_weight([5, 5]) == 0\n"
                    "assert last_stone_weight([9]) == 9\n"
                ),
            },
            {
                "name": "drain_by_priority safely tie-breaks uncomparable dicts",
                "description": "Must not raise TypeError when priorities collide on dict payloads.",
                "code": (
                    "items = [(2, {'id': 'a'}), (1, {'id': 'b'}), (2, {'id': 'c'}), (1, {'id': 'd'})]\n"
                    "res = drain_by_priority(items)\n"
                    "assert [d['id'] for d in res] == ['b', 'd', 'a', 'c']\n"
                ),
            },
        ],
    },
    {
        "order": 12,
        "slug": "sorting-binary-search",
        "title": "Sorting & Binary Search (`bisect`)",
        "summary": "Stable Timsort with tuple keys, custom comparators, and bisect_left vs bisect_right invariants.",
        "monograph": (
            "Python's Timsort (`list.sort()` in place, `sorted(it)` returning a new list) is **stable** and runs "
            "in O(n log n) worst case, O(n) on already-sorted runs. Pass `key=lambda x: ...` to project each item "
            "once rather than comparing repeatedly. For multi-criteria sorting, return a tuple key: e.g., "
            "`key=lambda x: (x[0], -x[1])` sorts ascending by field 0 and descending by numeric field 1.\n\n"
            "When a problem genuinely requires pairwise comparison (such as Largest Number comparing `a + b` vs "
            "`b + a`), wrap a comparator with `functools.cmp_to_key`.\n\n"
            "For sorted arrays, `bisect.bisect_left(a, x)` returns the **first index** where `a[i] >= x` (lower "
            "bound), whereas `bisect.bisect_right(a, x)` returns the **first index** where `a[i] > x` (upper "
            "bound). Notice the exact frequency of `x` in a sorted array is `bisect_right(a, x) - bisect_left(a, x)`. "
            "In manual binary search, Python integers have arbitrary precision, so `(l + r) // 2` never overflows."
        ),
        "comparison_note": (
            "Coming from C++/Java/JS: `bisect_left` is C++ `std::lower_bound` and `bisect_right` is `std::upper_bound`. "
            "Unlike JavaScript's `Array.prototype.sort()`, Python never converts numbers to strings by default, and "
            "unlike C++ `std::sort`, Python's sort is guaranteed stable."
        ),
        "syntax_reference": (
            "import bisect\n"
            "\n"
            "intervals = [[1, 4], [1, 2], [3, 5]]\n"
            "intervals.sort(key=lambda iv: (iv[0], -iv[1]))  # [[1, 4], [1, 2], [3, 5]]\n"
            "\n"
            "arr = [10, 20, 20, 20, 30]\n"
            "lo = bisect.bisect_left(arr, 20)   # 1 (first >= 20)\n"
            "hi = bisect.bisect_right(arr, 20)  # 4 (first > 20)\n"
            "count_20 = hi - lo                 # 3\n"
        ),
        "xp": 40,
        "starter_code": (
            "import bisect\n"
            "\n"
            "\n"
            "def sort_intervals(intervals: list[list[int]]) -> list[list[int]]:\n"
            '    """Return a new list sorted by start ascending, then end descending."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def count_in_range(sorted_nums: list[int], low: int, high: int) -> int:\n"
            '    """Return count of elements x with low <= x <= high in O(log n) using bisect."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def floor_value(sorted_nums: list[int], target: int) -> int | None:\n"
            '    """Return the largest element <= target in sorted_nums, or None if none exists, in O(log n)."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def lis_length(nums: list[int]) -> int:\n"
            '    """Return length of the strictly longest increasing subsequence in O(n log n) via patience sorting."""\n'
            "    pass\n"
        ),
        "solution_code": (
            "import bisect\n"
            "\n"
            "\n"
            "def sort_intervals(intervals: list[list[int]]) -> list[list[int]]:\n"
            "    return sorted(intervals, key=lambda iv: (iv[0], -iv[1]))\n"
            "\n"
            "\n"
            "def count_in_range(sorted_nums: list[int], low: int, high: int) -> int:\n"
            "    if low > high:\n"
            "        return 0\n"
            "    return bisect.bisect_right(sorted_nums, high) - bisect.bisect_left(sorted_nums, low)\n"
            "\n"
            "\n"
            "def floor_value(sorted_nums: list[int], target: int) -> int | None:\n"
            "    idx = bisect.bisect_right(sorted_nums, target) - 1\n"
            "    return sorted_nums[idx] if idx >= 0 else None\n"
            "\n"
            "\n"
            "def lis_length(nums: list[int]) -> int:\n"
            "    tails: list[int] = []\n"
            "    for x in nums:\n"
            "        i = bisect.bisect_left(tails, x)\n"
            "        if i == len(tails):\n"
            "            tails.append(x)\n"
            "        else:\n"
            "            tails[i] = x\n"
            "    return len(tails)\n"
        ),
        "tests": [
            {
                "name": "sort_intervals applies multi-key tuple ordering",
                "description": "Sorts ascending by start, descending by end without mutating input.",
                "code": (
                    "raw = [[2, 5], [1, 3], [1, 7], [2, 9]]\n"
                    "assert sort_intervals(raw) == [[1, 7], [1, 3], [2, 9], [2, 5]]\n"
                    "assert raw == [[2, 5], [1, 3], [1, 7], [2, 9]]\n"
                ),
            },
            {
                "name": "count_in_range uses bisect_left and bisect_right",
                "description": "Counts inclusive range elements with duplicates and boundary misses.",
                "code": (
                    "arr = [1, 2, 2, 2, 5, 8, 10]\n"
                    "assert count_in_range(arr, 2, 8) == 5\n"
                    "assert count_in_range(arr, 3, 4) == 0\n"
                    "assert count_in_range(arr, 10, 2) == 0\n"
                ),
            },
            {
                "name": "floor_value returns largest value <= target",
                "description": "Handles exact match, between values, and smaller-than-min.",
                "code": (
                    "arr = [10, 20, 30, 40]\n"
                    "assert floor_value(arr, 25) == 20\n"
                    "assert floor_value(arr, 30) == 30\n"
                    "assert floor_value(arr, 5) is None\n"
                    "assert floor_value([], 10) is None\n"
                ),
            },
            {
                "name": "lis_length computes strictly increasing LIS in O(n log n)",
                "description": "Uses bisect_left so duplicates replace instead of extending.",
                "code": (
                    "assert lis_length([10, 9, 2, 5, 3, 7, 101, 18]) == 4\n"
                    "assert lis_length([7, 7, 7, 7]) == 1\n"
                    "assert lis_length([]) == 0\n"
                ),
            },
        ],
    },
    {
        "order": 13,
        "slug": "classes-references-nodes",
        "title": "Classes, References & Nodes",
        "summary": "ListNode/TreeNode wiring, mutable default argument traps, object identity (is vs ==), and nonlocal.",
        "monograph": (
            "Every variable in Python is a reference to a heap object. Linked lists (`ListNode`) and trees "
            "(`TreeNode`) are just lightweight classes holding references. Always check `node is None` or "
            "`node is other` for identity (critical for Floyd's cycle detection and LCA), reserving `==` for "
            "value equality.\n\n"
            "Never write a mutable default parameter such as `def __init__(self, neighbors=[]):`. Default "
            "arguments are evaluated **once at function definition time**, so every instance would share the "
            "exact same list. Always write `neighbors=None` and assign `self.neighbors = [] if neighbors is None "
            "else neighbors`.\n\n"
            "Inside nested DFS helpers, rebinding an outer scalar (`best = max(best, cur)`) creates a new local "
            "variable and raises `UnboundLocalError` unless you declare `nonlocal best`. Mutating an outer list "
            "or dict (`res.append(...)`) works without `nonlocal` because it mutates the object rather than "
            "rebinding the name."
        ),
        "comparison_note": (
            "Coming from C++/Java/JS: Python has no `this->` pointer dereference or explicit `new`; calling "
            "`ListNode(val)` constructs and returns a reference directly. The mutable default argument trap has "
            "no analog in Java or JS (where default params evaluate per call), so guard every `= None` default."
        ),
        "syntax_reference": (
            "class Node:\n"
            "    def __init__(self, val: int = 0, neighbors: list['Node'] | None = None):\n"
            "        self.val = val\n"
            "        self.neighbors = [] if neighbors is None else neighbors\n"
            "\n"
            "def tree_max(root) -> int:\n"
            "    best = float('-inf')\n"
            "    def dfs(node) -> None:\n"
            "        nonlocal best\n"
            "        if node is None:\n"
            "            return\n"
            "        best = max(best, node.val)\n"
            "        dfs(node.left)\n"
            "        dfs(node.right)\n"
            "    dfs(root)\n"
            "    return int(best)\n"
        ),
        "xp": 40,
        "starter_code": (
            "class ListNode:\n"
            "    def __init__(self, val: int = 0, next: 'ListNode | None' = None):\n"
            "        self.val = val\n"
            "        self.next = next\n"
            "\n"
            "\n"
            "class GraphNode:\n"
            '    """Graph node with safe per-instance neighbors list (no shared mutable default)."""\n'
            "    def __init__(self, val: int = 0, neighbors: list['GraphNode'] | None = None):\n"
            "        pass\n"
            "\n"
            "\n"
            "def reverse_list(head: ListNode | None) -> ListNode | None:\n"
            '    """Reverse a singly linked list in place and return the new head."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def has_cycle(head: ListNode | None) -> bool:\n"
            '    """Detect a cycle in O(1) extra space using slow/fast pointers and `is` identity."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def max_path_depth(children: dict[int, list[int]], root: int) -> int:\n"
            '    """Return the maximum depth (root has depth 1) using a nested DFS closure with `nonlocal`."""\n'
            "    pass\n"
        ),
        "solution_code": (
            "class ListNode:\n"
            "    def __init__(self, val: int = 0, next: 'ListNode | None' = None):\n"
            "        self.val = val\n"
            "        self.next = next\n"
            "\n"
            "\n"
            "class GraphNode:\n"
            "    def __init__(self, val: int = 0, neighbors: list['GraphNode'] | None = None):\n"
            "        self.val = val\n"
            "        self.neighbors = [] if neighbors is None else list(neighbors)\n"
            "\n"
            "\n"
            "def reverse_list(head: ListNode | None) -> ListNode | None:\n"
            "    prev: ListNode | None = None\n"
            "    curr = head\n"
            "    while curr is not None:\n"
            "        nxt = curr.next\n"
            "        curr.next = prev\n"
            "        prev = curr\n"
            "        curr = nxt\n"
            "    return prev\n"
            "\n"
            "\n"
            "def has_cycle(head: ListNode | None) -> bool:\n"
            "    slow = fast = head\n"
            "    while fast is not None and fast.next is not None:\n"
            "        slow = slow.next\n"
            "        fast = fast.next.next\n"
            "        if slow is fast:\n"
            "            return True\n"
            "    return False\n"
            "\n"
            "\n"
            "def max_path_depth(children: dict[int, list[int]], root: int) -> int:\n"
            "    best = 0\n"
            "    def dfs(node: int, depth: int) -> None:\n"
            "        nonlocal best\n"
            "        if depth > best:\n"
            "            best = depth\n"
            "        for ch in children.get(node, []):\n"
            "            dfs(ch, depth + 1)\n"
            "    dfs(root, 1)\n"
            "    return best\n"
        ),
        "tests": [
            {
                "name": "GraphNode avoids shared mutable default list",
                "description": "Two default-constructed GraphNodes must have distinct neighbors lists.",
                "code": (
                    "a = GraphNode(1)\n"
                    "b = GraphNode(2)\n"
                    "a.neighbors.append(b)\n"
                    "assert len(a.neighbors) == 1 and a.neighbors[0] is b\n"
                    "assert b.neighbors == []\n"
                    "assert a.neighbors is not b.neighbors\n"
                ),
            },
            {
                "name": "reverse_list rewires next pointers in place",
                "description": "Reverses nodes preserving original node identities.",
                "code": (
                    "n3 = ListNode(3)\n"
                    "n2 = ListNode(2, n3)\n"
                    "n1 = ListNode(1, n2)\n"
                    "head = reverse_list(n1)\n"
                    "assert head is n3 and head.next is n2 and head.next.next is n1 and n1.next is None\n"
                    "assert reverse_list(None) is None\n"
                ),
            },
            {
                "name": "has_cycle detects pointer cycles with duplicate values",
                "description": "Distinguishes true reference cycles from repeated node values.",
                "code": (
                    "a = ListNode(5, ListNode(5, ListNode(5)))\n"
                    "assert has_cycle(a) is False\n"
                    "c1 = ListNode(1)\n"
                    "c2 = ListNode(2)\n"
                    "c3 = ListNode(3)\n"
                    "c1.next = c2\n"
                    "c2.next = c3\n"
                    "c3.next = c2\n"
                    "assert has_cycle(c1) is True\n"
                ),
            },
            {
                "name": "max_path_depth updates outer state via nonlocal",
                "description": "Computes maximum tree depth without UnboundLocalError.",
                "code": (
                    "tree = {1: [2, 3], 2: [4], 4: [5], 3: []}\n"
                    "assert max_path_depth(tree, 1) == 4\n"
                    "assert max_path_depth({}, 9) == 1\n"
                ),
            },
        ],
    },
    {
        "order": 14,
        "slug": "recursion-memoization",
        "title": "Recursion, Memoization & Limits",
        "summary": "sys.setrecursionlimit, @lru_cache/@cache memoization, hashable DP keys, and backtracking push/pop.",
        "monograph": (
            "CPython caps call-stack depth at **1000 frames** by default. On skewed trees or deep grid DFS with "
            "n > 1000, recursive solutions raise `RecursionError` unless you raise the cap with "
            "`sys.setrecursionlimit(20_000)` or convert to an explicit iterative stack.\n\n"
            "Top-down DP is effortless with `@functools.lru_cache(maxsize=None)` (or `@functools.cache` in "
            "Python 3.9+). Every argument to a cached function must be hashable (ints, tuples, strings—never "
            "`list` or `set`). If a recursive helper captures a mutable array from the enclosing function, pass "
            "only indices `(i, j)` to the cached `dfs(i, j)`.\n\n"
            "In backtracking (subsets, permutations, combinations), mutate a single `path` list with `path.append(x)`, "
            "recurse, and restore with `path.pop()`. When recording a valid result, **always copy** the path "
            "(`res.append(path.copy())` or `path[:]`); appending `path` directly stores a reference that will "
            "become `[]` by the time recursion unwinds."
        ),
        "comparison_note": (
            "Coming from C++/Java/JS: C++ and Java let you recurse tens of thousands of frames before stack "
            "overflow; Python hits `RecursionError` at 1000. Also, `@lru_cache(None)` replaces manual 2-D memo "
            "tables (`memo[i][j] = -1`) with one decorator, provided you keep parameters hashable."
        ),
        "syntax_reference": (
            "import sys\n"
            "from functools import lru_cache\n"
            "\n"
            "sys.setrecursionlimit(20000)\n"
            "\n"
            "def climb_stairs(n: int) -> int:\n"
            "    @lru_cache(maxsize=None)\n"
            "    def dp(i: int) -> int:\n"
            "        if i <= 1:\n"
            "            return 1\n"
            "        return dp(i - 1) + dp(i - 2)\n"
            "    return dp(n)\n"
            "\n"
            "# Backtracking: always copy path when saving!\n"
            "res, path = [], []\n"
            "res.append(path.copy())\n"
        ),
        "xp": 40,
        "starter_code": (
            "import sys\n"
            "from functools import lru_cache\n"
            "\n"
            "\n"
            "def grid_paths(m: int, n: int) -> int:\n"
            '    """Count unique right/down paths in an m x n grid using @lru_cache(maxsize=None)."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def all_subsets(nums: list[int]) -> list[list[int]]:\n"
            '    """Return all subsets of nums via backtracking push/pop (remember to copy path!)."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def deep_chain_sum(n: int) -> int:\n"
            '    """Recursively compute 1 + 2 + ... + n for n up to 2500 by raising recursion limit safely."""\n'
            "    pass\n"
        ),
        "solution_code": (
            "import sys\n"
            "from functools import lru_cache\n"
            "\n"
            "\n"
            "def grid_paths(m: int, n: int) -> int:\n"
            "    @lru_cache(maxsize=None)\n"
            "    def dfs(r: int, c: int) -> int:\n"
            "        if r == 0 or c == 0:\n"
            "            return 1\n"
            "        return dfs(r - 1, c) + dfs(r, c - 1)\n"
            "    return dfs(m - 1, n - 1)\n"
            "\n"
            "\n"
            "def all_subsets(nums: list[int]) -> list[list[int]]:\n"
            "    res: list[list[int]] = []\n"
            "    path: list[int] = []\n"
            "    def dfs(i: int) -> None:\n"
            "        if i == len(nums):\n"
            "            res.append(path.copy())\n"
            "            return\n"
            "        path.append(nums[i])\n"
            "        dfs(i + 1)\n"
            "        path.pop()\n"
            "        dfs(i + 1)\n"
            "    dfs(0)\n"
            "    return res\n"
            "\n"
            "\n"
            "def deep_chain_sum(n: int) -> int:\n"
            "    if sys.getrecursionlimit() < n + 200:\n"
            "        sys.setrecursionlimit(n + 200)\n"
            "    def rec(k: int) -> int:\n"
            "        if k <= 0:\n"
            "            return 0\n"
            "        return k + rec(k - 1)\n"
            "    return rec(n)\n"
        ),
        "tests": [
            {
                "name": "grid_paths memoizes large grids without exponential blowup",
                "description": "Verifies 20x20 grid finishes instantly via memoization.",
                "code": (
                    "assert grid_paths(3, 7) == 28\n"
                    "assert grid_paths(1, 5) == 1\n"
                    "assert grid_paths(20, 20) == 35345263800\n"
                ),
            },
            {
                "name": "all_subsets copies path snapshots cleanly",
                "description": "Ensures saved subsets are not aliased to the mutated path list.",
                "code": (
                    "subs = all_subsets([1, 2, 3])\n"
                    "assert len(subs) == 8\n"
                    "assert sorted(subs) == sorted([[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]])\n"
                ),
            },
            {
                "name": "deep_chain_sum handles recursion deeper than 1000",
                "description": "Raises recursion limit so n=2000 succeeds without RecursionError.",
                "code": (
                    "assert deep_chain_sum(0) == 0\n"
                    "assert deep_chain_sum(10) == 55\n"
                    "assert deep_chain_sum(2000) == 2001000\n"
                ),
            },
        ],
    },
    {
        "order": 15,
        "slug": "big-o-python-costs",
        "title": "Big-O & Python Stdlib Costs",
        "summary": "Hidden O(n) operations in Python containers and how to refactor them into O(1) / O(n) solutions.",
        "monograph": (
            "Knowing the algorithm is half the battle; hidden O(n) operations inside a loop silently turn an "
            "intended O(n) solution into O(n^2) TLE. Memorize four primary Python cost traps:\n\n"
            "1. `x in list` is **O(n)** linear scan; `x in set` / `x in dict` is **O(1)** average.\n"
            "2. `list.pop(0)` and `list.insert(0, x)` are **O(n)** array shifts; `deque.popleft()` and "
            "`deque.appendleft(x)` are **O(1)**.\n"
            "3. `s += chunk` inside a loop can be **O(n^2)**; accumulate in a list and `\"\".join(parts)` in O(n).\n"
            "4. `arr[i:]` copies the tail in **O(n)**; pass integer indices `(l, r)` instead of slicing in "
            "recursion or loops. Similarly, `len(x)` is always **O(1)** across `list`, `str`, `dict`, `set`, "
            "and `deque`, while `list.copy()` and `dict.copy()` are **O(n)**.\n\n"
            "On 50,000 items, the difference between O(n) and O(n^2) is ~10 milliseconds versus multiple seconds."
        ),
        "comparison_note": (
            "Coming from C++/Java/JS: Python hides allocations behind clean syntax (`x in arr`, `arr[1:]`, "
            "`a + b`). Before clicking Submit, scan every loop body for `in <list>`, `.pop(0)`, slicing `[:]`, "
            "and string `+`."
        ),
        "syntax_reference": (
            "from collections import deque\n"
            "\n"
            "# O(1) membership instead of O(n) list scan\n"
            "seen = set(range(10000))\n"
            "found = 9999 in seen           # O(1)\n"
            "\n"
            "# O(1) queue pop instead of list.pop(0)\n"
            "q = deque([1, 2, 3])\n"
            "first = q.popleft()            # O(1)\n"
            "\n"
            "# Index pointers instead of O(n) slice copies\n"
            "def sum_range(arr: list[int], l: int, r: int) -> int:\n"
            "    total = 0\n"
            "    for i in range(l, r):\n"
            "        total += arr[i]\n"
            "    return total\n"
        ),
        "xp": 40,
        "starter_code": (
            "from collections import deque\n"
            "\n"
            "\n"
            "def count_present(queries: list[int], universe: list[int]) -> int:\n"
            '    """Return how many elements of queries appear in universe in O(len(queries) + len(universe))."""\n'
            "    pass\n"
            "\n"
            "\n"
            "def simulate_fifo_sum(n: int) -> int:\n"
            '    """Enqueue 0..n-1 into a deque, then popleft until empty, returning the weighted sum\n'
            '    sum(step_index * value) in O(n) time.\n'
            '    """\n'
            "    pass\n"
            "\n"
            "\n"
            "def longest_consecutive_run(nums: list[int]) -> int:\n"
            '    """Return length of the longest consecutive integer sequence in O(n) using a set\n'
            '    (only start counting when x - 1 is not in the set).\n'
            '    """\n'
            "    pass\n"
        ),
        "solution_code": (
            "from collections import deque\n"
            "\n"
            "\n"
            "def count_present(queries: list[int], universe: list[int]) -> int:\n"
            "    lookup = set(universe)\n"
            "    return sum(1 for q in queries if q in lookup)\n"
            "\n"
            "\n"
            "def simulate_fifo_sum(n: int) -> int:\n"
            "    q = deque(range(n))\n"
            "    total = 0\n"
            "    step = 0\n"
            "    while q:\n"
            "        total += step * q.popleft()\n"
            "        step += 1\n"
            "    return total\n"
            "\n"
            "\n"
            "def longest_consecutive_run(nums: list[int]) -> int:\n"
            "    num_set = set(nums)\n"
            "    best = 0\n"
            "    for x in num_set:\n"
            "        if x - 1 not in num_set:\n"
            "            cur = x\n"
            "            while cur in num_set:\n"
            "                cur += 1\n"
            "            best = max(best, cur - x)\n"
            "    return best\n"
        ),
        "tests": [
            {
                "name": "count_present runs in linear time on 50k elements",
                "description": "Uses set lookup so 50,000 queries finish in milliseconds.",
                "code": (
                    "import time\n"
                    "u = list(range(0, 50000, 2))\n"
                    "q = list(range(50000))\n"
                    "t0 = time.perf_counter()\n"
                    "assert count_present(q, u) == 25000\n"
                    "assert time.perf_counter() - t0 < 1.0\n"
                ),
            },
            {
                "name": "simulate_fifo_sum drains 60k items in O(n)",
                "description": "Verifies O(1) popleft instead of O(n) list.pop(0).",
                "code": (
                    "import time\n"
                    "assert simulate_fifo_sum(4) == 0*0 + 1*1 + 2*2 + 3*3\n"
                    "t0 = time.perf_counter()\n"
                    "n = 60000\n"
                    "expected = (n - 1) * n * (2 * n - 1) // 6\n"
                    "assert simulate_fifo_sum(n) == expected\n"
                    "assert time.perf_counter() - t0 < 1.0\n"
                ),
            },
            {
                "name": "longest_consecutive_run finds runs in O(n)",
                "description": "Verifies set-start trick on unordered and large inputs.",
                "code": (
                    "assert longest_consecutive_run([100, 4, 200, 1, 3, 2]) == 4\n"
                    "assert longest_consecutive_run([]) == 0\n"
                    "assert longest_consecutive_run(list(range(30000, 0, -1))) == 30000\n"
                ),
            },
        ],
    },
]
