from __future__ import annotations

from typing import Any

PROBLEMS: list[dict[str, Any]] = [
    # ------------------------------------------------------------------
    # #15 Valid Parentheses
    # ------------------------------------------------------------------
    {
        "id": 15,
        "slug": "valid-parentheses",
        "title": "Valid Parentheses",
        "act_slug": "stack",
        "order": 1,
        "difficulty": "Easy",
        "pattern_tags": ["Stack", "Hash Map", "String"],
        "statement": (
            "Given a string `s` containing just the characters `'('`, `')'`, `'{'`, `'}'`, `'['`, and `']'`, "
            "determine if the input string is valid.\n\n"
            "An input string is valid if:\n"
            "1. Open brackets must be closed by the same type of brackets.\n"
            "2. Open brackets must be closed in the correct nesting order.\n"
            "3. Every close bracket has a corresponding open bracket of the same type."
        ),
        "examples": [
            {
                "input": 's = "()"',
                "output": "True",
                "explanation": "Single matched pair of parentheses.",
            },
            {
                "input": 's = "()[]{}"',
                "output": "True",
                "explanation": "Each bracket type opens and closes cleanly in sequence.",
            },
            {
                "input": 's = "(]"',
                "output": "False",
                "explanation": "Opening '(' is closed by mismatched ']'.",
            },
        ],
        "constraints": [
            "1 <= len(s) <= 10^4",
            "`s` consists only of `'()[]{}'`.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def isValid(self, s: str) -> bool:\n"
            "        pass\n"
        ),
        "method_name": "isValid",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Single pair", "input": ["()"], "expected": True},
            {"name": "Multiple sequential pairs", "input": ["()[]{}"], "expected": True},
            {"name": "Mismatched closing bracket", "input": ["(]"], "expected": False},
        ],
        "hidden_tests": [
            {"name": "Deeply nested valid", "input": ["({[()]})"], "expected": True},
            {"name": "Crossed nesting invalid", "input": ["([)]"], "expected": False},
            {"name": "Unclosed opening bracket", "input": ["((("], "expected": False},
            {"name": "Leading closing bracket", "input": ["]"], "expected": False},
            {"name": "Odd length string", "input": ["(()"], "expected": False},
            {"name": "Empty string", "input": [""], "expected": True},
            {"name": "Extra closing at end", "input": ["()[]{}}"], "expected": False},
        ],
        "hints": [
            "The most recently opened bracket must be the very first one closed (LIFO ordering).",
            "Use a list as a stack and a dictionary mapping each closing bracket to its matching opening bracket: `{')': '(', ']': '[', '}': '{'}`.",
            "Push opening brackets onto the stack. On a closing bracket, fail immediately if the stack is empty or `stack.pop() != pairs[ch]`. Return `not stack` at the end.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def isValid(self, s: str) -> bool:\n"
                "        pairs = {')': '(', ']': '[', '}': '{'}\n"
                "        stack: list[str] = []\n"
                "        for ch in s:\n"
                "            if ch in pairs:\n"
                "                if not stack or stack[-1] != pairs[ch]:\n"
                "                    return False\n"
                "                stack.pop()\n"
                "            else:\n"
                "                stack.append(ch)\n"
                "        return not stack\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(n)",
            "explanation": (
                "Push opening brackets onto a stack and match each closing bracket against the stack top. "
                "The string is valid if every close matches cleanly and no unclosed brackets remain."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #16 Min Stack
    # ------------------------------------------------------------------
    {
        "id": 16,
        "slug": "min-stack",
        "title": "Min Stack",
        "act_slug": "stack",
        "order": 2,
        "difficulty": "Medium",
        "pattern_tags": ["Stack", "Design"],
        "statement": (
            "Design a stack that supports `push`, `pop`, `top`, and retrieving the minimum element "
            "in **O(1)** constant time.\n\n"
            "Implement the `MinStack` class:\n"
            "- `MinStack()` initializes the stack object.\n"
            "- `push(val: int) -> None` pushes the element `val` onto the stack.\n"
            "- `pop() -> None` removes the element on the top of the stack.\n"
            "- `top() -> int` gets the top element of the stack.\n"
            "- `getMin() -> int` retrieves the minimum element in the stack.\n\n"
            "You must implement each operation in **O(1)** time complexity."
        ),
        "examples": [
            {
                "input": '["MinStack","push","push","push","getMin","pop","top","getMin"], [[],[-2],[0],[-3],[],[],[],[]]',
                "output": "[None, None, None, None, -3, None, 0, -2]",
                "explanation": "After pushing -2, 0, -3, getMin returns -3; after popping -3, top is 0 and getMin reverts to -2.",
            },
            {
                "input": '["MinStack","push","push","getMin","pop","getMin"], [[],[5],[5],[],[],[]]',
                "output": "[None, None, None, 5, None, 5]",
                "explanation": "Duplicate minimums remain tracked cleanly after popping one copy.",
            },
        ],
        "constraints": [
            "-2^31 <= val <= 2^31 - 1",
            "Methods `pop`, `top`, and `getMin` will always be called on non-empty stacks.",
            "At most 3 * 10^4 calls will be made to `push`, `pop`, `top`, and `getMin`.",
        ],
        "starter_code": (
            "class MinStack:\n"
            "    def __init__(self) -> None:\n"
            "        pass\n"
            "\n"
            "    def push(self, val: int) -> None:\n"
            "        pass\n"
            "\n"
            "    def pop(self) -> None:\n"
            "        pass\n"
            "\n"
            "    def top(self) -> int:\n"
            "        pass\n"
            "\n"
            "    def getMin(self) -> int:\n"
            "        pass\n"
        ),
        "method_name": None,
        "runner_type": "design_class",
        "comparison_mode": "exact",
        "visible_tests": [
            {
                "name": "Standard push/pop/min sequence",
                "input": [
                    ["MinStack", "push", "push", "push", "getMin", "pop", "top", "getMin"],
                    [[], [-2], [0], [-3], [], [], [], []],
                ],
                "expected": [None, None, None, None, -3, None, 0, -2],
            },
            {
                "name": "Duplicate minimums",
                "input": [
                    ["MinStack", "push", "push", "getMin", "pop", "getMin"],
                    [[], [5], [5], [], [], []],
                ],
                "expected": [None, None, None, 5, None, 5],
            },
        ],
        "hidden_tests": [
            {
                "name": "Single element push and query",
                "input": [["MinStack", "push", "top", "getMin"], [[], [42], [], []]],
                "expected": [None, None, 42, 42],
            },
            {
                "name": "Strictly decreasing then unwinding",
                "input": [
                    ["MinStack", "push", "push", "push", "getMin", "pop", "getMin", "pop", "getMin"],
                    [[], [10], [5], [1], [], [], [], [], []],
                ],
                "expected": [None, None, None, None, 1, None, 5, None, 10],
            },
            {
                "name": "Empty then refill with new min",
                "input": [
                    ["MinStack", "push", "pop", "push", "push", "getMin", "top"],
                    [[], [-100], [], [10], [20], [], []],
                ],
                "expected": [None, None, None, None, None, 10, 20],
            },
            {
                "name": "32-bit signed integer boundaries",
                "input": [
                    ["MinStack", "push", "push", "getMin", "pop", "getMin"],
                    [[], [2147483647], [-2147483648], [], [], []],
                ],
                "expected": [None, None, None, -2147483648, None, 2147483647],
            },
            {
                "name": "Multiple equal mins interleaved",
                "input": [
                    ["MinStack", "push", "push", "push", "push", "pop", "getMin", "pop", "getMin", "pop", "getMin"],
                    [[], [2], [0], [3], [0], [], [], [], [], [], []],
                ],
                "expected": [None, None, None, None, None, None, 0, None, 0, None, 2],
            },
        ],
        "hints": [
            "The minimum value of a stack only changes when elements are pushed or popped—it is a pure prefix property of the current stack.",
            "Maintain a synchronized auxiliary stack `mins` (or store `(val, current_min)` tuples) recording the minimum at every stack depth.",
            "On `push(val)`, compute `new_min = val if not mins else min(val, mins[-1])` and push to both stacks; on `pop()`, pop from both stacks; `getMin()` simply returns `mins[-1]`.",
        ],
        "solution": {
            "code": (
                "class MinStack:\n"
                "    def __init__(self) -> None:\n"
                "        self._stack: list[int] = []\n"
                "        self._mins: list[int] = []\n"
                "\n"
                "    def push(self, val: int) -> None:\n"
                "        self._stack.append(val)\n"
                "        if not self._mins or val < self._mins[-1]:\n"
                "            self._mins.append(val)\n"
                "        else:\n"
                "            self._mins.append(self._mins[-1])\n"
                "\n"
                "    def pop(self) -> None:\n"
                "        self._stack.pop()\n"
                "        self._mins.pop()\n"
                "\n"
                "    def top(self) -> int:\n"
                "        return self._stack[-1]\n"
                "\n"
                "    def getMin(self) -> int:\n"
                "        return self._mins[-1]\n"
            ),
            "time_complexity": "O(1) per operation",
            "space_complexity": "O(n)",
            "explanation": (
                "A parallel `_mins` stack mirrors `_stack` by storing the prefix minimum at each height. "
                "Every push, pop, top, and getMin executes in O(1) time with zero edge-case bugs on duplicate minimums."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #17 Evaluate Reverse Polish Notation
    # ------------------------------------------------------------------
    {
        "id": 17,
        "slug": "evaluate-reverse-polish-notation",
        "title": "Evaluate Reverse Polish Notation",
        "act_slug": "stack",
        "order": 3,
        "difficulty": "Medium",
        "pattern_tags": ["Stack", "Math", "Expression Evaluation"],
        "statement": (
            "You are given an array of strings `tokens` that represents an arithmetic expression in "
            "**Reverse Polish Notation** (postfix notation).\n\n"
            "Evaluate the expression and return an integer representing its value.\n\n"
            "- Valid operators are `'+'`, `'-'`, `'*'`, and `'/'`.\n"
            "- Each operand is an integer or another sub-expression.\n"
            "- Division between two integers always **truncates toward zero** (e.g., `6 / -132 == 0`, `-7 / 2 == -3`).\n"
            "- There will not be any division by zero, and the input is always a valid RPN expression."
        ),
        "examples": [
            {
                "input": 'tokens = ["2", "1", "+", "3", "*"]',
                "output": "9",
                "explanation": "((2 + 1) * 3) = 9.",
            },
            {
                "input": 'tokens = ["4", "13", "5", "/", "+"]',
                "output": "6",
                "explanation": "(4 + (13 / 5)) = 4 + 2 = 6.",
            },
            {
                "input": 'tokens = ["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]',
                "output": "22",
                "explanation": "Evaluates ((10 * (6 / ((9 + 3) * -11))) + 17) + 5 = 22.",
            },
        ],
        "constraints": [
            "1 <= len(tokens) <= 10^4",
            "`tokens[i]` is `'+'`, `'-'`, `'*'`, `'/'`, or an integer string in `[-200, 200]`.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def evalRPN(self, tokens: list[str]) -> int:\n"
            "        pass\n"
        ),
        "method_name": "evalRPN",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Add then multiply", "input": [["2", "1", "+", "3", "*"]], "expected": 9},
            {"name": "Divide then add", "input": [["4", "13", "5", "/", "+"]], "expected": 6},
            {
                "name": "Complex nested expression",
                "input": [["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]],
                "expected": 22,
            },
        ],
        "hidden_tests": [
            {"name": "Single number token", "input": [["42"]], "expected": 42},
            {"name": "Single negative number", "input": [["-17"]], "expected": -17},
            {"name": "Negative division truncates toward zero (-7 / 2 == -3)", "input": [["-7", "2", "/"]], "expected": -3},
            {"name": "Positive divided by negative truncates toward zero", "input": [["7", "-2", "/"]], "expected": -3},
            {"name": "Subtraction operand ordering", "input": [["5", "3", "-"]], "expected": 2},
            {"name": "Negative result subtraction", "input": [["3", "5", "-"]], "expected": -2},
            {"name": "Negative divided by negative", "input": [["-7", "-2", "/"]], "expected": 3},
        ],
        "hints": [
            "In postfix notation, each operator consumes the two most recently computed values.",
            "Push integer operands onto a stack; when an operator appears, pop `b` first (right operand) then `a` (left operand).",
            "Watch Python's `//` floor division on negatives: `-7 // 2 == -4`, whereas truncation toward zero requires `int(a / b)` which yields `-3`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def evalRPN(self, tokens: list[str]) -> int:\n"
                "        stack: list[int] = []\n"
                "        for tok in tokens:\n"
                "            if tok == '+':\n"
                "                b, a = stack.pop(), stack.pop()\n"
                "                stack.append(a + b)\n"
                "            elif tok == '-':\n"
                "                b, a = stack.pop(), stack.pop()\n"
                "                stack.append(a - b)\n"
                "            elif tok == '*':\n"
                "                b, a = stack.pop(), stack.pop()\n"
                "                stack.append(a * b)\n"
                "            elif tok == '/':\n"
                "                b, a = stack.pop(), stack.pop()\n"
                "                stack.append(int(a / b))\n"
                "            else:\n"
                "                stack.append(int(tok))\n"
                "        return stack[0]\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(n)",
            "explanation": (
                "Process tokens left to right on an operand stack. Popping `b` then `a` preserves "
                "non-commutative operand order for `-` and `/`, and `int(a / b)` truncates toward zero."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #18 Generate Parentheses
    # ------------------------------------------------------------------
    {
        "id": 18,
        "slug": "generate-parentheses",
        "title": "Generate Parentheses",
        "act_slug": "stack",
        "order": 4,
        "difficulty": "Medium",
        "pattern_tags": ["Stack", "Backtracking"],
        "statement": (
            "Given `n` pairs of parentheses, write a function to generate all combinations of "
            "well-formed parentheses. You may return the combinations in any order."
        ),
        "examples": [
            {
                "input": "n = 3",
                "output": '["((()))", "(()())", "(())()", "()(())", "()()()"]',
                "explanation": "There are 5 (the 3rd Catalan number) valid 3-pair strings.",
            },
            {
                "input": "n = 1",
                "output": '["()"]',
                "explanation": "Only one valid arrangement exists for a single pair.",
            },
        ],
        "constraints": [
            "1 <= n <= 8",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def generateParenthesis(self, n: int) -> list[str]:\n"
            "        pass\n"
        ),
        "method_name": "generateParenthesis",
        "runner_type": "function",
        "comparison_mode": "unordered_list",
        "visible_tests": [
            {
                "name": "n = 3",
                "input": [3],
                "expected": ["((()))", "(()())", "(())()", "()(())", "()()()"],
            },
            {"name": "n = 1", "input": [1], "expected": ["()"]},
        ],
        "hidden_tests": [
            {"name": "n = 2", "input": [2], "expected": ["(())", "()()"]},
            {
                "name": "n = 4 (14 Catalan combinations)",
                "input": [4],
                "expected": [
                    "(((())))", "((()()))", "((())())", "((()))()", "(()(()))",
                    "(()()())", "(()())()", "(())(())", "(())()()", "()((()))",
                    "()(()())", "()(())()", "()()(())", "()()()()",
                ],
            },
            {"name": "n = 0 empty pair", "input": [0], "expected": [""]},
            {
                "name": "n = 5 (42 Catalan combinations)",
                "input": [5],
                "expected": [
                    "((((()))))", "(((()())))", "(((())()))", "(((()))())", "(((())))()",
                    "((()(())))", "((()()()))", "((()())())", "((()()))()", "((())(()))",
                    "((())()())", "((())())()", "((()))(())", "((()))()()", "(()((())))",
                    "(()(()()))", "(()(())())", "(()(()))()", "(()()(()))", "(()()()())",
                    "(()()())()", "(()())(())", "(()())()()", "(())((()))", "(())(()())",
                    "(())(())()", "(())()(())", "(())()()()", "()(((())))", "()((()()))",
                    "()((())())", "()((()))()", "()(()(()))", "()(()()())", "()(()())()",
                    "()(())(())", "()(())()()", "()()((()))", "()()(()())", "()()(())()",
                    "()()()(())", "()()()()()",
                ],
            },
            {
                "name": "n = 1 verify exact singleton",
                "input": [1],
                "expected": ["()"],
            },
        ],
        "hints": [
            "Only build valid prefixes so you never waste time generating and filtering invalid strings.",
            "Track two counts alongside a character stack `path`: `opened` (number of `'('` placed) and `closed` (number of `')'` placed).",
            "You can append `'('` whenever `opened < n`, and append `')'` whenever `closed < opened`. When `len(path) == 2 * n`, emit `''.join(path)`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def generateParenthesis(self, n: int) -> list[str]:\n"
                "        res: list[str] = []\n"
                "        path: list[str] = []\n"
                "\n"
                "        def backtrack(opened: int, closed: int) -> None:\n"
                "            if opened == n and closed == n:\n"
                "                res.append(''.join(path))\n"
                "                return\n"
                "            if opened < n:\n"
                "                path.append('(')\n"
                "                backtrack(opened + 1, closed)\n"
                "                path.pop()\n"
                "            if closed < opened:\n"
                "                path.append(')')\n"
                "                backtrack(opened, closed + 1)\n"
                "                path.pop()\n"
                "\n"
                "        backtrack(0, 0)\n"
                "        return res\n"
            ),
            "time_complexity": "O(4^n / sqrt(n)) (n-th Catalan number)",
            "space_complexity": "O(n) recursion depth",
            "explanation": (
                "Enforcing `opened < n` and `closed < opened` at every recursive branch guarantees "
                "every generated string is well-formed without exploring invalid prefixes."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #19 Daily Temperatures
    # ------------------------------------------------------------------
    {
        "id": 19,
        "slug": "daily-temperatures",
        "title": "Daily Temperatures",
        "act_slug": "stack",
        "order": 5,
        "difficulty": "Medium",
        "pattern_tags": ["Monotonic Stack", "Array"],
        "statement": (
            "Given an array of integers `temperatures` representing the daily temperatures, return "
            "an array `answer` such that `answer[i]` is the number of days you have to wait after "
            "the `i`-th day to get a **strictly warmer** temperature.\n\n"
            "If there is no future day for which this is possible, set `answer[i] = 0`."
        ),
        "examples": [
            {
                "input": "temperatures = [73, 74, 75, 71, 69, 72, 76, 73]",
                "output": "[1, 1, 4, 2, 1, 1, 0, 0]",
                "explanation": "Day 0 (73) waits 1 day for 74; day 2 (75) waits 4 days for 76; days 6 and 7 have no warmer future day.",
            },
            {
                "input": "temperatures = [30, 40, 50, 60]",
                "output": "[1, 1, 1, 0]",
                "explanation": "Each day except the last is immediately followed by a warmer day.",
            },
            {
                "input": "temperatures = [30, 60, 90]",
                "output": "[1, 1, 0]",
                "explanation": "Strictly increasing temperatures yield wait times of 1 until the final day.",
            },
        ],
        "constraints": [
            "1 <= len(temperatures) <= 10^5",
            "30 <= temperatures[i] <= 100",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:\n"
            "        pass\n"
        ),
        "method_name": "dailyTemperatures",
        "runner_type": "function",
        "comparison_mode": "exact",
        "stress_test_code": (
            "def generate_stress_tests():\n"
            "    n = 18000\n"
            "    # Flat plateau followed by a warmer spike at the final index:\n"
            "    # worst case for naive O(n^2) forward scan, O(n) for monotonic stack.\n"
            "    temps = [50] * (n - 1) + [100]\n"
            "    expected = [n - 1 - i for i in range(n - 1)] + [0]\n"
            "    return [\n"
            "        {\n"
            "            'name': 'Stress O(n) flat plateau + final spike (n=18000)',\n"
            "            'input': [temps],\n"
            "            'expected': expected,\n"
            "        }\n"
            "    ]\n"
        ),
        "visible_tests": [
            {
                "name": "Standard mixed temperatures",
                "input": [[73, 74, 75, 71, 69, 72, 76, 73]],
                "expected": [1, 1, 4, 2, 1, 1, 0, 0],
            },
            {"name": "Strictly increasing", "input": [[30, 40, 50, 60]], "expected": [1, 1, 1, 0]},
            {"name": "Three increasing days", "input": [[30, 60, 90]], "expected": [1, 1, 0]},
        ],
        "hidden_tests": [
            {"name": "Single day", "input": [[70]], "expected": [0]},
            {"name": "Strictly decreasing", "input": [[90, 80, 70, 60, 50]], "expected": [0, 0, 0, 0, 0]},
            {"name": "All equal temperatures", "input": [[75, 75, 75, 75]], "expected": [0, 0, 0, 0]},
            {"name": "Equal then warmer at end", "input": [[70, 70, 70, 71]], "expected": [3, 2, 1, 0]},
            {"name": "V-shaped valley", "input": [[80, 70, 60, 70, 85]], "expected": [4, 3, 1, 1, 0]},
            {"name": "Alternating high low", "input": [[50, 60, 50, 60, 50]], "expected": [1, 0, 1, 0, 0]},
        ],
        "hints": [
            "Days waiting for a warmer day remain unresolved until a higher temperature arrives.",
            "Maintain a monotonic decreasing stack of day indices whose temperatures have not yet found a warmer future day.",
            "For each `(i, temp)`, while `stack` is non-empty and `temp > temperatures[stack[-1]]`, pop `prev = stack.pop()` and set `ans[prev] = i - prev`, then push `i`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:\n"
                "        ans = [0] * len(temperatures)\n"
                "        stack: list[int] = []\n"
                "        for i, temp in enumerate(temperatures):\n"
                "            while stack and temp > temperatures[stack[-1]]:\n"
                "                prev = stack.pop()\n"
                "                ans[prev] = i - prev\n"
                "            stack.append(i)\n"
                "        return ans\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(n)",
            "explanation": (
                "Each day index is pushed onto the monotonic decreasing stack once and popped at most "
                "once when its first strictly warmer future day is encountered, yielding O(n) total time."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #20 Car Fleet
    # ------------------------------------------------------------------
    {
        "id": 20,
        "slug": "car-fleet",
        "title": "Car Fleet",
        "act_slug": "stack",
        "order": 6,
        "difficulty": "Medium",
        "pattern_tags": ["Stack", "Sorting", "Monotonic"],
        "statement": (
            "There are `n` cars at given miles away from the starting mile `0`, traveling to reach "
            "the mile `target`.\n\n"
            "You are given two integer arrays `position` and `speed`, both of length `n`, where "
            "`position[i]` is the starting mile of the `i`-th car and `speed[i]` is its speed in miles per hour.\n\n"
            "A car cannot pass another car ahead of it, but it can catch up and then travel next to it "
            "at the speed of the slower car. A **car fleet** is a single car or a non-empty group of cars "
            "driving together at the same position and speed. Note that if a car catches up to a fleet "
            "at the exact `target` mile, it still becomes part of that fleet.\n\n"
            "Return the total number of car fleets that will arrive at `target`."
        ),
        "examples": [
            {
                "input": "target = 12, position = [10, 8, 0, 5, 3], speed = [2, 4, 1, 1, 3]",
                "output": "3",
                "explanation": "Cars at 10 & 8 merge (time 1.0); car at 0 arrives alone (time 12.0); cars at 5 & 3 merge (time 7.0).",
            },
            {
                "input": "target = 10, position = [3], speed = [3]",
                "output": "1",
                "explanation": "A single car forms one fleet.",
            },
            {
                "input": "target = 100, position = [0, 2, 4], speed = [4, 2, 1]",
                "output": "1",
                "explanation": "The fastest car at 0 catches car at 2, and together they catch the slowest car at 4 before mile 100.",
            },
        ],
        "constraints": [
            "1 <= len(position) == len(speed) <= 10^5",
            "0 < target <= 10^6",
            "0 <= position[i] < target",
            "All values of `position` are unique.",
            "1 <= speed[i] <= 10^6",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:\n"
            "        pass\n"
        ),
        "method_name": "carFleet",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Five cars three fleets", "input": [12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3]], "expected": 3},
            {"name": "Single car", "input": [10, [3], [3]], "expected": 1},
            {"name": "All merge into one fleet", "input": [100, [0, 2, 4], [4, 2, 1]], "expected": 1},
        ],
        "hidden_tests": [
            {"name": "Catch up at exact target", "input": [10, [6, 8], [3, 2]], "expected": 2},
            {"name": "Exact tie at target merges", "input": [10, [0, 5], [2, 1]], "expected": 1},
            {"name": "No cars ever catch up", "input": [20, [15, 10, 5, 0], [5, 4, 3, 2]], "expected": 4},
            {"name": "Same speed different starts", "input": [50, [10, 20, 30], [5, 5, 5]], "expected": 3},
            {"name": "Fast car blocked by slow car ahead", "input": [10, [0, 4, 2], [2, 1, 3]], "expected": 1},
            {"name": "Precision float check", "input": [10, [8, 3, 7, 4, 6, 5], [4, 4, 4, 4, 4, 4]], "expected": 6},
        ],
        "hints": [
            "A car's behavior is only constrained by cars starting ahead of it (closer to `target`).",
            "Sort cars by starting `position` descending and compute each car's unimpeded arrival time `(target - pos) / spd`.",
            "Sweep from closest to farthest: if a trailing car's arrival time is `<=` the fleet arrival time ahead of it (top of stack), it catches up and merges; otherwise it forms a new fleet pushed onto the stack.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:\n"
                "        cars = sorted(zip(position, speed), reverse=True)\n"
                "        fleets = 0\n"
                "        slowest_time = 0.0\n"
                "        for pos, spd in cars:\n"
                "            arrival = (target - pos) / spd\n"
                "            if arrival > slowest_time:\n"
                "                fleets += 1\n"
                "                slowest_time = arrival\n"
                "        return fleets\n"
            ),
            "time_complexity": "O(n log n)",
            "space_complexity": "O(n)",
            "explanation": (
                "Ordering cars from closest to `target` backward means a trailing car merges into "
                "the fleet ahead whenever its arrival time is `<= slowest_time`. Strictly larger "
                "arrival times start a new independent fleet."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #21 Largest Rectangle in Histogram
    # ------------------------------------------------------------------
    {
        "id": 21,
        "slug": "largest-rectangle-in-histogram",
        "title": "Largest Rectangle in Histogram",
        "act_slug": "stack",
        "order": 7,
        "difficulty": "Hard",
        "pattern_tags": ["Monotonic Stack", "Array"],
        "statement": (
            "Given an array of integers `heights` representing the histogram's bar height where the "
            "width of each bar is `1`, return the area of the largest rectangle that fits inside the histogram."
        ),
        "examples": [
            {
                "input": "heights = [2, 1, 5, 6, 2, 3]",
                "output": "10",
                "explanation": "Bars at indices 2 and 3 (heights 5 and 6) form a rectangle of height 5 and width 2, area = 10.",
            },
            {
                "input": "heights = [2, 4]",
                "output": "4",
                "explanation": "Either height 2 across width 2 (area 4) or height 4 across width 1 (area 4).",
            },
        ],
        "constraints": [
            "1 <= len(heights) <= 10^5",
            "0 <= heights[i] <= 10^4",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def largestRectangleArea(self, heights: list[int]) -> int:\n"
            "        pass\n"
        ),
        "method_name": "largestRectangleArea",
        "runner_type": "function",
        "comparison_mode": "exact",
        "stress_test_code": (
            "def generate_stress_tests():\n"
            "    n = 20000\n"
            "    # Strictly increasing heights 1..n: max rectangle is at k = n//2 -> (n//2 + 1) * (n - n//2)\n"
            "    heights = list(range(1, n + 1))\n"
            "    # For height h in 1..n, width is (n - h + 1); max of h*(n - h + 1) at h = 10000 or 10001\n"
            "    expected = 10000 * 10001\n"
            "    return [\n"
            "        {\n"
            "            'name': 'Stress O(n) strictly increasing histogram (n=20000)',\n"
            "            'input': [heights],\n"
            "            'expected': expected,\n"
            "        }\n"
            "    ]\n"
        ),
        "visible_tests": [
            {"name": "Standard histogram", "input": [[2, 1, 5, 6, 2, 3]], "expected": 10},
            {"name": "Two bars", "input": [[2, 4]], "expected": 4},
        ],
        "hidden_tests": [
            {"name": "Single bar", "input": [[7]], "expected": 7},
            {"name": "Single zero bar", "input": [[0]], "expected": 0},
            {"name": "All equal heights", "input": [[3, 3, 3, 3, 3]], "expected": 15},
            {"name": "Strictly increasing", "input": [[1, 2, 3, 4, 5]], "expected": 9},
            {"name": "Strictly decreasing", "input": [[5, 4, 3, 2, 1]], "expected": 9},
            {"name": "Zero separating two peaks", "input": [[4, 2, 0, 3, 2, 5]], "expected": 6},
            {"name": "Tall spike surrounded by short bars", "input": [[1, 1, 1, 100, 1, 1, 1]], "expected": 100},
        ],
        "hints": [
            "Every maximal rectangle has its height equal to some bar `heights[k]` and extends left and right until hitting a strictly shorter bar.",
            "Maintain a monotonic increasing stack of `(start_index, height)` pairs. When a shorter bar arrives at index `i`, every taller bar on the stack terminates at right boundary `i`.",
            "While popping taller bars `(start, h)`, update `best = max(best, h * (i - start))` and carry `new_start = start` backward so the incoming shorter bar knows how far left it extends. Append a trailing sentinel `0` (or flush the stack at `len(heights)`) to score all remaining bars.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def largestRectangleArea(self, heights: list[int]) -> int:\n"
                "        stack: list[tuple[int, int]] = []\n"
                "        best = 0\n"
                "        for i, h in enumerate(heights):\n"
                "            start = i\n"
                "            while stack and stack[-1][1] > h:\n"
                "                idx, height = stack.pop()\n"
                "                area = height * (i - idx)\n"
                "                if area > best:\n"
                "                    best = area\n"
                "                start = idx\n"
                "            stack.append((start, h))\n"
                "        n = len(heights)\n"
                "        for idx, height in stack:\n"
                "            area = height * (n - idx)\n"
                "            if area > best:\n"
                "                best = area\n"
                "        return best\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(n)",
            "explanation": (
                "The monotonic increasing stack tracks the leftmost index each height can extend to. "
                "When a shorter bar arrives, taller bars are popped and scored against their exact right "
                "boundary while propagating their start index left. Remaining bars extend to `len(heights)`."
            ),
        },
    },
]
