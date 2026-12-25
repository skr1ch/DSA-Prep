from __future__ import annotations

from typing import Any

INF = 2147483647

PROBLEMS: list[dict[str, Any]] = [
    # ------------------------------------------------------------------
    # #80 Number of Islands
    # ------------------------------------------------------------------
    {
        "id": 80,
        "slug": "number-of-islands",
        "title": "Number of Islands",
        "act_slug": "graphs",
        "order": 1,
        "difficulty": "Medium",
        "pattern_tags": ["Grid DFS", "BFS", "Connected Components"],
        "statement": (
            "Given an `m x n` 2-D binary grid `grid` representing a map of `'1'`s (land) and `'0'`s "
            "(water), return the **number of islands**.\n\n"
            "An island is surrounded by water and is formed by connecting adjacent land cells "
            "horizontally or vertically. You may assume all four edges of the grid are surrounded by water."
        ),
        "examples": [
            {
                "input": 'grid = [["1","1","1","1","0"],["1","1","0","1","0"],["1","1","0","0","0"],["0","0","0","0","0"]]',
                "output": "1",
                "explanation": "All land cells form one single 4-connected component.",
            },
            {
                "input": 'grid = [["1","1","0","0","0"],["1","1","0","0","0"],["0","0","1","0","0"],["0","0","0","1","1"]]',
                "output": "3",
                "explanation": "Diagonal land cells do not connect, yielding 3 separate islands.",
            },
        ],
        "constraints": [
            "1 <= m, n <= 300",
            "`grid[i][j]` is `'0'` or `'1'`.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def numIslands(self, grid: list[list[str]]) -> int:\n"
            "        pass\n"
        ),
        "method_name": "numIslands",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {
                "name": "Single large island",
                "input": [
                    [
                        ["1", "1", "1", "1", "0"],
                        ["1", "1", "0", "1", "0"],
                        ["1", "1", "0", "0", "0"],
                        ["0", "0", "0", "0", "0"],
                    ]
                ],
                "expected": 1,
            },
            {
                "name": "Three separate islands",
                "input": [
                    [
                        ["1", "1", "0", "0", "0"],
                        ["1", "1", "0", "0", "0"],
                        ["0", "0", "1", "0", "0"],
                        ["0", "0", "0", "1", "1"],
                    ]
                ],
                "expected": 3,
            },
        ],
        "hidden_tests": [
            {"name": "All water", "input": [[["0", "0"], ["0", "0"]]], "expected": 0},
            {"name": "All land", "input": [[["1", "1"], ["1", "1"]]], "expected": 1},
            {"name": "Single land cell", "input": [[["1"]]], "expected": 1},
            {"name": "Single water cell", "input": [[["0"]]], "expected": 0},
            {
                "name": "Checkerboard diagonals are separate islands",
                "input": [[["1", "0", "1"], ["0", "1", "0"], ["1", "0", "1"]]],
                "expected": 5,
            },
            {
                "name": "U-shaped single island",
                "input": [[["1", "0", "1"], ["1", "0", "1"], ["1", "1", "1"]]],
                "expected": 1,
            },
        ],
        "hints": [
            "Treat each `'1'` cell as a graph vertex with edges to its 4 orthogonal `'1'` neighbors; counting islands is counting connected components.",
            "Scan every cell `(r, c)`. Whenever `grid[r][c] == '1'`, increment `islands` and flood-fill its entire component with BFS or iterative DFS.",
            "Mark visited cells as `'0'` immediately upon pushing them onto the queue/stack (not when popping!) to avoid pushing duplicate cells.",
        ],
        "solution": {
            "code": (
                "from collections import deque\n"
                "\n"
                "class Solution:\n"
                "    def numIslands(self, grid: list[list[str]]) -> int:\n"
                "        rows, cols = len(grid), len(grid[0])\n"
                "        islands = 0\n"
                "        for r in range(rows):\n"
                "            for c in range(cols):\n"
                "                if grid[r][c] == '1':\n"
                "                    islands += 1\n"
                "                    grid[r][c] = '0'\n"
                "                    q: deque[tuple[int, int]] = deque([(r, c)])\n"
                "                    while q:\n"
                "                        cr, cc = q.popleft()\n"
                "                        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):\n"
                "                            nr, nc = cr + dr, cc + dc\n"
                "                            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == '1':\n"
                "                                grid[nr][nc] = '0'\n"
                "                                q.append((nr, nc))\n"
                "        return islands\n"
            ),
            "time_complexity": "O(m * n)",
            "space_complexity": "O(min(m, n)) BFS queue",
            "explanation": (
                "Each `'1'` cell triggers one BFS flood-fill that sinks its entire connected component to `'0'`, "
                "visiting every cell a constant number of times."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #81 Max Area of Island
    # ------------------------------------------------------------------
    {
        "id": 81,
        "slug": "max-area-of-island",
        "title": "Max Area of Island",
        "act_slug": "graphs",
        "order": 2,
        "difficulty": "Medium",
        "pattern_tags": ["Grid DFS", "BFS", "Connected Components"],
        "statement": (
            "You are given an `m x n` binary matrix `grid`. An island is a group of `1`s (representing "
            "land) connected 4-directionally (horizontal or vertical).\n\n"
            "The **area** of an island is the number of cells with value `1` in the island. Return the "
            "maximum area of an island in `grid`. If there is no island, return `0`."
        ),
        "examples": [
            {
                "input": "grid = [[0,0,1,0,0],[0,1,1,1,0],[0,0,1,0,0],[1,1,0,0,0]]",
                "output": "5",
                "explanation": "The plus-shaped island has area 5, larger than the 2-cell island at bottom-left.",
            },
            {
                "input": "grid = [[0,0,0,0,0,0,0,0]]",
                "output": "0",
                "explanation": "No land cells exist, so the max area is 0.",
            },
        ],
        "constraints": [
            "1 <= m, n <= 50",
            "`grid[i][j]` is `0` or `1`.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:\n"
            "        pass\n"
        ),
        "method_name": "maxAreaOfIsland",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {
                "name": "Plus-shaped island area 5",
                "input": [
                    [
                        [0, 0, 1, 0, 0],
                        [0, 1, 1, 1, 0],
                        [0, 0, 1, 0, 0],
                        [1, 1, 0, 0, 0],
                    ]
                ],
                "expected": 5,
            },
            {"name": "All zeros", "input": [[[0, 0, 0, 0, 0, 0, 0, 0]]], "expected": 0},
        ],
        "hidden_tests": [
            {"name": "Single land cell", "input": [[[1]]], "expected": 1},
            {"name": "Full 3x3 land block", "input": [[[1, 1, 1], [1, 1, 1], [1, 1, 1]]], "expected": 9},
            {
                "name": "Diagonal components do not merge",
                "input": [[[1, 1, 0, 0], [1, 1, 0, 0], [0, 0, 1, 1], [0, 0, 1, 1]]],
                "expected": 4,
            },
            {
                "name": "Winding snake island",
                "input": [
                    [
                        [1, 1, 1, 1],
                        [0, 0, 0, 1],
                        [1, 1, 1, 1],
                        [1, 0, 0, 0],
                    ]
                ],
                "expected": 10,
            },
            {
                "name": "Classic 8x13 benchmark grid",
                "input": [
                    [
                        [0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
                        [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0],
                        [0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0],
                        [0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0],
                        [0, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 0],
                        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0],
                        [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0],
                        [0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0],
                    ]
                ],
                "expected": 6,
            },
        ],
        "hints": [
            "This extends Number of Islands: instead of just incrementing a counter per component, measure how many cells each flood-fill sinks.",
            "Write a helper `area(r, c)` that marks `grid[r][c] = 0` and sums `1 + area(neighbors)` (or counts pops in an iterative BFS/stack).",
            "Track `best = max(best, area)` across all unvisited `1` cells and return `best`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:\n"
                "        rows, cols = len(grid), len(grid[0])\n"
                "        best = 0\n"
                "\n"
                "        for r in range(rows):\n"
                "            for c in range(cols):\n"
                "                if grid[r][c] == 1:\n"
                "                    grid[r][c] = 0\n"
                "                    stack = [(r, c)]\n"
                "                    area = 0\n"
                "                    while stack:\n"
                "                        cr, cc = stack.pop()\n"
                "                        area += 1\n"
                "                        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):\n"
                "                            nr, nc = cr + dr, cc + dc\n"
                "                            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:\n"
                "                                grid[nr][nc] = 0\n"
                "                                stack.append((nr, nc))\n"
                "                    if area > best:\n"
                "                        best = area\n"
                "        return best\n"
            ),
            "time_complexity": "O(m * n)",
            "space_complexity": "O(m * n) worst-case stack",
            "explanation": (
                "Iterative flood-fill sinks each land component in place while tallying its cell count, "
                "updating the running maximum in O(m * n) total time."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #82 Clone Graph
    # ------------------------------------------------------------------
    {
        "id": 82,
        "slug": "clone-graph",
        "title": "Clone Graph",
        "act_slug": "graphs",
        "order": 3,
        "difficulty": "Medium",
        "pattern_tags": ["Graph", "DFS", "BFS", "Hash Map"],
        "statement": (
            "Given a reference of a node in a **connected** undirected graph, return a **deep copy** "
            "(clone) of the graph.\n\n"
            "Each node in the graph contains an integer value `val` (`1`-indexed) and a list of its "
            "neighboring nodes `neighbors: list[Node]`. If the input `node` is `None`, return `None`.\n\n"
            "No node in the returned graph may share object identity with any node in the input graph."
        ),
        "examples": [
            {
                "input": "adjList = [[2, 4], [1, 3], [2, 4], [1, 3]]",
                "output": "[[2, 4], [1, 3], [2, 4], [1, 3]]",
                "explanation": "A 4-node cycle is deep-cloned with fresh Node instances and identical adjacency.",
            },
            {
                "input": "adjList = [[]]",
                "output": "[[]]",
                "explanation": "Single node 1 with an empty neighbors list.",
            },
            {
                "input": "adjList = []",
                "output": "[]",
                "explanation": "Empty graph (None) returns None.",
            },
        ],
        "constraints": [
            "0 <= number of nodes <= 100",
            "1 <= Node.val <= 100 and all `Node.val` are unique.",
            "There are no self-loops or repeated edges in the graph.",
            "The graph is connected and undirected.",
        ],
        "starter_code": (
            "# Definition for a Node (provided by harness):\n"
            "# class Node:\n"
            "#     def __init__(self, val: int = 0, neighbors: Optional[list['Node']] = None):\n"
            "#         self.val = val\n"
            "#         self.neighbors = neighbors if neighbors is not None else []\n"
            "\n"
            "class Solution:\n"
            "    def cloneGraph(self, node: Optional[Node]) -> Optional[Node]:\n"
            "        pass\n"
        ),
        "method_name": "cloneGraph",
        "runner_type": "graph",
        "comparison_mode": "exact",
        "visible_tests": [
            {
                "name": "Four-node cycle",
                "input": [[[2, 4], [1, 3], [2, 4], [1, 3]]],
                "expected": [[2, 4], [1, 3], [2, 4], [1, 3]],
            },
            {"name": "Single isolated node", "input": [[[]]], "expected": [[]]},
            {"name": "Empty graph", "input": [[]], "expected": []},
        ],
        "hidden_tests": [
            {"name": "Two connected nodes", "input": [[[2], [1]]], "expected": [[2], [1]]},
            {
                "name": "Complete graph K4",
                "input": [[[2, 3, 4], [1, 3, 4], [1, 2, 4], [1, 2, 3]]],
                "expected": [[2, 3, 4], [1, 3, 4], [1, 2, 4], [1, 2, 3]],
            },
            {
                "name": "Star graph centered at 1",
                "input": [[[2, 3, 4, 5], [1], [1], [1], [1]]],
                "expected": [[2, 3, 4, 5], [1], [1], [1], [1]],
            },
            {
                "name": "Linear path of 5 nodes",
                "input": [[[2], [1, 3], [2, 4], [3, 5], [4]]],
                "expected": [[2], [1, 3], [2, 4], [3, 5], [4]],
            },
            {
                "name": "Two triangles joined by a bridge",
                "input": [[[2, 3], [1, 3], [1, 2, 4], [3, 5, 6], [4, 6], [4, 5]]],
                "expected": [[2, 3], [1, 3], [1, 2, 4], [3, 5, 6], [4, 6], [4, 5]],
            },
        ],
        "hints": [
            "Because the graph is undirected and contains cycles, traversing without a visited map causes infinite recursion.",
            "Maintain a dictionary `clones: dict[Node, Node]` mapping every visited original node to its newly allocated `Node(curr.val)`.",
            "Insert `clones[curr] = Node(curr.val)` **before** recursing into `curr.neighbors` so back-edges immediately reuse the already-created clone.",
        ],
        "solution": {
            "code": (
                "from collections import deque\n"
                "\n"
                "class Solution:\n"
                "    def cloneGraph(self, node: Optional[Node]) -> Optional[Node]:\n"
                "        if node is None:\n"
                "            return None\n"
                "        clones: dict[Node, Node] = {node: Node(node.val)}\n"
                "        q: deque[Node] = deque([node])\n"
                "        while q:\n"
                "            curr = q.popleft()\n"
                "            curr_clone = clones[curr]\n"
                "            for nei in curr.neighbors:\n"
                "                if nei not in clones:\n"
                "                    clones[nei] = Node(nei.val)\n"
                "                    q.append(nei)\n"
                "                curr_clone.neighbors.append(clones[nei])\n"
                "        return clones[node]\n"
            ),
            "time_complexity": "O(V + E)",
            "space_complexity": "O(V)",
            "explanation": (
                "BFS with a `orig -> clone` hash map instantiates each node once upon first discovery "
                "and wires every cloned adjacency list in O(V + E) time."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #83 Walls and Gates
    # ------------------------------------------------------------------
    {
        "id": 83,
        "slug": "walls-and-gates",
        "title": "Walls and Gates",
        "act_slug": "graphs",
        "order": 4,
        "difficulty": "Medium",
        "pattern_tags": ["Multi-Source BFS", "Grid", "Shortest Path"],
        "statement": (
            "You are given an `m x n` grid `rooms` initialized with three possible values:\n"
            "- `-1`: a wall or obstacle.\n"
            "- `0`: a gate.\n"
            "- `2147483647` (`2^31 - 1`, denoted `INF`): an empty room.\n\n"
            "Fill each empty room **in place** with the distance to its **nearest gate** (moving "
            "4-directionally). If it is impossible to reach a gate, leave that room as `2147483647`."
        ),
        "examples": [
            {
                "input": "rooms = [[2147483647,-1,0,2147483647],[2147483647,2147483647,2147483647,-1],[2147483647,-1,2147483647,-1],[0,-1,2147483647,2147483647]]",
                "output": "[[3,-1,0,1],[2,2,1,-1],[1,-1,2,-1],[0,-1,3,4]]",
                "explanation": "Each empty cell receives the shortest Manhattan path around walls to either gate.",
            },
            {
                "input": "rooms = [[-1]]",
                "output": "[[-1]]",
                "explanation": "A single wall remains unchanged.",
            },
        ],
        "constraints": [
            "1 <= m, n <= 250",
            "`rooms[i][j]` is `-1`, `0`, or `2147483647`.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def wallsAndGates(self, rooms: list[list[int]]) -> None:\n"
            "        pass\n"
        ),
        "method_name": "wallsAndGates",
        "runner_type": "in_place",
        "in_place_arg_index": 0,
        "comparison_mode": "exact",
        "visible_tests": [
            {
                "name": "4x4 grid with two gates",
                "input": [
                    [
                        [INF, -1, 0, INF],
                        [INF, INF, INF, -1],
                        [INF, -1, INF, -1],
                        [0, -1, INF, INF],
                    ]
                ],
                "expected": [
                    [3, -1, 0, 1],
                    [2, 2, 1, -1],
                    [1, -1, 2, -1],
                    [0, -1, 3, 4],
                ],
            },
            {"name": "Single wall", "input": [[[-1]]], "expected": [[-1]]},
        ],
        "hidden_tests": [
            {"name": "Single gate", "input": [[[0]]], "expected": [[0]]},
            {"name": "No gates leaves INF untouched", "input": [[[INF, -1], [INF, INF]]], "expected": [[INF, -1], [INF, INF]]},
            {
                "name": "Walled-off unreachable room stays INF",
                "input": [[[0, -1, INF], [INF, -1, INF], [INF, -1, INF]]],
                "expected": [[0, -1, INF], [1, -1, INF], [2, -1, INF]],
            },
            {
                "name": "Two gates compete symmetrically",
                "input": [[[0, INF, INF, INF, 0]]],
                "expected": [[0, 1, 2, 1, 0]],
            },
            {
                "name": "All gates",
                "input": [[[0, 0], [0, 0]]],
                "expected": [[0, 0], [0, 0]],
            },
        ],
        "hints": [
            "Running BFS independently from every empty room takes O((m * n)^2). Flip the perspective and expand outward **simultaneously from all gates**.",
            "Enqueue every cell `(r, c)` where `rooms[r][c] == 0` into a single `deque` before starting BFS.",
            "Whenever a neighbor `(nr, nc)` still holds `INF` (`2147483647`), set `rooms[nr][nc] = rooms[r][c] + 1` and push `(nr, nc)`. Because BFS visits cells in non-decreasing distance order, the first write is always optimal.",
        ],
        "solution": {
            "code": (
                "from collections import deque\n"
                "\n"
                "class Solution:\n"
                "    def wallsAndGates(self, rooms: list[list[int]]) -> None:\n"
                "        INF = 2147483647\n"
                "        rows, cols = len(rooms), len(rooms[0])\n"
                "        q: deque[tuple[int, int]] = deque()\n"
                "        for r in range(rows):\n"
                "            for c in range(cols):\n"
                "                if rooms[r][c] == 0:\n"
                "                    q.append((r, c))\n"
                "\n"
                "        while q:\n"
                "            r, c = q.popleft()\n"
                "            next_dist = rooms[r][c] + 1\n"
                "            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):\n"
                "                nr, nc = r + dr, c + dc\n"
                "                if 0 <= nr < rows and 0 <= nc < cols and rooms[nr][nc] == INF:\n"
                "                    rooms[nr][nc] = next_dist\n"
                "                    q.append((nr, nc))\n"
            ),
            "time_complexity": "O(m * n)",
            "space_complexity": "O(m * n)",
            "explanation": (
                "Multi-source BFS seeded with every `0` gate simultaneously relaxes each reachable `INF` "
                "room exactly once on its shortest unweighted distance from the nearest gate."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #84 Rotting Oranges
    # ------------------------------------------------------------------
    {
        "id": 84,
        "slug": "rotting-oranges",
        "title": "Rotting Oranges",
        "act_slug": "graphs",
        "order": 5,
        "difficulty": "Medium",
        "pattern_tags": ["Multi-Source BFS", "Grid", "Level Order"],
        "statement": (
            "You are given an `m x n` grid where each cell has one of three values:\n"
            "- `0`: an empty cell.\n"
            "- `1`: a fresh orange.\n"
            "- `2`: a rotten orange.\n\n"
            "Every minute, any fresh orange that is 4-directionally adjacent to a rotten orange becomes "
            "rotten. Return the **minimum number of minutes** until no cell has a fresh orange. If this "
            "is impossible, return `-1`."
        ),
        "examples": [
            {
                "input": "grid = [[2, 1, 1], [1, 1, 0], [0, 1, 1]]",
                "output": "4",
                "explanation": "Rot spreads layer by layer from (0,0) and reaches (2,2) at minute 4.",
            },
            {
                "input": "grid = [[2, 1, 1], [0, 1, 1], [1, 0, 1]]",
                "output": "-1",
                "explanation": "The fresh orange at bottom-left (2,0) is isolated and can never rot.",
            },
            {
                "input": "grid = [[0, 2]]",
                "output": "0",
                "explanation": "Zero fresh oranges exist at minute 0.",
            },
        ],
        "constraints": [
            "1 <= m, n <= 10",
            "`grid[i][j]` is `0`, `1`, or `2`.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def orangesRotting(self, grid: list[list[int]]) -> int:\n"
            "        pass\n"
        ),
        "method_name": "orangesRotting",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "All rot in 4 minutes", "input": [[[2, 1, 1], [1, 1, 0], [0, 1, 1]]], "expected": 4},
            {"name": "Isolated fresh orange returns -1", "input": [[[2, 1, 1], [0, 1, 1], [1, 0, 1]]], "expected": -1},
            {"name": "No fresh oranges returns 0", "input": [[[0, 2]]], "expected": 0},
        ],
        "hidden_tests": [
            {"name": "All empty cells", "input": [[[0, 0], [0, 0]]], "expected": 0},
            {"name": "Fresh orange with no rotten oranges", "input": [[[1]]], "expected": -1},
            {"name": "Multiple simultaneous rotten sources", "input": [[[2, 1, 1, 1, 2]]], "expected": 2},
            {"name": "Single rotten orange", "input": [[[2]]], "expected": 0},
            {
                "name": "Two components one reachable one isolated",
                "input": [[[2, 1, 0, 1], [1, 1, 0, 0]]],
                "expected": -1,
            },
        ],
        "hints": [
            "Seed a multi-source BFS queue with all initially rotten (`2`) cells and count `fresh` (`1`) cells.",
            "Loop `while q and fresh > 0:` so you do not count an extra idle minute after the final wave finishes rotting.",
            "In each minute, process `len(q)` cells, turn adjacent `1`s to `2`, decrement `fresh`, enqueue them, and increment `minutes`. Return `minutes` if `fresh == 0` else `-1`.",
        ],
        "solution": {
            "code": (
                "from collections import deque\n"
                "\n"
                "class Solution:\n"
                "    def orangesRotting(self, grid: list[list[int]]) -> int:\n"
                "        rows, cols = len(grid), len(grid[0])\n"
                "        q: deque[tuple[int, int]] = deque()\n"
                "        fresh = 0\n"
                "        for r in range(rows):\n"
                "            for c in range(cols):\n"
                "                if grid[r][c] == 2:\n"
                "                    q.append((r, c))\n"
                "                elif grid[r][c] == 1:\n"
                "                    fresh += 1\n"
                "\n"
                "        minutes = 0\n"
                "        while q and fresh > 0:\n"
                "            minutes += 1\n"
                "            for _ in range(len(q)):\n"
                "                r, c = q.popleft()\n"
                "                for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):\n"
                "                    nr, nc = r + dr, c + dc\n"
                "                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:\n"
                "                        grid[nr][nc] = 2\n"
                "                        fresh -= 1\n"
                "                        q.append((nr, nc))\n"
                "\n"
                "        return minutes if fresh == 0 else -1\n"
            ),
            "time_complexity": "O(m * n)",
            "space_complexity": "O(m * n)",
            "explanation": (
                "Level-by-level multi-source BFS tracks elapsed minutes accurately by gating the loop on "
                "`q and fresh > 0`, returning `-1` if any fresh orange remains unreachable."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #85 Pacific Atlantic Water Flow
    # ------------------------------------------------------------------
    {
        "id": 85,
        "slug": "pacific-atlantic-water-flow",
        "title": "Pacific Atlantic Water Flow",
        "act_slug": "graphs",
        "order": 6,
        "difficulty": "Medium",
        "pattern_tags": ["Reverse Multi-Source BFS", "DFS", "Grid"],
        "statement": (
            "There is an `m x n` rectangular island bordering both the **Pacific Ocean** (top and left "
            "edges) and the **Atlantic Ocean** (bottom and right edges).\n\n"
            "You are given an `m x n` integer matrix `heights` where `heights[r][c]` represents the "
            "elevation at cell `(r, c)`. Rain water can flow to a 4-directionally adjacent cell if the "
            "neighboring cell's height is **less than or equal** to the current cell's height.\n\n"
            "Return a list of coordinates `[r, c]` where rain water can flow to **both** the Pacific "
            "and Atlantic oceans. You may return the coordinates in any order."
        ),
        "examples": [
            {
                "input": "heights = [[1,2,2,3,5],[3,2,3,4,4],[2,4,5,3,1],[6,7,1,4,5],[5,1,1,2,4]]",
                "output": "[[0,4],[1,3],[1,4],[2,2],[3,0],[3,1],[4,0]]",
                "explanation": "These 7 ridge cells can drain downhill (or flat) to both the Pacific and Atlantic edges.",
            },
            {
                "input": "heights = [[1]]",
                "output": "[[0, 0]]",
                "explanation": "A 1x1 island touches both oceans directly.",
            },
        ],
        "constraints": [
            "1 <= m, n <= 200",
            "0 <= heights[r][c] <= 10^5",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:\n"
            "        pass\n"
        ),
        "method_name": "pacificAtlantic",
        "runner_type": "function",
        "comparison_mode": "unordered_list",
        "visible_tests": [
            {
                "name": "5x5 ridge island",
                "input": [
                    [
                        [1, 2, 2, 3, 5],
                        [3, 2, 3, 4, 4],
                        [2, 4, 5, 3, 1],
                        [6, 7, 1, 4, 5],
                        [5, 1, 1, 2, 4],
                    ]
                ],
                "expected": [[0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]],
            },
            {"name": "1x1 island", "input": [[[1]]], "expected": [[0, 0]]},
        ],
        "hidden_tests": [
            {
                "name": "Flat plateau all cells reach both",
                "input": [[[5, 5], [5, 5]]],
                "expected": [[0, 0], [0, 1], [1, 0], [1, 1]],
            },
            {
                "name": "Single row island",
                "input": [[[1, 2, 3, 2, 1]]],
                "expected": [[0, 0], [0, 1], [0, 2], [0, 3], [0, 4]],
            },
            {
                "name": "Single column island",
                "input": [[[3], [1], [2]]],
                "expected": [[0, 0], [1, 0], [2, 0]],
            },
            {
                "name": "Bowl depression only corners reach both",
                "input": [[[10, 10, 10], [10, 1, 10], [10, 10, 10]]],
                "expected": [[0, 0], [0, 1], [0, 2], [1, 0], [1, 2], [2, 0], [2, 1], [2, 2]],
            },
            {
                "name": "Strictly increasing slope from top-left to bottom-right",
                "input": [[[1, 2, 3], [2, 3, 4], [3, 4, 5]]],
                "expected": [[0, 2], [1, 2], [2, 0], [2, 1], [2, 2]],
            },
        ],
        "hints": [
            "Running DFS downhill from every cell to check ocean reachability costs O((m * n)^2).",
            "Reverse the flow: start **at the ocean borders** and climb **uphill** (`heights[nr][nc] >= heights[r][c]`).",
            "Run one BFS/DFS from all Pacific border cells (row 0 and col 0) to get set `pac`, and one from all Atlantic border cells (row `m-1` and col `n-1`) to get set `atl`. Return `[[r, c] for r, c in pac & atl]`.",
        ],
        "solution": {
            "code": (
                "from collections import deque\n"
                "\n"
                "class Solution:\n"
                "    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:\n"
                "        rows, cols = len(heights), len(heights[0])\n"
                "\n"
                "        def reachable(starts: list[tuple[int, int]]) -> set[tuple[int, int]]:\n"
                "            seen = set(starts)\n"
                "            q: deque[tuple[int, int]] = deque(starts)\n"
                "            while q:\n"
                "                r, c = q.popleft()\n"
                "                h = heights[r][c]\n"
                "                for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):\n"
                "                    nr, nc = r + dr, c + dc\n"
                "                    if (\n"
                "                        0 <= nr < rows\n"
                "                        and 0 <= nc < cols\n"
                "                        and (nr, nc) not in seen\n"
                "                        and heights[nr][nc] >= h\n"
                "                    ):\n"
                "                        seen.add((nr, nc))\n"
                "                        q.append((nr, nc))\n"
                "            return seen\n"
                "\n"
                "        pac_starts = [(0, c) for c in range(cols)] + [(r, 0) for r in range(rows)]\n"
                "        atl_starts = [(rows - 1, c) for c in range(cols)] + [(r, cols - 1) for r in range(rows)]\n"
                "        pac = reachable(pac_starts)\n"
                "        atl = reachable(atl_starts)\n"
                "        return [[r, c] for r, c in (pac & atl)]\n"
            ),
            "time_complexity": "O(m * n)",
            "space_complexity": "O(m * n)",
            "explanation": (
                "Two reverse-flow BFS sweeps starting from the Pacific and Atlantic borders climb only to "
                "neighbors with height `>= current`. The intersection of both reachable sets is the answer."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #86 Surrounded Regions
    # ------------------------------------------------------------------
    {
        "id": 86,
        "slug": "surrounded-regions",
        "title": "Surrounded Regions",
        "act_slug": "graphs",
        "order": 7,
        "difficulty": "Medium",
        "pattern_tags": ["Border Flood-Fill", "BFS", "DFS", "Grid"],
        "statement": (
            "You are given an `m x n` matrix `board` containing letters `'X'` and `'O'`. Capture all "
            "regions that are **4-directionally surrounded** by `'X'` by flipping every `'O'` in those "
            "captured regions to `'X'` **in place**.\n\n"
            "A region of connected `'O'` cells is **not** surrounded if any cell in the region lies "
            "on the border of `board`."
        ),
        "examples": [
            {
                "input": 'board = [["X","X","X","X"],["X","O","O","X"],["X","X","O","X"],["X","O","X","X"]]',
                "output": '[["X","X","X","X"],["X","X","X","X"],["X","X","X","X"],["X","O","X","X"]]',
                "explanation": "The interior cluster of three 'O's is captured, while (3,1) touches the bottom border and survives.",
            },
            {
                "input": 'board = [["X"]]',
                "output": '[["X"]]',
                "explanation": "Single 'X' cell stays unchanged.",
            },
        ],
        "constraints": [
            "1 <= m, n <= 200",
            "`board[i][j]` is `'X'` or `'O'`.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def solve(self, board: list[list[str]]) -> None:\n"
            "        pass\n"
        ),
        "method_name": "solve",
        "runner_type": "in_place",
        "in_place_arg_index": 0,
        "comparison_mode": "exact",
        "visible_tests": [
            {
                "name": "Interior captured border survives",
                "input": [
                    [
                        ["X", "X", "X", "X"],
                        ["X", "O", "O", "X"],
                        ["X", "X", "O", "X"],
                        ["X", "O", "X", "X"],
                    ]
                ],
                "expected": [
                    ["X", "X", "X", "X"],
                    ["X", "X", "X", "X"],
                    ["X", "X", "X", "X"],
                    ["X", "O", "X", "X"],
                ],
            },
            {"name": "Single X cell", "input": [[["X"]]], "expected": [["X"]]},
        ],
        "hidden_tests": [
            {"name": "Single O cell on border", "input": [[["O"]]], "expected": [["O"]]},
            {
                "name": "Interior O connected to border via snake",
                "input": [
                    [
                        ["X", "O", "X", "X"],
                        ["X", "O", "O", "X"],
                        ["X", "X", "O", "X"],
                        ["X", "X", "X", "X"],
                    ]
                ],
                "expected": [
                    ["X", "O", "X", "X"],
                    ["X", "O", "O", "X"],
                    ["X", "X", "O", "X"],
                    ["X", "X", "X", "X"],
                ],
            },
            {
                "name": "All O board unchanged",
                "input": [[["O", "O", "O"], ["O", "O", "O"], ["O", "O", "O"]]],
                "expected": [["O", "O", "O"], ["O", "O", "O"], ["O", "O", "O"]],
            },
            {
                "name": "Multiple separate interior pockets captured",
                "input": [
                    [
                        ["X", "X", "X", "X", "X"],
                        ["X", "O", "X", "O", "X"],
                        ["X", "X", "X", "X", "X"],
                        ["X", "O", "O", "X", "X"],
                        ["X", "X", "X", "X", "X"],
                    ]
                ],
                "expected": [
                    ["X", "X", "X", "X", "X"],
                    ["X", "X", "X", "X", "X"],
                    ["X", "X", "X", "X", "X"],
                    ["X", "X", "X", "X", "X"],
                    ["X", "X", "X", "X", "X"],
                ],
            },
            {
                "name": "2x2 board all cells are border",
                "input": [[["O", "X"], ["X", "O"]]],
                "expected": [["O", "X"], ["X", "O"]],
            },
        ],
        "hints": [
            "Instead of trying to determine whether each interior `'O'` region is enclosed, find the exact complement: every `'O'` region that **cannot** be captured.",
            "Seed a BFS/DFS from every `'O'` on the four outer borders (`r in {0, m-1}` or `c in {0, n-1}`) and temporarily mark all reachable `'O'` cells as `'S'` (safe).",
            "In a final pass over the grid, flip every remaining `'O'` to `'X'` and restore every `'S'` back to `'O'`.",
        ],
        "solution": {
            "code": (
                "from collections import deque\n"
                "\n"
                "class Solution:\n"
                "    def solve(self, board: list[list[str]]) -> None:\n"
                "        rows, cols = len(board), len(board[0])\n"
                "        q: deque[tuple[int, int]] = deque()\n"
                "\n"
                "        for r in range(rows):\n"
                "            for c in (0, cols - 1):\n"
                "                if board[r][c] == 'O':\n"
                "                    board[r][c] = 'S'\n"
                "                    q.append((r, c))\n"
                "        for c in range(cols):\n"
                "            for r in (0, rows - 1):\n"
                "                if board[r][c] == 'O':\n"
                "                    board[r][c] = 'S'\n"
                "                    q.append((r, c))\n"
                "\n"
                "        while q:\n"
                "            r, c = q.popleft()\n"
                "            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):\n"
                "                nr, nc = r + dr, c + dc\n"
                "                if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] == 'O':\n"
                "                    board[nr][nc] = 'S'\n"
                "                    q.append((nr, nc))\n"
                "\n"
                "        for r in range(rows):\n"
                "            for c in range(cols):\n"
                "                if board[r][c] == 'O':\n"
                "                    board[r][c] = 'X'\n"
                "                elif board[r][c] == 'S':\n"
                "                    board[r][c] = 'O'\n"
            ),
            "time_complexity": "O(m * n)",
            "space_complexity": "O(m * n)",
            "explanation": (
                "Border-seeded BFS marks all border-connected `'O'` cells as `'S'`; a single cleanup "
                "sweep then captures every remaining `'O'` to `'X'` and restores `'S'` to `'O'`."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #87 Course Schedule
    # ------------------------------------------------------------------
    {
        "id": 87,
        "slug": "course-schedule",
        "title": "Course Schedule",
        "act_slug": "graphs",
        "order": 8,
        "difficulty": "Medium",
        "pattern_tags": ["Topological Sort", "Cycle Detection", "Directed Graph", "BFS"],
        "statement": (
            "There are a total of `numCourses` courses you have to take, labeled from `0` to "
            "`numCourses - 1`. You are given an array `prerequisites` where `prerequisites[i] = [a, b]` "
            "indicates that you must take course `b` **before** taking course `a`.\n\n"
            "Return `True` if you can finish all courses, and `False` otherwise."
        ),
        "examples": [
            {
                "input": "numCourses = 2, prerequisites = [[1, 0]]",
                "output": "True",
                "explanation": "Take course 0 first, then course 1.",
            },
            {
                "input": "numCourses = 2, prerequisites = [[1, 0], [0, 1]]",
                "output": "False",
                "explanation": "Courses 0 and 1 form a cycle, making completion impossible.",
            },
        ],
        "constraints": [
            "1 <= numCourses <= 2000",
            "0 <= len(prerequisites) <= 5000",
            "0 <= a, b < numCourses",
            "All pairs `[a, b]` are distinct.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:\n"
            "        pass\n"
        ),
        "method_name": "canFinish",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Simple 2-course DAG", "input": [2, [[1, 0]]], "expected": True},
            {"name": "2-course cycle", "input": [2, [[1, 0], [0, 1]]], "expected": False},
        ],
        "hidden_tests": [
            {"name": "No prerequisites", "input": [5, []], "expected": True},
            {"name": "Self-loop prerequisite", "input": [3, [[1, 1]]], "expected": False},
            {"name": "Diamond DAG (shared prereq, not a cycle)", "input": [4, [[1, 0], [2, 0], [3, 1], [3, 2]]], "expected": True},
            {
                "name": "Disconnected graph with cycle in one component",
                "input": [5, [[1, 0], [3, 2], [4, 3], [2, 4]]],
                "expected": False,
            },
            {
                "name": "Long valid chain",
                "input": [6, [[1, 0], [2, 1], [3, 2], [4, 3], [5, 4]]],
                "expected": True,
            },
        ],
        "hints": [
            "You can finish all courses if and only if the directed prerequisite graph (`b -> a`) is a **DAG** (contains no directed cycles).",
            "Use **Kahn's algorithm** (BFS topological sort): compute `indegree[a]` for every course and enqueue all courses with `indegree == 0`.",
            "Pop each ready course, increment `completed`, and decrement `indegree[nxt]` for each dependent course (enqueuing when it hits 0). Return `completed == numCourses`.",
        ],
        "solution": {
            "code": (
                "from collections import deque\n"
                "\n"
                "class Solution:\n"
                "    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:\n"
                "        adj: list[list[int]] = [[] for _ in range(numCourses)]\n"
                "        indeg = [0] * numCourses\n"
                "        for course, prereq in prerequisites:\n"
                "            adj[prereq].append(course)\n"
                "            indeg[course] += 1\n"
                "\n"
                "        q = deque(i for i in range(numCourses) if indeg[i] == 0)\n"
                "        completed = 0\n"
                "        while q:\n"
                "            u = q.popleft()\n"
                "            completed += 1\n"
                "            for v in adj[u]:\n"
                "                indeg[v] -= 1\n"
                "                if indeg[v] == 0:\n"
                "                    q.append(v)\n"
                "        return completed == numCourses\n"
            ),
            "time_complexity": "O(V + E)",
            "space_complexity": "O(V + E)",
            "explanation": (
                "Kahn's algorithm peels zero-indegree nodes until none remain. Any directed cycle leaves "
                "nodes with positive in-degree, so `completed == numCourses` holds iff the graph is acyclic."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #88 Course Schedule II
    # ------------------------------------------------------------------
    {
        "id": 88,
        "slug": "course-schedule-ii",
        "title": "Course Schedule II",
        "act_slug": "graphs",
        "order": 9,
        "difficulty": "Medium",
        "pattern_tags": ["Topological Sort", "Kahn's Algorithm", "Directed Graph"],
        "statement": (
            "There are a total of `numCourses` courses you have to take, labeled from `0` to "
            "`numCourses - 1`. You are given an array `prerequisites` where `prerequisites[i] = [a, b]` "
            "indicates that you must take course `b` **before** taking course `a`.\n\n"
            "Return a valid ordering of courses you should take to finish all courses. If there are "
            "multiple valid orderings, return **any** of them. If it is impossible to finish all "
            "courses, return an empty array `[]`."
        ),
        "examples": [
            {
                "input": "numCourses = 2, prerequisites = [[1, 0]]",
                "output": "[0, 1]",
                "explanation": "Course 0 must precede course 1.",
            },
            {
                "input": "numCourses = 4, prerequisites = [[1, 0], [2, 0], [3, 1], [3, 2]]",
                "output": "[0, 1, 2, 3]",
                "explanation": "Both [0, 1, 2, 3] and [0, 2, 1, 3] satisfy all prerequisites.",
            },
            {
                "input": "numCourses = 1, prerequisites = []",
                "output": "[0]",
                "explanation": "Only course 0 is required.",
            },
        ],
        "constraints": [
            "1 <= numCourses <= 2000",
            "0 <= len(prerequisites) <= numCourses * (numCourses - 1)",
            "0 <= a, b < numCourses and a != b",
            "All pairs `[a, b]` are distinct.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:\n"
            "        pass\n"
        ),
        "method_name": "findOrder",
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
            "    if not hasattr(sol, 'findOrder'):\n"
            "        return False, None, \"Solution has no method 'findOrder'.\"\n"
            "    num_courses = test_input[0]\n"
            "    prereqs = [list(pair) for pair in test_input[1]]\n"
            "    actual = sol.findOrder(num_courses, [list(pair) for pair in prereqs])\n"
            "    if not isinstance(actual, list):\n"
            "        return False, actual, f'Expected list return value, got {type(actual).__name__}'\n"
            "\n"
            "    # Determine whether a valid topological ordering exists\n"
            "    adj = [[] for _ in range(num_courses)]\n"
            "    indeg = [0] * num_courses\n"
            "    for a, b in prereqs:\n"
            "        adj[b].append(a)\n"
            "        indeg[a] += 1\n"
            "    q = deque(i for i in range(num_courses) if indeg[i] == 0)\n"
            "    visited = 0\n"
            "    while q:\n"
            "        u = q.popleft()\n"
            "        visited += 1\n"
            "        for v in adj[u]:\n"
            "            indeg[v] -= 1\n"
            "            if indeg[v] == 0:\n"
            "                q.append(v)\n"
            "    possible = (visited == num_courses)\n"
            "\n"
            "    if not possible:\n"
            "        if actual == []:\n"
            "            return True, actual, None\n"
            "        return False, actual, f'Cycle exists; expected [], got {actual!r}'\n"
            "\n"
            "    if len(actual) != num_courses:\n"
            "        return False, actual, f'Expected ordering of length {num_courses}, got {len(actual)}'\n"
            "    if any(not isinstance(x, int) or isinstance(x, bool) for x in actual):\n"
            "        return False, actual, 'All course IDs in output must be integers.'\n"
            "    if set(actual) != set(range(num_courses)):\n"
            "        return False, actual, f'Output must be a permutation of 0..{num_courses - 1}, got {actual!r}'\n"
            "    pos = {course: idx for idx, course in enumerate(actual)}\n"
            "    for a, b in prereqs:\n"
            "        if pos[b] >= pos[a]:\n"
            "            return False, actual, f'Prerequisite violated: course {b} must appear before course {a}.'\n"
            "    return True, actual, None\n"
        ),
        "visible_tests": [
            {"name": "Two courses", "input": [2, [[1, 0]]], "expected": [0, 1]},
            {
                "name": "Diamond DAG",
                "input": [4, [[1, 0], [2, 0], [3, 1], [3, 2]]],
                "expected": [0, 1, 2, 3],
            },
            {"name": "Single course no prereqs", "input": [1, []], "expected": [0]},
        ],
        "hidden_tests": [
            {"name": "2-node cycle returns empty", "input": [2, [[1, 0], [0, 1]]], "expected": []},
            {"name": "3-node cycle with extra node returns empty", "input": [4, [[1, 0], [2, 1], [0, 2]]], "expected": []},
            {"name": "Disconnected DAG components", "input": [5, [[1, 0], [4, 3]]], "expected": [0, 2, 3, 1, 4]},
            {"name": "No prerequisites with 4 courses", "input": [4, []], "expected": [0, 1, 2, 3]},
            {"name": "Reverse-numbered linear chain", "input": [4, [[0, 1], [1, 2], [2, 3]]], "expected": [3, 2, 1, 0]},
        ],
        "hints": [
            "Record the exact order in which Kahn's algorithm pops zero-indegree courses.",
            "Direct every prerequisite `[a, b]` as edge `b -> a` and increment `indegree[a]`.",
            "If `len(order) == numCourses`, return `order`; otherwise a cycle blocked the remaining courses, so return `[]`.",
        ],
        "solution": {
            "code": (
                "from collections import deque\n"
                "\n"
                "class Solution:\n"
                "    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:\n"
                "        adj: list[list[int]] = [[] for _ in range(numCourses)]\n"
                "        indeg = [0] * numCourses\n"
                "        for course, prereq in prerequisites:\n"
                "            adj[prereq].append(course)\n"
                "            indeg[course] += 1\n"
                "\n"
                "        q = deque(i for i in range(numCourses) if indeg[i] == 0)\n"
                "        order: list[int] = []\n"
                "        while q:\n"
                "            u = q.popleft()\n"
                "            order.append(u)\n"
                "            for v in adj[u]:\n"
                "                indeg[v] -= 1\n"
                "                if indeg[v] == 0:\n"
                "                    q.append(v)\n"
                "        return order if len(order) == numCourses else []\n"
            ),
            "time_complexity": "O(V + E)",
            "space_complexity": "O(V + E)",
            "explanation": (
                "Kahn's BFS topological sort appends each unlocked course as its prerequisite count drops "
                "to 0, emitting a valid schedule iff all `numCourses` nodes are visited."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #89 Graph Valid Tree
    # ------------------------------------------------------------------
    {
        "id": 89,
        "slug": "graph-valid-tree",
        "title": "Graph Valid Tree",
        "act_slug": "graphs",
        "order": 10,
        "difficulty": "Medium",
        "pattern_tags": ["Union-Find", "Graph", "Tree", "DFS"],
        "statement": (
            "You have a graph of `n` nodes labeled from `0` to `n - 1`. You are given an integer `n` "
            "and a list of undirected `edges` where `edges[i] = [u, v]` indicates an undirected edge "
            "between nodes `u` and `v`.\n\n"
            "Return `True` if the edges of the given graph make up a **valid tree**, and `False` otherwise."
        ),
        "examples": [
            {
                "input": "n = 5, edges = [[0, 1], [0, 2], [0, 3], [1, 4]]",
                "output": "True",
                "explanation": "5 nodes connected by 4 edges with no cycles form a valid tree.",
            },
            {
                "input": "n = 5, edges = [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]]",
                "output": "False",
                "explanation": "Nodes 1, 2, 3 form a cycle (and 5 edges for 5 nodes cannot be a tree).",
            },
        ],
        "constraints": [
            "1 <= n <= 2000",
            "0 <= len(edges) <= 5000",
            "0 <= u, v < n and u != v",
            "There are no duplicate edges.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def validTree(self, n: int, edges: list[list[int]]) -> bool:\n"
            "        pass\n"
        ),
        "method_name": "validTree",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Valid 5-node tree", "input": [5, [[0, 1], [0, 2], [0, 3], [1, 4]]], "expected": True},
            {"name": "Cycle in 5-node graph", "input": [5, [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]]], "expected": False},
        ],
        "hidden_tests": [
            {"name": "Single node no edges", "input": [1, []], "expected": True},
            {"name": "Disconnected graph with n-1 edges (cycle + isolated node)", "input": [4, [[0, 1], [1, 2], [2, 0]]], "expected": False},
            {"name": "Disconnected forest (too few edges)", "input": [4, [[0, 1], [2, 3]]], "expected": False},
            {"name": "Linear path tree of 6 nodes", "input": [6, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]]], "expected": True},
            {"name": "Two nodes disconnected", "input": [2, []], "expected": False},
        ],
        "hints": [
            "By graph theory, an undirected graph on `n` vertices is a tree iff ANY TWO of the following hold: (1) it has exactly `n - 1` edges, (2) it is connected, (3) it is acyclic.",
            "Immediately reject `if len(edges) != n - 1: return False`.",
            "With `len(edges) == n - 1`, run Union-Find (DSU) over every edge: if `find(u) == find(v)` a cycle exists so return `False`; if all `n - 1` unions succeed, the graph is guaranteed connected and acyclic (`True`).",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def validTree(self, n: int, edges: list[list[int]]) -> bool:\n"
                "        if len(edges) != n - 1:\n"
                "            return False\n"
                "        parent = list(range(n))\n"
                "        rank = [0] * n\n"
                "\n"
                "        def find(x: int) -> int:\n"
                "            while parent[x] != x:\n"
                "                parent[x] = parent[parent[x]]\n"
                "                x = parent[x]\n"
                "            return x\n"
                "\n"
                "        for u, v in edges:\n"
                "            ru, rv = find(u), find(v)\n"
                "            if ru == rv:\n"
                "                return False\n"
                "            if rank[ru] < rank[rv]:\n"
                "                ru, rv = rv, ru\n"
                "            parent[rv] = ru\n"
                "            if rank[ru] == rank[rv]:\n"
                "                rank[ru] += 1\n"
                "        return True\n"
            ),
            "time_complexity": "O(n * alpha(n))",
            "space_complexity": "O(n)",
            "explanation": (
                "Checking `len(edges) == n - 1` plus verifying acyclicity via Disjoint Set Union proves "
                "both connectivity and absence of cycles in nearly linear time."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #90 Number of Connected Components in an Undirected Graph
    # ------------------------------------------------------------------
    {
        "id": 90,
        "slug": "number-of-connected-components-in-an-undirected-graph",
        "title": "Number of Connected Components in an Undirected Graph",
        "act_slug": "graphs",
        "order": 11,
        "difficulty": "Medium",
        "pattern_tags": ["Union-Find", "DFS", "BFS", "Connected Components"],
        "statement": (
            "You have a graph of `n` nodes labeled from `0` to `n - 1`. You are given an integer `n` "
            "and an array `edges` where `edges[i] = [u, v]` indicates an undirected edge between `u` and `v`.\n\n"
            "Return the **number of connected components** in the graph."
        ),
        "examples": [
            {
                "input": "n = 5, edges = [[0, 1], [1, 2], [3, 4]]",
                "output": "2",
                "explanation": "Components are {0, 1, 2} and {3, 4}.",
            },
            {
                "input": "n = 5, edges = [[0, 1], [1, 2], [2, 3], [3, 4]]",
                "output": "1",
                "explanation": "All 5 nodes belong to one connected chain.",
            },
        ],
        "constraints": [
            "1 <= n <= 2000",
            "0 <= len(edges) <= 5000",
            "0 <= u, v < n and u != v",
            "There are no duplicate edges.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def countComponents(self, n: int, edges: list[list[int]]) -> int:\n"
            "        pass\n"
        ),
        "method_name": "countComponents",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Two components", "input": [5, [[0, 1], [1, 2], [3, 4]]], "expected": 2},
            {"name": "One connected component", "input": [5, [[0, 1], [1, 2], [2, 3], [3, 4]]], "expected": 1},
        ],
        "hidden_tests": [
            {"name": "All isolated nodes", "input": [4, []], "expected": 4},
            {"name": "Single node", "input": [1, []], "expected": 1},
            {"name": "Cycles do not over-decrement count", "input": [4, [[0, 1], [1, 2], [2, 0]]], "expected": 2},
            {"name": "Merging two subtrees at the end", "input": [6, [[0, 1], [2, 3], [4, 5], [1, 2], [3, 4]]], "expected": 1},
            {"name": "Multiple triangles plus isolated node", "input": [7, [[0, 1], [1, 2], [2, 0], [3, 4], [4, 5], [5, 3]]], "expected": 3},
        ],
        "hints": [
            "Start with `components = n` (each node is initially its own singleton component).",
            "For each edge `(u, v)`, merge the components of `u` and `v` using Disjoint Set Union (Union-Find).",
            "Decrement `components` by `1` **only when** `find(u) != find(v)` (i.e., when two distinct components actually merge).",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def countComponents(self, n: int, edges: list[list[int]]) -> int:\n"
                "        parent = list(range(n))\n"
                "        rank = [0] * n\n"
                "        components = n\n"
                "\n"
                "        def find(x: int) -> int:\n"
                "            while parent[x] != x:\n"
                "                parent[x] = parent[parent[x]]\n"
                "                x = parent[x]\n"
                "            return x\n"
                "\n"
                "        for u, v in edges:\n"
                "            ru, rv = find(u), find(v)\n"
                "            if ru != rv:\n"
                "                if rank[ru] < rank[rv]:\n"
                "                    ru, rv = rv, ru\n"
                "                parent[rv] = ru\n"
                "                if rank[ru] == rank[rv]:\n"
                "                    rank[ru] += 1\n"
                "                components -= 1\n"
                "        return components\n"
            ),
            "time_complexity": "O(V + E * alpha(V))",
            "space_complexity": "O(V)",
            "explanation": (
                "Disjoint Set Union with path halving and union by rank tracks the exact number of "
                "components by decrementing `components` on every successful merge."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #91 Redundant Connection
    # ------------------------------------------------------------------
    {
        "id": 91,
        "slug": "redundant-connection",
        "title": "Redundant Connection",
        "act_slug": "graphs",
        "order": 12,
        "difficulty": "Medium",
        "pattern_tags": ["Union-Find", "Cycle Detection", "Undirected Graph"],
        "statement": (
            "In this problem, a tree is an undirected graph that is connected and has no cycles.\n\n"
            "You are given a graph that started as a tree with `n` nodes labeled from `1` to `n`, "
            "with **one additional edge** added. The resulting graph is given as an array `edges` of "
            "length `n` where `edges[i] = [u, v]` indicates an undirected edge between `u` and `v`.\n\n"
            "Return an edge that can be removed so that the resulting graph is a tree of `n` nodes. "
            "If there are multiple valid answers, return the edge that occurs **last** in `edges`."
        ),
        "examples": [
            {
                "input": "edges = [[1, 2], [1, 3], [2, 3]]",
                "output": "[2, 3]",
                "explanation": "Adding [2, 3] closes the triangle cycle 1-2-3, so [2, 3] is the last edge on the cycle.",
            },
            {
                "input": "edges = [[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]",
                "output": "[1, 4]",
                "explanation": "[1, 4] completes the cycle 1-2-3-4-1; [1, 5] is a tree branch and not part of the cycle.",
            },
        ],
        "constraints": [
            "3 <= n <= 1000",
            "len(edges) == n",
            "1 <= u < v <= n",
            "There are no repeated edges and the given graph is connected.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:\n"
            "        pass\n"
        ),
        "method_name": "findRedundantConnection",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Triangle cycle", "input": [[[1, 2], [1, 3], [2, 3]]], "expected": [2, 3]},
            {
                "name": "4-cycle with tail branch",
                "input": [[[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]],
                "expected": [1, 4],
            },
        ],
        "hidden_tests": [
            {
                "name": "Cycle edge appears before remaining tree edges",
                "input": [[[1, 2], [2, 3], [1, 3], [3, 4], [4, 5]]],
                "expected": [1, 3],
            },
            {
                "name": "Cycle closes on very last edge",
                "input": [[[1, 2], [2, 3], [3, 4], [4, 5], [1, 5]]],
                "expected": [1, 5],
            },
            {
                "name": "Disconnected subtrees merge before closing cycle",
                "input": [[[1, 2], [3, 4], [2, 3], [4, 5], [2, 4]]],
                "expected": [2, 4],
            },
            {
                "name": "Star plus one chord",
                "input": [[[1, 2], [1, 3], [1, 4], [1, 5], [3, 5]]],
                "expected": [3, 5],
            },
            {
                "name": "Out-of-order edge sequence",
                "input": [[[3, 4], [1, 2], [2, 4], [3, 5], [2, 5]]],
                "expected": [2, 5],
            },
        ],
        "hints": [
            "Because the graph is a tree plus exactly one edge, there is a unique simple cycle in the entire graph.",
            "Process `edges` in order from left to right using Disjoint Set Union (Union-Find).",
            "The very first edge `[u, v]` whose endpoints already satisfy `find(u) == find(v)` is guaranteed to be the **last** edge of the unique cycle in `edges`—return it immediately.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:\n"
                "        n = len(edges)\n"
                "        parent = list(range(n + 1))\n"
                "        rank = [0] * (n + 1)\n"
                "\n"
                "        def find(x: int) -> int:\n"
                "            while parent[x] != x:\n"
                "                parent[x] = parent[parent[x]]\n"
                "                x = parent[x]\n"
                "            return x\n"
                "\n"
                "        for u, v in edges:\n"
                "            ru, rv = find(u), find(v)\n"
                "            if ru == rv:\n"
                "                return [u, v]\n"
                "            if rank[ru] < rank[rv]:\n"
                "                ru, rv = rv, ru\n"
                "            parent[rv] = ru\n"
                "            if rank[ru] == rank[rv]:\n"
                "                rank[ru] += 1\n"
                "        return []\n"
            ),
            "time_complexity": "O(n * alpha(n))",
            "space_complexity": "O(n)",
            "explanation": (
                "Adding edges sequentially into a Disjoint Set Union finds the exact edge that completes "
                "the graph's unique cycle—which is also the last edge of that cycle in input order."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #92 Word Ladder
    # ------------------------------------------------------------------
    {
        "id": 92,
        "slug": "word-ladder",
        "title": "Word Ladder",
        "act_slug": "graphs",
        "order": 13,
        "difficulty": "Hard",
        "pattern_tags": ["BFS", "Shortest Path", "Implicit Graph", "Hash Map"],
        "statement": (
            "A **transformation sequence** from word `beginWord` to word `endWord` using a dictionary "
            "`wordList` is a sequence of words `beginWord -> s1 -> s2 -> ... -> sk` such that:\n"
            "- Every adjacent pair of words differs by a **single letter**.\n"
            "- Every `si` for `1 <= i <= k` is in `wordList`. Note that `beginWord` does not need to be in `wordList`.\n"
            "- `sk == endWord`.\n\n"
            "Return the **number of words** in the shortest transformation sequence from `beginWord` "
            "to `endWord`, or `0` if no such sequence exists."
        ),
        "examples": [
            {
                "input": 'beginWord = "hit", endWord = "cog", wordList = ["hot","dot","dog","lot","log","cog"]',
                "output": "5",
                "explanation": 'Shortest sequence is "hit" -> "hot" -> "dot" -> "dog" -> "cog" (5 words).',
            },
            {
                "input": 'beginWord = "hit", endWord = "cog", wordList = ["hot","dot","dog","lot","log"]',
                "output": "0",
                "explanation": '"cog" is not in wordList, so no valid transformation exists.',
            },
        ],
        "constraints": [
            "1 <= len(beginWord) <= 10",
            "len(endWord) == len(beginWord)",
            "1 <= len(wordList) <= 5000",
            "len(wordList[i]) == len(beginWord)",
            "`beginWord`, `endWord`, and `wordList[i]` consist of lowercase English letters, and `beginWord != endWord`.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:\n"
            "        pass\n"
        ),
        "method_name": "ladderLength",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {
                "name": "Standard 5-word ladder",
                "input": ["hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"]],
                "expected": 5,
            },
            {
                "name": "endWord missing from wordList",
                "input": ["hit", "cog", ["hot", "dot", "dog", "lot", "log"]],
                "expected": 0,
            },
        ],
        "hidden_tests": [
            {
                "name": "Direct single-letter transformation",
                "input": ["a", "c", ["a", "b", "c"]],
                "expected": 2,
            },
            {
                "name": "No path despite endWord present",
                "input": ["hot", "dog", ["hot", "dog"]],
                "expected": 0,
            },
            {
                "name": "Two competing paths pick shorter",
                "input": ["red", "tax", ["ted", "tex", "red", "tax", "tad", "den", "rex", "pee"]],
                "expected": 4,
            },
            {
                "name": "beginWord already inside wordList",
                "input": ["hit", "hot", ["hit", "hot"]],
                "expected": 2,
            },
            {
                "name": "Longer 4-letter word chain",
                "input": ["game", "thee", ["fame", "fume", "fuse", "tuse", "gale", "tale", "tame", "time", "tile", "file", "fill", "tall", "tell", "teel", "thee"]],
                "expected": 0,
            },
            {
                "name": "Valid 4-letter ladder",
                "input": ["cold", "warm", ["cord", "card", "ward", "warm", "wold", "word"]],
                "expected": 5,
            },
        ],
        "hints": [
            "Every word is a node in an unweighted graph where two words share an edge if they differ at exactly one index. Shortest path length -> **BFS**.",
            "Comparing every pair of words takes O(N^2 * L). Instead, either group words by wildcard patterns (`h*t -> [hot, hit]`) or generate all `26 * L` single-letter mutations against a `word_set`.",
            "For even faster search, use **bidirectional BFS** starting from `{beginWord}` and `{endWord}`, always expanding whichever frontier is smaller, and removing visited words from `word_set`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:\n"
                "        word_set = set(wordList)\n"
                "        if endWord not in word_set:\n"
                "            return 0\n"
                "        word_set.discard(beginWord)\n"
                "        front = {beginWord}\n"
                "        back = {endWord}\n"
                "        word_set.discard(endWord)\n"
                "        length = 1\n"
                "        word_len = len(beginWord)\n"
                "        alphabet = 'abcdefghijklmnopqrstuvwxyz'\n"
                "\n"
                "        while front and back:\n"
                "            if len(front) > len(back):\n"
                "                front, back = back, front\n"
                "            nxt: set[str] = set()\n"
                "            for word in front:\n"
                "                for i in range(word_len):\n"
                "                    prefix, suffix = word[:i], word[i + 1 :]\n"
                "                    orig = word[i]\n"
                "                    for ch in alphabet:\n"
                "                        if ch == orig:\n"
                "                            continue\n"
                "                        cand = prefix + ch + suffix\n"
                "                        if cand in back:\n"
                "                            return length + 1\n"
                "                        if cand in word_set:\n"
                "                            word_set.remove(cand)\n"
                "                            nxt.add(cand)\n"
                "            front = nxt\n"
                "            length += 1\n"
                "        return 0\n"
            ),
            "time_complexity": "O(N * L^2) worst-case (dramatically reduced by bidirectional search)",
            "space_complexity": "O(N * L)",
            "explanation": (
                "Bidirectional BFS expands the smaller of the two frontiers (`front`, `back`) one edit at "
                "a time, meeting in the middle and returning the exact word count on first overlap."
            ),
        },
    },
]
