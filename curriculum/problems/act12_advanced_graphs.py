from __future__ import annotations

from typing import Any

PROBLEMS: list[dict[str, Any]] = [
    # ------------------------------------------------------------------
    # #93 Network Delay Time
    # ------------------------------------------------------------------
    {
        "id": 93,
        "slug": "network-delay-time",
        "title": "Network Delay Time",
        "act_slug": "advanced-graphs",
        "order": 1,
        "difficulty": "Medium",
        "pattern_tags": ["Dijkstra", "Shortest Path", "Heap / Priority Queue", "Directed Graph"],
        "statement": (
            "You are given a network of `n` nodes labeled from `1` to `n`, and a list of directed "
            "travel times `times` where `times[i] = [u, v, w]` means a signal travels from source "
            "node `u` to target node `v` in `w` units of time (`w >= 0`).\n\n"
            "We send a signal from a given starting node `k`. Return the **minimum time** it takes "
            "for all `n` nodes to receive the signal. If it is impossible for all `n` nodes to receive "
            "the signal, return `-1`."
        ),
        "examples": [
            {
                "input": "times = [[2,1,1],[2,3,1],[3,4,1]], n = 4, k = 2",
                "output": "2",
                "explanation": "Node 2 reaches 1 (time 1), 3 (time 1), and 4 via 3 (time 2). Max time is 2.",
            },
            {
                "input": "times = [[1,2,1]], n = 2, k = 1",
                "output": "1",
                "explanation": "Signal reaches node 2 in 1 unit.",
            },
            {
                "input": "times = [[1,2,1]], n = 2, k = 2",
                "output": "-1",
                "explanation": "Directed edge goes 1 -> 2, so node 1 is unreachable from node 2.",
            },
        ],
        "constraints": [
            "1 <= k <= n <= 100",
            "1 <= len(times) <= 6000",
            "1 <= u, v <= n and u != v",
            "0 <= w <= 100",
            "All pairs `(u, v)` are unique (no parallel edges).",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:\n"
            "        pass\n"
        ),
        "method_name": "networkDelayTime",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "4-node broadcast from 2", "input": [[[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2], "expected": 2},
            {"name": "2-node reachable", "input": [[[1, 2, 1]], 2, 1], "expected": 1},
            {"name": "2-node unreachable", "input": [[[1, 2, 1]], 2, 2], "expected": -1},
        ],
        "hidden_tests": [
            {
                "name": "Shorter indirect path beats direct edge",
                "input": [[[1, 2, 10], [1, 3, 2], [3, 2, 3]], 3, 1],
                "expected": 5,
            },
            {
                "name": "Zero-weight edges",
                "input": [[[1, 2, 0], [2, 3, 0], [3, 4, 0]], 4, 1],
                "expected": 0,
            },
            {
                "name": "Cycle in graph handled cleanly",
                "input": [[[1, 2, 1], [2, 3, 2], [3, 1, 1], [2, 4, 5]], 4, 1],
                "expected": 6,
            },
            {
                "name": "Disconnected island returns -1",
                "input": [[[1, 2, 1], [2, 3, 1], [4, 5, 1]], 5, 1],
                "expected": -1,
            },
            {
                "name": "Dense diamond with multiple relaxations",
                "input": [
                    [[1, 2, 4], [1, 3, 1], [3, 2, 2], [2, 4, 1], [3, 4, 5], [4, 5, 3], [2, 5, 8]],
                    5,
                    1,
                ],
                "expected": 7,
            },
        ],
        "hints": [
            "Because all edge weights are non-negative (`w >= 0`), the shortest arrival time from `k` to every node is found by Dijkstra's algorithm.",
            "Build an adjacency list `adj[u].append((v, w))` and use a min-heap seeded with `(0, k)`.",
            "Skip stale heap entries whenever `d > dist[u]`. After the heap empties, if `len(dist) < n` return `-1`; otherwise return `max(dist.values())`.",
        ],
        "solution": {
            "code": (
                "from collections import defaultdict\n"
                "import heapq\n"
                "\n"
                "class Solution:\n"
                "    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:\n"
                "        adj: defaultdict[int, list[tuple[int, int]]] = defaultdict(list)\n"
                "        for u, v, w in times:\n"
                "            adj[u].append((v, w))\n"
                "\n"
                "        dist: dict[int, int] = {}\n"
                "        heap: list[tuple[int, int]] = [(0, k)]\n"
                "        while heap:\n"
                "            d, u = heapq.heappop(heap)\n"
                "            if u in dist:\n"
                "                continue\n"
                "            dist[u] = d\n"
                "            if len(dist) == n:\n"
                "                break\n"
                "            for v, w in adj[u]:\n"
                "                if v not in dist:\n"
                "                    heapq.heappush(heap, (d + w, v))\n"
                "\n"
                "        return max(dist.values()) if len(dist) == n else -1\n"
            ),
            "time_complexity": "O(E log V)",
            "space_complexity": "O(V + E)",
            "explanation": (
                "Dijkstra's algorithm settles each reachable node on its first pop from the min-heap. "
                "The broadcast finishes at the maximum settled distance, or `-1` if fewer than `n` nodes are settled."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #94 Reconstruct Itinerary
    # ------------------------------------------------------------------
    {
        "id": 94,
        "slug": "reconstruct-itinerary",
        "title": "Reconstruct Itinerary",
        "act_slug": "advanced-graphs",
        "order": 2,
        "difficulty": "Hard",
        "pattern_tags": ["Eulerian Path", "Hierholzer's Algorithm", "DFS", "Heap / Priority Queue"],
        "statement": (
            "You are given a list of airline `tickets` where `tickets[i] = [from_i, to_i]` represents "
            "the departure and arrival airports of one flight. Reconstruct the itinerary in order and "
            "return it.\n\n"
            "All tickets belong to a traveler who departs from `\"JFK\"`, so the itinerary must begin "
            "with `\"JFK\"`. Every ticket must be used **once and only once**. If there are multiple "
            "valid itineraries, return the itinerary that has the **smallest lexical order** when read "
            "as a sequence of airport codes."
        ),
        "examples": [
            {
                "input": 'tickets = [["MUC","LHR"],["JFK","MUC"],["SFO","SJC"],["LHR","SFO"]]',
                "output": '["JFK","MUC","LHR","SFO","SJC"]',
                "explanation": "A unique directed path uses all 4 tickets starting from JFK.",
            },
            {
                "input": 'tickets = [["JFK","SFO"],["JFK","ATL"],["SFO","ATL"],["ATL","JFK"],["ATL","SFO"]]',
                "output": '["JFK","ATL","JFK","SFO","ATL","SFO"]',
                "explanation": "Between two valid itineraries, JFK -> ATL -> ... is lexicographically smaller than JFK -> SFO -> ...",
            },
        ],
        "constraints": [
            "1 <= len(tickets) <= 300",
            "len(tickets[i]) == 2",
            "Airport codes consist of 3 uppercase English letters and `from_i != to_i`.",
            "At least one valid itinerary starting from `\"JFK\"` is guaranteed to exist.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def findItinerary(self, tickets: list[list[str]]) -> list[str]:\n"
            "        pass\n"
        ),
        "method_name": "findItinerary",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {
                "name": "Linear chain itinerary",
                "input": [[["MUC", "LHR"], ["JFK", "MUC"], ["SFO", "SJC"], ["LHR", "SFO"]]],
                "expected": ["JFK", "MUC", "LHR", "SFO", "SJC"],
            },
            {
                "name": "Lexicographically smallest among cycles",
                "input": [[["JFK", "SFO"], ["JFK", "ATL"], ["SFO", "ATL"], ["ATL", "JFK"], ["ATL", "SFO"]]],
                "expected": ["JFK", "ATL", "JFK", "SFO", "ATL", "SFO"],
            },
        ],
        "hidden_tests": [
            {
                "name": "Dead-end lex-first branch must be visited last",
                "input": [[["JFK", "KUL"], ["JFK", "NRT"], ["NRT", "JFK"]]],
                "expected": ["JFK", "NRT", "JFK", "KUL"],
            },
            {
                "name": "Single ticket",
                "input": [[["JFK", "LAX"]]],
                "expected": ["JFK", "LAX"],
            },
            {
                "name": "Duplicate identical tickets",
                "input": [[["JFK", "ATL"], ["ATL", "JFK"], ["JFK", "ATL"], ["ATL", "SFO"]]],
                "expected": ["JFK", "ATL", "JFK", "ATL", "SFO"],
            },
            {
                "name": "Multiple nested cycles from JFK",
                "input": [
                    [["JFK", "AAA"], ["AAA", "JFK"], ["JFK", "BBB"], ["BBB", "JFK"], ["JFK", "CCC"]],
                ],
                "expected": ["JFK", "AAA", "JFK", "BBB", "JFK", "CCC"],
            },
            {
                "name": "Round trip ending back at JFK",
                "input": [[["JFK", "SFO"], ["SFO", "LAX"], ["LAX", "JFK"]]],
                "expected": ["JFK", "SFO", "LAX", "JFK"],
            },
        ],
        "hints": [
            "Using every directed edge exactly once starting at `\"JFK\"` is an **Eulerian path** problem.",
            "Greedy forward traversal fails when the lexicographically smallest edge leads to a dead end (e.g., `JFK -> KUL` while `JFK -> NRT -> JFK` still remains).",
            "Apply **Hierholzer's algorithm**: sort each airport's destinations in reverse order (so `.pop()` yields the lexicographically smallest in O(1)), walk edges until stuck, append the stuck airport to `route`, and reverse `route` at the end.",
        ],
        "solution": {
            "code": (
                "from collections import defaultdict\n"
                "\n"
                "class Solution:\n"
                "    def findItinerary(self, tickets: list[list[str]]) -> list[str]:\n"
                "        adj: defaultdict[str, list[str]] = defaultdict(list)\n"
                "        for src, dst in sorted(tickets, reverse=True):\n"
                "            adj[src].append(dst)\n"
                "\n"
                "        route: list[str] = []\n"
                "        stack = ['JFK']\n"
                "        while stack:\n"
                "            while adj[stack[-1]]:\n"
                "                stack.append(adj[stack[-1]].pop())\n"
                "            route.append(stack.pop())\n"
                "        route.reverse()\n"
                "        return route\n"
            ),
            "time_complexity": "O(E log E)",
            "space_complexity": "O(V + E)",
            "explanation": (
                "Sorting tickets in reverse puts the lexicographically smallest destination at the end of "
                "each adjacency list for O(1) `.pop()`. Iterative Hierholzer's algorithm records airports in "
                "postorder when out-edges are exhausted, so reversing `route` produces the exact Eulerian path."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #95 Min Cost to Connect All Points
    # ------------------------------------------------------------------
    {
        "id": 95,
        "slug": "min-cost-to-connect-all-points",
        "title": "Min Cost to Connect All Points",
        "act_slug": "advanced-graphs",
        "order": 3,
        "difficulty": "Medium",
        "pattern_tags": ["Minimum Spanning Tree", "Prim's Algorithm", "Kruskal's Algorithm"],
        "statement": (
            "You are given an array `points` representing integer coordinates of points on a 2-D plane, "
            "where `points[i] = [xi, yi]`.\n\n"
            "The cost of connecting two points `[xi, yi]` and `[xj, yj]` is the **Manhattan distance** "
            "between them: `|xi - xj| + |yi - yj|`.\n\n"
            "Return the **minimum cost** to make all points connected. All points are connected if "
            "there is exactly one simple path between any two points (a Minimum Spanning Tree)."
        ),
        "examples": [
            {
                "input": "points = [[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]]",
                "output": "20",
                "explanation": "MST connects (0,0)-(2,2) [4], (2,2)-(5,2) [3], (5,2)-(7,0) [4], and (2,2)-(3,10) [9] for total 20.",
            },
            {
                "input": "points = [[3, 12], [-2, 5], [-4, 1]]",
                "output": "18",
                "explanation": "Connect (-4,1)-(-2,5) [6] and (-2,5)-(3,12) [12] for total 18.",
            },
        ],
        "constraints": [
            "1 <= len(points) <= 1000",
            "-10^6 <= xi, yi <= 10^6",
            "All pairs `(xi, yi)` are distinct.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def minCostConnectPoints(self, points: list[list[int]]) -> int:\n"
            "        pass\n"
        ),
        "method_name": "minCostConnectPoints",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {
                "name": "Five points example",
                "input": [[[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]]],
                "expected": 20,
            },
            {
                "name": "Three points with negative coords",
                "input": [[[3, 12], [-2, 5], [-4, 1]]],
                "expected": 18,
            },
        ],
        "hidden_tests": [
            {"name": "Single point costs 0", "input": [[[0, 0]]], "expected": 0},
            {"name": "Two points", "input": [[[-1000000, -1000000], [1000000, 1000000]]], "expected": 4000000},
            {"name": "Unit square 4 points", "input": [[[0, 0], [1, 0], [0, 1], [1, 1]]], "expected": 3},
            {"name": "Collinear points", "input": [[[0, 0], [10, 0], [3, 0], [7, 0]]], "expected": 10},
            {
                "name": "Star geometry around origin",
                "input": [[[0, 0], [0, 5], [0, -5], [5, 0], [-5, 0]]],
                "expected": 20,
            },
        ],
        "hints": [
            "This is a Minimum Spanning Tree (MST) problem on a complete graph of `n` vertices (`E = O(n^2)` edges).",
            "Because the graph is dense, **O(n^2) dense Prim's algorithm** (without materializing all `n^2` edges into a heap or sorting them) is both faster and uses only O(n) space.",
            "Maintain `min_dist[i]` = cheapest Manhattan edge from the current MST to unvisited vertex `i`. Each of the `n` iterations selects the unvisited vertex `u` with smallest `min_dist[u]`, adds `min_dist[u]` to `total`, and relaxes `min_dist[v]` for all unvisited `v`.",
        ],
        "solution": {
            "code": (
                "import math\n"
                "\n"
                "class Solution:\n"
                "    def minCostConnectPoints(self, points: list[list[int]]) -> int:\n"
                "        n = len(points)\n"
                "        in_mst = [False] * n\n"
                "        min_dist = [math.inf] * n\n"
                "        min_dist[0] = 0\n"
                "        total = 0\n"
                "\n"
                "        for _ in range(n):\n"
                "            u = -1\n"
                "            best = math.inf\n"
                "            for i in range(n):\n"
                "                if not in_mst[i] and min_dist[i] < best:\n"
                "                    best = min_dist[i]\n"
                "                    u = i\n"
                "            in_mst[u] = True\n"
                "            total += int(best)\n"
                "            ux, uy = points[u]\n"
                "            for v in range(n):\n"
                "                if not in_mst[v]:\n"
                "                    d = abs(ux - points[v][0]) + abs(uy - points[v][1])\n"
                "                    if d < min_dist[v]:\n"
                "                        min_dist[v] = d\n"
                "\n"
                "        return total\n"
            ),
            "time_complexity": "O(n^2)",
            "space_complexity": "O(n)",
            "explanation": (
                "Dense Prim's algorithm computes Manhattan edge weights on the fly and tracks the best "
                "frontier edge for each unvisited node in an O(n) array, avoiding O(n^2) memory and log factors."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #96 Swim in Rising Water
    # ------------------------------------------------------------------
    {
        "id": 96,
        "slug": "swim-in-rising-water",
        "title": "Swim in Rising Water",
        "act_slug": "advanced-graphs",
        "order": 4,
        "difficulty": "Hard",
        "pattern_tags": ["Dijkstra", "Minimax Path", "Heap / Priority Queue", "Grid"],
        "statement": (
            "You are given an `n x n` integer matrix `grid` where each value `grid[i][j]` represents "
            "the elevation at point `(i, j)`. The elevations are a permutation of `0, 1, ..., n^2 - 1`.\n\n"
            "At time `t`, the water depth everywhere is `t`. You can swim from a square to a "
            "4-directionally adjacent square if and only if the elevation of **both** squares is at "
            "most `t`. You can swim infinite distances in zero time.\n\n"
            "Return the **least time `t`** until you can reach the bottom-right square `(n - 1, n - 1)` "
            "starting from the top-left square `(0, 0)`."
        ),
        "examples": [
            {
                "input": "grid = [[0, 2], [1, 3]]",
                "output": "3",
                "explanation": "You must wait until t = 3 because destination cell (1,1) has elevation 3.",
            },
            {
                "input": "grid = [[0,1,2,3,4],[24,23,22,21,5],[12,13,14,15,16],[11,17,18,19,20],[10,9,8,7,6]]",
                "output": "16",
                "explanation": "Following the spiral 0->1->2->3->4->5->16->15->14->13->12->11->10->9->8->7->6 peaks at elevation 16.",
            },
        ],
        "constraints": [
            "1 <= n <= 50",
            "0 <= grid[i][j] < n^2",
            "Each value in `grid` is unique.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def swimInWater(self, grid: list[list[int]]) -> int:\n"
            "        pass\n"
        ),
        "method_name": "swimInWater",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "2x2 grid", "input": [[[0, 2], [1, 3]]], "expected": 3},
            {
                "name": "5x5 spiral grid",
                "input": [
                    [
                        [0, 1, 2, 3, 4],
                        [24, 23, 22, 21, 5],
                        [12, 13, 14, 15, 16],
                        [11, 17, 18, 19, 20],
                        [10, 9, 8, 7, 6],
                    ]
                ],
                "expected": 16,
            },
        ],
        "hidden_tests": [
            {"name": "1x1 grid", "input": [[[0]]], "expected": 0},
            {
                "name": "Start cell is highest bottleneck",
                "input": [[[3, 2], [1, 0]]],
                "expected": 3,
            },
            {
                "name": "Detour around high center wall",
                "input": [[[0, 1, 8], [7, 6, 2], [5, 4, 3]]],
                "expected": 6,
            },
            {
                "name": "Low corridor winding through 3x3",
                "input": [[[0, 8, 7], [1, 2, 6], [5, 3, 4]]],
                "expected": 4,
            },
            {
                "name": "4x4 grid with direct vs winding path",
                "input": [
                    [
                        [0, 15, 14, 13],
                        [1, 2, 12, 11],
                        [10, 3, 4, 9],
                        [8, 7, 5, 6],
                    ]
                ],
                "expected": 6,
            },
        ],
        "hints": [
            "We want a path from `(0, 0)` to `(n - 1, n - 1)` that **minimizes the maximum elevation** along the path.",
            "Replace sum-relaxation in Dijkstra's algorithm with max-relaxation: `next_t = max(cur_t, grid[nr][nc])`.",
            "Seed a min-heap with `(grid[0][0], 0, 0)` and mark cells visited when pushed (or popped). The first time `(n - 1, n - 1)` is popped, its `cur_t` is guaranteed optimal.",
        ],
        "solution": {
            "code": (
                "import heapq\n"
                "\n"
                "class Solution:\n"
                "    def swimInWater(self, grid: list[list[int]]) -> int:\n"
                "        n = len(grid)\n"
                "        visited = [[False] * n for _ in range(n)]\n"
                "        visited[0][0] = True\n"
                "        heap: list[tuple[int, int, int]] = [(grid[0][0], 0, 0)]\n"
                "\n"
                "        while heap:\n"
                "            t, r, c = heapq.heappop(heap)\n"
                "            if r == n - 1 and c == n - 1:\n"
                "                return t\n"
                "            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):\n"
                "                nr, nc = r + dr, c + dc\n"
                "                if 0 <= nr < n and 0 <= nc < n and not visited[nr][nc]:\n"
                "                    visited[nr][nc] = True\n"
                "                    nxt_t = grid[nr][nc] if grid[nr][nc] > t else t\n"
                "                    heapq.heappush(heap, (nxt_t, nr, nc))\n"
                "        return -1\n"
            ),
            "time_complexity": "O(n^2 log n)",
            "space_complexity": "O(n^2)",
            "explanation": (
                "Minimax Dijkstra always expands the reachable frontier cell with the smallest required "
                "water level `max(path elevations)`, guaranteeing optimality on the first visit to `(n-1, n-1)`."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #97 Alien Dictionary
    # ------------------------------------------------------------------
    {
        "id": 97,
        "slug": "alien-dictionary",
        "title": "Alien Dictionary",
        "act_slug": "advanced-graphs",
        "order": 5,
        "difficulty": "Hard",
        "pattern_tags": ["Topological Sort", "Kahn's Algorithm", "Directed Graph", "String"],
        "statement": (
            "There is a new alien language that uses the English lowercase alphabet, but the order "
            "among its letters is unknown to you.\n\n"
            "You are given a list of strings `words` from the alien language's dictionary, where the "
            "strings in `words` are **sorted lexicographically** according to the rules of this new language.\n\n"
            "Derive and return a string of the **unique letters** in `words` sorted in strictly "
            "increasing order according to the alien language's rules. If there is no valid ordering, "
            "return `\"\"`. If multiple valid orderings exist, return **any** of them."
        ),
        "examples": [
            {
                "input": 'words = ["wrt", "wrf", "er", "ett", "rftt"]',
                "output": '"wertf"',
                "explanation": "Adjacent pairs imply t->f, w->e, r->t, e->r, uniquely yielding w->e->r->t->f.",
            },
            {
                "input": 'words = ["z", "x"]',
                "output": '"zx"',
                "explanation": "'z' precedes 'x'.",
            },
            {
                "input": 'words = ["z", "x", "z"]',
                "output": '""',
                "explanation": "Contradiction: z -> x and x -> z form a cycle, so no valid order exists.",
            },
        ],
        "constraints": [
            "1 <= len(words) <= 100",
            "1 <= len(words[i]) <= 100",
            "`words[i]` consists only of lowercase English letters.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def alienOrder(self, words: list[str]) -> str:\n"
            "        pass\n"
        ),
        "method_name": "alienOrder",
        "runner_type": "custom_validator",
        "comparison_mode": "exact",
        "validator_code": (
            "from collections import deque\n"
            "\n"
            "def validate(user_module, test_input, expected):\n"
            "    sol_cls = getattr(user_module, 'Solution', None)\n"
            "    if sol_cls is None:\n"
            "        return False, None, \"Class 'Solution' is not defined.\"\n"
            "    sol = sol_cls()\n"
            "    if not hasattr(sol, 'alienOrder'):\n"
            "        return False, None, \"Solution has no method 'alienOrder'.\"\n"
            "    words = list(test_input[0])\n"
            "    actual = sol.alienOrder(list(words))\n"
            "    if not isinstance(actual, str):\n"
            "        return False, actual, f'Expected str return value, got {type(actual).__name__}'\n"
            "\n"
            "    chars = {ch for w in words for ch in w}\n"
            "    adj = {ch: set() for ch in chars}\n"
            "    indeg = {ch: 0 for ch in chars}\n"
            "    edges = []\n"
            "    valid_input = True\n"
            "    for w1, w2 in zip(words, words[1:]):\n"
            "        min_len = min(len(w1), len(w2))\n"
            "        if len(w1) > len(w2) and w1[:min_len] == w2[:min_len]:\n"
            "            valid_input = False\n"
            "            break\n"
            "        for c1, c2 in zip(w1, w2):\n"
            "            if c1 != c2:\n"
            "                if c2 not in adj[c1]:\n"
            "                    adj[c1].add(c2)\n"
            "                    indeg[c2] += 1\n"
            "                    edges.append((c1, c2))\n"
            "                break\n"
            "\n"
            "    if valid_input:\n"
            "        q = deque([c for c, d in indeg.items() if d == 0])\n"
            "        seen = 0\n"
            "        while q:\n"
            "            u = q.popleft()\n"
            "            seen += 1\n"
            "            for v in adj[u]:\n"
            "                indeg[v] -= 1\n"
            "                if indeg[v] == 0:\n"
            "                    q.append(v)\n"
            "        valid_input = (seen == len(chars))\n"
            "\n"
            "    if not valid_input:\n"
            "        if actual == '':\n"
            "            return True, actual, None\n"
            "        return False, actual, f'No valid ordering exists; expected \"\", got {actual!r}'\n"
            "\n"
            "    if len(actual) != len(chars) or set(actual) != chars:\n"
            "        return False, actual, f'Result must contain each unique letter {sorted(chars)} exactly once, got {actual!r}'\n"
            "    pos = {ch: i for i, ch in enumerate(actual)}\n"
            "    for u, v in edges:\n"
            "        if pos[u] >= pos[v]:\n"
            "            return False, actual, f'Constraint violated: {u!r} must precede {v!r} in {actual!r}'\n"
            "    return True, actual, None\n"
        ),
        "visible_tests": [
            {"name": "Unique 5-letter ordering", "input": [["wrt", "wrf", "er", "ett", "rftt"]], "expected": "wertf"},
            {"name": "Two single-letter words", "input": [["z", "x"]], "expected": "zx"},
            {"name": "Cycle contradiction", "input": [["z", "x", "z"]], "expected": ""},
        ],
        "hidden_tests": [
            {"name": "Invalid prefix rule (abc before ab)", "input": [["abc", "ab"]], "expected": ""},
            {"name": "Valid prefix rule (ab before abc)", "input": [["ab", "abc"]], "expected": "abc"},
            {"name": "Single word with repeated letters", "input": [["zzx"]], "expected": "zx"},
            {"name": "Disconnected alphabet components", "input": [["a", "b", "ca", "cc"]], "expected": "abc"},
            {"name": "Duplicate consecutive words", "input": [["wrt", "wrt", "wrf"]], "expected": "wrtf"},
            {"name": "Three-cycle invalid order", "input": [["a", "b", "c", "a"]], "expected": ""},
        ],
        "hints": [
            "Every adjacent pair `(w1, w2)` gives at most ONE ordering constraint: at the first index where `w1[i] != w2[i]`, add directed edge `w1[i] -> w2[i]` and stop comparing that pair.",
            "Watch the critical edge case: if `w2` is a strict prefix of `w1` (e.g., `[\"abc\", \"ab\"]`), the dictionary is invalid by definition—immediately return `\"\"`.",
            "Seed the graph with ALL unique characters appearing anywhere in `words` (even unconstrained ones), deduplicate edges so in-degrees are accurate, and run Kahn's BFS topological sort; return `\"\"` if the output length `< len(unique_chars)`.",
        ],
        "solution": {
            "code": (
                "from collections import deque\n"
                "\n"
                "class Solution:\n"
                "    def alienOrder(self, words: list[str]) -> str:\n"
                "        adj: dict[str, set[str]] = {ch: set() for w in words for ch in w}\n"
                "        indeg: dict[str, int] = {ch: 0 for ch in adj}\n"
                "\n"
                "        for w1, w2 in zip(words, words[1:]):\n"
                "            min_len = min(len(w1), len(w2))\n"
                "            if len(w1) > len(w2) and w1[:min_len] == w2[:min_len]:\n"
                "                return ''\n"
                "            for c1, c2 in zip(w1, w2):\n"
                "                if c1 != c2:\n"
                "                    if c2 not in adj[c1]:\n"
                "                        adj[c1].add(c2)\n"
                "                        indeg[c2] += 1\n"
                "                    break\n"
                "\n"
                "        q = deque([ch for ch, deg in indeg.items() if deg == 0])\n"
                "        order: list[str] = []\n"
                "        while q:\n"
                "            u = q.popleft()\n"
                "            order.append(u)\n"
                "            for v in adj[u]:\n"
                "                indeg[v] -= 1\n"
                "                if indeg[v] == 0:\n"
                "                    q.append(v)\n"
                "\n"
                "        return ''.join(order) if len(order) == len(adj) else ''\n"
            ),
            "time_complexity": "O(C) where C = total characters across all words",
            "space_complexity": "O(U + min(U^2, N)) where U <= 26 unique letters",
            "explanation": (
                "Adjacent word comparisons extract the precedence DAG (rejecting invalid prefix inversions). "
                "Kahn's BFS topological sort emits a valid letter order or detects cycles when fewer than `U` "
                "letters are resolved."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #98 Cheapest Flights Within K Stops
    # ------------------------------------------------------------------
    {
        "id": 98,
        "slug": "cheapest-flights-within-k-stops",
        "title": "Cheapest Flights Within K Stops",
        "act_slug": "advanced-graphs",
        "order": 6,
        "difficulty": "Medium",
        "pattern_tags": ["Bellman-Ford", "Shortest Path", "Dynamic Programming", "Directed Graph"],
        "statement": (
            "There are `n` cities connected by some number of flights. You are given an array `flights` "
            "where `flights[i] = [from_i, to_i, price_i]` indicates a one-way flight from city `from_i` "
            "to city `to_i` with cost `price_i`.\n\n"
            "You are also given three integers `src`, `dst`, and `k`. Return the **cheapest price** "
            "from `src` to `dst` with **at most `k` intermediate stops**. If there is no such route, "
            "return `-1`."
        ),
        "examples": [
            {
                "input": "n = 4, flights = [[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]], src = 0, dst = 3, k = 1",
                "output": "700",
                "explanation": "With at most 1 stop, 0 -> 1 -> 3 costs 700 (0 -> 1 -> 2 -> 3 costs 400 but uses 2 stops).",
            },
            {
                "input": "n = 3, flights = [[0,1,100],[1,2,100],[0,2,500]], src = 0, dst = 2, k = 1",
                "output": "200",
                "explanation": "0 -> 1 -> 2 uses 1 stop and costs 200.",
            },
            {
                "input": "n = 3, flights = [[0,1,100],[1,2,100],[0,2,500]], src = 0, dst = 2, k = 0",
                "output": "500",
                "explanation": "With 0 stops allowed, only the direct flight 0 -> 2 (cost 500) is valid.",
            },
        ],
        "constraints": [
            "1 <= n <= 100",
            "0 <= len(flights) <= (n * (n - 1) / 2)",
            "0 <= from_i, to_i < n and from_i != to_i",
            "1 <= price_i <= 10^4",
            "0 <= src, dst, k < n and src != dst",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:\n"
            "        pass\n"
        ),
        "method_name": "findCheapestPrice",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {
                "name": "Stop limit rejects cheaper 2-stop path",
                "input": [4, [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]], 0, 3, 1],
                "expected": 700,
            },
            {
                "name": "1 stop cheaper than direct",
                "input": [3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 1],
                "expected": 200,
            },
            {
                "name": "0 stops forces direct flight",
                "input": [3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 0],
                "expected": 500,
            },
        ],
        "hidden_tests": [
            {
                "name": "Unreachable within k stops",
                "input": [4, [[0, 1, 10], [1, 2, 10], [2, 3, 10]], 0, 3, 1],
                "expected": -1,
            },
            {
                "name": "Reachable with exact k stops",
                "input": [4, [[0, 1, 10], [1, 2, 10], [2, 3, 10]], 0, 3, 2],
                "expected": 30,
            },
            {
                "name": "No flights at all",
                "input": [3, [], 0, 2, 1],
                "expected": -1,
            },
            {
                "name": "More expensive earlier path unlocks cheaper finish within stop limit",
                "input": [
                    5,
                    [[0, 1, 5], [1, 2, 5], [0, 3, 2], [3, 1, 2], [1, 4, 1], [4, 2, 1]],
                    0,
                    2,
                    2,
                ],
                "expected": 7,
            },
            {
                "name": "Graph with cycle does not loop infinitely",
                "input": [3, [[0, 1, 10], [1, 0, 10]], 0, 2, 2],
                "expected": -1,
            },
        ],
        "hints": [
            "At most `k` intermediate stops means at most **`k + 1` flight edges**.",
            "Standard Dijkstra that visits each node once can fail: a more expensive path to node `u` with fewer stops might be the only one able to reach `dst` within `k` stops.",
            "Use **Bellman-Ford** for `k + 1` rounds: in each round, copy `nxt = prices.copy()` and relax every edge `(u, v, w)` strictly from the previous round's `prices[u]` into `nxt[v]` so paths never advance more than one edge per round.",
        ],
        "solution": {
            "code": (
                "import math\n"
                "\n"
                "class Solution:\n"
                "    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:\n"
                "        prices = [math.inf] * n\n"
                "        prices[src] = 0\n"
                "\n"
                "        for _ in range(k + 1):\n"
                "            nxt = prices.copy()\n"
                "            updated = False\n"
                "            for u, v, w in flights:\n"
                "                if prices[u] != math.inf and prices[u] + w < nxt[v]:\n"
                "                    nxt[v] = prices[u] + w\n"
                "                    updated = True\n"
                "            prices = nxt\n"
                "            if not updated:\n"
                "                break\n"
                "\n"
                "        return -1 if prices[dst] == math.inf else int(prices[dst])\n"
            ),
            "time_complexity": "O(k * E)",
            "space_complexity": "O(V)",
            "explanation": (
                "Relaxing edges from a frozen snapshot `prices` into `nxt` for `k + 1` iterations enforces "
                "the exact invariant that after round `r`, `prices[v]` is the minimum cost to reach `v` using "
                "at most `r` flights."
            ),
        },
    },
]
