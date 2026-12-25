from __future__ import annotations

from typing import Any

PROBLEMS: list[dict[str, Any]] = [
    # ------------------------------------------------------------------
    # #64 Kth Largest Element in a Stream
    # ------------------------------------------------------------------
    {
        "id": 64,
        "slug": "kth-largest-element-in-a-stream",
        "title": "Kth Largest Element in a Stream",
        "act_slug": "heap-priority-queue",
        "order": 1,
        "difficulty": "Easy",
        "pattern_tags": ["Heap / Priority Queue", "Design", "Stream"],
        "statement": (
            "Design a class to find the `k`-th largest element in a stream. Note that it is the `k`-th "
            "largest element in sorted order, not the `k`-th distinct element.\n\n"
            "Implement the `KthLargest` class:\n"
            "- `KthLargest(self, k: int, nums: list[int])` initializes the object with integer `k` "
            "and the stream of integers `nums`.\n"
            "- `add(self, val: int) -> int` appends `val` to the stream and returns the element "
            "representing the `k`-th largest element in the stream."
        ),
        "examples": [
            {
                "input": '["KthLargest", "add", "add", "add", "add", "add"], [[3, [4, 5, 8, 2]], [3], [5], [10], [9], [4]]',
                "output": "[None, 4, 5, 5, 8, 8]",
                "explanation": "Top-3 values evolve as [4,5,8] -> [5,5,8] -> [5,8,10] -> [8,9,10] -> [8,9,10].",
            },
            {
                "input": '["KthLargest", "add", "add", "add"], [[1, []], [-3], [-2], [-4]]',
                "output": "[None, -3, -2, -2]",
                "explanation": "With k = 1 and an empty initial list, each add returns the running maximum.",
            },
        ],
        "constraints": [
            "1 <= k <= 10^4",
            "0 <= len(nums) <= 10^4",
            "-10^4 <= nums[i], val <= 10^4",
            "At most 10^4 calls will be made to `add`.",
            "It is guaranteed that there will be at least `k` elements in the stream when `add` is called.",
        ],
        "starter_code": (
            "class KthLargest:\n"
            "    def __init__(self, k: int, nums: list[int]) -> None:\n"
            "        pass\n"
            "\n"
            "    def add(self, val: int) -> int:\n"
            "        pass\n"
        ),
        "method_name": None,
        "runner_type": "design_class",
        "comparison_mode": "exact",
        "visible_tests": [
            {
                "name": "Standard k=3 stream",
                "input": [
                    ["KthLargest", "add", "add", "add", "add", "add"],
                    [[3, [4, 5, 8, 2]], [3], [5], [10], [9], [4]],
                ],
                "expected": [None, 4, 5, 5, 8, 8],
            },
            {
                "name": "Empty initial list with k=1",
                "input": [
                    ["KthLargest", "add", "add", "add"],
                    [[1, []], [-3], [-2], [-4]],
                ],
                "expected": [None, -3, -2, -2],
            },
        ],
        "hidden_tests": [
            {
                "name": "Initial list has k-1 elements",
                "input": [
                    ["KthLargest", "add", "add", "add"],
                    [[2, [0]], [-1], [1], [-2]],
                ],
                "expected": [None, -1, 0, 0],
            },
            {
                "name": "All duplicate values",
                "input": [
                    ["KthLargest", "add", "add", "add"],
                    [[3, [5, 5, 5, 5]], [5], [6], [6]],
                ],
                "expected": [None, 5, 5, 5],
            },
            {
                "name": "Strictly decreasing additions",
                "input": [
                    ["KthLargest", "add", "add", "add"],
                    [[2, [10, 20, 30]], [5], [1], [-100]],
                ],
                "expected": [None, 20, 20, 20],
            },
            {
                "name": "Strictly increasing additions",
                "input": [
                    ["KthLargest", "add", "add", "add", "add"],
                    [[3, [1, 2]], [3], [4], [5], [6]],
                ],
                "expected": [None, 1, 2, 3, 4],
            },
            {
                "name": "Negative boundary values",
                "input": [
                    ["KthLargest", "add", "add", "add"],
                    [[2, [-10000, -9999]], [-10000], [10000], [9999]],
                ],
                "expected": [None, -10000, -9999, 9999],
            },
        ],
        "hints": [
            "You never need to retain elements smaller than the current `k`-th largest because elements are only added, never removed.",
            "Maintain a **min-heap** of size at most `k` holding the `k` largest elements seen so far; its root `heap[0]` is always the `k`-th largest.",
            "In `__init__`, `heapify` a copy of `nums` and pop while `len(heap) > k`. In `add(val)`, push `val` (or `heapreplace` if `len(heap) == k` and `val > heap[0]`) and return `heap[0]`.",
        ],
        "solution": {
            "code": (
                "import heapq\n"
                "\n"
                "class KthLargest:\n"
                "    def __init__(self, k: int, nums: list[int]) -> None:\n"
                "        self._k = k\n"
                "        self._heap = list(nums)\n"
                "        heapq.heapify(self._heap)\n"
                "        while len(self._heap) > k:\n"
                "            heapq.heappop(self._heap)\n"
                "\n"
                "    def add(self, val: int) -> int:\n"
                "        if len(self._heap) < self._k:\n"
                "            heapq.heappush(self._heap, val)\n"
                "        elif val > self._heap[0]:\n"
                "            heapq.heapreplace(self._heap, val)\n"
                "        return self._heap[0]\n"
            ),
            "time_complexity": "O(n log n) init (or O(n + (n-k) log n)); O(log k) per add",
            "space_complexity": "O(k) after init",
            "explanation": (
                "A size-`k` min-heap stores the `k` largest elements so far, placing the `k`-th largest "
                "at index 0 for O(1) queries and O(log k) stream insertions."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #65 Last Stone Weight
    # ------------------------------------------------------------------
    {
        "id": 65,
        "slug": "last-stone-weight",
        "title": "Last Stone Weight",
        "act_slug": "heap-priority-queue",
        "order": 2,
        "difficulty": "Easy",
        "pattern_tags": ["Heap / Priority Queue", "Simulation"],
        "statement": (
            "You are given an array of positive integers `stones` where `stones[i]` is the weight of "
            "the `i`-th stone.\n\n"
            "On each turn, choose the **two heaviest** stones and smash them together. Suppose their "
            "weights are `x` and `y` with `x <= y`:\n"
            "- If `x == y`, both stones are destroyed.\n"
            "- If `x != y`, the stone of weight `x` is destroyed, and the stone of weight `y` now has "
            "weight `y - x`.\n\n"
            "At the end of the process, there is at most one stone left. Return the weight of the last "
            "remaining stone, or `0` if no stones remain."
        ),
        "examples": [
            {
                "input": "stones = [2, 7, 4, 1, 8, 1]",
                "output": "1",
                "explanation": "Smash 8 & 7 -> 1; 4 & 2 -> 2; 2 & 1 -> 1; 1 & 1 -> 0; remaining stone is 1.",
            },
            {
                "input": "stones = [1]",
                "output": "1",
                "explanation": "Only one stone exists, so its weight 1 is returned immediately.",
            },
        ],
        "constraints": [
            "1 <= len(stones) <= 30",
            "1 <= stones[i] <= 1000",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def lastStoneWeight(self, stones: list[int]) -> int:\n"
            "        pass\n"
        ),
        "method_name": "lastStoneWeight",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Six stones example", "input": [[2, 7, 4, 1, 8, 1]], "expected": 1},
            {"name": "Single stone", "input": [[1]], "expected": 1},
        ],
        "hidden_tests": [
            {"name": "Two equal stones annihilate", "input": [[5, 5]], "expected": 0},
            {"name": "Two unequal stones", "input": [[3, 10]], "expected": 7},
            {"name": "All equal even count", "input": [[4, 4, 4, 4]], "expected": 0},
            {"name": "All equal odd count", "input": [[4, 4, 4, 4, 4]], "expected": 4},
            {"name": "Powers of two", "input": [[1, 2, 4, 8, 16]], "expected": 1},
            {"name": "Max weight stones", "input": [[1000, 999, 1]], "expected": 0},
        ],
        "hints": [
            "Repeatedly extracting the two maximum elements and reinserting their difference is the textbook use case for a max-heap.",
            "Python's `heapq` implements a min-heap, so negate all weights (`[-s for s in stones]`) and call `heapq.heapify`.",
            "While `len(heap) > 1`, pop `first = -heappop(heap)` and `second = -heappop(heap)`. If `first != second`, push `-(first - second)`. Return `-heap[0]` if `heap` is non-empty else `0`.",
        ],
        "solution": {
            "code": (
                "import heapq\n"
                "\n"
                "class Solution:\n"
                "    def lastStoneWeight(self, stones: list[int]) -> int:\n"
                "        max_heap = [-s for s in stones]\n"
                "        heapq.heapify(max_heap)\n"
                "        while len(max_heap) > 1:\n"
                "            first = -heapq.heappop(max_heap)\n"
                "            second = -heapq.heappop(max_heap)\n"
                "            if first != second:\n"
                "                heapq.heappush(max_heap, -(first - second))\n"
                "        return -max_heap[0] if max_heap else 0\n"
            ),
            "time_complexity": "O(n log n)",
            "space_complexity": "O(n)",
            "explanation": (
                "Negating weights turns `heapq` into a max-heap. Each smash removes at least one stone "
                "in O(log n) time, so at most `n` iterations occur."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #66 K Closest Points to Origin
    # ------------------------------------------------------------------
    {
        "id": 66,
        "slug": "k-closest-points-to-origin",
        "title": "K Closest Points to Origin",
        "act_slug": "heap-priority-queue",
        "order": 3,
        "difficulty": "Medium",
        "pattern_tags": ["Heap / Priority Queue", "Geometry", "Quickselect"],
        "statement": (
            "Given an array of `points` where `points[i] = [xi, yi]` represents a point on the 2-D "
            "plane and an integer `k`, return the `k` closest points to the origin `(0, 0)`.\n\n"
            "The distance between two points on the plane is the Euclidean distance "
            "`sqrt((x1 - x2)^2 + (y1 - y2)^2)`. You may return the answer in any order. The answer is "
            "guaranteed to be unique (except for the order of points)."
        ),
        "examples": [
            {
                "input": "points = [[1, 3], [-2, 2]], k = 1",
                "output": "[[-2, 2]]",
                "explanation": "Squared distances are 10 for [1,3] and 8 for [-2,2], so [-2,2] is closer.",
            },
            {
                "input": "points = [[3, 3], [5, -1], [-2, 4]], k = 2",
                "output": "[[3, 3], [-2, 4]]",
                "explanation": "Squared distances are 18, 26, and 20; the two closest are [3,3] and [-2,4].",
            },
        ],
        "constraints": [
            "1 <= k <= len(points) <= 10^4",
            "-10^4 <= xi, yi <= 10^4",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:\n"
            "        pass\n"
        ),
        "method_name": "kClosest",
        "runner_type": "function",
        "comparison_mode": "unordered_list",
        "visible_tests": [
            {"name": "k=1 of 2 points", "input": [[[1, 3], [-2, 2]], 1], "expected": [[-2, 2]]},
            {
                "name": "k=2 of 3 points",
                "input": [[[3, 3], [5, -1], [-2, 4]], 2],
                "expected": [[3, 3], [-2, 4]],
            },
        ],
        "hidden_tests": [
            {"name": "Origin point included", "input": [[[0, 0], [1, 1], [-1, 0]], 2], "expected": [[0, 0], [-1, 0]]},
            {"name": "k equals total points", "input": [[[1, 2], [-3, 4], [0, -1]], 3], "expected": [[1, 2], [-3, 4], [0, -1]]},
            {"name": "Single point", "input": [[[-10000, 10000]], 1], "expected": [[-10000, 10000]]},
            {
                "name": "Equal-distance points all inside top k",
                "input": [[[1, 0], [0, 1], [-1, 0], [0, -1], [5, 5]], 4],
                "expected": [[1, 0], [0, 1], [-1, 0], [0, -1]],
            },
            {
                "name": "Duplicate coordinates",
                "input": [[[2, 2], [2, 2], [3, 3], [1, 1]], 3],
                "expected": [[1, 1], [2, 2], [2, 2]],
            },
        ],
        "hints": [
            "Avoid floating-point `math.sqrt`: since `sqrt` is strictly increasing on non-negative values, comparing exact integer squared distances `x*x + y*y` gives the exact same ordering.",
            "Maintain a **max-heap** of size `k` storing `(-(x*x + y*y), x, y)` so the farthest of your current `k` candidates sits at index 0.",
            "For each point, push if `len(heap) < k`, else if `-dist_sq > heap[0][0]` call `heapq.heapreplace(heap, (-dist_sq, x, y))`. Return `[[x, y] for _, x, y in heap]` in O(n log k) time.",
        ],
        "solution": {
            "code": (
                "import heapq\n"
                "\n"
                "class Solution:\n"
                "    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:\n"
                "        heap: list[tuple[int, int, int]] = []\n"
                "        for x, y in points:\n"
                "            neg_d = -(x * x + y * y)\n"
                "            if len(heap) < k:\n"
                "                heapq.heappush(heap, (neg_d, x, y))\n"
                "            elif neg_d > heap[0][0]:\n"
                "                heapq.heapreplace(heap, (neg_d, x, y))\n"
                "        return [[x, y] for _, x, y in heap]\n"
            ),
            "time_complexity": "O(n log k)",
            "space_complexity": "O(k)",
            "explanation": (
                "A size-`k` max-heap (via negated squared Euclidean distance) keeps only the `k` closest "
                "points seen so far, evicting the farthest candidate in O(log k) whenever a closer point arrives."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #67 Kth Largest Element in an Array
    # ------------------------------------------------------------------
    {
        "id": 67,
        "slug": "kth-largest-element-in-an-array",
        "title": "Kth Largest Element in an Array",
        "act_slug": "heap-priority-queue",
        "order": 4,
        "difficulty": "Medium",
        "pattern_tags": ["Quickselect", "Heap / Priority Queue", "Divide and Conquer"],
        "statement": (
            "Given an integer array `nums` and an integer `k`, return the `k`-th largest element in "
            "the array.\n\n"
            "Note that it is the `k`-th largest element in sorted order, not the `k`-th distinct "
            "element. Can you solve it in **O(n)** expected time without fully sorting the array?"
        ),
        "examples": [
            {
                "input": "nums = [3, 2, 1, 5, 6, 4], k = 2",
                "output": "5",
                "explanation": "Sorted descending is [6, 5, 4, 3, 2, 1]; the 2nd largest is 5.",
            },
            {
                "input": "nums = [3, 2, 3, 1, 2, 4, 5, 5, 6], k = 4",
                "output": "4",
                "explanation": "Sorted descending is [6, 5, 5, 4, 3, 3, 2, 2, 1]; the 4th largest is 4.",
            },
        ],
        "constraints": [
            "1 <= k <= len(nums) <= 10^5",
            "-10^4 <= nums[i] <= 10^4",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def findKthLargest(self, nums: list[int], k: int) -> int:\n"
            "        pass\n"
        ),
        "method_name": "findKthLargest",
        "runner_type": "function",
        "comparison_mode": "exact",
        "stress_test_code": (
            "def generate_stress_tests():\n"
            "    # 1) All-equal array with one outlier: breaks naive 2-way Lomuto quickselect O(n^2)\n"
            "    dup_nums = [7] * 30000 + [9999, -9999]\n"
            "    # 2) Already-sorted 40000 elements: breaks deterministic last-pivot quickselect\n"
            "    sorted_nums = [i % 10000 - 5000 for i in range(40000)]\n"
            "    sorted_nums.sort()\n"
            "    return [\n"
            "        {\n"
            "            'name': 'Stress heavy duplicates (n=30002)',\n"
            "            'input': [dup_nums, 15000],\n"
            "            'expected': 7,\n"
            "        },\n"
            "        {\n"
            "            'name': 'Stress sorted array median (n=40000)',\n"
            "            'input': [sorted_nums, 20000],\n"
            "            'expected': sorted_nums[-20000],\n"
            "        },\n"
            "    ]\n"
        ),
        "visible_tests": [
            {"name": "Distinct values k=2", "input": [[3, 2, 1, 5, 6, 4], 2], "expected": 5},
            {"name": "With duplicates k=4", "input": [[3, 2, 3, 1, 2, 4, 5, 5, 6], 4], "expected": 4},
        ],
        "hidden_tests": [
            {"name": "Single element", "input": [[42], 1], "expected": 42},
            {"name": "k equals 1 (maximum)", "input": [[-5, -1, -10, -3], 1], "expected": -1},
            {"name": "k equals n (minimum)", "input": [[-5, -1, -10, -3], 4], "expected": -10},
            {"name": "All equal elements", "input": [[7, 7, 7, 7, 7], 3], "expected": 7},
            {"name": "Two elements k=2", "input": [[10, -10], 2], "expected": -10},
            {"name": "Boundary values", "input": [[-10000, 10000, 0, 10000, -10000], 2], "expected": 10000},
        ],
        "hints": [
            "A size-`k` min-heap solves this in O(n log k) time; Quickselect solves it in O(n) average time.",
            "Beware naive 2-way Quickselect with a deterministic pivot: sorted arrays or arrays full of duplicates degrade it to O(n^2)!",
            "Use **randomized 3-way Quickselect** (Dutch National Flag partition into `< pivot`, `== pivot`, `> pivot`): recurse only into the single partition containing the target rank, returning immediately if it lands in `== pivot`.",
        ],
        "solution": {
            "code": (
                "import random\n"
                "\n"
                "class Solution:\n"
                "    def findKthLargest(self, nums: list[int], k: int) -> int:\n"
                "        rng = random.Random(42)\n"
                "        cur = nums\n"
                "        rem = k\n"
                "        while True:\n"
                "            pivot = cur[rng.randrange(len(cur))]\n"
                "            gt = [x for x in cur if x > pivot]\n"
                "            if rem <= len(gt):\n"
                "                cur = gt\n"
                "                continue\n"
                "            eq_count = 0\n"
                "            lt: list[int] = []\n"
                "            for x in cur:\n"
                "                if x == pivot:\n"
                "                    eq_count += 1\n"
                "                elif x < pivot:\n"
                "                    lt.append(x)\n"
                "            if rem <= len(gt) + eq_count:\n"
                "                return pivot\n"
                "            rem -= len(gt) + eq_count\n"
                "            cur = lt\n"
            ),
            "time_complexity": "O(n) expected",
            "space_complexity": "O(n) (or O(1) with in-place 3-way partition)",
            "explanation": (
                "Randomized 3-way Quickselect partitions elements into `> pivot`, `== pivot`, and `< pivot`. "
                "Collapsing equal elements eliminates the O(n^2) duplicate-array trap while keeping expected time O(n)."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #68 Task Scheduler
    # ------------------------------------------------------------------
    {
        "id": 68,
        "slug": "task-scheduler",
        "title": "Task Scheduler",
        "act_slug": "heap-priority-queue",
        "order": 5,
        "difficulty": "Medium",
        "pattern_tags": ["Heap / Priority Queue", "Greedy", "Math"],
        "statement": (
            "You are given an array of CPU `tasks`, each labeled with an uppercase letter `'A'` to `'Z'`, "
            "and a non-negative cooling interval `n`.\n\n"
            "Each CPU cycle can either execute one task or remain idle. Identical tasks must be "
            "separated by at least `n` intervals (so if `'A'` runs at cycle `t`, the next `'A'` cannot "
            "run until cycle `t + n + 1`).\n\n"
            "Return the **minimum number of CPU intervals** required to finish all given tasks."
        ),
        "examples": [
            {
                "input": 'tasks = ["A","A","A","B","B","B"], n = 2',
                "output": "8",
                "explanation": "One optimal schedule is A -> B -> idle -> A -> B -> idle -> A -> B (8 cycles).",
            },
            {
                "input": 'tasks = ["A","C","A","B","D","B"], n = 1',
                "output": "6",
                "explanation": "A -> B -> C -> D -> A -> B finishes all 6 tasks with zero idle cycles.",
            },
            {
                "input": 'tasks = ["A","A","A","B","B","B"], n = 3',
                "output": "10",
                "explanation": "A -> B -> idle -> idle -> A -> B -> idle -> idle -> A -> B takes 10 cycles.",
            },
        ],
        "constraints": [
            "1 <= len(tasks) <= 10^4",
            "`tasks[i]` is an uppercase English letter `'A'`..`'Z'`.",
            "0 <= n <= 100",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def leastInterval(self, tasks: list[str], n: int) -> int:\n"
            "        pass\n"
        ),
        "method_name": "leastInterval",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Two tasks with cooldown 2", "input": [["A", "A", "A", "B", "B", "B"], 2], "expected": 8},
            {"name": "Enough distinct tasks no idle", "input": [["A", "C", "A", "B", "D", "B"], 1], "expected": 6},
            {"name": "Cooldown 3", "input": [["A", "A", "A", "B", "B", "B"], 3], "expected": 10},
        ],
        "hidden_tests": [
            {"name": "Zero cooldown", "input": [["A", "A", "A", "B", "B", "B"], 0], "expected": 6},
            {"name": "Single task", "input": [["Z"], 5], "expected": 1},
            {"name": "All identical tasks", "input": [["A", "A", "A", "A"], 2], "expected": 10},
            {"name": "All distinct tasks", "input": [["A", "B", "C", "D", "E"], 10], "expected": 5},
            {
                "name": "Three tied max-frequency tasks",
                "input": [["A", "A", "A", "B", "B", "B", "C", "C", "C", "D"], 2],
                "expected": 10,
            },
            {
                "name": "Single dominant task with fillers",
                "input": [["A", "A", "A", "A", "A", "A", "B", "C", "D", "E", "F", "G"], 2],
                "expected": 16,
            },
        ],
        "hints": [
            "Greedily scheduling the most frequent available task minimizes forced idle gaps; you can simulate this with a max-heap plus a cooldown queue `(remaining_count, ready_time)`.",
            "Even cleaner: analyze the bottleneck directly. Let `max_freq` be the highest task count and `num_max` be how many distinct tasks share `max_freq`.",
            "The `max_freq - 1` full frames each require `n + 1` slots, followed by a final tail of `num_max` tasks: `(max_freq - 1) * (n + 1) + num_max`. The answer is `max(len(tasks), formula)`.",
        ],
        "solution": {
            "code": (
                "from collections import Counter\n"
                "\n"
                "class Solution:\n"
                "    def leastInterval(self, tasks: list[str], n: int) -> int:\n"
                "        counts = Counter(tasks)\n"
                "        max_freq = max(counts.values())\n"
                "        num_max = sum(1 for c in counts.values() if c == max_freq)\n"
                "        min_frames = (max_freq - 1) * (n + 1) + num_max\n"
                "        return max(len(tasks), min_frames)\n"
            ),
            "time_complexity": "O(T) where T = len(tasks)",
            "space_complexity": "O(1) (at most 26 task types)",
            "explanation": (
                "Arranging the `max_freq` most frequent tasks creates `max_freq - 1` frames of width `n + 1` "
                "plus `num_max` trailing slots. If other tasks overflow those idle slots, zero idle cycles are "
                "needed and the total length is simply `len(tasks)`."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #69 Design Twitter
    # ------------------------------------------------------------------
    {
        "id": 69,
        "slug": "design-twitter",
        "title": "Design Twitter",
        "act_slug": "heap-priority-queue",
        "order": 6,
        "difficulty": "Medium",
        "pattern_tags": ["Heap / Priority Queue", "Hash Map", "Design", "K-Way Merge"],
        "statement": (
            "Design a simplified version of Twitter where users can post tweets, follow/unfollow "
            "another user, and see the **10 most recent** tweets in their news feed.\n\n"
            "Implement the `Twitter` class:\n"
            "- `Twitter()` initializes the Twitter object.\n"
            "- `postTweet(self, userId: int, tweetId: int) -> None` composes a new tweet with ID "
            "`tweetId` by user `userId`. Each call has a unique `tweetId`.\n"
            "- `getNewsFeed(self, userId: int) -> list[int]` retrieves the 10 most recent tweet IDs "
            "in the user's news feed. Each item in the news feed must be posted by users whom the "
            "user followed or by the user themselves. Tweets must be ordered from most recent to "
            "least recent.\n"
            "- `follow(self, followerId: int, followeeId: int) -> None` causes `followerId` to start "
            "following `followeeId`.\n"
            "- `unfollow(self, followerId: int, followeeId: int) -> None` causes `followerId` to stop "
            "following `followeeId` (if not following, or if unfollowing self, no-op)."
        ),
        "examples": [
            {
                "input": '["Twitter","postTweet","getNewsFeed","follow","postTweet","getNewsFeed","unfollow","getNewsFeed"], [[],[1,5],[1],[1,2],[2,6],[1],[1,2],[1]]',
                "output": "[None, None, [5], None, None, [6, 5], None, [5]]",
                "explanation": "User 1 sees [5], follows user 2 who posts 6 so feed becomes [6, 5], then unfollows 2 so feed reverts to [5].",
            },
            {
                "input": '["Twitter","getNewsFeed","postTweet","postTweet","getNewsFeed"], [[],[1],[1,10],[1,20],[1]]',
                "output": "[None, [], None, None, [20, 10]]",
                "explanation": "User 1 starts with an empty feed and then sees own tweets newest-first.",
            },
        ],
        "constraints": [
            "1 <= userId, followerId, followeeId <= 500",
            "0 <= tweetId <= 10^4",
            "All tweets have unique IDs.",
            "At most 3 * 10^4 calls will be made to `postTweet`, `getNewsFeed`, `follow`, and `unfollow`.",
        ],
        "starter_code": (
            "class Twitter:\n"
            "    def __init__(self) -> None:\n"
            "        pass\n"
            "\n"
            "    def postTweet(self, userId: int, tweetId: int) -> None:\n"
            "        pass\n"
            "\n"
            "    def getNewsFeed(self, userId: int) -> list[int]:\n"
            "        pass\n"
            "\n"
            "    def follow(self, followerId: int, followeeId: int) -> None:\n"
            "        pass\n"
            "\n"
            "    def unfollow(self, followerId: int, followeeId: int) -> None:\n"
            "        pass\n"
        ),
        "method_name": None,
        "runner_type": "design_class",
        "comparison_mode": "exact",
        "visible_tests": [
            {
                "name": "Standard follow and unfollow flow",
                "input": [
                    ["Twitter", "postTweet", "getNewsFeed", "follow", "postTweet", "getNewsFeed", "unfollow", "getNewsFeed"],
                    [[], [1, 5], [1], [1, 2], [2, 6], [1], [1, 2], [1]],
                ],
                "expected": [None, None, [5], None, None, [6, 5], None, [5]],
            },
            {
                "name": "Empty feed then own tweets",
                "input": [
                    ["Twitter", "getNewsFeed", "postTweet", "postTweet", "getNewsFeed"],
                    [[], [1], [1, 10], [1, 20], [1]],
                ],
                "expected": [None, [], None, None, [20, 10]],
            },
        ],
        "hidden_tests": [
            {
                "name": "Cap news feed at 10 tweets",
                "input": [
                    ["Twitter"] + ["postTweet"] * 12 + ["getNewsFeed"],
                    [[]] + [[1, i] for i in range(1, 13)] + [[1]],
                ],
                "expected": [None] + [None] * 12 + [[12, 11, 10, 9, 8, 7, 6, 5, 4, 3]],
            },
            {
                "name": "Self follow and self unfollow do not hide own tweets",
                "input": [
                    ["Twitter", "postTweet", "follow", "getNewsFeed", "unfollow", "getNewsFeed"],
                    [[], [1, 101], [1, 1], [1], [1, 1], [1]],
                ],
                "expected": [None, None, None, [101], None, [101]],
            },
            {
                "name": "Unfollow non-followed user safely",
                "input": [
                    ["Twitter", "unfollow", "postTweet", "getNewsFeed"],
                    [[], [1, 2], [1, 7], [1]],
                ],
                "expected": [None, None, None, [7]],
            },
            {
                "name": "Follow existing tweets posted earlier",
                "input": [
                    ["Twitter", "postTweet", "postTweet", "follow", "getNewsFeed"],
                    [[], [2, 10], [1, 20], [1, 2], [1]],
                ],
                "expected": [None, None, None, None, [20, 10]],
            },
            {
                "name": "Interleaved tweets across 3 followed users",
                "input": [
                    [
                        "Twitter",
                        "postTweet",
                        "postTweet",
                        "postTweet",
                        "postTweet",
                        "postTweet",
                        "follow",
                        "follow",
                        "getNewsFeed",
                        "unfollow",
                        "getNewsFeed",
                    ],
                    [
                        [],
                        [1, 1],
                        [2, 2],
                        [3, 3],
                        [2, 4],
                        [1, 5],
                        [1, 2],
                        [1, 3],
                        [1],
                        [1, 2],
                        [1],
                    ],
                ],
                "expected": [None, None, None, None, None, None, None, None, [5, 4, 3, 2, 1], None, [5, 3, 1]],
            },
        ],
        "hints": [
            "Maintain a global monotonically increasing (or decreasing for max-heap) timestamp counter `self._time` so every tweet across all users has a strict chronological order.",
            "Store `tweets[userId]` as an append-only list of `(neg_time, tweetId)` and `follows[followerId]` as a `set[int]`.",
            "In `getNewsFeed(userId)`, perform a k-way merge with `heapq`: push the latest tweet of `userId` and every followed user into a heap, then pop up to 10 times pushing the next-older tweet from the same author.",
        ],
        "solution": {
            "code": (
                "from collections import defaultdict\n"
                "import heapq\n"
                "\n"
                "class Twitter:\n"
                "    def __init__(self) -> None:\n"
                "        self._time = 0\n"
                "        self._tweets: defaultdict[int, list[tuple[int, int]]] = defaultdict(list)\n"
                "        self._follows: defaultdict[int, set[int]] = defaultdict(set)\n"
                "\n"
                "    def postTweet(self, userId: int, tweetId: int) -> None:\n"
                "        self._time -= 1\n"
                "        self._tweets[userId].append((self._time, tweetId))\n"
                "\n"
                "    def getNewsFeed(self, userId: int) -> list[int]:\n"
                "        authors = self._follows[userId] | {userId}\n"
                "        heap: list[tuple[int, int, int, int]] = []\n"
                "        for uid in authors:\n"
                "            user_tweets = self._tweets.get(uid)\n"
                "            if user_tweets:\n"
                "                idx = len(user_tweets) - 1\n"
                "                t, tid = user_tweets[idx]\n"
                "                heap.append((t, tid, uid, idx - 1))\n"
                "        heapq.heapify(heap)\n"
                "        feed: list[int] = []\n"
                "        while heap and len(feed) < 10:\n"
                "            _, tid, uid, prev_idx = heapq.heappop(heap)\n"
                "            feed.append(tid)\n"
                "            if prev_idx >= 0:\n"
                "                t, next_tid = self._tweets[uid][prev_idx]\n"
                "                heapq.heappush(heap, (t, next_tid, uid, prev_idx - 1))\n"
                "        return feed\n"
                "\n"
                "    def follow(self, followerId: int, followeeId: int) -> None:\n"
                "        if followerId != followeeId:\n"
                "            self._follows[followerId].add(followeeId)\n"
                "\n"
                "    def unfollow(self, followerId: int, followeeId: int) -> None:\n"
                "        if followerId != followeeId:\n"
                "            self._follows[followerId].discard(followeeId)\n"
            ),
            "time_complexity": "O(1) post/follow/unfollow; O(F + 10 log F) getNewsFeed (F = followees)",
            "space_complexity": "O(U + T) users and tweets",
            "explanation": (
                "Storing per-user tweet lists with a negative global clock turns `getNewsFeed` into a "
                "10-step k-way merge over the tails of followed users' timelines using `heapq`."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #70 Find Median from Data Stream
    # ------------------------------------------------------------------
    {
        "id": 70,
        "slug": "find-median-from-data-stream",
        "title": "Find Median from Data Stream",
        "act_slug": "heap-priority-queue",
        "order": 7,
        "difficulty": "Hard",
        "pattern_tags": ["Two Heaps", "Heap / Priority Queue", "Design", "Stream"],
        "statement": (
            "The **median** is the middle value in an ordered integer list. If the size of the list "
            "is even, there is no single middle value, and the median is the mean of the two middle values.\n\n"
            "Implement the `MedianFinder` class:\n"
            "- `MedianFinder()` initializes the `MedianFinder` object.\n"
            "- `addNum(self, num: int) -> None` adds the integer `num` from the data stream to the data structure.\n"
            "- `findMedian(self) -> float` returns the median of all elements so far. Answers within "
            "`10^-5` of the actual answer are accepted."
        ),
        "examples": [
            {
                "input": '["MedianFinder", "addNum", "addNum", "findMedian", "addNum", "findMedian"], [[], [1], [2], [], [3], []]',
                "output": "[None, None, None, 1.5, None, 2.0]",
                "explanation": "After [1, 2], median is (1 + 2) / 2 = 1.5; after [1, 2, 3], median is 2.0.",
            },
            {
                "input": '["MedianFinder", "addNum", "findMedian", "addNum", "findMedian"], [[], [-1], [], [-2], []]',
                "output": "[None, None, -1.0, None, -1.5]",
                "explanation": "Handles negative numbers cleanly.",
            },
        ],
        "constraints": [
            "-10^5 <= num <= 10^5",
            "There will be at least one element in the data structure before calling `findMedian`.",
            "At most 5 * 10^4 calls will be made to `addNum` and `findMedian`.",
        ],
        "starter_code": (
            "class MedianFinder:\n"
            "    def __init__(self) -> None:\n"
            "        pass\n"
            "\n"
            "    def addNum(self, num: int) -> None:\n"
            "        pass\n"
            "\n"
            "    def findMedian(self) -> float:\n"
            "        pass\n"
        ),
        "method_name": None,
        "runner_type": "custom_validator",
        "comparison_mode": "float_tol",
        "validator_code": (
            "import math\n"
            "\n"
            "def validate(user_module, test_input, expected):\n"
            "    if len(test_input) != 2 or not isinstance(test_input[0], list) or not isinstance(test_input[1], list):\n"
            "        return False, None, 'Input must be [methods, args_list].'\n"
            "    methods, args_list = test_input[0], test_input[1]\n"
            "    if not methods or len(methods) != len(args_list):\n"
            "        return False, None, 'Methods and args_list must be non-empty and have equal length.'\n"
            "    cls_name = methods[0]\n"
            "    cls = getattr(user_module, cls_name, None)\n"
            "    if cls is None or not callable(cls):\n"
            "        return False, None, f\"Class '{cls_name}' is not defined.\"\n"
            "    inst = cls(*args_list[0])\n"
            "    outputs = [None]\n"
            "    for m_name, m_args in zip(methods[1:], args_list[1:]):\n"
            "        if not hasattr(inst, m_name):\n"
            "            return False, outputs, f\"'{cls_name}' object has no method '{m_name}'.\"\n"
            "        outputs.append(getattr(inst, m_name)(*m_args))\n"
            "    if expected is None:\n"
            "        return True, outputs, None\n"
            "    if len(outputs) != len(expected):\n"
            "        return False, outputs, f'Output length mismatch: expected {len(expected)}, got {len(outputs)}'\n"
            "    for i, (a, b) in enumerate(zip(outputs, expected)):\n"
            "        if b is None:\n"
            "            if a is not None:\n"
            "                return False, outputs, f'Step {i}: expected None, got {a!r}'\n"
            "        else:\n"
            "            if isinstance(a, bool) or not isinstance(a, (int, float)) or math.isnan(a):\n"
            "                return False, outputs, f'Step {i}: expected numeric median {b!r}, got {a!r}'\n"
            "            if abs(float(a) - float(b)) > 1e-5:\n"
            "                return False, outputs, f'Step {i}: expected {b!r}, got {a!r}'\n"
            "    return True, outputs, None\n"
        ),
        "visible_tests": [
            {
                "name": "Standard 1, 2, 3 stream",
                "input": [
                    ["MedianFinder", "addNum", "addNum", "findMedian", "addNum", "findMedian"],
                    [[], [1], [2], [], [3], []],
                ],
                "expected": [None, None, None, 1.5, None, 2.0],
            },
            {
                "name": "Negative stream",
                "input": [
                    ["MedianFinder", "addNum", "findMedian", "addNum", "findMedian"],
                    [[], [-1], [], [-2], []],
                ],
                "expected": [None, None, -1.0, None, -1.5],
            },
        ],
        "hidden_tests": [
            {
                "name": "Decreasing negative sequence",
                "input": [
                    [
                        "MedianFinder",
                        "addNum", "findMedian",
                        "addNum", "findMedian",
                        "addNum", "findMedian",
                        "addNum", "findMedian",
                        "addNum", "findMedian",
                    ],
                    [[], [-1], [], [-2], [], [-3], [], [-4], [], [-5], []],
                ],
                "expected": [None, None, -1.0, None, -1.5, None, -2.0, None, -2.5, None, -3.0],
            },
            {
                "name": "All duplicate values",
                "input": [
                    ["MedianFinder", "addNum", "addNum", "addNum", "findMedian", "addNum", "findMedian"],
                    [[], [5], [5], [5], [], [5], []],
                ],
                "expected": [None, None, None, None, 5.0, None, 5.0],
            },
            {
                "name": "Alternating extreme values",
                "input": [
                    ["MedianFinder", "addNum", "addNum", "findMedian", "addNum", "findMedian", "addNum", "findMedian"],
                    [[], [100000], [-100000], [], [0], [], [50000], []],
                ],
                "expected": [None, None, None, 0.0, None, 0.0, None, 25000.0],
            },
            {
                "name": "Unsorted mixed stream",
                "input": [
                    [
                        "MedianFinder",
                        "addNum", "addNum", "addNum", "addNum", "findMedian",
                        "addNum", "findMedian",
                    ],
                    [[], [6], [10], [2], [6], [], [5], []],
                ],
                "expected": [None, None, None, None, None, 6.0, None, 6.0],
            },
            {
                "name": "Single zero element",
                "input": [
                    ["MedianFinder", "addNum", "findMedian"],
                    [[], [0], []],
                ],
                "expected": [None, None, 0.0],
            },
        ],
        "hints": [
            "Sorting on every `findMedian` costs O(n log n) per query; we want O(log n) `addNum` and O(1) `findMedian`.",
            "Split the stream into two balanced halves: `small` (a **max-heap** of the smaller half, stored negated) and `large` (a **min-heap** of the larger half), maintaining the invariants `max(small) <= min(large)` and `len(small) == len(large)` or `len(small) == len(large) + 1`.",
            "On `addNum(num)`: push `-num` into `small`, pop `-small[0]` into `large`, and if `len(large) > len(small)` pop `large[0]` back into `small`. On `findMedian()`, return `-small[0]` if sizes differ else `(-small[0] + large[0]) / 2.0`.",
        ],
        "solution": {
            "code": (
                "import heapq\n"
                "\n"
                "class MedianFinder:\n"
                "    def __init__(self) -> None:\n"
                "        self._small: list[int] = []  # max-heap (negated values)\n"
                "        self._large: list[int] = []  # min-heap\n"
                "\n"
                "    def addNum(self, num: int) -> None:\n"
                "        heapq.heappush(self._small, -num)\n"
                "        heapq.heappush(self._large, -heapq.heappop(self._small))\n"
                "        if len(self._large) > len(self._small):\n"
                "            heapq.heappush(self._small, -heapq.heappop(self._large))\n"
                "\n"
                "    def findMedian(self) -> float:\n"
                "        if len(self._small) > len(self._large):\n"
                "            return float(-self._small[0])\n"
                "        return (-self._small[0] + self._large[0]) / 2.0\n"
            ),
            "time_complexity": "O(log n) addNum, O(1) findMedian",
            "space_complexity": "O(n)",
            "explanation": (
                "Two complementary heaps (`_small` max-heap and `_large` min-heap) keep the two middle "
                "elements exposed at their roots while enforcing `0 <= len(_small) - len(_large) <= 1`."
            ),
        },
    },
]
