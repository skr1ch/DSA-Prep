from __future__ import annotations

from typing import Any

ACTS_META: list[dict[str, Any]] = [
    # ------------------------------------------------------------------
    # Act 1: Arrays & Hashing
    # ------------------------------------------------------------------
    {
        "order": 1,
        "slug": "arrays-hashing",
        "title": "Arrays & Hashing",
        "short_title": "Arrays & Hash",
        "expected_count": 9,
        "prerequisites": [],
        "sprint_day": 1,
        "briefing": {
            "mental_model": (
                "Trading O(n) space for O(1) hash lookup collapses nested O(n^2) membership or complement "
                "scans into a single linear pass. Whenever element identity, frequency, or canonical "
                "equivalence class matters more than sorted order, project each item into a hashable key "
                "(value, frequency tuple, or prefix sum) and query prior state in O(1).\n\n"
                "Invariant: at index i, the hash table stores the exact summary of elements in [0..i-1], "
                "so checking complement/duplicate before inserting guarantees no self-pairing."
            ),
            "triggers": [
                {
                    "signal": "Find a pair summing to target or detect duplicates in unsorted input",
                    "reach_for": "Single-pass hash map (value -> index) or hash set",
                },
                {
                    "signal": "Group strings or sequences by anagram / equivalence class",
                    "reach_for": "defaultdict(list) keyed by 26-letter frequency tuple",
                },
                {
                    "signal": "Top-k frequent items without O(n log n) full sort",
                    "reach_for": "Frequency Counter + bucket array indexed by count (0..n)",
                },
                {
                    "signal": "Subarray/product queries excluding self without division",
                    "reach_for": "Prefix pass left-to-right multiplied by suffix pass right-to-left",
                },
                {
                    "signal": "Longest consecutive value run in O(n) on unsorted array",
                    "reach_for": "Hash set; only start counting when (x - 1) is absent",
                },
            ],
            "template": (
                "from collections import defaultdict\n"
                "\n"
                "def two_sum_pattern(nums: list[int], target: int) -> list[int]:\n"
                "    # Invariant: seen maps every prior value nums[j] (j < i) to its index j\n"
                "    seen: dict[int, int] = {}\n"
                "    for i, x in enumerate(nums):\n"
                "        need = target - x\n"
                "        if need in seen:\n"
                "            return [seen[need], i]\n"
                "        seen[x] = i\n"
                "    return []\n"
                "\n"
                "def group_by_signature(words: list[str]) -> list[list[str]]:\n"
                "    groups: defaultdict[tuple[int, ...], list[str]] = defaultdict(list)\n"
                "    for w in words:\n"
                "        counts = [0] * 26\n"
                "        for ch in w:\n"
                "            counts[ord(ch) - ord('a')] += 1\n"
                "        groups[tuple(counts)].append(w)\n"
                "    return list(groups.values())\n"
            ),
            "complexity_table": [
                {"operation": "Hash lookup / insert (dict, set)", "time": "O(1) avg", "space": "O(n)", "note": "Amortized; requires hashable keys"},
                {"operation": "Frequency counting (Counter)", "time": "O(n)", "space": "O(k)", "note": "k = distinct elements"},
                {"operation": "Bucket sort by frequency", "time": "O(n)", "space": "O(n)", "note": "Beats O(n log k) heap for Top-K Frequent"},
                {"operation": "Prefix / suffix array pass", "time": "O(n)", "space": "O(1) aux", "note": "Write prefix into output, sweep suffix scalar"},
            ],
            "traps": [
                "Inserting nums[i] into the hash map before checking for target - nums[i], causing an element to pair with itself.",
                "Using a mutable list (e.g. [0]*26) as a dict key instead of converting to tuple(counts).",
                "Iterating over the original array with duplicates in Longest Consecutive Sequence instead of iterating over the deduplicated set.",
                "Using division in Product of Array Except Self and crashing on single or multiple zeros.",
            ],
        },
        "boss_quiz": [
            {
                "id": "arrays-hashing-q1",
                "scenario": (
                    "Given 100,000 lowercase strings of length <= 50, group all anagrams together. "
                    "You want optimal asymptotic runtime without sorting every string."
                ),
                "options": [
                    "Sort every string and group in a hash map in O(n * m log m)",
                    "Map each string to a 26-int frequency tuple key in a defaultdict(list) in O(n * m)",
                    "Compare every pair of Counter objects in O(n^2 * m)",
                    "Store sorted characters inside a balanced binary search tree in O(n log n)",
                ],
                "correct_index": 1,
                "explanation": "A fixed 26-count tuple signature builds in O(m) per string and hashes in O(1), yielding O(n * m) total time.",
            },
            {
                "id": "arrays-hashing-q2",
                "scenario": (
                    "You must return the k most frequent integers from an unsorted array of length n "
                    "strictly faster than O(n log n) worst-case time."
                ),
                "options": [
                    "Count frequencies in a Counter, then bucket elements by frequency into an array of size n + 1 in O(n)",
                    "Sort the array and scan runs in O(n log n)",
                    "Insert all pairs into a sorted list using bisect.insort in O(n^2)",
                    "Use two pointers from both ends after computing prefix sums in O(n)",
                ],
                "correct_index": 0,
                "explanation": "Frequencies are bounded by 1..n, so bucket-indexing counts and scanning from bucket n down to 1 runs in O(n) time.",
            },
            {
                "id": "arrays-hashing-q3",
                "scenario": (
                    "Given an unsorted array of integers, find the length of the longest sequence of "
                    "consecutive integers (x, x+1, x+2, ...) in strict O(n) time."
                ),
                "options": [
                    "Sort the array and track the longest contiguous run in O(n log n)",
                    "Build a min-heap and pop elements sequentially in O(n log n)",
                    "Run sliding window over indices tracking max - min == r - l in O(n)",
                    "Insert all numbers into a hash set and only expand upward from numbers x where (x - 1) is not in the set in O(n)",
                ],
                "correct_index": 3,
                "explanation": "Expanding only from sequence starts (x - 1 not in set) ensures each distinct element is visited at most twice, giving O(n) time.",
            },
        ],
    },
    # ------------------------------------------------------------------
    # Act 2: Two Pointers
    # ------------------------------------------------------------------
    {
        "order": 2,
        "slug": "two-pointers",
        "title": "Two Pointers",
        "short_title": "Two Pointers",
        "expected_count": 5,
        "prerequisites": ["arrays-hashing"],
        "sprint_day": 1,
        "briefing": {
            "mental_model": (
                "Two pointers exploit monotonicity (sorted order, symmetry, or a limiting boundary) to "
                "eliminate an entire row or column of the pair search space in O(1) per step. Instead of "
                "testing all O(n^2) pairs (l, r), moving the bottleneck pointer guarantees you never skip "
                "the optimal solution.\n\n"
                "Invariant: every index outside [l..r] has already been proven either strictly suboptimal "
                "or fully accounted for."
            ),
            "triggers": [
                {
                    "signal": "Input array is sorted (or sorting is allowed) and you need pairs/triplets with target sum",
                    "reach_for": "Converging left/right pointers (sort first for 3Sum, skip duplicate values)",
                },
                {
                    "signal": "Check symmetry / palindrome ignoring punctuation in O(1) extra space",
                    "reach_for": "Converging l, r pointers skipping non-alphanumeric chars",
                },
                {
                    "signal": "Maximize area or trapped volume bounded by min(height[l], height[r])",
                    "reach_for": "Move the shorter boundary inward; moving the taller boundary can never raise min height",
                },
                {
                    "signal": "In-place array compaction or partitioning without extra memory",
                    "reach_for": "Same-direction slow (write) / fast (read) pointers",
                },
            ],
            "template": (
                "def converging_two_sum(sorted_nums: list[int], target: int) -> list[int]:\n"
                "    # Invariant: any valid pair must lie within closed interval [l, r]\n"
                "    l, r = 0, len(sorted_nums) - 1\n"
                "    while l < r:\n"
                "        cur = sorted_nums[l] + sorted_nums[r]\n"
                "        if cur < target:\n"
                "            l += 1\n"
                "        elif cur > target:\n"
                "            r -= 1\n"
                "        else:\n"
                "            return [l, r]\n"
                "    return []\n"
            ),
            "complexity_table": [
                {"operation": "Converging scan on sorted array", "time": "O(n)", "space": "O(1)", "note": "Each step shrinks r - l by 1"},
                {"operation": "3Sum (sort + inner two pointers)", "time": "O(n^2)", "space": "O(1) aux", "note": "Sort O(n log n) dominated by O(n^2)"},
                {"operation": "Trapping Rain Water (two-pointer)", "time": "O(n)", "space": "O(1)", "note": "Tracks running left_max and right_max"},
            ],
            "traps": [
                "Using `while l <= r` when two distinct indices are required, accidentally pairing an element with itself.",
                "Forgetting to skip duplicate values in 3Sum for BOTH the outer index `i` and inner pointer `l` after finding a match.",
                "In Trapping Rain Water, forgetting to update `left_max` / `right_max` before computing `left_max - height[l]`, yielding negative water.",
                "Failing to check `l < r` inside inner `while` loops that skip non-alphanumeric characters.",
            ],
        },
        "boss_quiz": [
            {
                "id": "two-pointers-q1",
                "scenario": (
                    "You are given n vertical lines of heights h[0..n-1] and must choose two lines that "
                    "maximize min(h[l], h[r]) * (r - l) in O(n) time and O(1) space."
                ),
                "options": [
                    "Sort heights descending and pick the top two heights",
                    "Start l=0, r=n-1 and advance whichever pointer has the larger height",
                    "Start l=0, r=n-1 and advance whichever pointer has the smaller height",
                    "Maintain a sliding window expanding r while area increases",
                ],
                "correct_index": 2,
                "explanation": "Width always decreases when moving inward; only moving the shorter wall can possibly increase min(h[l], h[r]).",
            },
            {
                "id": "two-pointers-q2",
                "scenario": (
                    "Given an unsorted array of n integers, find all unique triplets summing to 0 without "
                    "using a hash set of output tuples to deduplicate."
                ),
                "options": [
                    "Run three nested loops and check adjacency in O(n^3)",
                    "Sort the array, fix index i (skipping nums[i] == nums[i-1]), and run converging two pointers on (i+1..n-1) skipping equal l values in O(n^2)",
                    "Build a prefix sum array and binary search each pair in O(n^2 log n)",
                    "Use a monotonic stack to find sign transitions in O(n)",
                ],
                "correct_index": 1,
                "explanation": "Sorting groups identical values adjacently, allowing O(1) duplicate skipping on both outer and inner pointers in O(n^2) time.",
            },
            {
                "id": "two-pointers-q3",
                "scenario": (
                    "Compute total water trapped between elevation bars in O(n) time and O(1) extra space "
                    "(without allocating prefix-max and suffix-max arrays)."
                ),
                "options": [
                    "Converge l and r pointers maintaining running left_max and right_max, advancing the side with the smaller running max",
                    "Use a max-heap of bar heights and sweep from tallest to shortest",
                    "Sort bars by height and integrate differences between neighbors",
                    "Run binary search on the maximum water level",
                ],
                "correct_index": 0,
                "explanation": "When left_max <= right_max, water at l is strictly bounded by left_max regardless of unseen taller bars to the right, giving O(n) time and O(1) space.",
            },
        ],
    },
    # ------------------------------------------------------------------
    # Act 3: Stack
    # ------------------------------------------------------------------
    {
        "order": 3,
        "slug": "stack",
        "title": "Stack",
        "short_title": "Stack",
        "expected_count": 7,
        "prerequisites": ["arrays-hashing"],
        "sprint_day": 1,
        "briefing": {
            "mental_model": (
                "A stack resolves LIFO dependencies where the most recently opened context must close first "
                "(brackets, expressions, nested scopes) or where past unresolved elements wait for the first "
                "future element that dominates them (monotonic stack).\n\n"
                "Invariant (Monotonic Stack): elements remaining on the stack are strictly ordered (increasing "
                "or decreasing) and have not yet encountered their nearest dominating neighbor; each index "
                "enters and exits at most once -> amortized O(n)."
            ),
            "triggers": [
                {
                    "signal": "Nested delimiters, balanced parentheses, or postfix/infix expression evaluation",
                    "reach_for": "Plain list stack pushing open tokens or operands",
                },
                {
                    "signal": "Next greater / next warmer / previous smaller element for every index",
                    "reach_for": "Monotonic stack storing indices (pop when incoming breaks monotonicity)",
                },
                {
                    "signal": "Largest rectangle in histogram or bounded spans limited by smaller bars",
                    "reach_for": "Monotonic increasing stack recording (start_index, height) or sentinel 0 bar",
                },
                {
                    "signal": "O(1) getMin alongside push/pop",
                    "reach_for": "Dual stack (or stack of (val, current_min) tuples)",
                },
                {
                    "signal": "Agents moving along a line where faster items behind catch slower items ahead",
                    "reach_for": "Sort by position descending and track arrival times on a stack",
                },
            ],
            "template": (
                "def monotonic_next_greater(nums: list[int]) -> list[int]:\n"
                "    # Invariant: stack holds indices whose nums values are monotonically non-increasing\n"
                "    res = [-1] * len(nums)\n"
                "    stack: list[int] = []\n"
                "    for i, val in enumerate(nums):\n"
                "        while stack and nums[stack[-1]] < val:\n"
                "            idx = stack.pop()\n"
                "            res[idx] = val  # or (i - idx) for distance\n"
                "        stack.append(i)\n"
                "    return res\n"
            ),
            "complexity_table": [
                {"operation": "push / pop / peek (list)", "time": "O(1) amort", "space": "O(n)", "note": "Use list.append / list.pop / stack[-1]"},
                {"operation": "Monotonic stack sweep", "time": "O(n)", "space": "O(n)", "note": "Each element pushed once and popped at most once"},
                {"operation": "MinStack getMin", "time": "O(1)", "space": "O(n)", "note": "Track running min alongside each stack frame"},
            ],
            "traps": [
                "Peeking stack[-1] without checking `if stack:` first, causing IndexError on unmatched closing brackets.",
                "Subtracting operands in reversed order in RPN evaluation: pop `b` first, then `a`, and compute `a - b` or `int(a / b)`.",
                "Forgetting to drain remaining bars on the stack at the end of Largest Rectangle in Histogram (append a trailing height 0 or sweep to len(heights)).",
                "Using `//` instead of `int(a / b)` for negative division in Evaluate Reverse Polish Notation.",
            ],
        },
        "boss_quiz": [
            {
                "id": "stack-q1",
                "scenario": (
                    "For an array of n daily temperatures, return for each day how many days until a strictly "
                    "warmer day occurs, in O(n) worst-case time."
                ),
                "options": [
                    "Run binary search forward from each index",
                    "Maintain a min-heap of all seen temperatures and peek the root each day",
                    "Sort (temp, index) pairs and compute adjacent differences",
                    "Maintain a monotonic decreasing stack of indices; pop while current temp > temps[stack[-1]]",
                ],
                "correct_index": 3,
                "explanation": "Unresolved colder days wait on a decreasing stack; the first warmer day resolves all colder tops in O(n) amortized time.",
            },
            {
                "id": "stack-q2",
                "scenario": (
                    "Given histogram bar heights h[0..n-1] of unit width, find the area of the largest "
                    "axis-aligned rectangle completely inside the histogram in O(n) time."
                ),
                "options": [
                    "Converge two pointers from both ends advancing the shorter bar",
                    "Use sliding window tracking window minimum with a min-heap",
                    "Use a monotonic increasing stack of (start_idx, height); when a shorter bar arrives, pop taller bars and extend the incoming bar's start_idx backward",
                    "Apply 1-D dynamic programming on prefix minimums",
                ],
                "correct_index": 2,
                "explanation": "Popping taller bars determines their exact right boundary while propagating their leftmost valid start index to the shorter bar, running in O(n).",
            },
            {
                "id": "stack-q3",
                "scenario": (
                    "Design a stack supporting push, pop, top, and getMin all in strict O(1) time."
                ),
                "options": [
                    "Pair a list stack with a min-heap for getMin",
                    "Store (value, min_so_far) on the stack (or maintain a synchronized auxiliary min_stack)",
                    "Keep the stack sorted on every push using bisect.insort",
                    "Track a single scalar min_val and rescan the stack when min_val is popped",
                ],
                "correct_index": 1,
                "explanation": "Recording the prefix minimum with each pushed frame gives O(1) push, pop, top, and getMin with no rescan or log factor.",
            },
        ],
    },
    # ------------------------------------------------------------------
    # Act 4: Binary Search
    # ------------------------------------------------------------------
    {
        "order": 4,
        "slug": "binary-search",
        "title": "Binary Search",
        "short_title": "Binary Search",
        "expected_count": 7,
        "prerequisites": ["two-pointers"],
        "sprint_day": 2,
        "briefing": {
            "mental_model": (
                "Binary search is not limited to sorted arrays—it applies to **any monotonic boolean "
                "predicate** `ok(x)` that transitions from `False` to `True` (or vice versa) at a single "
                "boundary. Every iteration halves the candidate space in O(1) or O(f(n)) predicate time.\n\n"
                "Invariant: for closed search `[l, r]`, the target (or transition boundary) is guaranteed to "
                "lie within `[l, r]`; each branch must strictly shrink `r - l` to prevent infinite loops."
            ),
            "triggers": [
                {
                    "signal": "O(log n) lookup in sorted array, 2-D sorted matrix, or rotated sorted array",
                    "reach_for": "Closed-interval binary search checking which half is sorted",
                },
                {
                    "signal": "Minimize the maximum / find minimum feasible rate/capacity/speed satisfying a constraint",
                    "reach_for": "Binary search on answer space [lo, hi] with O(n) feasibility check `can_finish(mid)`",
                },
                {
                    "signal": "Timestamped key-value queries asking for largest timestamp <= query",
                    "reach_for": "Per-key list of (timestamp, val) + bisect_right - 1",
                },
                {
                    "signal": "Median of two sorted arrays in O(log(min(m, n)))",
                    "reach_for": "Binary search partition cut `i` on the shorter array so left max <= right min",
                },
            ],
            "template": (
                "def first_true(lo: int, hi: int, feasible) -> int:\n"
                "    # Invariant: feasible(hi) is True; find smallest x in [lo, hi] with feasible(x) == True\n"
                "    l, r = lo, hi\n"
                "    while l < r:\n"
                "        mid = (l + r) // 2\n"
                "        if feasible(mid):\n"
                "            r = mid        # mid works, keep it in search space\n"
                "        else:\n"
                "            l = mid + 1    # mid fails, exclude it strictly\n"
                "    return l\n"
            ),
            "complexity_table": [
                {"operation": "Standard / rotated array search", "time": "O(log n)", "space": "O(1)", "note": "Compare nums[l] <= nums[mid] for sorted half"},
                {"operation": "Binary search on answer space [1..M]", "time": "O(n log M)", "space": "O(1)", "note": "O(n) feasibility check per probe"},
                {"operation": "Median of two sorted arrays", "time": "O(log(min(m, n)))", "space": "O(1)", "note": "Always binary search the shorter array"},
            ],
            "traps": [
                "Infinite loop when `l = mid` under `mid = (l + r) // 2` with `r - l == 1` (use `r = mid` / `l = mid + 1`, or bias mid upward `(l + r + 1) // 2`).",
                "Off-by-one boundary condition `l < r` vs `l <= r` mismatched with `r = mid` vs `r = mid - 1`.",
                "In Rotated Sorted Array, using `<` instead of `<=` in `nums[l] <= nums[mid]`, failing on 2-element subarrays where `l == mid`.",
                "In Median of Two Sorted Arrays, forgetting `-inf` and `+inf` guards when a partition falls at index 0 or n.",
            ],
        },
        "boss_quiz": [
            {
                "id": "binary-search-q1",
                "scenario": (
                    "Koko must eat piles of bananas within h hours at constant speed k bananas/hour. "
                    "You need the minimum integer speed k in O(n log(max(piles))) time."
                ),
                "options": [
                    "Binary search k in [1, max(piles)] using an O(n) ceiling-division feasibility check",
                    "Sort piles and apply a sliding window of size h",
                    "Use a max-heap to split the largest pile h times",
                    "Run 1-D DP over pile indices and remaining hours",
                ],
                "correct_index": 0,
                "explanation": "If speed k finishes within h hours, every speed > k also finishes; monotonicity enables binary search on the answer space [1, max(piles)].",
            },
            {
                "id": "binary-search-q2",
                "scenario": (
                    "Given a strictly ascending array rotated at an unknown pivot, find target in O(log n) time."
                ),
                "options": [
                    "Linearly scan for the pivot then binary search",
                    "Rebuild a sorted copy via merge of the two halves",
                    "Compare target only with nums[mid] as in standard binary search",
                    "At each mid, identify whether [l..mid] or [mid..r] is sorted (nums[l] <= nums[mid]) and test if target lies inside the sorted half",
                ],
                "correct_index": 3,
                "explanation": "At least one half around mid is always strictly sorted, allowing O(1) range containment check to discard half the array each step.",
            },
            {
                "id": "binary-search-q3",
                "scenario": (
                    "Find the median of two sorted arrays of sizes m and n in O(log(min(m, n))) time."
                ),
                "options": [
                    "Merge both arrays with two pointers until reaching (m + n) // 2",
                    "Concatenate and run quickselect on the combined array",
                    "Binary search the partition index i on the shorter array (with j = half - i on the longer) until maxLeft <= minRight across both arrays",
                    "Binary search the median value across [-10^6, 10^6] with linear counting",
                ],
                "correct_index": 2,
                "explanation": "Partitioning the shorter array ensures j stays in bounds and narrows the cut in O(log(min(m, n))) time.",
            },
        ],
    },
    # ------------------------------------------------------------------
    # Act 5: Sliding Window
    # ------------------------------------------------------------------
    {
        "order": 5,
        "slug": "sliding-window",
        "title": "Sliding Window",
        "short_title": "Sliding Window",
        "expected_count": 6,
        "prerequisites": ["two-pointers"],
        "sprint_day": 2,
        "briefing": {
            "mental_model": (
                "Sliding window maintains a contiguous subarray/substring `[l..r]` whose aggregate state "
                "(counts, sum, max frequency, or monotonic deque max) updates incrementally in O(1) as `r` "
                "expands and `l` shrinks. Because neither pointer ever moves backward, total work is O(n).\n\n"
                "Invariant: after the inner shrink loop finishes for index `r`, `[l..r]` is the optimal "
                "(longest valid, or shortest valid before shrinking past validity) window ending at `r`."
            ),
            "triggers": [
                {
                    "signal": "Longest/shortest contiguous substring or subarray meeting a frequency/distinct constraint",
                    "reach_for": "Variable sliding window with `r` expanding and `while invalid: l += 1`",
                },
                {
                    "signal": "Check whether a permutation / anagram of s1 appears inside s2",
                    "reach_for": "Fixed-size window of length len(s1) tracking `matches == 26` in O(n)",
                },
                {
                    "signal": "Minimum window containing all characters of t (with multiplicities)",
                    "reach_for": "Variable window tracking `have == need` count of satisfied distinct chars; shrink while `have == need`",
                },
                {
                    "signal": "Maximum value in every contiguous window of length k",
                    "reach_for": "Monotonic decreasing `deque` of indices; popleft expired indices `< r - k + 1`",
                },
            ],
            "template": (
                "from collections import defaultdict\n"
                "\n"
                "def longest_valid_window(s: str) -> int:\n"
                "    # Invariant: window s[l..r] satisfies the problem constraint after the while loop\n"
                "    counts: defaultdict[str, int] = defaultdict(int)\n"
                "    l = 0\n"
                "    best = 0\n"
                "    for r, ch in enumerate(s):\n"
                "        counts[ch] += 1\n"
                "        while counts[ch] > 1:          # replace with domain invalidity check\n"
                "            counts[s[l]] -= 1\n"
                "            l += 1\n"
                "        best = max(best, r - l + 1)\n"
                "    return best\n"
            ),
            "complexity_table": [
                {"operation": "Variable window (longest/shortest)", "time": "O(n)", "space": "O(|Sigma|)", "note": "l and r each advance at most n times"},
                {"operation": "Fixed window anagram check", "time": "O(n)", "space": "O(1)", "note": "26-slot array + incremental `matches` counter"},
                {"operation": "Sliding Window Maximum (deque)", "time": "O(n)", "space": "O(k)", "note": "Monotonic decreasing deque of indices"},
            ],
            "traps": [
                "Re-scanning the entire frequency map on every step (`O(26 * n)` is fine for lowercase, `O(|U| * n)` TLEs on general keys—maintain an incremental `have == need` counter instead).",
                "Updating `best` at the wrong place: for LONGEST valid window update AFTER shrinking invalid state; for SHORTEST valid window update INSIDE `while valid:` before shrinking.",
                "In Longest Repeating Character Replacement, forgetting that `max_freq` does not need to decrease when shrinking because a smaller `max_freq` can never beat the best length already seen.",
                "In Sliding Window Maximum, storing values instead of indices in the deque and failing to evict elements that fall out of `[r - k + 1, r]`.",
            ],
        },
        "boss_quiz": [
            {
                "id": "sliding-window-q1",
                "scenario": (
                    "Find the shortest substring of s that contains every character of t (including duplicate "
                    "counts) in O(|s| + |t|) time."
                ),
                "options": [
                    "Binary search the substring length and check every window with Counter equality",
                    "Expand r until all required counts are met (`have == need`), then record candidate and shrink l while `have == need` remains true",
                    "Use two pointers starting at 0 and len(s) - 1 moving inward",
                    "Sort both strings and find the shortest matching range",
                ],
                "correct_index": 1,
                "explanation": "Tracking `have` (satisfied character types) vs `need` (unique chars in t) lets expand/shrink update validity in O(1), yielding O(|s| + |t|).",
            },
            {
                "id": "sliding-window-q2",
                "scenario": (
                    "Given an array nums of size n and window width k, output the maximum element in every "
                    "contiguous subarray of length k in O(n) worst-case time."
                ),
                "options": [
                    "Maintain a monotonic decreasing deque of indices: pop smaller tails on push, popleft if front <= r - k, read nums[dq[0]]",
                    "Maintain a size-k max-heap and remove outgoing elements by value",
                    "Compute prefix maxes only from index 0",
                    "Keep a balanced frequency dictionary and scan max(counts) each step",
                ],
                "correct_index": 0,
                "explanation": "A monotonic decreasing deque discards dominated elements immediately and expires out-of-window indices from the front in O(1) amortized per element.",
            },
            {
                "id": "sliding-window-q3",
                "scenario": (
                    "You may replace at most k characters in uppercase string s to make the longest substring "
                    "of identical letters. What condition signals the window [l..r] is invalid?"
                ),
                "options": [
                    "len(counts) > k",
                    "sum(counts.values()) < k",
                    "counts[s[r]] > k",
                    "(r - l + 1) - max_freq > k",
                ],
                "correct_index": 3,
                "explanation": "Keeping the most frequent character inside [l..r] minimizes replacements needed to `(window_len - max_freq)`; when that exceeds k, shrink `l`.",
            },
        ],
    },
    # ------------------------------------------------------------------
    # Act 6: Linked List
    # ------------------------------------------------------------------
    {
        "order": 6,
        "slug": "linked-list",
        "title": "Linked List",
        "short_title": "Linked List",
        "expected_count": 11,
        "prerequisites": ["two-pointers"],
        "sprint_day": 2,
        "briefing": {
            "mental_model": (
                "Linked lists forbid O(1) random access, so structure transformations rely on **pointer "
                "re-wiring** with three idioms: (1) a `dummy` sentinel before `head` to eliminate head "
                "special cases, (2) fast/slow pointers for midpoint, k-from-end, and cycle detection, and "
                "(3) O(1) in-place pointer reversal (`prev, curr, nxt`).\n\n"
                "Invariant: always save `nxt = curr.next` before overwriting `curr.next`, and null-terminate "
                "split halves (`slow.next = None`) to avoid accidental cycles."
            ),
            "triggers": [
                {
                    "signal": "Insert, delete, merge, or reverse groups where `head` itself may change",
                    "reach_for": "Dummy sentinel node `dummy = ListNode(0, head)` and return `dummy.next`",
                },
                {
                    "signal": "Find midpoint, detect cycle, or locate cycle entry in O(1) space",
                    "reach_for": "Floyd's slow (+1) and fast (+2) pointers; reset one to head on meeting for entry",
                },
                {
                    "signal": "Remove N-th node from end in one pass",
                    "reach_for": "Advance fast pointer n steps ahead of slow (starting slow at dummy)",
                },
                {
                    "signal": "O(1) get/put cache with recency eviction (LRU Cache)",
                    "reach_for": "Hash map (key -> Node) + doubly linked list with head/tail sentinels",
                },
                {
                    "signal": "Merge k sorted linked lists",
                    "reach_for": "Min-heap of `(node.val, tie_id, node)` or divide-and-conquer pairwise merge in O(N log k)",
                },
            ],
            "template": (
                "def reverse_and_split_pattern(head):\n"
                "    # 1) Find middle with slow/fast; invariant: slow ends at end of first half\n"
                "    slow, fast = head, head.next if head else None\n"
                "    while fast and fast.next:\n"
                "        slow = slow.next\n"
                "        fast = fast.next.next\n"
                "\n"
                "    # 2) Reverse second half in place\n"
                "    prev = None\n"
                "    curr = slow.next if slow else None\n"
                "    if slow:\n"
                "        slow.next = None\n"
                "    while curr:\n"
                "        nxt = curr.next\n"
                "        curr.next = prev\n"
                "        prev = curr\n"
                "        curr = nxt\n"
                "    return head, prev\n"
            ),
            "complexity_table": [
                {"operation": "In-place reversal / merge two lists", "time": "O(n)", "space": "O(1)", "note": "Iterative pointer rewiring"},
                {"operation": "Floyd's cycle detection & entry", "time": "O(n)", "space": "O(1)", "note": "Works on implicit index-graph arrays too (Find Duplicate)"},
                {"operation": "Merge k sorted lists", "time": "O(N log k)", "space": "O(k)", "note": "Heap with tie-breaker or pairwise merge"},
                {"operation": "LRU Cache get / put", "time": "O(1)", "space": "O(cap)", "note": "Dict + doubly linked list"},
            ],
            "traps": [
                "Checking `fast.next` before verifying `fast is not None`, causing AttributeError on even-length lists.",
                "Forgetting `slow.next = None` when splitting a list in Reorder List, leaving a self-cycle at the tail.",
                "Pushing `(node.val, node)` into Python's `heapq` in Merge K Sorted Lists without a tie-breaker index -> `TypeError: '<' not supported between instances of 'ListNode'`.",
                "In LRU Cache, forgetting to delete the evicted tail's key from the dictionary (or updating value without moving node to MRU).",
            ],
        },
        "boss_quiz": [
            {
                "id": "linked-list-q1",
                "scenario": (
                    "Given an array of n + 1 integers where every value is in [1..n] and exactly one number "
                    "repeats, find the duplicate in O(n) time and O(1) extra space without modifying the array."
                ),
                "options": [
                    "Sort the array in place and check adjacent elements",
                    "XOR all elements with 1..n (handles any repetition multiplicity)",
                    "Treat nums[i] as a next pointer (i -> nums[i]) and apply Floyd's Tortoise and Hare cycle-entry algorithm",
                    "Store seen integers in a hash set",
                ],
                "correct_index": 2,
                "explanation": "A repeated value creates two incoming edges to the same index, forming a cycle whose entry is the duplicate; Floyd's algorithm finds it in O(n) time and O(1) space even if repeated 3+ times.",
            },
            {
                "id": "linked-list-q2",
                "scenario": (
                    "Reorder singly linked list L0 -> L1 -> ... -> Ln into L0 -> Ln -> L1 -> Ln-1 -> ... "
                    "in O(n) time and O(1) extra space."
                ),
                "options": [
                    "Copy all nodes into an array and rewire with two pointers",
                    "Find midpoint with slow/fast, split and reverse the second half in place, then interleave the two halves",
                    "Repeatedly walk to the tail to pluck the last node",
                    "Reverse the entire list and merge sorted",
                ],
                "correct_index": 1,
                "explanation": "Midpoint + in-place reverse of the second half + alternating merge executes three linear O(1)-space passes.",
            },
            {
                "id": "linked-list-q3",
                "scenario": (
                    "Design an LRU Cache with O(1) `get(key)` and O(1) `put(key, val)`."
                ),
                "options": [
                    "Use a hash map (key -> Node) paired with a doubly linked list using dummy head/tail sentinels",
                    "Use a hash map paired with a min-heap of timestamps",
                    "Use a singly linked list plus a hash map of key -> Node",
                    "Use a Python list and call list.remove(key) on access",
                ],
                "correct_index": 0,
                "explanation": "A doubly linked list supports O(1) arbitrary node removal given the Node reference from the hash map, unlike a singly linked list or heap.",
            },
        ],
    },
    # ------------------------------------------------------------------
    # Act 7: Trees
    # ------------------------------------------------------------------
    {
        "order": 7,
        "slug": "trees",
        "title": "Trees",
        "short_title": "Trees",
        "expected_count": 15,
        "prerequisites": ["binary-search", "linked-list"],
        "sprint_day": 3,
        "briefing": {
            "mental_model": (
                "Every binary tree problem reduces to defining what information flows **downward** (parameters "
                "like BST bounds `(lo, hi)` or running path max) versus **upward** (return value summarizing "
                "a subtree like height, validity, or max single-branch gain). Separate the global answer "
                "(updated via `nonlocal` for cross-subtree paths like diameter/max-path-sum) from the value "
                "returned to the parent.\n\n"
                "Invariant: postorder DFS evaluates `left` and `right` completely before combining at `node`; "
                "level-order BFS snapshots `len(q)` before iterating to isolate each depth layer."
            ),
            "triggers": [
                {
                    "signal": "Height, balanced check, diameter, or maximum path sum through any node",
                    "reach_for": "Postorder DFS returning single-branch metric while updating `nonlocal best` for split path",
                },
                {
                    "signal": "Validate BST, LCA in BST, or k-th smallest element in BST",
                    "reach_for": "Top-down `(lo, hi)` bounds for validation; iterative inorder stack for k-th smallest",
                },
                {
                    "signal": "Level-order traversal, right-side view, or minimum depth",
                    "reach_for": "BFS with `collections.deque` processing `for _ in range(len(q)):` per level",
                },
                {
                    "signal": "Reconstruct tree from preorder + inorder traversals",
                    "reach_for": "Index map for inorder + preorder root cursor splitting left/right index bounds (no slicing)",
                },
                {
                    "signal": "Serialize and deserialize arbitrary binary tree",
                    "reach_for": "Preorder DFS emitting null markers `'#'` + iterator `next(it)` on rebuild",
                },
            ],
            "template": (
                "def postorder_with_global_metric(root) -> int:\n"
                "    # Invariant: dfs(node) returns height of subtree rooted at node;\n"
                "    # best tracks longest path passing through any node as its highest point.\n"
                "    best = 0\n"
                "\n"
                "    def dfs(node) -> int:\n"
                "        nonlocal best\n"
                "        if node is None:\n"
                "            return 0\n"
                "        lh = dfs(node.left)\n"
                "        rh = dfs(node.right)\n"
                "        best = max(best, lh + rh)\n"
                "        return 1 + max(lh, rh)\n"
                "\n"
                "    dfs(root)\n"
                "    return best\n"
            ),
            "complexity_table": [
                {"operation": "DFS traversal (pre/in/post)", "time": "O(n)", "space": "O(h)", "note": "h = height: O(log n) balanced, O(n) skewed"},
                {"operation": "BFS level-order traversal", "time": "O(n)", "space": "O(w)", "note": "w = max level width <= n/2"},
                {"operation": "BST search / LCA in BST", "time": "O(h)", "space": "O(1) iter", "note": "Follow single branch without backtracking"},
            ],
            "traps": [
                "Validating a BST by only checking `node.left.val < node.val < node.right.val` instead of propagating `(lo, hi)` ancestor bounds.",
                "In Binary Tree Maximum Path Sum, returning a split path `node.val + left + right` to the parent instead of returning only ONE branch `node.val + max(left, right)` (clamped with `max(0, ...)`).",
                "Slicing `inorder[:mid]` inside recursive tree construction, degrading O(n) build to O(n^2).",
                "Forgetting `if root is None:` base case or using `node.val` when `node` can be `None`.",
            ],
        },
        "boss_quiz": [
            {
                "id": "trees-q1",
                "scenario": (
                    "Verify whether a binary tree is a valid Binary Search Tree (all left-subtree keys strictly "
                    "smaller, all right-subtree keys strictly larger) in O(n) time."
                ),
                "options": [
                    "Check `node.left.val < node.val < node.right.val` locally at every node",
                    "Compute subtree heights and check balance factor <= 1",
                    "Run BFS and ensure each level is strictly increasing",
                    "Pass ancestor bounds `(lo, hi)` top-down (starting `(-inf, +inf)`) and assert `lo < node.val < hi` at every node",
                ],
                "correct_index": 3,
                "explanation": "A node deep in a right subtree of a left child must still obey ancestor bounds; top-down `(lo, hi)` (or strictly increasing inorder traversal) enforces the global BST invariant in O(n).",
            },
            {
                "id": "trees-q2",
                "scenario": (
                    "Find the maximum path sum in a binary tree containing possibly negative node values, "
                    "where a path may start and end at any node."
                ),
                "options": [
                    "Return `node.val + max(0, left) + max(0, right)` from each recursive call to its parent",
                    "Run Dijkstra from every leaf node",
                    "Update `nonlocal best = max(best, node.val + max(0, left) + max(0, right))`, and return `node.val + max(0, left, right)` upward",
                    "Take the sum of all positive nodes in the tree",
                ],
                "correct_index": 2,
                "explanation": "A path turning at `node` uses both children to challenge `best`, but extending upward to `node`'s parent may only include one downward branch (or neither if negative).",
            },
            {
                "id": "trees-q3",
                "scenario": (
                    "Reconstruct a binary tree from unique-valued `preorder` and `inorder` arrays in O(n) time."
                ),
                "options": [
                    "Find the preorder root in `inorder` using `inorder.index(root)` and slice both arrays recursively",
                    "Precompute `{val: idx}` for `inorder` and recurse with `(in_l, in_r)` index bounds + a single advancing preorder index",
                    "Sort both arrays and build a balanced BST",
                    "Use BFS queue matching preorder to inorder sequentially",
                ],
                "correct_index": 1,
                "explanation": "An O(1) hash map lookup plus index bounds avoids O(n) linear scans and O(n) slice copies, achieving O(n) time instead of O(n^2).",
            },
        ],
    },
    # ------------------------------------------------------------------
    # Act 8: Tries
    # ------------------------------------------------------------------
    {
        "order": 8,
        "slug": "tries",
        "title": "Tries",
        "short_title": "Tries",
        "expected_count": 3,
        "prerequisites": ["trees"],
        "sprint_day": 4,
        "briefing": {
            "mental_model": (
                "A Trie (prefix tree) factors shared string prefixes into a single tree path where each "
                "edge represents one character and each node carries a boolean `is_end` (or stored word). "
                "Prefix existence, wildcard branching, and multi-word board search run in time proportional "
                "to the query length L rather than the number of stored words N.\n\n"
                "Invariant: the path of characters from `root` to `node` spells a unique prefix; a complete "
                "word exists iff walking its characters stays in the trie and terminates at `node.is_end == True`."
            ),
            "triggers": [
                {
                    "signal": "Fast `insert`, `search`, and `startsWith` prefix queries over a dictionary",
                    "reach_for": "TrieNode with `children: dict[str, TrieNode]` and `is_end: bool`",
                },
                {
                    "signal": "Dictionary lookup supporting `.` wildcard matching any character",
                    "reach_for": "Trie + recursive DFS branching over `node.children.values()` on `'.'`",
                },
                {
                    "signal": "Find all words from a large word list present in a 2-D character board",
                    "reach_for": "Insert all words into a Trie, run ONE DFS from each board cell guided by Trie nodes, and prune matched/empty leaves",
                },
            ],
            "template": (
                "class TrieNode:\n"
                "    __slots__ = ('children', 'is_end')\n"
                "    def __init__(self) -> None:\n"
                "        self.children: dict[str, TrieNode] = {}\n"
                "        self.is_end: bool = False\n"
                "\n"
                "class Trie:\n"
                "    def __init__(self) -> None:\n"
                "        self.root = TrieNode()\n"
                "\n"
                "    def insert(self, word: str) -> None:\n"
                "        cur = self.root\n"
                "        for ch in word:\n"
                "            if ch not in cur.children:\n"
                "                cur.children[ch] = TrieNode()\n"
                "            cur = cur.children[ch]\n"
                "        cur.is_end = True\n"
                "\n"
                "    def search(self, word: str) -> bool:\n"
                "        cur = self.root\n"
                "        for ch in word:\n"
                "            if ch not in cur.children:\n"
                "                return False\n"
                "            cur = cur.children[ch]\n"
                "        return cur.is_end\n"
            ),
            "complexity_table": [
                {"operation": "insert / search / startsWith", "time": "O(L)", "space": "O(L) new", "note": "L = word length, independent of dictionary size N"},
                {"operation": "Wildcard search (w dots)", "time": "O(|Sigma|^w * L)", "space": "O(L)", "note": "Branches only on '.' wildcards"},
                {"operation": "Word Search II (board + Trie)", "time": "O(M*N * 3^L)", "space": "O(total chars)", "note": "Trie pruning kills dead prefixes immediately"},
            ],
            "traps": [
                "Returning `True` in `search()` when `cur` exists without checking `cur.is_end` (confusing prefix match with full word match).",
                "In Word Search II, not clearing `node.word = None` after matching (causing duplicates) and not pruning empty Trie branches (causing TLE on dense boards).",
                "Forgetting to restore the visited board cell (`board[r][c] = ch`) during backtracking in Word Search II.",
            ],
        },
        "boss_quiz": [
            {
                "id": "tries-q1",
                "scenario": (
                    "Given a 12x12 character grid and 30,000 target words, find all words that can be formed "
                    "by sequentially adjacent cells without reusing a cell in the same word."
                ),
                "options": [
                    "Insert all 30,000 words into a Trie, run DFS from each board cell following Trie edges, and prune empty Trie nodes as words are found",
                    "Run Word Search I DFS independently for each of the 30,000 words",
                    "Hash every 1..10-character path in the grid into a set first",
                    "Run BFS from all cells simultaneously using a global visited set",
                ],
                "correct_index": 0,
                "explanation": "A Trie shares prefixes across all 30,000 words so dead board paths abort in O(1), and pruning matched leaf branches prevents repeated traversal.",
            },
            {
                "id": "tries-q2",
                "scenario": (
                    "Implement a word dictionary where `search(pattern)` treats `'.'` as matching any single "
                    "letter, with fast exact lookups when no dots are present."
                ),
                "options": [
                    "Store words in a set and run regex over every word on each query",
                    "Keep a sorted array and binary search around the first dot",
                    "Store all 26^L wildcard expansions in a hash set during `addWord`",
                    "Store words in a Trie and traverse linearly on letters, branching recursively over `node.children.values()` only when encountering `'.'`",
                ],
                "correct_index": 3,
                "explanation": "A Trie gives O(L) exact lookups and restricts wildcard branching strictly to existing child edges at dot positions.",
            },
            {
                "id": "tries-q3",
                "scenario": (
                    "What bug causes `Trie.search('app')` to falsely return `True` after only calling `Trie.insert('apple')`?"
                ),
                "options": [
                    "Using a dict instead of a 26-element array for children",
                    "Not sorting keys in `cur.children`",
                    "Returning `True` whenever the character loop finishes instead of returning `cur.is_end`",
                    "Failing to create a dummy parent above `self.root`",
                ],
                "correct_index": 2,
                "explanation": "Every prefix of an inserted word exists as a node path; only the `is_end` flag distinguishes a stored word from a mere prefix.",
            },
        ],
    },
    # ------------------------------------------------------------------
    # Act 9: Heap / Priority Queue
    # ------------------------------------------------------------------
    {
        "order": 9,
        "slug": "heap-priority-queue",
        "title": "Heap / Priority Queue",
        "short_title": "Heap / PQ",
        "expected_count": 7,
        "prerequisites": ["trees"],
        "sprint_day": 4,
        "briefing": {
            "mental_model": (
                "A binary heap gives O(1) access to the current extreme (min or max) and O(log n) updates "
                "when the candidate set changes dynamically. Never sort repeatedly inside a loop: maintain "
                "a heap whenever you only need the top-1, top-k, or running median.\n\n"
                "Three core patterns dominate NeetCode 150: (1) bounded size-k min-heap for k-th largest, "
                "(2) negated max-heap + cooldown queue for greedy task scheduling, and (3) balanced two-heap "
                "(max-heap lower half + min-heap upper half) for streaming median."
            ),
            "triggers": [
                {
                    "signal": "K-th largest / K closest points / streaming top-K",
                    "reach_for": "Size-k heap (min-heap for k-th largest, max-heap for k closest) in O(n log k)",
                },
                {
                    "signal": "Repeatedly extract max/min, transform it, and push it back (stones, task cooldowns)",
                    "reach_for": "Negated max-heap (`heapq`) + optional `deque` holding `(ready_time, rem_count)`",
                },
                {
                    "signal": "Maintain median dynamically as numbers stream in",
                    "reach_for": "Two heaps: `small` (negated max-heap) and `large` (min-heap), keeping `0 <= len(small) - len(large) <= 1`",
                },
                {
                    "signal": "Merge k sorted streams (feeds, linked lists, tweets)",
                    "reach_for": "Min-heap (or negated max-heap on timestamp) holding only the current head of each of the k streams",
                },
            ],
            "template": (
                "import heapq\n"
                "\n"
                "class MedianStream:\n"
                "    # Invariant: all elements in small (max-heap, negated) <= all elements in large (min-heap)\n"
                "    # and len(small) == len(large) or len(small) == len(large) + 1\n"
                "    def __init__(self) -> None:\n"
                "        self.small: list[int] = []\n"
                "        self.large: list[int] = []\n"
                "\n"
                "    def add(self, num: int) -> None:\n"
                "        heapq.heappush(self.small, -num)\n"
                "        heapq.heappush(self.large, -heapq.heappop(self.small))\n"
                "        if len(self.large) > len(self.small):\n"
                "            heapq.heappush(self.small, -heapq.heappop(self.large))\n"
                "\n"
                "    def median(self) -> float:\n"
                "        if len(self.small) > len(self.large):\n"
                "            return float(-self.small[0])\n"
                "        return (-self.small[0] + self.large[0]) / 2.0\n"
            ),
            "complexity_table": [
                {"operation": "heapify(arr)", "time": "O(n)", "space": "O(1) in-place", "note": "Faster than n calls to heappush"},
                {"operation": "heappush / heappop / heapreplace", "time": "O(log n)", "space": "O(1)", "note": "Min-heap only; negate for max-heap"},
                {"operation": "Top-k from n items", "time": "O(n log k)", "space": "O(k)", "note": "Keep heap size capped at k"},
                {"operation": "Two-heap streaming median", "time": "O(log n) add, O(1) query", "space": "O(n)", "note": "Rebalance after every insertion"},
            ],
            "traps": [
                "Forgetting that Python `heapq` is a MIN-heap and skipping negation when extracting maximums.",
                "Using a max-heap of size n instead of a min-heap of size k for K-th Largest in a Stream, wasting memory.",
                "In Two-Heap Median, only balancing heap sizes without ensuring `-small[0] <= large[0]` (always route through `small -> large` first, then rebalance).",
                "Pushing tuples `(priority, object)` without a tie-breaker when `object` lacks `<`.",
            ],
        },
        "boss_quiz": [
            {
                "id": "heap-priority-queue-q1",
                "scenario": (
                    "Support `addNum(x)` and `findMedian()` on an unbounded stream of integers in O(log n) "
                    "insert and O(1) median query."
                ),
                "options": [
                    "Maintain a single sorted list with `bisect.insort`",
                    "Maintain a negated max-heap for the lower half and a min-heap for the upper half, rebalancing so sizes differ by at most 1",
                    "Maintain one min-heap and pop n // 2 elements on each median query",
                    "Keep a running sum and divide by count",
                ],
                "correct_index": 1,
                "explanation": "Two balanced heaps expose the middle 1 or 2 elements at their roots in O(1) while inserting in O(log n).",
            },
            {
                "id": "heap-priority-queue-q2",
                "scenario": (
                    "Schedule CPU tasks with identical types requiring cooldown `n` intervals between executions, "
                    "minimizing total time intervals."
                ),
                "options": [
                    "Use a max-heap of remaining task counts paired with a cooldown deque of `(ready_time, rem_count)` (or direct math formula)",
                    "Execute tasks in alphabetical order using a FIFO queue",
                    "Use a min-heap so the least frequent task finishes first",
                    "Sort tasks once and interleave with two pointers",
                ],
                "correct_index": 0,
                "explanation": "Always scheduling the highest-remaining-count available task maximizes interleaving and prevents late idle tails.",
            },
            {
                "id": "heap-priority-queue-q3",
                "scenario": (
                    "Maintain the k-th largest element in a stream as new values arrive, using only O(k) memory."
                ),
                "options": [
                    "Keep a max-heap of size k and return `-heap[0]`",
                    "Keep a deque of the last k inserted items",
                    "Keep a min-heap of all n items and read `heap[k - 1]`",
                    "Keep a min-heap capped at size k; push new items and pop when len > k so `heap[0]` is always the k-th largest",
                ],
                "correct_index": 3,
                "explanation": "A size-k min-heap retains the k largest elements seen so far, placing the smallest of those k (the k-th largest overall) at index 0.",
            },
        ],
    },
    # ------------------------------------------------------------------
    # Act 10: Backtracking
    # ------------------------------------------------------------------
    {
        "order": 10,
        "slug": "backtracking",
        "title": "Backtracking",
        "short_title": "Backtracking",
        "expected_count": 9,
        "prerequisites": ["trees"],
        "sprint_day": 4,
        "briefing": {
            "mental_model": (
                "Backtracking is systematic DFS over a **decision tree** where each level commits one "
                "choice (include/exclude, pick next candidate, place a queen), recurses, and undoes the "
                "choice upon return so sibling branches share clean state.\n\n"
                "Invariant: before returning from `dfs()`, every mutable structure modified on entry "
                "(`path`, `used`, `cols/diag` sets, board cell) is restored to its exact pre-call state; "
                "every saved answer is a snapshot copy `path.copy()`."
            ),
            "triggers": [
                {
                    "signal": "Generate all subsets, combinations, permutations, or palindrome partitions",
                    "reach_for": "Decision-tree DFS with `path.append()` / `dfs(...)` / `path.pop()` and `res.append(path.copy())`",
                },
                {
                    "signal": "Input contains duplicate values and output must contain only unique combinations/subsets",
                    "reach_for": "Sort input first; inside `for j in range(start, n):` skip if `j > start and nums[j] == nums[j - 1]`",
                },
                {
                    "signal": "Unbounded reuse of candidates allowed (Combination Sum I)",
                    "reach_for": "Pass `j` (not `j + 1`) to recursive call so candidate `j` can be picked again",
                },
                {
                    "signal": "Constraint satisfaction (N-Queens, Sudoku, Word Search)",
                    "reach_for": "O(1) constraint sets (`cols`, `pos_diag = r + c`, `neg_diag = r - c`) to prune invalid branches immediately",
                },
            ],
            "template": (
                "def unique_combinations(nums: list[int], target: int) -> list[list[int]]:\n"
                "    nums.sort()  # Enables sibling duplicate pruning\n"
                "    res: list[list[int]] = []\n"
                "    path: list[int] = []\n"
                "\n"
                "    def dfs(start: int, rem: int) -> None:\n"
                "        if rem == 0:\n"
                "            res.append(path.copy())  # Snapshot copy, never raw path\n"
                "            return\n"
                "        for j in range(start, len(nums)):\n"
                "            if j > start and nums[j] == nums[j - 1]:\n"
                "                continue             # Skip duplicate choice at same tree depth\n"
                "            if nums[j] > rem:\n"
                "                break                # Sorted pruning\n"
                "            path.append(nums[j])\n"
                "            dfs(j + 1, rem - nums[j])\n"
                "            path.pop()\n"
                "\n"
                "    dfs(0, target)\n"
                "    return res\n"
            ),
            "complexity_table": [
                {"operation": "Subsets (n items)", "time": "O(n * 2^n)", "space": "O(n) stack", "note": "2^n subsets, O(n) copy per leaf"},
                {"operation": "Permutations (n items)", "time": "O(n * n!)", "space": "O(n) stack", "note": "Track `used` boolean array"},
                {"operation": "N-Queens", "time": "O(n!)", "space": "O(n)", "note": "O(1) diagonal checks via r+c and r-c sets"},
            ],
            "traps": [
                "Appending `res.append(path)` instead of `res.append(path.copy())`, resulting in a list of empty lists `[[], [], ...]`. ",
                "Using `j > 0` instead of `j > start` when skipping duplicates in Combination Sum II / Subsets II, accidentally forbidding valid reuse of duplicate input values at deeper levels.",
                "Forgetting to restore `board[r][c]` or `used[i] = False` on ALL exit paths (including early `return True`).",
                "Allowing permutations when combinations were requested by iterating from `0` instead of `start`.",
            ],
        },
        "boss_quiz": [
            {
                "id": "backtracking-q1",
                "scenario": (
                    "Given sorted `candidates` containing duplicate numbers, find all unique combinations "
                    "summing to `target` where each array element may be used at most once."
                ),
                "options": [
                    "Skip whenever `j > 0 and candidates[j] == candidates[j - 1]`",
                    "Deduplicate `candidates` with `set(candidates)` before DFS",
                    "Skip whenever `j > start and candidates[j] == candidates[j - 1]`, and recurse with `j + 1`",
                    "Recurse with `j` instead of `j + 1` so duplicates can repeat",
                ],
                "correct_index": 2,
                "explanation": "Skipping only when `j > start` prevents identical sibling branches at the same depth while still permitting two identical input elements at consecutive depths.",
            },
            {
                "id": "backtracking-q2",
                "scenario": (
                    "In N-Queens, how do you test in O(1) time whether placing a queen at `(r, c)` attacks "
                    "any previously placed queen on either diagonal?"
                ),
                "options": [
                    "Scan all four diagonal rays up to the board boundary on each cell",
                    "Maintain three sets: `cols` (storing `c`), `pos_diag` (storing `r + c`), and `neg_diag` (storing `r - c`)",
                    "Store a 2-D attack count matrix and copy it on every recursive call",
                    "Check only `(r - 1, c - 1)` and `(r - 1, c + 1)`",
                ],
                "correct_index": 1,
                "explanation": "Every cell on an anti-diagonal shares constant `r + c` and every cell on a main diagonal shares constant `r - c`, enabling O(1) membership checks.",
            },
            {
                "id": "backtracking-q3",
                "scenario": (
                    "Your backtracking solution for Subsets returns `[[], [], [], [], [], [], [], []]` "
                    "instead of the 8 subsets of `[1, 2, 3]`. What is the cause?"
                ),
                "options": [
                    "Calling `res.append(path)` instead of `res.append(path.copy())`, storing 8 references to the same emptied list",
                    "Missing `nonlocal res` declaration",
                    "Starting DFS at index 1 instead of 0",
                    "Using a list instead of a deque for `path`",
                ],
                "correct_index": 0,
                "explanation": "Lists are mutable references; `path.pop()` empties the single shared list as recursion unwinds unless each leaf appends a snapshot copy.",
            },
        ],
    },
    # ------------------------------------------------------------------
    # Act 11: Graphs
    # ------------------------------------------------------------------
    {
        "order": 11,
        "slug": "graphs",
        "title": "Graphs",
        "short_title": "Graphs",
        "expected_count": 13,
        "prerequisites": ["backtracking"],
        "sprint_day": 5,
        "briefing": {
            "mental_model": (
                "Graphs generalize trees by allowing cycles and multiple components, so **explicit visited "
                "tracking** is mandatory. Pick traversal by question shape: BFS (`deque`) for unweighted "
                "shortest paths and simultaneous multi-source spread; DFS for connected components, flood "
                "fill, and cycle detection; Kahn's BFS (in-degree) for topological ordering; Union-Find "
                "(DSU) for dynamic connectivity and undirected cycle detection.\n\n"
                "Invariant: mark a node visited **when enqueuing** (BFS), not when popping, so no node is "
                "enqueued O(deg) times."
            ),
            "triggers": [
                {
                    "signal": "Shortest path in unweighted graph / word ladder / grid distance from multiple sources",
                    "reach_for": "Multi-source BFS seeding all sources into `deque` at distance 0",
                },
                {
                    "signal": "Connected components / islands / reverse-flow from ocean borders",
                    "reach_for": "DFS or BFS flood fill (for borders, start from the boundary inward)",
                },
                {
                    "signal": "Course prerequisites / directed cycle detection / valid build order",
                    "reach_for": "Kahn's topological sort (`indegree == 0` queue) or 3-color DFS (unvisited/visiting/done)",
                },
                {
                    "signal": "Dynamic union of components, redundant undirected edge, or graph valid tree",
                    "reach_for": "Union-Find with path compression and union by rank/size",
                },
            ],
            "template": (
                "from collections import deque\n"
                "\n"
                "def kahn_topological_order(n: int, edges: list[list[int]]) -> list[int]:\n"
                "    # edges = [u, v] meaning u must come before v\n"
                "    adj: list[list[int]] = [[] for _ in range(n)]\n"
                "    indeg = [0] * n\n"
                "    for u, v in edges:\n"
                "        adj[u].append(v)\n"
                "        indeg[v] += 1\n"
                "\n"
                "    # Invariant: queue holds all remaining nodes with zero unmet prerequisites\n"
                "    q = deque(i for i in range(n) if indeg[i] == 0)\n"
                "    order: list[int] = []\n"
                "    while q:\n"
                "        u = q.popleft()\n"
                "        order.append(u)\n"
                "        for v in adj[u]:\n"
                "            indeg[v] -= 1\n"
                "            if indeg[v] == 0:\n"
                "                q.append(v)\n"
                "    return order if len(order) == n else []  # empty => cycle detected\n"
            ),
            "complexity_table": [
                {"operation": "BFS / DFS on adjacency list", "time": "O(V + E)", "space": "O(V + E)", "note": "Mark visited on enqueue in BFS"},
                {"operation": "Grid flood fill (m x n)", "time": "O(m * n)", "space": "O(m * n)", "note": "4 directions: ((1,0),(-1,0),(0,1),(0,-1))"},
                {"operation": "Kahn's topological sort", "time": "O(V + E)", "space": "O(V + E)", "note": "len(order) < V proves a directed cycle"},
                {"operation": "Union-Find (path comp + rank)", "time": "O(alpha(V)) ~ O(1)", "space": "O(V)", "note": "union(u, v) returning False detects cycle"},
            ],
            "traps": [
                "Marking BFS nodes visited on `popleft()` instead of on `append()`, causing exponential duplicate enqueues on grids.",
                "Using a single boolean `visited` set for directed cycle detection instead of 3 states (`visiting` on current path vs `visited` finished) — diamond DAGs falsely trigger cycles.",
                "In Pacific Atlantic Water Flow, running DFS outward from every interior cell (O((mn)^2)) instead of flowing uphill inward from the ocean borders (O(mn)).",
                "Forgetting that an undirected graph is a valid tree iff `len(edges) == n - 1` AND all `n` nodes are connected (1 component).",
            ],
        },
        "boss_quiz": [
            {
                "id": "graphs-q1",
                "scenario": (
                    "In a grid of fresh oranges, rotten oranges, and empty cells, each minute every rotten "
                    "orange rots its 4-neighbors. Find the minimum minutes until no fresh orange remains."
                ),
                "options": [
                    "Run separate DFS from each rotten orange and take the maximum depth",
                    "Apply Dijkstra's algorithm with unit weights from one rotten orange",
                    "Use Union-Find to merge adjacent oranges",
                    "Enqueue ALL initially rotten oranges into one deque at t = 0 and run level-by-level multi-source BFS",
                ],
                "correct_index": 3,
                "explanation": "Simultaneous spread from multiple origins is exact multi-source BFS; each BFS layer advances time by 1 minute in O(m * n) total time.",
            },
            {
                "id": "graphs-q2",
                "scenario": (
                    "Given `numCourses` and directed prerequisite pairs `[a, b]`, return a valid course order "
                    "or `[]` if impossible."
                ),
                "options": [
                    "Use Union-Find and check if any edge connects two nodes with the same root",
                    "Sort courses by out-degree descending",
                    "Build adjacency list and in-degree array, run Kahn's BFS from all in-degree 0 nodes, and verify `len(order) == numCourses`",
                    "Run single-source BFS from course 0",
                ],
                "correct_index": 2,
                "explanation": "Union-Find does not capture edge direction; Kahn's topological sort resolves dependencies in O(V + E) and detects directed cycles when fewer than V nodes are processed.",
            },
            {
                "id": "graphs-q3",
                "scenario": (
                    "An undirected graph starts as a tree of n nodes, then one extra edge is added. Find the "
                    "last edge in the input list that creates a cycle, in near-O(n) time."
                ),
                "options": [
                    "Run Kahn's topological sort on undirected edges",
                    "Iterate edges in order using Union-Find (path compression + rank); the first edge whose endpoints already share a root is the redundant edge",
                    "Run Bellman-Ford from node 1",
                    "Find the edge connecting the two highest-degree vertices",
                ],
                "correct_index": 1,
                "explanation": "With exactly one extra edge added to a tree, DSU detects the exact cycle-closing edge in O(n * alpha(n)) time.",
            },
        ],
    },
    # ------------------------------------------------------------------
    # Act 12: Advanced Graphs
    # ------------------------------------------------------------------
    {
        "order": 12,
        "slug": "advanced-graphs",
        "title": "Advanced Graphs",
        "short_title": "Adv. Graphs",
        "expected_count": 6,
        "prerequisites": ["heap-priority-queue", "graphs"],
        "sprint_day": 5,
        "briefing": {
            "mental_model": (
                "Advanced graph problems add **edge weights, hop limits, spanning costs, or Eulerian edge "
                "constraints**. Match the exact algorithm to the graph property:\n"
                "- Non-negative weights -> **Dijkstra** (min-heap, lazy deletion).\n"
                "- Negative weights or at-most-K stops -> **Bellman-Ford** (K+1 layer relaxation copying `dist`).\n"
                "- Minimum cost to connect all nodes -> **Prim** (min-heap) or **Kruskal** (sorted edges + DSU).\n"
                "- Use every directed edge once in lexical order -> **Hierholzer's Eulerian path** (postorder stack).\n\n"
                "Invariant (Dijkstra): the first time node `u` is popped with `d == dist[u]`, `d` is its final "
                "shortest path distance (provided all edge weights >= 0)."
            ),
            "triggers": [
                {
                    "signal": "Shortest path / minimax path cost on graph or grid with non-negative weights",
                    "reach_for": "Dijkstra with min-heap `(cost, node)` and stale-entry skip `if d > dist[u]: continue`",
                },
                {
                    "signal": "Cheapest path with at most K intermediate stops (or negative edge weights)",
                    "reach_for": "Bellman-Ford running `k + 1` rounds over edges using a snapshot `prev_dist = dist[:]` each round",
                },
                {
                    "signal": "Connect all points with minimum total Manhattan/edge cost (MST)",
                    "reach_for": "Prim's algorithm with min-heap (dense complete graph) or Kruskal's + DSU (sparse graph)",
                },
                {
                    "signal": "Use every flight ticket exactly once returning lexicographically smallest itinerary",
                    "reach_for": "Sort destinations descending per origin, pop from end in DFS, append to result in postorder, reverse at end (Hierholzer)",
                },
                {
                    "signal": "Derive alphabet order from sorted alien dictionary words",
                    "reach_for": "Extract first differing char edge from adjacent words (check invalid prefix trap) + topological sort",
                },
            ],
            "template": (
                "import heapq\n"
                "from math import inf\n"
                "\n"
                "def dijkstra(n: int, adj: list[list[tuple[int, int]]], src: int) -> list[float]:\n"
                "    # adj[u] contains (v, weight) with weight >= 0\n"
                "    dist: list[float] = [inf] * n\n"
                "    dist[src] = 0\n"
                "    pq: list[tuple[float, int]] = [(0, src)]\n"
                "\n"
                "    while pq:\n"
                "        d, u = heapq.heappop(pq)\n"
                "        if d > dist[u]:\n"
                "            continue  # Lazy-deletion skip of stale heap entry\n"
                "        for v, w in adj[u]:\n"
                "            nd = d + w\n"
                "            if nd < dist[v]:\n"
                "                dist[v] = nd\n"
                "                heapq.heappush(pq, (nd, v))\n"
                "    return dist\n"
            ),
            "complexity_table": [
                {"operation": "Dijkstra (binary heap)", "time": "O((V + E) log V)", "space": "O(V + E)", "note": "Requires non-negative edge weights"},
                {"operation": "Bellman-Ford (K stops)", "time": "O(K * E)", "space": "O(V)", "note": "Snapshot dist[] per round to enforce hop cap"},
                {"operation": "Prim's MST (complete graph)", "time": "O(V^2) or O(E log V)", "space": "O(V)", "note": "O(V^2) array Prim beats heap on dense n-point MST"},
                {"operation": "Hierholzer's Eulerian path", "time": "O(E log E)", "space": "O(E)", "note": "Sorting adjacency dominates O(E) traversal"},
            ],
            "traps": [
                "In Bellman-Ford for Cheapest Flights Within K Stops, relaxing directly into `dist` instead of reading `prev_dist` and writing `next_dist`, allowing multiple hops in a single round.",
                "In Dijkstra, marking `visited` when pushing to the heap instead of when popping (a later path can offer a shorter distance before pop!).",
                "In Alien Dictionary, missing the invalid prefix case where `len(w1) > len(w2)` and `w1.startswith(w2)` (must return `\"\"`), or omitting characters that appear with zero edges.",
                "In Reconstruct Itinerary, backtracking over all permutations (O(E!)) instead of Hierholzer's postorder algorithm (O(E log E)).",
            ],
        },
        "boss_quiz": [
            {
                "id": "advanced-graphs-q1",
                "scenario": (
                    "Find the cheapest flight price from `src` to `dst` using at most `k` stops across "
                    "weighted directed flights."
                ),
                "options": [
                    "Bellman-Ford for `k + 1` iterations, copying `prices` to `tmp` each round so each round advances at most 1 edge",
                    "Standard Dijkstra stopping when `dst` is popped regardless of stops",
                    "Kruskal's MST over all flight routes",
                    "Unweighted BFS stopping at depth `k + 1` ignoring prices",
                ],
                "correct_index": 0,
                "explanation": "Snapshotting distances per iteration strictly limits paths to <= k + 1 edges in O(k * E) time and avoids Dijkstra's stop-vs-cost tradeoff pitfalls.",
            },
            {
                "id": "advanced-graphs-q2",
                "scenario": (
                    "Given an n x n elevation grid where entering `(r, c)` requires water level >= `grid[r][c]`, "
                    "find the minimum time `t` to swim from `(0, 0)` to `(n-1, n-1)`."
                ),
                "options": [
                    "Run plain BFS without priorities",
                    "Find the minimum spanning tree and sum all its weights",
                    "Run Bellman-Ford for n^2 rounds",
                    "Run modified Dijkstra with min-heap `(max_elevation_on_path, r, c)`, stopping the moment `(n-1, n-1)` is popped",
                ],
                "correct_index": 3,
                "explanation": "Path cost `max(path elevations)` is monotonically non-decreasing along edges, so Dijkstra's min-heap pops `(n-1, n-1)` at the exact minimum possible max elevation in O(n^2 log n).",
            },
            {
                "id": "advanced-graphs-q3",
                "scenario": (
                    "Given `n` 2-D points where connecting any two points costs their Manhattan distance, "
                    "find the minimum total cost to connect all `n` points."
                ),
                "options": [
                    "Run Dijkstra from point 0 and sum distances to all other points",
                    "Sort points by x-coordinate and connect consecutive points",
                    "Compute a Minimum Spanning Tree with Prim's (min-heap or O(n^2) array) or Kruskal's + Union-Find",
                    "Run Floyd-Warshall all-pairs shortest paths",
                ],
                "correct_index": 2,
                "explanation": "Connecting all vertices with minimum total edge weight is the definition of an MST; Prim's algorithm solves it cleanly without sorting O(n^2) edges.",
            },
        ],
    },
    # ------------------------------------------------------------------
    # Act 13: 1-D Dynamic Programming
    # ------------------------------------------------------------------
    {
        "order": 13,
        "slug": "1d-dp",
        "title": "1-D Dynamic Programming",
        "short_title": "1-D DP",
        "expected_count": 12,
        "prerequisites": ["backtracking"],
        "sprint_day": 5,
        "briefing": {
            "mental_model": (
                "1-D DP replaces exponential overlapping recursion with a linear state table `dp[i]` "
                "representing the optimal answer for prefix `0..i` (or suffix `i..n`, or target sum `i`). "
                "Design every DP in four disciplined steps: (1) State definition, (2) Recurrence transition, "
                "(3) Base cases, (4) Iteration order (and optional O(1) rolling variables).\n\n"
                "Invariant: when computing `dp[i]`, every subproblem state referenced by the recurrence has "
                "already been finalized."
            ),
            "triggers": [
                {
                    "signal": "Count ways or minimize/maximize cost stepping 1..k positions forward (stairs, rob, decode)",
                    "reach_for": "Linear `dp[i]` from `dp[i-1]`, `dp[i-2]` (compress to two rolling variables `prev2, prev1`)",
                },
                {
                    "signal": "Minimum coins to make exact `amount` (unbounded knapsack)",
                    "reach_for": "`dp[a] = 1 + min(dp[a - c])` initialized with `inf` and `dp[0] = 0`",
                },
                {
                    "signal": "Can partition array into equal-sum subsets (0/1 subset sum)",
                    "reach_for": "Boolean `dp[s]` updated **right-to-left** (`s` from `target` down to `num`) so each item is used once",
                },
                {
                    "signal": "Maximum product subarray with negatives and zeros",
                    "reach_for": "Track BOTH `cur_max` and `cur_min` at each index because a negative flips min to max",
                },
                {
                    "signal": "Longest palindromic substring / count palindromic substrings",
                    "reach_for": "Expand around every center `(i, i)` (odd) and `(i, i+1)` (even) in O(n^2) time, O(1) space",
                },
            ],
            "template": (
                "def coin_change_1d(coins: list[int], amount: int) -> int:\n"
                "    # State: dp[a] = minimum coins needed to form exact sum a\n"
                "    INF = amount + 1\n"
                "    dp = [INF] * (amount + 1)\n"
                "    dp[0] = 0\n"
                "    for a in range(1, amount + 1):\n"
                "        for c in coins:\n"
                "            if a >= c and dp[a - c] + 1 < dp[a]:\n"
                "                dp[a] = dp[a - c] + 1\n"
                "    return -1 if dp[amount] == INF else dp[amount]\n"
            ),
            "complexity_table": [
                {"operation": "Rolling-state 1-D DP (Robber, Stairs)", "time": "O(n)", "space": "O(1)", "note": "Only last 2 states needed"},
                {"operation": "Coin Change / Word Break", "time": "O(n * m)", "space": "O(n)", "note": "m = coins or dict words"},
                {"operation": "0/1 Subset Sum (Partition Equal)", "time": "O(n * sum)", "space": "O(sum)", "note": "Reverse inner loop prevents item reuse"},
                {"operation": "Longest Increasing Subsequence", "time": "O(n^2) DP / O(n log n) bisect", "space": "O(n)", "note": "Patience sorting optimizes to O(n log n)"},
            ],
            "traps": [
                "Using greedy largest-coin-first for Coin Change (fails on coins=[1, 3, 4], amount=6 where optimal is 3+3, not 4+1+1).",
                "Iterating `sum` forward instead of backward in 1-D 0/1 Partition Equal Subset Sum, reusing the same number multiple times.",
                "In Maximum Product Subarray, overwriting `cur_max` before computing `cur_min` from the old `cur_max`.",
                "In House Robber II (circular), forgetting to handle `len(nums) == 1` before splitting into `rob(nums[:-1])` and `rob(nums[1:])`.",
            ],
        },
        "boss_quiz": [
            {
                "id": "1d-dp-q1",
                "scenario": (
                    "Given coin denominations `coins` (unlimited supply) and `amount`, find the fewest coins "
                    "required to make `amount` (or -1 if impossible)."
                ),
                "options": [
                    "Sort coins descending and greedily take as many of the largest coin as fit",
                    "1-D DP where `dp[a] = min(dp[a - c] + 1)` over all coins `c <= a`, with `dp[0] = 0` in O(amount * len(coins))",
                    "Sliding window over sorted coin denominations",
                    "Binary search on the number of coins",
                ],
                "correct_index": 1,
                "explanation": "Arbitrary coin systems lack the greedy-choice property; bottom-up 1-D DP explores all optimal sub-amounts cleanly in O(amount * len(coins)).",
            },
            {
                "id": "1d-dp-q2",
                "scenario": (
                    "Determine if an array of positive integers can be partitioned into two subsets with equal "
                    "sum, using only O(sum) space."
                ),
                "options": [
                    "Compute `target = total // 2` (false if odd) and update boolean `dp[s] |= dp[s - x]` iterating `s` DOWNWARD from `target` to `x`",
                    "Sort and split with two pointers from both ends",
                    "Update `dp[s] |= dp[s - x]` iterating `s` UPWARD from `x` to `target`",
                    "Greedily assign each largest number to the currently smaller bucket",
                ],
                "correct_index": 0,
                "explanation": "Iterating `s` downward guarantees `dp[s - x]` comes from the previous item layer, enforcing 0/1 single use of each number.",
            },
            {
                "id": "1d-dp-q3",
                "scenario": (
                    "Find the contiguous subarray with the largest product when the array contains positive "
                    "numbers, negative numbers, and zeros, in O(n) time and O(1) space."
                ),
                "options": [
                    "Standard Kadane's algorithm tracking only `cur_max`",
                    "Prefix product array dividing `pref[r] / pref[l]`",
                    "Sliding window shrinking whenever product becomes negative",
                    "Track both `cur_max` and `cur_min` ending at `i`, updating them simultaneously from `(x, cur_max * x, cur_min * x)`",
                ],
                "correct_index": 3,
                "explanation": "A negative `x` flips the most negative `cur_min` into the largest positive product, so maintaining both extremes handles signs and zeros in O(n)/O(1).",
            },
        ],
    },
    # ------------------------------------------------------------------
    # Act 14: 2-D Dynamic Programming
    # ------------------------------------------------------------------
    {
        "order": 14,
        "slug": "2d-dp",
        "title": "2-D Dynamic Programming",
        "short_title": "2-D DP",
        "expected_count": 11,
        "prerequisites": ["graphs", "1d-dp"],
        "sprint_day": 6,
        "briefing": {
            "mental_model": (
                "2-D DP handles two independent dimensions: two string prefixes `(i, j)` (LCS, Edit Distance, "
                "Regex), grid coordinates `(r, c)` (Unique Paths, Longest Increasing Path), index + state "
                "`(i, holding/cooldown)` (Stock Trading), or interval bounds `(l, r)` (Burst Balloons).\n\n"
                "Invariant: always allocate 2-D tables via `[[val] * cols for _ in range(rows)]` (never "
                "`[[val]*cols]*rows`). For top-down clarity on tricky transitions (Regex, Burst Balloons, "
                "Interleaving String), `@lru_cache(maxsize=None)` over integer indices `(i, j)` avoids "
                "iteration-order bugs."
            ),
            "triggers": [
                {
                    "signal": "Compare/align two strings `s1` and `s2` (LCS, Edit Distance, Distinct Subsequences, Interleaving)",
                    "reach_for": "2-D state `dp[i][j]` over suffixes/prefixes of `s1[i:]` and `s2[j:]`",
                },
                {
                    "signal": "Count combinations (order-independent) summing to `amount` (Coin Change II)",
                    "reach_for": "Outer loop over **coins**, inner loop over **amount** (opposite of permutation counting!)",
                },
                {
                    "signal": "DAG longest path on a matrix (Longest Increasing Path)",
                    "reach_for": "DFS + memoization `@lru_cache(None)` on `(r, c)` — strictly increasing guarantees no cycles",
                },
                {
                    "signal": "Optimal order to remove/merge interval elements (Burst Balloons)",
                    "reach_for": "Interval DP `dp(l, r)` choosing which balloon `k` bursts **LAST** inside `(l, r)` so subproblems decouple",
                },
            ],
            "template": (
                "def edit_distance_2d(w1: str, w2: str) -> int:\n"
                "    m, n = len(w1), len(w2)\n"
                "    # State: dp[i][j] = min edits converting w1[i:] to w2[j:]\n"
                "    dp = [[0] * (n + 1) for _ in range(m + 1)]\n"
                "    for i in range(m + 1):\n"
                "        dp[i][n] = m - i\n"
                "    for j in range(n + 1):\n"
                "        dp[m][j] = n - j\n"
                "\n"
                "    for i in range(m - 1, -1, -1):\n"
                "        for j in range(n - 1, -1, -1):\n"
                "            if w1[i] == w2[j]:\n"
                "                dp[i][j] = dp[i + 1][j + 1]\n"
                "            else:\n"
                "                dp[i][j] = 1 + min(dp[i + 1][j], dp[i][j + 1], dp[i + 1][j + 1])\n"
                "    return dp[0][0]\n"
            ),
            "complexity_table": [
                {"operation": "Two-string DP (LCS / Edit Distance)", "time": "O(m * n)", "space": "O(m * n) -> O(min(m, n))", "note": "Row compression cuts space to 1-D"},
                {"operation": "Coin Change II (combinations)", "time": "O(len(coins) * amount)", "space": "O(amount)", "note": "Coins outer loop prevents order duplicates"},
                {"operation": "Burst Balloons (interval DP)", "time": "O(n^3)", "space": "O(n^2)", "note": "Pad with virtual 1s at both ends"},
            ],
            "traps": [
                "Initializing `dp = [[0] * (n + 1)] * (m + 1)` — aliases every row to the same list object.",
                "Putting `amount` as the outer loop in Coin Change II, which counts ordered permutations (`1+2` and `2+1`) instead of combinations.",
                "In Burst Balloons, choosing which balloon bursts FIRST (couples left and right neighbors) instead of choosing which bursts LAST.",
                "In Regular Expression Matching (`*`), forgetting that `a*` can match ZERO occurrences (`dp(i, j + 2)`) even when `i == len(s)`.",
            ],
        },
        "boss_quiz": [
            {
                "id": "2d-dp-q1",
                "scenario": (
                    "Count the number of **combinations** (order does not matter) of coins that sum to `amount` "
                    "with unlimited supply of each coin."
                ),
                "options": [
                    "Outer loop `a` from 1..amount, inner loop over `coins`: `dp[a] += dp[a - c]`",
                    "Outer loop over `coins`, inner loop `a` downward from `amount`..`c`",
                    "Outer loop over `coins`, inner loop `a` from `c`..amount: `dp[a] += dp[a - c]`",
                    "Use greedy division from largest coin",
                ],
                "correct_index": 2,
                "explanation": "Iterating coins in the outer loop enforces a canonical coin order so each multiset is counted once, while iterating `a` upward allows unlimited reuse of coin `c`.",
            },
            {
                "id": "2d-dp-q2",
                "scenario": (
                    "In Burst Balloons, bursting balloon `k` gives `nums[left] * nums[k] * nums[right]` coins "
                    "where `left` and `right` are the remaining adjacent balloons. How do you formulate independent subproblems?"
                ),
                "options": [
                    "Choose which balloon bursts FIRST and split `[l..k-1]` and `[k+1..r]`",
                    "Pad ends with `1`, define `dp(l, r)` for open interval `(l, r)`, and choose which balloon `k` bursts LAST inside `(l, r)` so its neighbors are fixed as `nums[l]` and `nums[r]`",
                    "Greedily burst the smallest interior balloon first",
                    "Use 1-D DP `dp[i]` over prefixes",
                ],
                "correct_index": 1,
                "explanation": "If `k` bursts last inside `(l, r)`, all balloons in `(l, k)` and `(k, r)` are already gone, decoupling the two subintervals with fixed boundaries `l` and `r`.",
            },
            {
                "id": "2d-dp-q3",
                "scenario": (
                    "Find the length of the longest strictly increasing path in an `m x n` integer matrix "
                    "(moving 4-directionally)."
                ),
                "options": [
                    "Run memoized DFS `dp(r, c)` over all cells caching `1 + max(dp(nr, nc))` for strictly larger neighbors in O(m * n)",
                    "Run BFS from `(0, 0)` keeping a global visited set",
                    "Sort all matrix values and return the count of distinct values",
                    "Run Dijkstra's algorithm with negated weights",
                ],
                "correct_index": 0,
                "explanation": "Strict inequality forbids cycles, making the grid a DAG where memoized DFS computes every cell once in O(m * n) time.",
            },
        ],
    },
    # ------------------------------------------------------------------
    # Act 15: Greedy
    # ------------------------------------------------------------------
    {
        "order": 15,
        "slug": "greedy",
        "title": "Greedy",
        "short_title": "Greedy",
        "expected_count": 8,
        "prerequisites": ["heap-priority-queue"],
        "sprint_day": 6,
        "briefing": {
            "mental_model": (
                "Greedy succeeds when a locally optimal irrevocable choice can be proven never to hurt the "
                "global optimum (exchange argument or reachability envelope). Before committing to greedy "
                "over DP, test a counterexample—if local choice doesn't depend on future splits, greedy "
                "reduces O(n^2) DP to O(n) or O(n log n).\n\n"
                "Invariant: maintain the strongest frontier invariant (max reachable index, best prefix "
                "balance, valid min/max open-paren count `[lo, hi]`) in a single linear sweep."
            ),
            "triggers": [
                {
                    "signal": "Maximum contiguous subarray sum (Kadane)",
                    "reach_for": "Reset `cur = max(x, cur + x)` whenever running prefix sum drops below 0",
                },
                {
                    "signal": "Reachability or minimum jumps along an array (`Jump Game I / II`)",
                    "reach_for": "Track `farthest` reachable index; for min jumps, treat each jump level `[l..r]` as an implicit O(1)-space BFS window",
                },
                {
                    "signal": "Circular net-resource tour (`Gas Station`)",
                    "reach_for": "If `sum(gas) < sum(cost)` return -1; otherwise reset `start = i + 1` whenever running tank < 0",
                },
                {
                    "signal": "Partition string so each letter appears in at most one piece",
                    "reach_for": "Precompute `last[ch]`; extend current partition end `end = max(end, last[ch])` and cut when `i == end`",
                },
                {
                    "signal": "Wildcard `*` parenthesis validity (`Valid Parenthesis String`)",
                    "reach_for": "Track feasible open-bracket range `[lo, hi]`, clamping `lo = max(lo, 0)` and failing if `hi < 0`",
                },
            ],
            "template": (
                "def min_jumps_greedy(nums: list[int]) -> int:\n"
                "    # Invariant: [l, r] is the range of indices reachable using exactly `jumps` jumps\n"
                "    jumps = 0\n"
                "    cur_end = 0\n"
                "    farthest = 0\n"
                "    for i in range(len(nums) - 1):\n"
                "        farthest = max(farthest, i + nums[i])\n"
                "        if i == cur_end:\n"
                "            jumps += 1\n"
                "            cur_end = farthest\n"
                "    return jumps\n"
            ),
            "complexity_table": [
                {"operation": "Kadane / Jump Game / Gas Station", "time": "O(n)", "space": "O(1)", "note": "Single-pass frontier invariant"},
                {"operation": "Partition Labels", "time": "O(n)", "space": "O(1)", "note": "26-char last-index map"},
                {"operation": "Hand of Straights (k-groups)", "time": "O(n log n)", "space": "O(n)", "note": "Counter + min-heap (or sorted keys) starting from smallest available card"},
            ],
            "traps": [
                "In Jump Game II, looping `range(len(nums))` instead of `range(len(nums) - 1)`, adding an extra jump when already standing on the last index.",
                "In Maximum Subarray (Kadane), initializing `best = 0` instead of `nums[0]`, failing on all-negative arrays.",
                "In Valid Parenthesis String, forgetting to clamp `lo = max(lo, 0)` after decrementing `lo` on `)` or `*`.",
                "In Merge Triplets, blindly merging triplets that exceed the target on ANY coordinate.",
            ],
        },
        "boss_quiz": [
            {
                "id": "greedy-q1",
                "scenario": (
                    "Given circular stations with `gas[i]` and travel `cost[i]`, find the unique starting "
                    "station that completes the circuit in O(n) time and O(1) space."
                ),
                "options": [
                    "Simulate starting from every index with `gas[i] >= cost[i]`",
                    "Use binary search on the starting index",
                    "Start at the index with the maximum `gas[i] - cost[i]`",
                    "Verify `sum(gas) >= sum(cost)`, then sweep once resetting `start = i + 1` and `tank = 0` whenever `tank < 0`",
                ],
                "correct_index": 3,
                "explanation": "If running out of gas between `start` and `i`, no intermediate station in `[start..i]` can reach `i + 1` either; if total gas >= total cost, the last surviving `start` is guaranteed valid.",
            },
            {
                "id": "greedy-q2",
                "scenario": (
                    "Validate a string of `(`, `)`, and wildcard `*` (which can be `(`, `)`, or empty) in "
                    "O(n) time and O(1) space."
                ),
                "options": [
                    "Count total `(` + `*` and check if >= `)`",
                    "Use 3-way recursion branching on every `*`",
                    "Track `[lo, hi]` = min and max possible open `(` counts; fail immediately if `hi < 0`, clamp `lo = max(lo, 0)`, and require `lo == 0` at the end",
                    "Replace every `*` greedily with `(` on the left half and `)` on the right half",
                ],
                "correct_index": 2,
                "explanation": "The set of reachable open counts is always a contiguous interval `[lo, hi]`; maintaining both bounds resolves all wildcard choices in O(n)/O(1).",
            },
            {
                "id": "greedy-q3",
                "scenario": (
                    "Partition a string into as many contiguous parts as possible so that each letter appears "
                    "in at most one part, in O(n) time."
                ),
                "options": [
                    "Use 1-D DP over all possible cut positions in O(n^2)",
                    "Record each letter's last occurrence `last[ch]`, scan keeping `end = max(end, last[s[i]])`, and emit a cut whenever `i == end`",
                    "Sort characters and group identical runs",
                    "Use a sliding window shrinking whenever a duplicate character appears",
                ],
                "correct_index": 1,
                "explanation": "A partition cannot close until it reaches the last occurrence of every character inside it; cutting at the earliest `i == end` maximizes partition count in O(n).",
            },
        ],
    },
    # ------------------------------------------------------------------
    # Act 16: Intervals
    # ------------------------------------------------------------------
    {
        "order": 16,
        "slug": "intervals",
        "title": "Intervals",
        "short_title": "Intervals",
        "expected_count": 6,
        "prerequisites": ["heap-priority-queue"],
        "sprint_day": 7,
        "briefing": {
            "mental_model": (
                "Interval problems become linear once you **sort by the right endpoint**. Sorting by `start` "
                "exposes overlaps sequentially (`next.start <= cur.end`). For overlap removal (keeping max "
                "non-overlapping intervals), greedily keeping the **earliest `end`** leaves maximum room for "
                "future intervals.\n\n"
                "Invariant: after sorting by `start`, any interval that cannot overlap the current active "
                "interval can never overlap any earlier finalized interval either."
            ),
            "triggers": [
                {
                    "signal": "Merge overlapping intervals or insert a new interval into a sorted disjoint list",
                    "reach_for": "Sort by `start`; merge when `start <= merged[-1][1]` by extending `max(end)`",
                },
                {
                    "signal": "Minimum intervals to remove so remaining are non-overlapping",
                    "reach_for": "Sort by `start` (or `end`); on overlap, increment removals and keep `min(prev_end, cur_end)`",
                },
                {
                    "signal": "Minimum conference rooms / maximum simultaneous active intervals",
                    "reach_for": "Sweep line (sorted `starts` and `ends` two-pointer scan) or min-heap of active end times",
                },
                {
                    "signal": "Smallest interval containing each offline query point `q`",
                    "reach_for": "Sort intervals by `start` and queries by value; push eligible `(size, end)` into min-heap and pop expired `end < q`",
                },
            ],
            "template": (
                "def merge_intervals(intervals: list[list[int]]) -> list[list[int]]:\n"
                "    intervals.sort(key=lambda iv: iv[0])\n"
                "    merged: list[list[int]] = []\n"
                "    # Invariant: merged holds disjoint sorted intervals covering all processed inputs\n"
                "    for start, end in intervals:\n"
                "        if not merged or start > merged[-1][1]:\n"
                "            merged.append([start, end])\n"
                "        else:\n"
                "            merged[-1][1] = max(merged[-1][1], end)\n"
                "    return merged\n"
            ),
            "complexity_table": [
                {"operation": "Merge / Non-Overlapping Intervals", "time": "O(n log n)", "space": "O(n)", "note": "Sorting dominates linear merge pass"},
                {"operation": "Insert Interval (already sorted)", "time": "O(n)", "space": "O(n)", "note": "3 phases: before, overlapping merge, after"},
                {"operation": "Meeting Rooms II (sweep line / heap)", "time": "O(n log n)", "space": "O(n)", "note": "Process end <= start before incrementing room count"},
                {"operation": "Min Interval to Include Each Query", "time": "O((n + q) log n)", "space": "O(n + q)", "note": "Offline sort + min-heap of (length, end)"},
            ],
            "traps": [
                "In Merge Intervals, writing `merged[-1][1] = end` instead of `max(merged[-1][1], end)`, shrinking an enclosing interval like `[1, 10]` + `[2, 5]`.",
                "In Non-Overlapping Intervals, keeping the longer `end` instead of the shorter `min(prev_end, end)` on overlap.",
                "Confusing touching endpoints `[1, 2]` and `[2, 3]`: in Meeting Rooms they do NOT conflict (`end <= start` frees room), while in Merge Intervals they DO merge (`start <= end`).",
                "In Min Interval for Query, popping only when `size` changes instead of lazily popping every heap root with `end < q`.",
            ],
        },
        "boss_quiz": [
            {
                "id": "intervals-q1",
                "scenario": (
                    "Given an array of intervals, return the minimum number of intervals to remove so the "
                    "rest are non-overlapping."
                ),
                "options": [
                    "Sort by `start`; whenever `cur_start < prev_end`, increment removals and keep `prev_end = min(prev_end, cur_end)`",
                    "Sort by interval length ascending and greedily take shortest intervals",
                    "Sort by `start` and always keep whichever interval ends later",
                    "Merge all overlapping intervals and subtract 1",
                ],
                "correct_index": 0,
                "explanation": "Dropping the interval with the larger end time strictly maximizes available space for all remaining intervals (classic activity-selection greedy).",
            },
            {
                "id": "intervals-q2",
                "scenario": (
                    "Given meeting intervals `[start, end]`, find the minimum number of conference rooms "
                    "needed so no two overlapping meetings share a room."
                ),
                "options": [
                    "Count total overlapping pairs after sorting by start",
                    "Keep only the interval with minimum end time",
                    "Merge overlapping intervals and return the count of merged intervals",
                    "Separate and sort `starts` and `ends` arrays (or sort by start + min-heap of active end times), freeing rooms whenever `end <= start`",
                ],
                "correct_index": 3,
                "explanation": "The minimum rooms required equals the maximum number of meetings active simultaneously, tracked in O(n log n) via two-pointer sweep line or min-heap of end times.",
            },
            {
                "id": "intervals-q3",
                "scenario": (
                    "For `q` queries, find the length `r - l + 1` of the smallest interval `[l, r]` containing "
                    "each query point `x` in O((n + q) log n) time."
                ),
                "options": [
                    "For each query, scan all intervals checking `l <= x <= r`",
                    "Merge all intervals first, then binary search each query",
                    "Sort intervals by `l` and sort queries offline; for each query `x`, push all intervals with `l <= x` as `(r - l + 1, r)` into a min-heap, pop expired `r < x`, and read heap top",
                    "Use a sliding window over unsorted intervals",
                ],
                "correct_index": 2,
                "explanation": "Processing sorted queries offline ensures each interval enters and leaves the min-heap at most once, yielding O((n + q) log n) time.",
            },
        ],
    },
    # ------------------------------------------------------------------
    # Act 17: Math & Geometry
    # ------------------------------------------------------------------
    {
        "order": 17,
        "slug": "math-geometry",
        "title": "Math & Geometry",
        "short_title": "Math & Geom",
        "expected_count": 8,
        "prerequisites": ["graphs"],
        "sprint_day": 7,
        "briefing": {
            "mental_model": (
                "Math & Geometry problems reward **coordinate invariants and algebraic decompositions** "
                "over brute force: 90-degree matrix rotation is transpose + row-reverse (or 4-way layer "
                "swap); `x^n` splits via binary exponentiation in O(log n); in-place zero marking reuses "
                "row 0 and col 0 as O(1)-space flag bitmaps; geometric counting indexes points by "
                "diagonal/coordinate hash maps.\n\n"
                "Invariant: in spiral/layer traversals, maintain explicit closed boundaries `top, bottom, "
                "left, right` and re-check `top <= bottom` and `left <= right` before the reverse legs."
            ),
            "triggers": [
                {
                    "signal": "Rotate an `n x n` matrix 90 degrees clockwise in place",
                    "reach_for": "Transpose `m[r][c] <-> m[c][r]` for `c > r`, then reverse every row (O(n^2) time, O(1) space)",
                },
                {
                    "signal": "Traverse matrix in spiral order without visited matrix",
                    "reach_for": "Four shrinking boundary pointers `top, bottom, left, right`",
                },
                {
                    "signal": "Set entire row/col to zero in O(1) extra space",
                    "reach_for": "Use row 0 and col 0 as markers plus one boolean `row0_zero` for the overlapping corner `(0, 0)`",
                },
                {
                    "signal": "Compute `x^n` for large positive/negative `n` in O(log |n|)",
                    "reach_for": "Binary exponentiation (exponentiation by squaring), handling `n < 0` via `x = 1 / x, n = -n`",
                },
                {
                    "signal": "Detect repeating cycle in deterministic number transform (`Happy Number`)",
                    "reach_for": "Hash set or Floyd's slow/fast cycle detection on `next_num(x)`",
                },
            ],
            "template": (
                "def fast_pow(x: float, n: int) -> float:\n"
                "    # Invariant: res * (base ** exp) == original x ** n\n"
                "    if n < 0:\n"
                "        x = 1.0 / x\n"
                "        n = -n\n"
                "    res = 1.0\n"
                "    base = x\n"
                "    while n > 0:\n"
                "        if n & 1:\n"
                "            res *= base\n"
                "        base *= base\n"
                "        n >>= 1\n"
                "    return res\n"
            ),
            "complexity_table": [
                {"operation": "Matrix Rotate / Spiral / Set Zeroes", "time": "O(m * n)", "space": "O(1) aux", "note": "Reuse boundary rows/cols or 4-way swaps"},
                {"operation": "Binary exponentiation (Pow)", "time": "O(log |n|)", "space": "O(1)", "note": "Iterative bit-shift avoids recursion stack"},
                {"operation": "Multiply Strings (grade-school)", "time": "O(m * n)", "space": "O(m + n)", "note": "Digit products land at indices i + j and i + j + 1"},
                {"operation": "Detect Squares query", "time": "O(N) per count", "space": "O(N)", "note": "Iterate diagonal candidates + O(1) Counter lookups"},
            ],
            "traps": [
                "In Spiral Matrix, forgetting `if top <= bottom:` and `if left <= right:` guards before bottom/left legs, duplicating cells on single-row or single-column matrices.",
                "In Set Matrix Zeroes, overwriting row 0 / col 0 before finishing interior zeroing, or sharing `matrix[0][0]` for both row 0 and col 0 without a separate flag.",
                "In Multiply Strings, forgetting to strip leading zeros while keeping a single `'0'` when the product is zero.",
                "In Detect Squares, forgetting to reject degenerate zero-area squares where `px == qx` or `abs(px - qx) != abs(py - qy)`.",
            ],
        },
        "boss_quiz": [
            {
                "id": "math-geometry-q1",
                "scenario": (
                    "Zero out every row and column containing a `0` in an `m x n` matrix using O(1) extra space."
                ),
                "options": [
                    "Zero rows and columns immediately upon encountering a `0` during a single pass",
                    "Record zero flags inside row 0 and col 0 (with a separate boolean for row 0 / col 0 overlap), zero interior cells first, then handle col 0 and row 0 last",
                    "Store all zero coordinates in a hash set",
                    "Sort rows by minimum element",
                ],
                "correct_index": 1,
                "explanation": "Zeroing in-place immediately cascades false zeros across the matrix; using row 0 and col 0 as O(1) marker bitmaps cleanly separates detection from mutation.",
            },
            {
                "id": "math-geometry-q2",
                "scenario": (
                    "Given a stream of 2-D points (`add(point)` and `count(query)`), count axis-aligned "
                    "positive-area squares having `query = (qx, qy)` as one corner."
                ),
                "options": [
                    "Maintain a frequency Counter of `(x, y)` points; for each stored point `(px, py)` forming a valid non-zero diagonal (`abs(px - qx) == abs(py - qy) > 0`), add `freq[(px, qy)] * freq[(qx, py)]`",
                    "Check all O(N^3) triples of stored points on each query",
                    "Sort points by x and run sliding window",
                    "Build a Quadtree and run BFS",
                ],
                "correct_index": 0,
                "explanation": "Fixing the opposite diagonal corner `(px, py)` uniquely determines the other two corners `(px, qy)` and `(qx, py)`, yielding O(N) query time via O(1) hash lookups.",
            },
            {
                "id": "math-geometry-q3",
                "scenario": (
                    "Compute `x ** n` for float `x` and 32-bit signed integer `n` (possibly negative) in "
                    "O(log |n|) time and O(1) space."
                ),
                "options": [
                    "Multiply `x` in a loop `|n|` times",
                    "Split `n` into two halves once and multiply linearly",
                    "Use dynamic programming caching every power from 1 to `|n|`",
                    "Invert `x = 1/x` if `n < 0`, then iteratively square `base` and multiply `res *= base` whenever `n & 1` while shifting `n >>= 1`",
                ],
                "correct_index": 3,
                "explanation": "Iterative binary exponentiation halves `n` every step using O(1) space and handles negative exponents cleanly.",
            },
        ],
    },
    # ------------------------------------------------------------------
    # Act 18: Bit Manipulation
    # ------------------------------------------------------------------
    {
        "order": 18,
        "slug": "bit-manipulation",
        "title": "Bit Manipulation",
        "short_title": "Bit Manip",
        "expected_count": 7,
        "prerequisites": ["1d-dp"],
        "sprint_day": 7,
        "briefing": {
            "mental_model": (
                "Bitwise operators act on all 32 bits in parallel in O(1). Five identities unlock the "
                "entire NeetCode bit-manipulation set:\n"
                "1. `x ^ x == 0` and `x ^ 0 == x` (XOR cancels pairs in O(1) space).\n"
                "2. `n & (n - 1)` clears the lowest set 1-bit (Brian Kernighan popcount & power-of-two test).\n"
                "3. `dp[i] = dp[i >> 1] + (i & 1)` computes popcounts for `0..n` in O(n).\n"
                "4. Half-adder without `+`: sum without carry `a ^ b`, carry `(a & b) << 1`.\n"
                "5. **Python arbitrary-precision trap:** Python integers have infinite leading 1-bits when "
                "negative, so fixed-width 32-bit algorithms MUST mask with `MASK = 0xFFFFFFFF` and convert "
                "back if `a > 0x7FFFFFFF` (`~(a ^ MASK)`)."
            ),
            "triggers": [
                {
                    "signal": "Find the single non-duplicated number or missing number in `0..n` in O(1) space",
                    "reach_for": "XOR accumulator across all values (and indices `0..n` for Missing Number)",
                },
                {
                    "signal": "Count set bits in one integer or for every integer `0..n`",
                    "reach_for": "`n &= n - 1` loop for single number; `dp[i] = dp[i >> 1] + (i & 1)` for `0..n`",
                },
                {
                    "signal": "Reverse 32 bits of an unsigned integer",
                    "reach_for": "32-iteration loop: `res = (res << 1) | (n & 1); n >>= 1`",
                },
                {
                    "signal": "Add two signed 32-bit integers without `+` or `-`",
                    "reach_for": "Loop `a, b = (a ^ b) & MASK, ((a & b) << 1) & MASK` while `b != 0`, then restore Python sign",
                },
            ],
            "template": (
                "def add_32bit_no_plus(a: int, b: int) -> int:\n"
                "    # Python ints have arbitrary width -> mask explicitly to 32-bit two's complement\n"
                "    MASK = 0xFFFFFFFF\n"
                "    MAX_INT = 0x7FFFFFFF\n"
                "    while b != 0:\n"
                "        carry = ((a & b) << 1) & MASK\n"
                "        a = (a ^ b) & MASK\n"
                "        b = carry\n"
                "    return a if a <= MAX_INT else ~(a ^ MASK)\n"
            ),
            "complexity_table": [
                {"operation": "XOR single / missing number", "time": "O(n)", "space": "O(1)", "note": "Order-independent cancellation"},
                {"operation": "Brian Kernighan popcount", "time": "O(k) <= O(32)", "space": "O(1)", "note": "k = number of set bits"},
                {"operation": "Counting Bits 0..n", "time": "O(n)", "space": "O(n)", "note": "dp[i] = dp[i >> 1] + (i & 1)"},
                {"operation": "32-bit Sum without +/-", "time": "O(1) (<= 32 steps)", "space": "O(1)", "note": "Requires 0xFFFFFFFF mask in Python"},
            ],
            "traps": [
                "Infinite loop in Python's Sum of Two Integers when adding a negative number without masking `a` and `b` with `0xFFFFFFFF`.",
                "Forgetting operator precedence: `&`, `|`, `^` bind LOOSER than `==` and `<` — always parenthesize `(n & 1) == 0`.",
                "In Reverse Integer (signed 32-bit overflow check), using `% 10` and `// 10` on negative numbers in Python (which floors toward `-inf`): extract sign first or use `int(x / 10)` and `math.fmod`.",
                "Stopping Reverse Bits when `n == 0` instead of running all 32 bit shifts, dropping trailing zeros.",
            ],
        },
        "boss_quiz": [
            {
                "id": "bit-manipulation-q1",
                "scenario": (
                    "In Python, implementing `getSum(a, b)` with `while b: a, b = a ^ b, (a & b) << 1` "
                    "hangs forever on `getSum(-1, 1)`. Why, and how do you fix it?"
                ),
                "options": [
                    "XOR is undefined on negative ints in Python; cast to float first",
                    "Use `>> 1` instead of `<< 1` for the carry",
                    "Python ints have unbounded bit-width so carry shifts left forever; mask both `a` and `b` with `0xFFFFFFFF` each step and sign-extend at the end if `a > 0x7FFFFFFF`",
                    "Swap `a` and `b` before the loop",
                ],
                "correct_index": 2,
                "explanation": "Two's-complement carry propagation only terminates at bit 32 when explicitly truncated to 32 bits via `& 0xFFFFFFFF` in Python.",
            },
            {
                "id": "bit-manipulation-q2",
                "scenario": (
                    "Return an array `ans` of length `n + 1` where `ans[i]` is the number of 1-bits in the "
                    "binary representation of `i`, in strict O(n) time."
                ),
                "options": [
                    "Call Brian Kernighan's loop on every integer from 0 to n",
                    "Use DP recurrence `ans[i] = ans[i >> 1] + (i & 1)` (or `ans[i & (i - 1)] + 1`) in O(n)",
                    "Convert every integer to `bin(i)` and count `'1'` characters",
                    "XOR `i` with `i - 1` for each entry",
                ],
                "correct_index": 1,
                "explanation": "Shifting `i` right by 1 drops its LSB into an already-computed smaller index `i >> 1`, computing each popcount in O(1) for O(n) total.",
            },
            {
                "id": "bit-manipulation-q3",
                "scenario": (
                    "Every integer in `nums` appears twice except one unique integer. Find it in O(n) time "
                    "and O(1) extra space."
                ),
                "options": [
                    "XOR all elements together; duplicate pairs cancel (`x ^ x == 0`) leaving the unique number",
                    "Store counts in a Counter and pick count == 1",
                    "Sort the array and scan pairs in O(n log n)",
                    "Compute `sum(nums) % 2`",
                ],
                "correct_index": 0,
                "explanation": "XOR is commutative, associative, and self-inverse, cancelling every paired value in a single O(n) pass with O(1) memory.",
            },
        ],
    },
]
