from __future__ import annotations

from typing import Any

PROBLEMS: list[dict[str, Any]] = [
    # ------------------------------------------------------------------
    # #130 Insert Interval
    # ------------------------------------------------------------------
    {
        "id": 130,
        "slug": "insert-interval",
        "title": "Insert Interval",
        "act_slug": "intervals",
        "order": 1,
        "difficulty": "Medium",
        "pattern_tags": ["Intervals", "Linear Scan"],
        "statement": (
            "You are given an array of non-overlapping `intervals` where `intervals[i] = [start_i, end_i]` "
            "is sorted in ascending order by `start_i`. You are also given an interval `newInterval = [start, end]`.\n\n"
            "Insert `newInterval` into `intervals` such that `intervals` remains sorted in ascending order "
            "by `start_i` and has no overlapping intervals (merging overlapping intervals if necessary).\n\n"
            "Return the resulting list of intervals."
        ),
        "examples": [
            {
                "input": "intervals = [[1, 3], [6, 9]], newInterval = [2, 5]",
                "output": "[[1, 5], [6, 9]]",
                "explanation": "[2, 5] overlaps [1, 3] and merges into [1, 5].",
            },
            {
                "input": "intervals = [[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], newInterval = [4, 8]",
                "output": "[[1, 2], [3, 10], [12, 16]]",
                "explanation": "[4, 8] overlaps [3, 5], [6, 7], and [8, 10], merging into [3, 10].",
            },
        ],
        "constraints": [
            "0 <= len(intervals) <= 10^4",
            "len(intervals[i]) == len(newInterval) == 2",
            "0 <= start <= end <= 10^5",
            "`intervals` is sorted by `start_i` in ascending order and non-overlapping.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:\n"
            "        pass\n"
        ),
        "method_name": "insert",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Merge with first interval", "input": [[[1, 3], [6, 9]], [2, 5]], "expected": [[1, 5], [6, 9]]},
            {
                "name": "Bridge multiple intervals",
                "input": [[[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8]],
                "expected": [[1, 2], [3, 10], [12, 16]],
            },
        ],
        "hidden_tests": [
            {"name": "Empty intervals list", "input": [[], [5, 7]], "expected": [[5, 7]]},
            {"name": "Insert strictly before all", "input": [[[3, 5], [8, 10]], [1, 2]], "expected": [[1, 2], [3, 5], [8, 10]]},
            {"name": "Insert strictly after all", "input": [[[1, 2], [3, 5]], [7, 9]], "expected": [[1, 2], [3, 5], [7, 9]]},
            {"name": "Contained inside existing interval", "input": [[[1, 10]], [3, 5]], "expected": [[1, 10]]},
            {"name": "Swallows all existing intervals", "input": [[[2, 3], [5, 7], [8, 9]], [0, 12]], "expected": [[0, 12]]},
            {"name": "Touching endpoints merge", "input": [[[1, 2], [4, 5]], [2, 4]], "expected": [[1, 5]]},
        ],
        "hints": [
            "Because `intervals` is already sorted and disjoint, you do not need to sort—handle it in one O(n) pass split into three phases.",
            "Phase 1: append all intervals completely before `newInterval` (`iv[1] < new_start`). Phase 2: while `iv[0] <= new_end`, expand `[new_start, new_end]` using `min` and `max`.",
            "Append the merged `[new_start, new_end]`, then Phase 3: append all remaining intervals.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:\n"
                "        res: list[list[int]] = []\n"
                "        n = len(intervals)\n"
                "        i = 0\n"
                "        new_start, new_end = newInterval\n"
                "\n"
                "        while i < n and intervals[i][1] < new_start:\n"
                "            res.append(intervals[i])\n"
                "            i += 1\n"
                "\n"
                "        while i < n and intervals[i][0] <= new_end:\n"
                "            new_start = min(new_start, intervals[i][0])\n"
                "            new_end = max(new_end, intervals[i][1])\n"
                "            i += 1\n"
                "        res.append([new_start, new_end])\n"
                "\n"
                "        res.extend(intervals[i:])\n"
                "        return res\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(n)",
            "explanation": (
                "Three sequential linear phases copy non-overlapping prefix intervals, coalesce every "
                "interval overlapping `newInterval`, and append the untouched suffix in O(n) time."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #131 Merge Intervals
    # ------------------------------------------------------------------
    {
        "id": 131,
        "slug": "merge-intervals",
        "title": "Merge Intervals",
        "act_slug": "intervals",
        "order": 2,
        "difficulty": "Medium",
        "pattern_tags": ["Intervals", "Sorting"],
        "statement": (
            "Given an array of `intervals` where `intervals[i] = [start_i, end_i]`, merge all "
            "overlapping intervals and return an array of the **non-overlapping intervals** that cover "
            "all the intervals in the input."
        ),
        "examples": [
            {
                "input": "intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]",
                "output": "[[1, 6], [8, 10], [15, 18]]",
                "explanation": "[1, 3] and [2, 6] overlap and merge into [1, 6].",
            },
            {
                "input": "intervals = [[1, 4], [4, 5]]",
                "output": "[[1, 5]]",
                "explanation": "Intervals touching at endpoint 4 are considered overlapping.",
            },
        ],
        "constraints": [
            "1 <= len(intervals) <= 10^4",
            "len(intervals[i]) == 2",
            "0 <= start_i <= end_i <= 10^4",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def merge(self, intervals: list[list[int]]) -> list[list[int]]:\n"
            "        pass\n"
        ),
        "method_name": "merge",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {
                "name": "Standard overlapping intervals",
                "input": [[[1, 3], [2, 6], [8, 10], [15, 18]]],
                "expected": [[1, 6], [8, 10], [15, 18]],
            },
            {"name": "Touching endpoints merge", "input": [[[1, 4], [4, 5]]], "expected": [[1, 5]]},
        ],
        "hidden_tests": [
            {"name": "Single interval", "input": [[[3, 7]]], "expected": [[3, 7]]},
            {"name": "Unsorted input", "input": [[[5, 8], [1, 3], [2, 6]]], "expected": [[1, 8]]},
            {"name": "Nested shorter interval inside longer", "input": [[[1, 10], [2, 5], [6, 8]]], "expected": [[1, 10]]},
            {"name": "Zero-length point intervals", "input": [[[0, 0], [0, 0], [1, 1]]], "expected": [[0, 0], [1, 1]]},
            {"name": "All disjoint intervals", "input": [[[7, 8], [1, 2], [4, 5]]], "expected": [[1, 2], [4, 5], [7, 8]]},
            {"name": "Chain merge across reversed input", "input": [[[4, 6], [2, 4], [0, 2]]], "expected": [[0, 6]]},
        ],
        "hints": [
            "Sort `intervals` by their start time `iv[0]` so any two intervals that can overlap appear adjacent during a left-to-right sweep.",
            "Maintain `merged`; if `merged` is empty or `start > merged[-1][1]`, append `[start, end]`.",
            "Otherwise extend `merged[-1][1] = max(merged[-1][1], end)` (be sure to use `max`, not overwrite, in case the incoming interval is nested inside `merged[-1]`).",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def merge(self, intervals: list[list[int]]) -> list[list[int]]:\n"
                "        intervals.sort(key=lambda iv: iv[0])\n"
                "        merged: list[list[int]] = []\n"
                "        for start, end in intervals:\n"
                "            if not merged or start > merged[-1][1]:\n"
                "                merged.append([start, end])\n"
                "            elif end > merged[-1][1]:\n"
                "                merged[-1][1] = end\n"
                "        return merged\n"
            ),
            "time_complexity": "O(n log n)",
            "space_complexity": "O(n)",
            "explanation": (
                "Sorting by start coordinate guarantees that if an interval does not overlap `merged[-1]`, "
                "it cannot overlap any earlier interval either. Each overlap extends the active right "
                "endpoint with `max` in O(n log n) total time."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #132 Non-overlapping Intervals
    # ------------------------------------------------------------------
    {
        "id": 132,
        "slug": "non-overlapping-intervals",
        "title": "Non-overlapping Intervals",
        "act_slug": "intervals",
        "order": 3,
        "difficulty": "Medium",
        "pattern_tags": ["Intervals", "Greedy", "Sorting"],
        "statement": (
            "Given an array of `intervals` where `intervals[i] = [start_i, end_i]`, return the "
            "**minimum number of intervals you need to remove** to make the rest of the intervals "
            "non-overlapping.\n\n"
            "Intervals that only touch at a single point (such as `[1, 2]` and `[2, 3]`) are "
            "considered **non-overlapping**."
        ),
        "examples": [
            {
                "input": "intervals = [[1, 2], [2, 3], [3, 4], [1, 3]]",
                "output": "1",
                "explanation": "Removing [1, 3] leaves three non-overlapping intervals.",
            },
            {
                "input": "intervals = [[1, 2], [1, 2], [1, 2]]",
                "output": "2",
                "explanation": "Two of the three identical intervals must be removed.",
            },
            {
                "input": "intervals = [[1, 2], [2, 3]]",
                "output": "0",
                "explanation": "Touching endpoints do not overlap, so zero removals are needed.",
            },
        ],
        "constraints": [
            "1 <= len(intervals) <= 10^5",
            "len(intervals[i]) == 2",
            "-5 * 10^4 <= start_i < end_i <= 5 * 10^4",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:\n"
            "        pass\n"
        ),
        "method_name": "eraseOverlapIntervals",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Remove one spanning interval", "input": [[[1, 2], [2, 3], [3, 4], [1, 3]]], "expected": 1},
            {"name": "Identical intervals", "input": [[[1, 2], [1, 2], [1, 2]]], "expected": 2},
            {"name": "Touching endpoints allowed", "input": [[[1, 2], [2, 3]]], "expected": 0},
        ],
        "hidden_tests": [
            {"name": "Single interval", "input": [[[0, 5]]], "expected": 0},
            {"name": "Negative coordinates", "input": [[[-10, -5], [-8, -2], [-5, 0], [-2, 3]]], "expected": 2},
            {"name": "Long outer interval wraps many short ones", "input": [[[1, 100], [11, 22], [1, 11], [2, 12]]], "expected": 2},
            {"name": "Unsorted chain all non-overlapping", "input": [[[5, 7], [1, 3], [3, 5], [7, 9]]], "expected": 0},
            {"name": "All overlap at single point", "input": [[[0, 10], [1, 9], [2, 8], [3, 7]]], "expected": 3},
        ],
        "hints": [
            "Minimizing removals is equivalent to maximizing the number of mutually non-overlapping intervals (classic activity selection).",
            "Sort intervals by end time `iv[1]` (or by start time and keep the smaller end on conflict): always preferring the interval that finishes earliest leaves maximum space for future intervals.",
            "After sorting by `end`, track `prev_end = intervals[0][1]`. For each subsequent `[start, end]`, if `start < prev_end` increment `removals`, else advance `prev_end = end`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:\n"
                "        intervals.sort(key=lambda iv: iv[1])\n"
                "        removals = 0\n"
                "        prev_end = intervals[0][1]\n"
                "        for start, end in intervals[1:]:\n"
                "            if start < prev_end:\n"
                "                removals += 1\n"
                "            else:\n"
                "                prev_end = end\n"
                "        return removals\n"
            ),
            "time_complexity": "O(n log n)",
            "space_complexity": "O(1) aux (sort space O(n))",
            "explanation": (
                "Sorting by right endpoint ensures the first non-overlapping interval we encounter "
                "always ends earliest, maximizing remaining timeline capacity by the greedy exchange "
                "argument."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #133 Meeting Rooms
    # ------------------------------------------------------------------
    {
        "id": 133,
        "slug": "meeting-rooms",
        "title": "Meeting Rooms",
        "act_slug": "intervals",
        "order": 4,
        "difficulty": "Easy",
        "pattern_tags": ["Intervals", "Sorting"],
        "statement": (
            "Given an array of meeting time `intervals` where `intervals[i] = [start_i, end_i]`, "
            "determine if a single person can attend **all** meetings without any overlap.\n\n"
            "Note: a meeting ending at time `t` and another starting at time `t` do **not** conflict."
        ),
        "examples": [
            {
                "input": "intervals = [[0, 30], [5, 10], [15, 20]]",
                "output": "False",
                "explanation": "Meeting [0, 30] overlaps both [5, 10] and [15, 20].",
            },
            {
                "input": "intervals = [[7, 10], [2, 4]]",
                "output": "True",
                "explanation": "After sorting: [2, 4] ends before [7, 10] begins.",
            },
        ],
        "constraints": [
            "0 <= len(intervals) <= 10^4",
            "len(intervals[i]) == 2",
            "0 <= start_i < end_i <= 10^6",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def canAttendMeetings(self, intervals: list[list[int]]) -> bool:\n"
            "        pass\n"
        ),
        "method_name": "canAttendMeetings",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Overlapping meetings", "input": [[[0, 30], [5, 10], [15, 20]]], "expected": False},
            {"name": "Disjoint unsorted meetings", "input": [[[7, 10], [2, 4]]], "expected": True},
        ],
        "hidden_tests": [
            {"name": "No meetings", "input": [[]], "expected": True},
            {"name": "Single meeting", "input": [[[10, 20]]], "expected": True},
            {"name": "Back-to-back touching meetings allowed", "input": [[[1, 5], [5, 8], [8, 12]]], "expected": True},
            {"name": "Identical meetings conflict", "input": [[[4, 6], [4, 6]]], "expected": False},
            {"name": "Conflict only at end after sorting", "input": [[[1, 2], [3, 4], [5, 9], [8, 10]]], "expected": False},
            {"name": "Reverse-sorted non-overlapping", "input": [[[20, 25], [10, 15], [0, 5]]], "expected": True},
        ],
        "hints": [
            "Two meetings conflict if and only if, after sorting by start time, some meeting starts strictly before the previous meeting ends.",
            "Sort `intervals` by `iv[0]`.",
            "Scan adjacent pairs `i = 1..len(intervals) - 1`: if `intervals[i][0] < intervals[i - 1][1]`, return `False`; otherwise return `True`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def canAttendMeetings(self, intervals: list[list[int]]) -> bool:\n"
                "        intervals.sort(key=lambda iv: iv[0])\n"
                "        for i in range(1, len(intervals)):\n"
                "            if intervals[i][0] < intervals[i - 1][1]:\n"
                "                return False\n"
                "        return True\n"
            ),
            "time_complexity": "O(n log n)",
            "space_complexity": "O(1) aux (sort space O(n))",
            "explanation": (
                "Sorting by start time ensures any overlap manifests between consecutive meetings. "
                "Checking strict inequality `start < prev_end` permits back-to-back meetings."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #134 Meeting Rooms II
    # ------------------------------------------------------------------
    {
        "id": 134,
        "slug": "meeting-rooms-ii",
        "title": "Meeting Rooms II",
        "act_slug": "intervals",
        "order": 5,
        "difficulty": "Medium",
        "pattern_tags": ["Intervals", "Sweep Line", "Heap / Priority Queue"],
        "statement": (
            "Given an array of meeting time `intervals` where `intervals[i] = [start_i, end_i]`, "
            "return the **minimum number of conference rooms** required so that every meeting can "
            "be held without conflict.\n\n"
            "If one meeting ends at time `t` and another starts at time `t`, they may reuse the same room."
        ),
        "examples": [
            {
                "input": "intervals = [[0, 30], [5, 10], [15, 20]]",
                "output": "2",
                "explanation": "Room 1 holds [0, 30]; Room 2 holds [5, 10] and then [15, 20].",
            },
            {
                "input": "intervals = [[7, 10], [2, 4]]",
                "output": "1",
                "explanation": "Meetings do not overlap, so 1 room suffices.",
            },
        ],
        "constraints": [
            "0 <= len(intervals) <= 10^4",
            "len(intervals[i]) == 2",
            "0 <= start_i < end_i <= 10^6",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def minMeetingRooms(self, intervals: list[list[int]]) -> int:\n"
            "        pass\n"
        ),
        "method_name": "minMeetingRooms",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Two rooms needed", "input": [[[0, 30], [5, 10], [15, 20]]], "expected": 2},
            {"name": "One room suffices", "input": [[[7, 10], [2, 4]]], "expected": 1},
        ],
        "hidden_tests": [
            {"name": "No meetings", "input": [[]], "expected": 0},
            {"name": "Back-to-back reuse needs 1 room", "input": [[[1, 5], [5, 10], [10, 15]]], "expected": 1},
            {"name": "All overlap concurrently", "input": [[[1, 10], [2, 9], [3, 8], [4, 7]]], "expected": 4},
            {"name": "Same start and end times", "input": [[[2, 5], [2, 5], [2, 5]]], "expected": 3},
            {"name": "Peak concurrency in middle", "input": [[[1, 4], [2, 5], [3, 6], [6, 9], [7, 10]]], "expected": 3},
            {"name": "End equals next start across multiple rooms", "input": [[[0, 5], [0, 5], [5, 10], [5, 10]]], "expected": 2},
        ],
        "hints": [
            "The minimum number of rooms equals the maximum number of meetings active simultaneously at any instant.",
            "Sweep-line method: sort all `starts` and all `ends` independently. Walk two pointers `s` and `e`.",
            "Whenever `starts[s] < ends[e]`, a new meeting starts before the earliest active one finishes (`active += 1; s += 1`); otherwise a room frees up (`active -= 1; e += 1`). Track `max(active)`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def minMeetingRooms(self, intervals: list[list[int]]) -> int:\n"
                "        if not intervals:\n"
                "            return 0\n"
                "        starts = sorted(iv[0] for iv in intervals)\n"
                "        ends = sorted(iv[1] for iv in intervals)\n"
                "        e = 0\n"
                "        active = 0\n"
                "        best = 0\n"
                "        for s in starts:\n"
                "            while ends[e] <= s:\n"
                "                active -= 1\n"
                "                e += 1\n"
                "            active += 1\n"
                "            if active > best:\n"
                "                best = active\n"
                "        return best\n"
            ),
            "time_complexity": "O(n log n)",
            "space_complexity": "O(n)",
            "explanation": (
                "Separating and sorting start and end timestamps lets a two-pointer sweep free every "
                "meeting ending at or before `s` before occupying a room for `s`, recording the exact "
                "peak concurrency in O(n log n) time."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #135 Minimum Interval to Include Each Query
    # ------------------------------------------------------------------
    {
        "id": 135,
        "slug": "minimum-interval-to-include-each-query",
        "title": "Minimum Interval to Include Each Query",
        "act_slug": "intervals",
        "order": 6,
        "difficulty": "Hard",
        "pattern_tags": ["Intervals", "Offline Queries", "Heap / Priority Queue", "Sorting"],
        "statement": (
            "You are given a 2-D integer array `intervals` where `intervals[i] = [left_i, right_i]` "
            "represents a closed interval of size `right_i - left_i + 1`, and an integer array `queries`.\n\n"
            "The answer to the `j`-th query is the **size of the smallest interval** `i` such that "
            "`left_i <= queries[j] <= right_i`. If no such interval exists, the answer is `-1`.\n\n"
            "Return an array containing the answers to all queries in their original order."
        ),
        "examples": [
            {
                "input": "intervals = [[1,4],[2,4],[3,6],[4,4]], queries = [2,3,4,5]",
                "output": "[3, 3, 1, 4]",
                "explanation": "Query 2 -> [2,4] (size 3); Query 3 -> [2,4] (size 3); Query 4 -> [4,4] (size 1); Query 5 -> [3,6] (size 4).",
            },
            {
                "input": "intervals = [[2,3],[2,5],[1,8],[20,25]], queries = [2,19,5,22]",
                "output": "[2, -1, 4, 6]",
                "explanation": "Query 19 lies outside every interval and returns -1.",
            },
        ],
        "constraints": [
            "1 <= len(intervals) <= 10^5",
            "1 <= len(queries) <= 10^5",
            "len(intervals[i]) == 2",
            "1 <= left_i <= right_i <= 10^7",
            "1 <= queries[j] <= 10^7",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def minInterval(self, intervals: list[list[int]], queries: list[int]) -> list[int]:\n"
            "        pass\n"
        ),
        "method_name": "minInterval",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {
                "name": "Shrinking point interval wins at 4",
                "input": [[[1, 4], [2, 4], [3, 6], [4, 4]], [2, 3, 4, 5]],
                "expected": [3, 3, 1, 4],
            },
            {
                "name": "Includes miss returning -1",
                "input": [[[2, 3], [2, 5], [1, 8], [20, 25]], [2, 19, 5, 22]],
                "expected": [2, -1, 4, 6],
            },
        ],
        "hidden_tests": [
            {"name": "Duplicate queries preserve order", "input": [[[1, 5], [2, 3]], [3, 1, 3, 6, 2]], "expected": [2, 5, 2, -1, 2]},
            {"name": "No query hits any interval", "input": [[[10, 20], [30, 40]], [5, 25, 45]], "expected": [-1, -1, -1]},
            {"name": "Single-point interval boundary match", "input": [[[7, 7]], [6, 7, 8]], "expected": [-1, 1, -1]},
            {"name": "Unsorted intervals and unsorted queries", "input": [[[10, 15], [1, 100], [5, 7]], [12, 6, 99, 1]], "expected": [6, 3, 100, 100]},
            {"name": "Expired short interval lazily popped", "input": [[[1, 2], [1, 10], [4, 6]], [2, 3, 5]], "expected": [2, 10, 3]},
        ],
        "hints": [
            "Answering queries in arbitrary order takes O(n * q). Sort both `intervals` by `left` and the queries (retaining original indices) in ascending order.",
            "As query `q` increases monotonically, push every interval with `left <= q` into a min-heap keyed by `(right - left + 1, right)`.",
            "Before answering `q`, lazily pop heap entries whose `right < q` (they can never cover `q` or any larger future query). The heap root gives the minimum size, or `-1` if empty.",
        ],
        "solution": {
            "code": (
                "import heapq\n"
                "\n"
                "class Solution:\n"
                "    def minInterval(self, intervals: list[list[int]], queries: list[int]) -> list[int]:\n"
                "        intervals.sort(key=lambda iv: iv[0])\n"
                "        indexed_queries = sorted(enumerate(queries), key=lambda pair: pair[1])\n"
                "        res = [-1] * len(queries)\n"
                "        heap: list[tuple[int, int]] = []\n"
                "        i = 0\n"
                "        n = len(intervals)\n"
                "\n"
                "        for orig_idx, q in indexed_queries:\n"
                "            while i < n and intervals[i][0] <= q:\n"
                "                l, r = intervals[i]\n"
                "                heapq.heappush(heap, (r - l + 1, r))\n"
                "                i += 1\n"
                "            while heap and heap[0][1] < q:\n"
                "                heapq.heappop(heap)\n"
                "            if heap:\n"
                "                res[orig_idx] = heap[0][0]\n"
                "        return res\n"
            ),
            "time_complexity": "O((n + q) log n + q log q)",
            "space_complexity": "O(n + q)",
            "explanation": (
                "Processing sorted queries offline guarantees each interval enters and exits the min-heap "
                "at most once. Lazy expiration pops intervals whose right endpoint lies strictly left of "
                "`q`, leaving the smallest covering interval at `heap[0]`."
            ),
        },
    },
]
