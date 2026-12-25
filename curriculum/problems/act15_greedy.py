from __future__ import annotations

from typing import Any

PROBLEMS: list[dict[str, Any]] = [
    # ------------------------------------------------------------------
    # #122 Maximum Subarray
    # ------------------------------------------------------------------
    {
        "id": 122,
        "slug": "maximum-subarray",
        "title": "Maximum Subarray",
        "act_slug": "greedy",
        "order": 1,
        "difficulty": "Medium",
        "pattern_tags": ["Greedy", "Kadane's Algorithm", "Array"],
        "statement": (
            "Given an integer array `nums`, find the contiguous non-empty subarray with the "
            "**largest sum**, and return its sum."
        ),
        "examples": [
            {
                "input": "nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]",
                "output": "6",
                "explanation": "The subarray [4, -1, 2, 1] has the largest sum 6.",
            },
            {
                "input": "nums = [1]",
                "output": "1",
                "explanation": "The single element [1] is the optimal subarray.",
            },
            {
                "input": "nums = [5, 4, -1, 7, 8]",
                "output": "23",
                "explanation": "Taking the entire array gives sum 23.",
            },
        ],
        "constraints": [
            "1 <= len(nums) <= 10^5",
            "-10^4 <= nums[i] <= 10^4",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def maxSubArray(self, nums: list[int]) -> int:\n"
            "        pass\n"
        ),
        "method_name": "maxSubArray",
        "runner_type": "function",
        "comparison_mode": "exact",
        "stress_test_code": (
            "def generate_stress_tests():\n"
            "    n = 30000\n"
            "    nums = [((i * 131 + 17) % 2001) - 1000 for i in range(n)]\n"
            "    cur = best = nums[0]\n"
            "    for x in nums[1:]:\n"
            "        cur = x if cur < 0 else cur + x\n"
            "        if cur > best:\n"
            "            best = cur\n"
            "    return [\n"
            "        {\n"
            "            'name': 'Stress n=30000 (O(n) Kadane vs O(n^2))',\n"
            "            'input': [nums],\n"
            "            'expected': best,\n"
            "        }\n"
            "    ]\n"
        ),
        "visible_tests": [
            {"name": "Classic mixed array", "input": [[-2, 1, -3, 4, -1, 2, 1, -5, 4]], "expected": 6},
            {"name": "Single positive element", "input": [[1]], "expected": 1},
            {"name": "Whole array optimal", "input": [[5, 4, -1, 7, 8]], "expected": 23},
        ],
        "hidden_tests": [
            {"name": "Single negative element", "input": [[-7]], "expected": -7},
            {"name": "All negative numbers", "input": [[-8, -3, -6, -2, -5, -4]], "expected": -2},
            {"name": "All zeros", "input": [[0, 0, 0]], "expected": 0},
            {"name": "Peak separated by small dip", "input": [[4, -1, 4]], "expected": 7},
            {"name": "Peak separated by deep dip", "input": [[4, -5, 4]], "expected": 4},
            {"name": "Best subarray at very end", "input": [[-5, -2, -1, 10]], "expected": 10},
        ],
        "hints": [
            "Ask: if the best subarray ending at index `i - 1` has a negative sum, should you extend it to index `i` or start fresh at `nums[i]`?",
            "Any negative prefix only drags down future sums, so Kadane's recurrence sets `cur = max(x, cur + x)` at every element `x`.",
            "Initialize `cur = best = nums[0]` (never `0`, so all-negative inputs return the least negative element) and update `best = max(best, cur)` across `nums[1:]`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def maxSubArray(self, nums: list[int]) -> int:\n"
                "        cur = best = nums[0]\n"
                "        for x in nums[1:]:\n"
                "            cur = x if cur < 0 else cur + x\n"
                "            if cur > best:\n"
                "                best = cur\n"
                "        return best\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(1)",
            "explanation": (
                "Kadane's algorithm discards any negative running prefix immediately because restarting at "
                "`x` strictly dominates extending a negative sum, finding the global maximum in O(n) time "
                "and O(1) space."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #123 Jump Game
    # ------------------------------------------------------------------
    {
        "id": 123,
        "slug": "jump-game",
        "title": "Jump Game",
        "act_slug": "greedy",
        "order": 2,
        "difficulty": "Medium",
        "pattern_tags": ["Greedy", "Reachability", "Array"],
        "statement": (
            "You are given an integer array `nums`. You are initially positioned at the array's "
            "**first index**, and each element `nums[i]` represents your **maximum jump length** "
            "from index `i`.\n\n"
            "Return `True` if you can reach the last index, or `False` otherwise."
        ),
        "examples": [
            {
                "input": "nums = [2, 3, 1, 1, 4]",
                "output": "True",
                "explanation": "Jump 1 step from index 0 to 1, then 3 steps to the last index 4.",
            },
            {
                "input": "nums = [3, 2, 1, 0, 4]",
                "output": "False",
                "explanation": "All paths stall at index 3 where maximum jump length is 0.",
            },
        ],
        "constraints": [
            "1 <= len(nums) <= 10^4",
            "0 <= nums[i] <= 10^5",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def canJump(self, nums: list[int]) -> bool:\n"
            "        pass\n"
        ),
        "method_name": "canJump",
        "runner_type": "function",
        "comparison_mode": "exact",
        "stress_test_code": (
            "def generate_stress_tests():\n"
            "    # Descending ramp ending in 0 trap: defeats O(n^2) DP/backtracking\n"
            "    n = 10000\n"
            "    nums = [n - 2 - i for i in range(n - 1)] + [0]\n"
            "    nums[-2] = 0\n"
            "    return [\n"
            "        {\n"
            "            'name': 'Stress n=10000 unreachable trap (O(n) greedy vs O(n^2))',\n"
            "            'input': [nums],\n"
            "            'expected': False,\n"
            "        }\n"
            "    ]\n"
        ),
        "visible_tests": [
            {"name": "Reachable end", "input": [[2, 3, 1, 1, 4]], "expected": True},
            {"name": "Stalled at zero", "input": [[3, 2, 1, 0, 4]], "expected": False},
        ],
        "hidden_tests": [
            {"name": "Single zero element already at end", "input": [[0]], "expected": True},
            {"name": "Starts with zero length > 1", "input": [[0, 1]], "expected": False},
            {"name": "Zero at final index is reachable", "input": [[2, 0, 0]], "expected": True},
            {"name": "Exact jump over zero", "input": [[2, 0, 1, 0]], "expected": True},
            {"name": "One short of clearing zero", "input": [[1, 0, 1, 0]], "expected": False},
            {"name": "Single giant jump", "input": [[10, 0, 0, 0, 0]], "expected": True},
        ],
        "hints": [
            "Every index from `0` up to the current farthest reachable index is reachable (no gaps exist in the reachable prefix).",
            "Maintain `farthest = 0` as you iterate `i, jump in enumerate(nums)`. If `i > farthest`, index `i` is unreachable so return `False` immediately.",
            "Otherwise update `farthest = max(farthest, i + jump)` and return `True` early once `farthest >= len(nums) - 1`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def canJump(self, nums: list[int]) -> bool:\n"
                "        farthest = 0\n"
                "        last = len(nums) - 1\n"
                "        for i, jump in enumerate(nums):\n"
                "            if i > farthest:\n"
                "                return False\n"
                "            if i + jump > farthest:\n"
                "                farthest = i + jump\n"
                "            if farthest >= last:\n"
                "                return True\n"
                "        return True\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(1)",
            "explanation": (
                "Because any jump length from `0` to `nums[i]` is permitted, the set of reachable indices "
                "is always a contiguous prefix `[0..farthest]`. Tracking `farthest` in a single pass "
                "decides reachability in O(n) time and O(1) space."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #124 Jump Game II
    # ------------------------------------------------------------------
    {
        "id": 124,
        "slug": "jump-game-ii",
        "title": "Jump Game II",
        "act_slug": "greedy",
        "order": 3,
        "difficulty": "Medium",
        "pattern_tags": ["Greedy", "Implicit BFS", "Array"],
        "statement": (
            "You are given a 0-indexed array of integers `nums` of length `n`. You start at index `0`, "
            "and from index `i` you can jump to any index `i + j` where `0 <= j <= nums[i]` and "
            "`i + j < n`.\n\n"
            "Return the **minimum number of jumps** to reach index `n - 1`. Test cases guarantee that "
            "index `n - 1` is always reachable."
        ),
        "examples": [
            {
                "input": "nums = [2, 3, 1, 1, 4]",
                "output": "2",
                "explanation": "Jump from index 0 to 1, then from index 1 to 4 (2 jumps total).",
            },
            {
                "input": "nums = [2, 3, 0, 1, 4]",
                "output": "2",
                "explanation": "Jump from index 0 to 1, then from index 1 directly to index 4.",
            },
        ],
        "constraints": [
            "1 <= len(nums) <= 10^4",
            "0 <= nums[i] <= 1000",
            "It is guaranteed that you can reach `nums[n - 1]`.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def jump(self, nums: list[int]) -> int:\n"
            "        pass\n"
        ),
        "method_name": "jump",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Five elements two jumps", "input": [[2, 3, 1, 1, 4]], "expected": 2},
            {"name": "Jump over zero", "input": [[2, 3, 0, 1, 4]], "expected": 2},
        ],
        "hidden_tests": [
            {"name": "Single element needs zero jumps", "input": [[0]], "expected": 0},
            {"name": "Two elements one jump", "input": [[1, 0]], "expected": 1},
            {"name": "All ones linear jumps", "input": [[1, 1, 1, 1, 1]], "expected": 4},
            {"name": "Direct jump from start", "input": [[10, 1, 1, 1]], "expected": 1},
            {"name": "Exact frontier landing", "input": [[1, 2, 1, 1, 1]], "expected": 3},
            {"name": "Multiple jump windows", "input": [[2, 1, 3, 1, 1, 4, 1, 1]], "expected": 3},
        ],
        "hints": [
            "View each jump count as a BFS level: level `k` covers a contiguous interval of indices reachable in at most `k` jumps.",
            "Track `cur_end` (the rightmost index of the current jump level) and `farthest` (the farthest index reachable by one more jump from any index in the current level).",
            "Iterate `i` only through `range(len(nums) - 1)` (stop before the last index!). Whenever `i == cur_end`, increment `jumps` and advance `cur_end = farthest`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def jump(self, nums: list[int]) -> int:\n"
                "        jumps = 0\n"
                "        cur_end = 0\n"
                "        farthest = 0\n"
                "        for i in range(len(nums) - 1):\n"
                "            if i + nums[i] > farthest:\n"
                "                farthest = i + nums[i]\n"
                "            if i == cur_end:\n"
                "                jumps += 1\n"
                "                cur_end = farthest\n"
                "        return jumps\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(1)",
            "explanation": (
                "Each window ending at `cur_end` expands the next BFS frontier to `farthest`. Stopping "
                "the loop at `n - 2` avoids counting an extra jump once `n - 1` is reached, running in "
                "O(n) time and O(1) space."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #125 Gas Station
    # ------------------------------------------------------------------
    {
        "id": 125,
        "slug": "gas-station",
        "title": "Gas Station",
        "act_slug": "greedy",
        "order": 4,
        "difficulty": "Medium",
        "pattern_tags": ["Greedy", "Circular Array", "Prefix Sum"],
        "statement": (
            "There are `n` gas stations along a circular route, where the amount of gas at station `i` "
            "is `gas[i]`. Traveling from station `i` to station `(i + 1) % n` costs `cost[i]` units of "
            "gas, and your car begins with an empty tank.\n\n"
            "Given two integer arrays `gas` and `cost`, return the **starting gas station index** if "
            "you can travel around the circuit once in the clockwise direction, otherwise return `-1`.\n\n"
            "If a solution exists, it is guaranteed to be **unique**."
        ),
        "examples": [
            {
                "input": "gas = [1, 2, 3, 4, 5], cost = [3, 4, 5, 1, 2]",
                "output": "3",
                "explanation": "Starting at station 3 accumulates enough surplus to complete the full loop.",
            },
            {
                "input": "gas = [2, 3, 4], cost = [3, 4, 3]",
                "output": "-1",
                "explanation": "Total gas (9) is less than total cost (10), so no full circuit is possible.",
            },
        ],
        "constraints": [
            "1 <= len(gas) == len(cost) <= 10^5",
            "0 <= gas[i], cost[i] <= 10^4",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:\n"
            "        pass\n"
        ),
        "method_name": "canCompleteCircuit",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Unique start at index 3", "input": [[1, 2, 3, 4, 5], [3, 4, 5, 1, 2]], "expected": 3},
            {"name": "Insufficient total gas", "input": [[2, 3, 4], [3, 4, 3]], "expected": -1},
        ],
        "hidden_tests": [
            {"name": "Single station valid", "input": [[5], [4]], "expected": 0},
            {"name": "Single station exact match", "input": [[0], [0]], "expected": 0},
            {"name": "Single station impossible", "input": [[2], [3]], "expected": -1},
            {"name": "Start at index 0", "input": [[5, 1, 2, 3, 4], [4, 4, 1, 5, 1]], "expected": 4},
            {"name": "Zero net balance exact tour", "input": [[3, 1, 1], [1, 2, 2]], "expected": 0},
            {"name": "Reset multiple times before valid tail", "input": [[1, 1, 1, 10], [2, 2, 2, 1]], "expected": 3},
        ],
        "hints": [
            "If `sum(gas) < sum(cost)`, no starting station can ever complete the loop -> return `-1`.",
            "Suppose starting at `start` runs out of gas when reaching station `i`. Because every station between `start` and `i` was reached with non-negative fuel, starting fresh at any intermediate station `k` in `[start..i]` would have even LESS fuel and also fail at or before `i`.",
            "Sweep once tracking `total_surplus`, `tank`, and `start = 0`. Whenever `tank < 0`, reset `tank = 0` and `start = i + 1`. Return `start` if `total_surplus >= 0` else `-1`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:\n"
                "        total = 0\n"
                "        tank = 0\n"
                "        start = 0\n"
                "        for i, (g, c) in enumerate(zip(gas, cost)):\n"
                "            diff = g - c\n"
                "            total += diff\n"
                "            tank += diff\n"
                "            if tank < 0:\n"
                "                tank = 0\n"
                "                start = i + 1\n"
                "        return start if total >= 0 else -1\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(1)",
            "explanation": (
                "Any prefix failure eliminates the entire range `[start..i]` as candidate starts. When "
                "total gas covers total cost (`total >= 0`), the last surviving `start` is mathematically "
                "guaranteed to wrap around the circuit with non-negative fuel."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #126 Hand of Straights
    # ------------------------------------------------------------------
    {
        "id": 126,
        "slug": "hand-of-straights",
        "title": "Hand of Straights",
        "act_slug": "greedy",
        "order": 5,
        "difficulty": "Medium",
        "pattern_tags": ["Greedy", "Hash Map", "Heap / Sorting"],
        "statement": (
            "Alice has a hand of cards given as an integer array `hand`, where `hand[i]` is the value "
            "written on the `i`-th card.\n\n"
            "She wants to rearrange the cards into groups so that each group has size `groupSize` and "
            "consists of `groupSize` **consecutive** integer values.\n\n"
            "Return `True` if she can rearrange the cards this way, or `False` otherwise."
        ),
        "examples": [
            {
                "input": "hand = [1, 2, 3, 6, 2, 3, 4, 7, 8], groupSize = 3",
                "output": "True",
                "explanation": "Cards partition into [1, 2, 3], [2, 3, 4], and [6, 7, 8].",
            },
            {
                "input": "hand = [1, 2, 3, 4, 5], groupSize = 4",
                "output": "False",
                "explanation": "5 cards cannot be divided evenly into groups of size 4.",
            },
        ],
        "constraints": [
            "1 <= len(hand) <= 10^4",
            "0 <= hand[i] <= 10^9",
            "1 <= groupSize <= len(hand)",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def isNStraightHand(self, hand: list[int], groupSize: int) -> bool:\n"
            "        pass\n"
        ),
        "method_name": "isNStraightHand",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Three valid straights", "input": [[1, 2, 3, 6, 2, 3, 4, 7, 8], 3], "expected": True},
            {"name": "Indivisible hand size", "input": [[1, 2, 3, 4, 5], 4], "expected": False},
        ],
        "hidden_tests": [
            {"name": "Group size 1 always true", "input": [[9, 1, 5, 5], 1], "expected": True},
            {"name": "Duplicate starts required", "input": [[1, 1, 2, 2, 3, 3], 3], "expected": True},
            {"name": "Missing middle card", "input": [[1, 2, 4, 5], 3], "expected": False},
            {"name": "Insufficient duplicate frequency", "input": [[1, 1, 2, 3, 3, 4], 3], "expected": False},
            {"name": "Zero and large values", "input": [[0, 1, 2, 1000000000, 999999999, 999999998], 3], "expected": True},
            {"name": "Single straight exact length", "input": [[5, 3, 4, 2, 1], 5], "expected": True},
        ],
        "hints": [
            "First check `len(hand) % groupSize == 0`; if not, immediately return `False`.",
            "The smallest remaining card `x` MUST be the start of a straight `[x, x + 1, ..., x + groupSize - 1]` because no smaller card exists to precede it.",
            "Count frequencies with `Counter(hand)` and iterate sorted unique keys `x`. If `need = counts[x] > 0`, decrement `counts[x + d]` by `need` for every `d` in `range(groupSize)`, returning `False` if any count drops below 0.",
        ],
        "solution": {
            "code": (
                "from collections import Counter\n"
                "\n"
                "class Solution:\n"
                "    def isNStraightHand(self, hand: list[int], groupSize: int) -> bool:\n"
                "        if len(hand) % groupSize != 0:\n"
                "            return False\n"
                "        counts = Counter(hand)\n"
                "        for card in sorted(counts):\n"
                "            need = counts[card]\n"
                "            if need == 0:\n"
                "                continue\n"
                "            for nxt in range(card, card + groupSize):\n"
                "                if counts[nxt] < need:\n"
                "                    return False\n"
                "                counts[nxt] -= need\n"
                "        return True\n"
            ),
            "time_complexity": "O(n log n)",
            "space_complexity": "O(n)",
            "explanation": (
                "Every copy of the smallest available card must open a new consecutive run of length "
                "`groupSize`. Batch-subtracting `need = counts[card]` across `card..card + groupSize - 1` "
                "verifies the partition cleanly in O(n log n) time."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #127 Merge Triplets to Form Target Triplet
    # ------------------------------------------------------------------
    {
        "id": 127,
        "slug": "merge-triplets-to-form-target-triplet",
        "title": "Merge Triplets to Form Target Triplet",
        "act_slug": "greedy",
        "order": 6,
        "difficulty": "Medium",
        "pattern_tags": ["Greedy", "Array"],
        "statement": (
            "A **triplet** is an array of three integers `[a, b, c]`. You are given a 2-D integer "
            "array `triplets` and a `target = [x, y, z]`.\n\n"
            "In one operation, you may choose two indices `i != j` and replace `triplets[j]` with "
            "`[max(a_i, a_j), max(b_i, b_j), max(c_i, c_j)]`.\n\n"
            "Return `True` if it is possible to obtain `target` as an element of `triplets` after any "
            "number of operations, or `False` otherwise."
        ),
        "examples": [
            {
                "input": "triplets = [[2,5,3],[1,8,4],[1,7,5]], target = [2,7,5]",
                "output": "True",
                "explanation": "Merge [2,5,3] and [1,7,5] to obtain [max(2,1), max(5,7), max(3,5)] = [2,7,5].",
            },
            {
                "input": "triplets = [[3,4,5],[4,5,6]], target = [3,2,5]",
                "output": "False",
                "explanation": "Every triplet exceeds target's second coordinate 2.",
            },
            {
                "input": "triplets = [[2,5,3],[2,3,4],[1,2,5],[5,2,3]], target = [5,5,5]",
                "output": "True",
                "explanation": "Merging [2,5,3], [1,2,5], and [5,2,3] produces [5,5,5].",
            },
        ],
        "constraints": [
            "1 <= len(triplets) <= 10^5",
            "len(triplets[i]) == len(target) == 3",
            "1 <= a_i, b_i, c_i, x, y, z <= 1000",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def mergeTriplets(self, triplets: list[list[int]], target: list[int]) -> bool:\n"
            "        pass\n"
        ),
        "method_name": "mergeTriplets",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Skip oversized triplet", "input": [[[2, 5, 3], [1, 8, 4], [1, 7, 5]], [2, 7, 5]], "expected": True},
            {"name": "Impossible coordinate", "input": [[[3, 4, 5], [4, 5, 6]], [3, 2, 5]], "expected": False},
            {"name": "Three-way merge", "input": [[[2, 5, 3], [2, 3, 4], [1, 2, 5], [5, 2, 3]], [5, 5, 5]], "expected": True},
        ],
        "hidden_tests": [
            {"name": "Exact single triplet match", "input": [[[7, 8, 9]], [7, 8, 9]], "expected": True},
            {"name": "Single triplet mismatch", "input": [[[7, 8, 8]], [7, 8, 9]], "expected": False},
            {"name": "Matching coordinate poisoned by another oversized coordinate", "input": [[[5, 9, 1], [1, 5, 9], [9, 1, 5]], [5, 5, 5]], "expected": False},
            {"name": "All coordinates strictly below target", "input": [[[1, 2, 3], [2, 3, 4]], [5, 5, 5]], "expected": False},
            {"name": "Two safe triplets cover all three axes", "input": [[[4, 1, 6], [2, 5, 3], [9, 5, 6]], [4, 5, 6]], "expected": True},
        ],
        "hints": [
            "Because merging only takes coordinate-wise `max`, any triplet with `a > x`, `b > y`, or `c > z` can NEVER be used in a merge that yields `target`.",
            "Discard all triplets that exceed `target` in any coordinate. Among the remaining 'safe' triplets, merging all of them can never overshoot `target`.",
            "Simply check whether the safe triplets collectively hit `a == x`, `b == y`, and `c == z` (three booleans) in one O(n) pass.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def mergeTriplets(self, triplets: list[list[int]], target: list[int]) -> bool:\n"
                "        tx, ty, tz = target\n"
                "        found_x = found_y = found_z = False\n"
                "        for a, b, c in triplets:\n"
                "            if a > tx or b > ty or c > tz:\n"
                "                continue\n"
                "            if a == tx:\n"
                "                found_x = True\n"
                "            if b == ty:\n"
                "                found_y = True\n"
                "            if c == tz:\n"
                "                found_z = True\n"
                "            if found_x and found_y and found_z:\n"
                "                return True\n"
                "        return False\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(1)",
            "explanation": (
                "Filtering out any triplet that overshoots `target` on any axis leaves only safe triplets "
                "whose combined component-wise max equals `target` if and only if each target coordinate "
                "is attained at least once."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #128 Partition Labels
    # ------------------------------------------------------------------
    {
        "id": 128,
        "slug": "partition-labels",
        "title": "Partition Labels",
        "act_slug": "greedy",
        "order": 7,
        "difficulty": "Medium",
        "pattern_tags": ["Greedy", "Two Pointers", "Hash Map", "String"],
        "statement": (
            "You are given a string `s`. Partition `s` into as many contiguous parts as possible so "
            "that each letter appears in **at most one** part.\n\n"
            "Concatenating all parts in order must reproduce `s`. Return a list of integers "
            "representing the **size of each part**."
        ),
        "examples": [
            {
                "input": 's = "ababcbacadefegdehijhklij"',
                "output": "[9, 7, 8]",
                "explanation": 'Partitions are "ababcbaca" (9), "defegde" (7), and "hijhklij" (8).',
            },
            {
                "input": 's = "eccbbbbdec"',
                "output": "[10]",
                "explanation": "Letter 'c' spans from index 1 to 9 and overlaps 'e', forcing one single partition.",
            },
        ],
        "constraints": [
            "1 <= len(s) <= 500",
            "`s` consists of lowercase English letters.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def partitionLabels(self, s: str) -> list[int]:\n"
            "        pass\n"
        ),
        "method_name": "partitionLabels",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Three partitions", "input": ["ababcbacadefegdehijhklij"], "expected": [9, 7, 8]},
            {"name": "Single overlapping partition", "input": ["eccbbbbdec"], "expected": [10]},
        ],
        "hidden_tests": [
            {"name": "Single character", "input": ["z"], "expected": [1]},
            {"name": "All distinct characters", "input": ["abcdef"], "expected": [1, 1, 1, 1, 1, 1]},
            {"name": "All identical characters", "input": ["aaaaa"], "expected": [5]},
            {"name": "First and last char identical forces single block", "input": ["abcdeaf"], "expected": [6, 1]},
            {"name": "Nested intervals", "input": ["abccba"], "expected": [6]},
            {"name": "Multiple two-char pairs", "input": ["aabbcc"], "expected": [2, 2, 2]},
        ],
        "hints": [
            "Every letter appearing inside a partition forces that partition to extend at least to the letter's **last** occurrence in `s`.",
            "Precompute `last = {ch: i for i, ch in enumerate(s)}` in one pass.",
            "Scan `i, ch in enumerate(s)` keeping `start` and `end = max(end, last[ch])`. Whenever `i == end`, emit `end - start + 1` and set `start = i + 1`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def partitionLabels(self, s: str) -> list[int]:\n"
                "        last = {ch: i for i, ch in enumerate(s)}\n"
                "        res: list[int] = []\n"
                "        start = 0\n"
                "        end = 0\n"
                "        for i, ch in enumerate(s):\n"
                "            if last[ch] > end:\n"
                "                end = last[ch]\n"
                "            if i == end:\n"
                "                res.append(end - start + 1)\n"
                "                start = i + 1\n"
                "        return res\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(1)",
            "explanation": (
                "Recording the last index of each of the 26 letters takes O(1) space. Cutting greedily "
                "the first moment the scan cursor `i` catches up to `end` yields the maximum number of "
                "valid partitions in O(n) time."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #129 Valid Parenthesis String
    # ------------------------------------------------------------------
    {
        "id": 129,
        "slug": "valid-parenthesis-string",
        "title": "Valid Parenthesis String",
        "act_slug": "greedy",
        "order": 8,
        "difficulty": "Medium",
        "pattern_tags": ["Greedy", "String", "Range Invariant"],
        "statement": (
            "Given a string `s` containing only `'('`, `')'`, and `'*'`, return `True` if `s` is "
            "**valid**.\n\n"
            "Rules for validity:\n"
            "- Every `'('` must have a matching `')'` to its right, and every `')'` must have a matching `'('` to its left.\n"
            "- Each wildcard `'*'` may be treated as a single `'('`, a single `')'`, or an empty string `\"\"`."
        ),
        "examples": [
            {
                "input": 's = "()"',
                "output": "True",
                "explanation": "Balanced parentheses with no wildcards.",
            },
            {
                "input": 's = "(*)"',
                "output": "True",
                "explanation": "Treat '*' as empty string.",
            },
            {
                "input": 's = "(*))"',
                "output": "True",
                "explanation": "Treat '*' as '(' to form \"(())\".",
            },
        ],
        "constraints": [
            "1 <= len(s) <= 100",
            "`s[i]` is `'('`, `')'`, or `'*'`.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def checkValidString(self, s: str) -> bool:\n"
            "        pass\n"
        ),
        "method_name": "checkValidString",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Simple pair", "input": ["()"], "expected": True},
            {"name": "Wildcard as empty", "input": ["(*)"], "expected": True},
            {"name": "Wildcard as open paren", "input": ["(*))"], "expected": True},
        ],
        "hidden_tests": [
            {"name": "Single wildcard valid", "input": ["*"], "expected": True},
            {"name": "Leading close fails immediately", "input": [")("], "expected": False},
            {"name": "Wildcard before unmatched open cannot close it", "input": ["*("], "expected": False},
            {"name": "Unmatched open at end", "input": ["(()*"], "expected": True},
            {"name": "Too many closes even with wildcards", "input": ["(*)))"], "expected": False},
            {"name": "Long complex balanced wildcard string", "input": ["(((((*(()((((*((**(((()()*)()()()*((((**)())*)*)))))))(())(()))())((*()()(((()((()*(())*(()**)()(())"], "expected": False},
            {"name": "Nested stars acting both ways", "input": ["(**((**))**)"], "expected": True},
        ],
        "hints": [
            "Because each `'*'` can shift the open-parenthesis balance by `-1`, `0`, or `+1`, the set of possible valid open counts after any prefix is always a contiguous integer range `[lo, hi]`.",
            "On `'('`: increment both `lo` and `hi`. On `')'`: decrement both `lo` and `hi`. On `'*'`: `lo -= 1` and `hi += 1`.",
            "After each character, if `hi < 0` return `False` (too many `')'` even in best case), and clamp `lo = max(lo, 0)` (negative open counts are invalid branches). At the end return `lo == 0`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def checkValidString(self, s: str) -> bool:\n"
                "        lo = hi = 0\n"
                "        for ch in s:\n"
                "            if ch == '(':\n"
                "                lo += 1\n"
                "                hi += 1\n"
                "            elif ch == ')':\n"
                "                lo -= 1\n"
                "                hi -= 1\n"
                "            else:\n"
                "                lo -= 1\n"
                "                hi += 1\n"
                "            if hi < 0:\n"
                "                return False\n"
                "            if lo < 0:\n"
                "                lo = 0\n"
                "        return lo == 0\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(1)",
            "explanation": (
                "Tracking the minimum (`lo`) and maximum (`hi`) feasible unmatched `'('` counts captures "
                "all wildcard choices simultaneously. Pruning negative branches (`lo = max(lo, 0)`) and "
                "failing if `hi < 0` validates the string in O(n) time and O(1) space."
            ),
        },
    },
]
