from __future__ import annotations

from typing import Any

PROBLEMS: list[dict[str, Any]] = [
    # ------------------------------------------------------------------
    # #46 Invert Binary Tree
    # ------------------------------------------------------------------
    {
        "id": 46,
        "slug": "invert-binary-tree",
        "title": "Invert Binary Tree",
        "act_slug": "trees",
        "order": 1,
        "difficulty": "Easy",
        "pattern_tags": ["Binary Tree", "DFS", "BFS"],
        "statement": (
            "Given the `root` of a binary tree, invert the tree (mirror every node's left and right "
            "subtrees), and return its root."
        ),
        "examples": [
            {
                "input": "root = [4, 2, 7, 1, 3, 6, 9]",
                "output": "[4, 7, 2, 9, 6, 3, 1]",
                "explanation": "Swapping left and right children recursively mirrors every level.",
            },
            {
                "input": "root = [2, 1, 3]",
                "output": "[2, 3, 1]",
                "explanation": "Children 1 and 3 swap places under root 2.",
            },
            {
                "input": "root = []",
                "output": "[]",
                "explanation": "An empty tree remains empty.",
            },
        ],
        "constraints": [
            "0 <= number of nodes <= 100",
            "-100 <= Node.val <= 100",
        ],
        "starter_code": (
            "# Definition for a binary tree node (provided by harness):\n"
            "# class TreeNode:\n"
            "#     def __init__(self, val: int = 0, left: Optional['TreeNode'] = None, right: Optional['TreeNode'] = None):\n"
            "#         self.val = val\n"
            "#         self.left = left\n"
            "#         self.right = right\n"
            "\n"
            "class Solution:\n"
            "    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:\n"
            "        pass\n"
        ),
        "method_name": "invertTree",
        "runner_type": "tree",
        "tree_arg_indices": [0],
        "return_is_tree": True,
        "comparison_mode": "exact",
        "visible_tests": [
            {
                "name": "Complete tree of 7 nodes",
                "input": [[4, 2, 7, 1, 3, 6, 9]],
                "expected": [4, 7, 2, 9, 6, 3, 1],
            },
            {"name": "Three-node tree", "input": [[2, 1, 3]], "expected": [2, 3, 1]},
            {"name": "Empty tree", "input": [[]], "expected": []},
        ],
        "hidden_tests": [
            {"name": "Single node", "input": [[1]], "expected": [1]},
            {
                "name": "Left-skewed chain becomes right-skewed",
                "input": [[1, 2, None, 3, None, 4]],
                "expected": [1, None, 2, None, 3, None, 4],
            },
            {
                "name": "Right-skewed chain becomes left-skewed",
                "input": [[1, None, 2, None, 3]],
                "expected": [1, 2, None, 3],
            },
            {
                "name": "Asymmetric tree with missing children",
                "input": [[1, 2, 3, None, 4, 5, None]],
                "expected": [1, 3, 2, None, 5, 4],
            },
            {
                "name": "Negative and duplicate values",
                "input": [[0, -1, -1, -5, 2, None, 7]],
                "expected": [0, -1, -1, 7, None, 2, -5],
            },
        ],
        "hints": [
            "Mirroring a tree means swapping `node.left` and `node.right` at every node.",
            "Recursively invert the left subtree and right subtree, then exchange them on `root`.",
            "Base case: `if root is None: return None`. Swap `root.left, root.right = self.invertTree(root.right), self.invertTree(root.left)` and return `root`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:\n"
                "        if root is None:\n"
                "            return None\n"
                "        root.left, root.right = self.invertTree(root.right), self.invertTree(root.left)\n"
                "        return root\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(h)",
            "explanation": (
                "Visit each node once via DFS, recursively inverting both subtrees and swapping its "
                "`left` and `right` pointers. Call stack depth equals tree height `h`."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #47 Maximum Depth of Binary Tree
    # ------------------------------------------------------------------
    {
        "id": 47,
        "slug": "maximum-depth-of-binary-tree",
        "title": "Maximum Depth of Binary Tree",
        "act_slug": "trees",
        "order": 2,
        "difficulty": "Easy",
        "pattern_tags": ["Binary Tree", "DFS", "BFS"],
        "statement": (
            "Given the `root` of a binary tree, return its **maximum depth**.\n\n"
            "A binary tree's maximum depth is the number of nodes along the longest path from the "
            "root node down to the farthest leaf node."
        ),
        "examples": [
            {
                "input": "root = [3, 9, 20, None, None, 15, 7]",
                "output": "3",
                "explanation": "The longest root-to-leaf paths are 3 -> 20 -> 15 and 3 -> 20 -> 7, each with 3 nodes.",
            },
            {
                "input": "root = [1, None, 2]",
                "output": "2",
                "explanation": "Path 1 -> 2 has 2 nodes.",
            },
        ],
        "constraints": [
            "0 <= number of nodes <= 10^4",
            "-100 <= Node.val <= 100",
        ],
        "starter_code": (
            "# Definition for a binary tree node (provided by harness):\n"
            "# class TreeNode:\n"
            "#     def __init__(self, val: int = 0, left: Optional['TreeNode'] = None, right: Optional['TreeNode'] = None):\n"
            "#         self.val = val\n"
            "#         self.left = left\n"
            "#         self.right = right\n"
            "\n"
            "class Solution:\n"
            "    def maxDepth(self, root: Optional[TreeNode]) -> int:\n"
            "        pass\n"
        ),
        "method_name": "maxDepth",
        "runner_type": "tree",
        "tree_arg_indices": [0],
        "return_is_tree": False,
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Depth 3 example", "input": [[3, 9, 20, None, None, 15, 7]], "expected": 3},
            {"name": "Right child only", "input": [[1, None, 2]], "expected": 2},
        ],
        "hidden_tests": [
            {"name": "Empty tree", "input": [[]], "expected": 0},
            {"name": "Single node", "input": [[42]], "expected": 1},
            {"name": "Left-skewed chain of 5", "input": [[1, 2, None, 3, None, 4, None, 5]], "expected": 5},
            {"name": "Right-skewed chain of 4", "input": [[1, None, 2, None, 3, None, 4]], "expected": 4},
            {"name": "Perfect tree depth 3", "input": [[1, 2, 3, 4, 5, 6, 7]], "expected": 3},
            {"name": "Deep pocket on left branch", "input": [[1, 2, 3, 4, None, None, None, 5]], "expected": 4},
        ],
        "hints": [
            "The maximum depth of an empty tree is 0, and a single leaf has depth 1.",
            "The depth of any node is `1 + max(depth(left), depth(right))`.",
            "Alternatively, run an iterative BFS level by level (or an explicit stack of `(node, depth)`) to avoid recursion depth limits on skewed trees.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def maxDepth(self, root: Optional[TreeNode]) -> int:\n"
                "        if root is None:\n"
                "            return 0\n"
                "        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(h)",
            "explanation": (
                "Postorder DFS computes the height of each subtree once and returns `1 + max(left, right)`, "
                "visiting every node in O(n) time and O(h) call-stack space."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #48 Diameter of Binary Tree
    # ------------------------------------------------------------------
    {
        "id": 48,
        "slug": "diameter-of-binary-tree",
        "title": "Diameter of Binary Tree",
        "act_slug": "trees",
        "order": 3,
        "difficulty": "Easy",
        "pattern_tags": ["Binary Tree", "Postorder DFS"],
        "statement": (
            "Given the `root` of a binary tree, return the length of the **diameter** of the tree.\n\n"
            "The diameter of a binary tree is the length of the longest path between any two nodes in "
            "the tree, measured in **number of edges**. This path may or may not pass through the root."
        ),
        "examples": [
            {
                "input": "root = [1, 2, 3, 4, 5]",
                "output": "3",
                "explanation": "The longest path is [4, 2, 1, 3] or [5, 2, 1, 3], which has length 3 edges.",
            },
            {
                "input": "root = [1, 2]",
                "output": "1",
                "explanation": "The single edge between 1 and 2 has length 1.",
            },
        ],
        "constraints": [
            "1 <= number of nodes <= 10^4",
            "-100 <= Node.val <= 100",
        ],
        "starter_code": (
            "# Definition for a binary tree node (provided by harness):\n"
            "# class TreeNode:\n"
            "#     def __init__(self, val: int = 0, left: Optional['TreeNode'] = None, right: Optional['TreeNode'] = None):\n"
            "#         self.val = val\n"
            "#         self.left = left\n"
            "#         self.right = right\n"
            "\n"
            "class Solution:\n"
            "    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:\n"
            "        pass\n"
        ),
        "method_name": "diameterOfBinaryTree",
        "runner_type": "tree",
        "tree_arg_indices": [0],
        "return_is_tree": False,
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Five-node tree", "input": [[1, 2, 3, 4, 5]], "expected": 3},
            {"name": "Two-node tree", "input": [[1, 2]], "expected": 1},
        ],
        "hidden_tests": [
            {"name": "Single node diameter is 0", "input": [[1]], "expected": 0},
            {
                "name": "Diameter does not pass through root",
                "input": [[1, 2, None, 3, 4, 5, None, None, 6, 7, None, None, 8]],
                "expected": 6,
            },
            {"name": "Skewed chain of 5 nodes", "input": [[1, 2, None, 3, None, 4, None, 5]], "expected": 4},
            {"name": "Perfect tree of 7 nodes", "input": [[1, 2, 3, 4, 5, 6, 7]], "expected": 4},
            {"name": "Three-node V-shape", "input": [[1, 2, 3]], "expected": 2},
            {
                "name": "Asymmetric subtrees",
                "input": [[1, 2, 3, 4, None, None, 5, 6, None, None, 7]],
                "expected": 6,
            },
        ],
        "hints": [
            "Every simple path in a tree has a unique highest node (turning point) where the path joins a downward path in the left subtree and a downward path in the right subtree.",
            "If `height(node)` returns the number of nodes on the longest downward path from `node`, then the longest path turning at `node` has `height(node.left) + height(node.right)` edges.",
            "Run one postorder DFS returning `1 + max(lh, rh)` to the parent while updating a `nonlocal best = max(best, lh + rh)` tracker.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:\n"
                "        best = 0\n"
                "\n"
                "        def height(node: Optional[TreeNode]) -> int:\n"
                "            nonlocal best\n"
                "            if node is None:\n"
                "                return 0\n"
                "            lh = height(node.left)\n"
                "            rh = height(node.right)\n"
                "            if lh + rh > best:\n"
                "                best = lh + rh\n"
                "            return 1 + (lh if lh > rh else rh)\n"
                "\n"
                "        height(root)\n"
                "        return best\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(h)",
            "explanation": (
                "A single postorder DFS computes each subtree's height once while testing every node "
                "as the path's highest turning point (`lh + rh` edges), avoiding O(n^2) repeated height calls."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #49 Balanced Binary Tree
    # ------------------------------------------------------------------
    {
        "id": 49,
        "slug": "balanced-binary-tree",
        "title": "Balanced Binary Tree",
        "act_slug": "trees",
        "order": 4,
        "difficulty": "Easy",
        "pattern_tags": ["Binary Tree", "Postorder DFS"],
        "statement": (
            "Given a binary tree, determine if it is **height-balanced**.\n\n"
            "A binary tree is height-balanced if, for every node in the tree, the depths of its left "
            "and right subtrees never differ by more than `1`."
        ),
        "examples": [
            {
                "input": "root = [3, 9, 20, None, None, 15, 7]",
                "output": "True",
                "explanation": "Every node's left and right subtree heights differ by at most 1.",
            },
            {
                "input": "root = [1, 2, 2, 3, 3, None, None, 4, 4]",
                "output": "False",
                "explanation": "At root 1, the left subtree has height 3 and the right subtree has height 1.",
            },
            {
                "input": "root = []",
                "output": "True",
                "explanation": "An empty tree is height-balanced.",
            },
        ],
        "constraints": [
            "0 <= number of nodes <= 5000",
            "-10^4 <= Node.val <= 10^4",
        ],
        "starter_code": (
            "# Definition for a binary tree node (provided by harness):\n"
            "# class TreeNode:\n"
            "#     def __init__(self, val: int = 0, left: Optional['TreeNode'] = None, right: Optional['TreeNode'] = None):\n"
            "#         self.val = val\n"
            "#         self.left = left\n"
            "#         self.right = right\n"
            "\n"
            "class Solution:\n"
            "    def isBalanced(self, root: Optional[TreeNode]) -> bool:\n"
            "        pass\n"
        ),
        "method_name": "isBalanced",
        "runner_type": "tree",
        "tree_arg_indices": [0],
        "return_is_tree": False,
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Balanced tree", "input": [[3, 9, 20, None, None, 15, 7]], "expected": True},
            {"name": "Unbalanced at root", "input": [[1, 2, 2, 3, 3, None, None, 4, 4]], "expected": False},
            {"name": "Empty tree", "input": [[]], "expected": True},
        ],
        "hidden_tests": [
            {"name": "Single node", "input": [[1]], "expected": True},
            {"name": "Two nodes", "input": [[1, 2]], "expected": True},
            {"name": "Three-node skewed chain", "input": [[1, 2, None, 3]], "expected": False},
            {
                "name": "Root balanced in height but child subtrees unbalanced",
                "input": [[1, 2, 2, 3, None, None, 3, 4, None, None, 4]],
                "expected": False,
            },
            {"name": "Complete tree of 6 nodes", "input": [[1, 2, 3, 4, 5, 6]], "expected": True},
            {
                "name": "Balanced asymmetric height diff 1",
                "input": [[1, 2, 3, 4, 5, 6, None, 8]],
                "expected": True,
            },
        ],
        "hints": [
            "Checking height top-down at every node recomputes heights repeatedly in O(n^2) worst-case time.",
            "Compute height bottom-up in a single postorder DFS and propagate a sentinel value `-1` as soon as any subtree is unbalanced.",
            "If `lh == -1`, `rh == -1`, or `abs(lh - rh) > 1`, immediately return `-1`; otherwise return `1 + max(lh, rh)`. The tree is balanced iff `dfs(root) != -1`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def isBalanced(self, root: Optional[TreeNode]) -> bool:\n"
                "        def height(node: Optional[TreeNode]) -> int:\n"
                "            if node is None:\n"
                "                return 0\n"
                "            lh = height(node.left)\n"
                "            if lh == -1:\n"
                "                return -1\n"
                "            rh = height(node.right)\n"
                "            if rh == -1 or abs(lh - rh) > 1:\n"
                "                return -1\n"
                "            return 1 + (lh if lh > rh else rh)\n"
                "\n"
                "        return height(root) != -1\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(h)",
            "explanation": (
                "Bottom-up postorder DFS returns subtree height or `-1` on imbalance, short-circuiting "
                "immediately once any violation is detected so every node is visited at most once."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #50 Same Tree
    # ------------------------------------------------------------------
    {
        "id": 50,
        "slug": "same-tree",
        "title": "Same Tree",
        "act_slug": "trees",
        "order": 5,
        "difficulty": "Easy",
        "pattern_tags": ["Binary Tree", "DFS"],
        "statement": (
            "Given the roots of two binary trees `p` and `q`, return `True` if they are structurally "
            "identical and have the exact same node values at every position, and `False` otherwise."
        ),
        "examples": [
            {
                "input": "p = [1, 2, 3], q = [1, 2, 3]",
                "output": "True",
                "explanation": "Both trees share identical structure and values.",
            },
            {
                "input": "p = [1, 2], q = [1, None, 2]",
                "output": "False",
                "explanation": "2 is a left child in p but a right child in q.",
            },
            {
                "input": "p = [1, 2, 1], q = [1, 1, 2]",
                "output": "False",
                "explanation": "Left and right child values are swapped.",
            },
        ],
        "constraints": [
            "0 <= number of nodes in each tree <= 100",
            "-10^4 <= Node.val <= 10^4",
        ],
        "starter_code": (
            "# Definition for a binary tree node (provided by harness):\n"
            "# class TreeNode:\n"
            "#     def __init__(self, val: int = 0, left: Optional['TreeNode'] = None, right: Optional['TreeNode'] = None):\n"
            "#         self.val = val\n"
            "#         self.left = left\n"
            "#         self.right = right\n"
            "\n"
            "class Solution:\n"
            "    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:\n"
            "        pass\n"
        ),
        "method_name": "isSameTree",
        "runner_type": "tree",
        "tree_arg_indices": [0, 1],
        "return_is_tree": False,
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Identical trees", "input": [[1, 2, 3], [1, 2, 3]], "expected": True},
            {"name": "Different structure", "input": [[1, 2], [1, None, 2]], "expected": False},
            {"name": "Swapped values", "input": [[1, 2, 1], [1, 1, 2]], "expected": False},
        ],
        "hidden_tests": [
            {"name": "Both empty", "input": [[], []], "expected": True},
            {"name": "One empty one non-empty", "input": [[], [0]], "expected": False},
            {"name": "Single node equal", "input": [[-5], [-5]], "expected": True},
            {"name": "Single node different", "input": [[1], [2]], "expected": False},
            {
                "name": "Deep identical asymmetric trees",
                "input": [[1, 2, 3, None, 4, 5, None, 6], [1, 2, 3, None, 4, 5, None, 6]],
                "expected": True,
            },
            {
                "name": "Differ only at deepest leaf",
                "input": [[1, 2, 3, None, 4, 5, None, 6], [1, 2, 3, None, 4, 5, None, 7]],
                "expected": False,
            },
        ],
        "hints": [
            "Walk both trees in lockstep starting from `(p, q)`.",
            "If both nodes are `None`, that branch matches (`True`). If exactly one is `None` or `p.val != q.val`, return `False`.",
            "Otherwise recurse on `(p.left, q.left)` and `(p.right, q.right)` and combine with `and`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:\n"
                "        if p is None and q is None:\n"
                "            return True\n"
                "        if p is None or q is None or p.val != q.val:\n"
                "            return False\n"
                "        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)\n"
            ),
            "time_complexity": "O(min(n, m))",
            "space_complexity": "O(min(h1, h2))",
            "explanation": (
                "Lockstep DFS compares each corresponding pair of nodes and short-circuits on the "
                "first structural or value mismatch."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #51 Subtree of Another Tree
    # ------------------------------------------------------------------
    {
        "id": 51,
        "slug": "subtree-of-another-tree",
        "title": "Subtree of Another Tree",
        "act_slug": "trees",
        "order": 6,
        "difficulty": "Easy",
        "pattern_tags": ["Binary Tree", "DFS", "Tree Matching"],
        "statement": (
            "Given the roots of two binary trees `root` and `subRoot`, return `True` if there is a "
            "subtree of `root` with the exact same structure and node values as `subRoot`, and `False` "
            "otherwise.\n\n"
            "A subtree of a binary tree `tree` is a tree consisting of a node in `tree` and **all** "
            "of that node's descendants. The tree `tree` can also be considered a subtree of itself."
        ),
        "examples": [
            {
                "input": "root = [3, 4, 5, 1, 2], subRoot = [4, 1, 2]",
                "output": "True",
                "explanation": "The subtree rooted at node 4 in `root` matches `subRoot` exactly.",
            },
            {
                "input": "root = [3, 4, 5, 1, 2, None, None, None, None, 0], subRoot = [4, 1, 2]",
                "output": "False",
                "explanation": "Node 2 has an extra child 0 in `root`, so the subtree rooted at 4 does not match.",
            },
        ],
        "constraints": [
            "1 <= number of nodes in root <= 2000",
            "1 <= number of nodes in subRoot <= 1000",
            "-10^4 <= root.val, subRoot.val <= 10^4",
        ],
        "starter_code": (
            "# Definition for a binary tree node (provided by harness):\n"
            "# class TreeNode:\n"
            "#     def __init__(self, val: int = 0, left: Optional['TreeNode'] = None, right: Optional['TreeNode'] = None):\n"
            "#         self.val = val\n"
            "#         self.left = left\n"
            "#         self.right = right\n"
            "\n"
            "class Solution:\n"
            "    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:\n"
            "        pass\n"
        ),
        "method_name": "isSubtree",
        "runner_type": "tree",
        "tree_arg_indices": [0, 1],
        "return_is_tree": False,
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Matching subtree", "input": [[3, 4, 5, 1, 2], [4, 1, 2]], "expected": True},
            {
                "name": "Extra descendant breaks match",
                "input": [[3, 4, 5, 1, 2, None, None, None, None, 0], [4, 1, 2]],
                "expected": False,
            },
        ],
        "hidden_tests": [
            {"name": "Identical single-node trees", "input": [[1], [1]], "expected": True},
            {"name": "Subtree larger than root", "input": [[1], [1, 2]], "expected": False},
            {"name": "Entire tree matches itself", "input": [[1, 2, 3], [1, 2, 3]], "expected": True},
            {
                "name": "Repeated values requiring deeper match",
                "input": [[1, 1, None, 1, None, 2], [1, 2]],
                "expected": True,
            },
            {
                "name": "Matching leaf value only",
                "input": [[3, 4, 5, 1, 2], [2]],
                "expected": True,
            },
            {
                "name": "Negative values structural trap",
                "input": [[-1, -2, -3, None, -4], [-2, -4]],
                "expected": False,
            },
        ],
        "hints": [
            "A straightforward approach checks `isSameTree(node, subRoot)` at every node in `root` in O(n * m) time.",
            "For O(n + m) time, serialize both trees with explicit null markers and delimiters (e.g., `,val` and `,#`) so every subtree corresponds to a unique contiguous substring.",
            "Guard against prefix value collisions like `2` matching `12` by prefixing every node value with a separator (e.g., `^` or `,`). Then check `serialize(subRoot) in serialize(root)`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:\n"
                "        def serialize(node: Optional[TreeNode], out: list[str]) -> None:\n"
                "            if node is None:\n"
                "                out.append('#')\n"
                "                return\n"
                "            out.append(f'^{node.val}')\n"
                "            serialize(node.left, out)\n"
                "            serialize(node.right, out)\n"
                "\n"
                "        r_tokens: list[str] = []\n"
                "        s_tokens: list[str] = []\n"
                "        serialize(root, r_tokens)\n"
                "        serialize(subRoot, s_tokens)\n"
                "        return ','.join(s_tokens) in ','.join(r_tokens)\n"
            ),
            "time_complexity": "O(n + m)",
            "space_complexity": "O(n + m)",
            "explanation": (
                "Preorder serialization with `^` value prefixes and `#` null sentinels uniquely encodes "
                "every subtree as a contiguous token sequence, reducing subtree matching to substring search."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #52 Lowest Common Ancestor of a Binary Search Tree
    # ------------------------------------------------------------------
    {
        "id": 52,
        "slug": "lowest-common-ancestor-of-a-binary-search-tree",
        "title": "Lowest Common Ancestor of a BST",
        "act_slug": "trees",
        "order": 7,
        "difficulty": "Medium",
        "pattern_tags": ["BST", "Tree Traversal"],
        "statement": (
            "Given a binary search tree (BST), find the **lowest common ancestor** (LCA) node of two "
            "given nodes `p` and `q` in the BST.\n\n"
            "The lowest common ancestor is defined between two nodes `p` and `q` as the lowest node in "
            "`root` that has both `p` and `q` as descendants (a node is allowed to be a descendant of itself)."
        ),
        "examples": [
            {
                "input": "root = [6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], p = 2, q = 8",
                "output": "6",
                "explanation": "Nodes 2 and 8 lie on opposite sides of root 6, so 6 is their LCA.",
            },
            {
                "input": "root = [6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], p = 2, q = 4",
                "output": "2",
                "explanation": "Node 4 is a descendant of node 2, so 2 is the LCA.",
            },
            {
                "input": "root = [2, 1], p = 2, q = 1",
                "output": "2",
                "explanation": "Root 2 is an ancestor of 1 and itself.",
            },
        ],
        "constraints": [
            "2 <= number of nodes <= 10^5",
            "-10^9 <= Node.val <= 10^9",
            "All `Node.val` are unique.",
            "`p != q`, and both `p` and `q` exist in the BST.",
        ],
        "starter_code": (
            "# Definition for a binary tree node (provided by harness):\n"
            "# class TreeNode:\n"
            "#     def __init__(self, val: int = 0, left: Optional['TreeNode'] = None, right: Optional['TreeNode'] = None):\n"
            "#         self.val = val\n"
            "#         self.left = left\n"
            "#         self.right = right\n"
            "\n"
            "class Solution:\n"
            "    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:\n"
            "        pass\n"
        ),
        "method_name": "lowestCommonAncestor",
        "runner_type": "tree",
        "tree_arg_indices": [0],
        "tree_node_ref_args": [1, 2],
        "return_is_tree": False,
        "return_is_tree_node_val": True,
        "comparison_mode": "exact",
        "visible_tests": [
            {
                "name": "Split at root",
                "input": [[6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 2, 8],
                "expected": 6,
            },
            {
                "name": "One node is ancestor of other",
                "input": [[6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 2, 4],
                "expected": 2,
            },
            {"name": "Two-node BST", "input": [[2, 1], 2, 1], "expected": 2},
        ],
        "hidden_tests": [
            {
                "name": "Deep split on left subtree",
                "input": [[6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 3, 5],
                "expected": 4,
            },
            {
                "name": "Reversed order p > q",
                "input": [[6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 9, 7],
                "expected": 8,
            },
            {
                "name": "Right-skewed BST chain",
                "input": [[1, None, 2, None, 3, None, 4, None, 5], 3, 5],
                "expected": 3,
            },
            {
                "name": "Left-skewed BST chain",
                "input": [[5, 4, None, 3, None, 2, None, 1], 1, 2],
                "expected": 2,
            },
            {
                "name": "Negative values across zero",
                "input": [[0, -5, 5, -10, -2, 2, 10], -10, -2],
                "expected": -5,
            },
        ],
        "hints": [
            "Exploit the BST ordering invariant: every node in `curr.left` has value `< curr.val` and every node in `curr.right` has value `> curr.val`.",
            "If both `p.val` and `q.val` are strictly less than `curr.val`, the LCA must lie in `curr.left`. If both are strictly greater, it lies in `curr.right`.",
            "Otherwise `curr` is the split point (or equals `p` or `q`), so return `curr` immediately. A simple `while curr:` loop achieves O(h) time and O(1) space.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:\n"
                "        curr = root\n"
                "        pv, qv = p.val, q.val\n"
                "        while curr is not None:\n"
                "            if pv < curr.val and qv < curr.val:\n"
                "                curr = curr.left\n"
                "            elif pv > curr.val and qv > curr.val:\n"
                "                curr = curr.right\n"
                "            else:\n"
                "                return curr\n"
                "        return root\n"
            ),
            "time_complexity": "O(h)",
            "space_complexity": "O(1)",
            "explanation": (
                "Walking down the BST follows a single branch whenever both targets lie strictly on the "
                "same side of `curr`. The first node where they diverge (or match `curr`) is the LCA."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #53 Binary Tree Level Order Traversal
    # ------------------------------------------------------------------
    {
        "id": 53,
        "slug": "binary-tree-level-order-traversal",
        "title": "Binary Tree Level Order Traversal",
        "act_slug": "trees",
        "order": 8,
        "difficulty": "Medium",
        "pattern_tags": ["Binary Tree", "BFS", "Queue"],
        "statement": (
            "Given the `root` of a binary tree, return the **level order traversal** of its nodes' "
            "values (i.e., from left to right, level by level)."
        ),
        "examples": [
            {
                "input": "root = [3, 9, 20, None, None, 15, 7]",
                "output": "[[3], [9, 20], [15, 7]]",
                "explanation": "Level 0 has [3], level 1 has [9, 20], and level 2 has [15, 7].",
            },
            {
                "input": "root = [1]",
                "output": "[[1]]",
                "explanation": "Single root node forms one level.",
            },
            {
                "input": "root = []",
                "output": "[]",
                "explanation": "Empty tree produces an empty list.",
            },
        ],
        "constraints": [
            "0 <= number of nodes <= 2000",
            "-1000 <= Node.val <= 1000",
        ],
        "starter_code": (
            "# Definition for a binary tree node (provided by harness):\n"
            "# class TreeNode:\n"
            "#     def __init__(self, val: int = 0, left: Optional['TreeNode'] = None, right: Optional['TreeNode'] = None):\n"
            "#         self.val = val\n"
            "#         self.left = left\n"
            "#         self.right = right\n"
            "\n"
            "class Solution:\n"
            "    def levelOrder(self, root: Optional[TreeNode]) -> list[list[int]]:\n"
            "        pass\n"
        ),
        "method_name": "levelOrder",
        "runner_type": "tree",
        "tree_arg_indices": [0],
        "return_is_tree": False,
        "comparison_mode": "exact",
        "visible_tests": [
            {
                "name": "Three-level tree",
                "input": [[3, 9, 20, None, None, 15, 7]],
                "expected": [[3], [9, 20], [15, 7]],
            },
            {"name": "Single node", "input": [[1]], "expected": [[1]]},
            {"name": "Empty tree", "input": [[]], "expected": []},
        ],
        "hidden_tests": [
            {
                "name": "Left-skewed tree",
                "input": [[1, 2, None, 3, None, 4]],
                "expected": [[1], [2], [3], [4]],
            },
            {
                "name": "Right-skewed tree",
                "input": [[1, None, 2, None, 3]],
                "expected": [[1], [2], [3]],
            },
            {
                "name": "Complete tree of 7 nodes",
                "input": [[1, 2, 3, 4, 5, 6, 7]],
                "expected": [[1], [2, 3], [4, 5, 6, 7]],
            },
            {
                "name": "Sparse bottom level",
                "input": [[1, 2, 3, 4, None, None, 5]],
                "expected": [[1], [2, 3], [4, 5]],
            },
            {
                "name": "Negative and zero values",
                "input": [[0, -10, 10, -20, None, None, 20]],
                "expected": [[0], [-10, 10], [-20, 20]],
            },
        ],
        "hints": [
            "Breadth-first search (BFS) with `collections.deque` naturally visits nodes level by level from left to right.",
            "To separate levels cleanly, capture `level_size = len(queue)` before processing the current level.",
            "Pop exactly `level_size` nodes into `level`, enqueue each non-null `left` then `right` child, and append `level` to `result`.",
        ],
        "solution": {
            "code": (
                "from collections import deque\n"
                "\n"
                "class Solution:\n"
                "    def levelOrder(self, root: Optional[TreeNode]) -> list[list[int]]:\n"
                "        if root is None:\n"
                "            return []\n"
                "        res: list[list[int]] = []\n"
                "        q: deque[TreeNode] = deque([root])\n"
                "        while q:\n"
                "            level: list[int] = []\n"
                "            for _ in range(len(q)):\n"
                "                node = q.popleft()\n"
                "                level.append(node.val)\n"
                "                if node.left is not None:\n"
                "                    q.append(node.left)\n"
                "                if node.right is not None:\n"
                "                    q.append(node.right)\n"
                "            res.append(level)\n"
                "        return res\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(w)",
            "explanation": (
                "Snapshotting `len(q)` at the start of each BFS round isolates all nodes at the current "
                "depth in left-to-right order. Queue size peaks at the tree's maximum width `w <= n/2`."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #54 Binary Tree Right Side View
    # ------------------------------------------------------------------
    {
        "id": 54,
        "slug": "binary-tree-right-side-view",
        "title": "Binary Tree Right Side View",
        "act_slug": "trees",
        "order": 9,
        "difficulty": "Medium",
        "pattern_tags": ["Binary Tree", "BFS", "DFS"],
        "statement": (
            "Given the `root` of a binary tree, imagine yourself standing on the **right side** of it. "
            "Return the values of the nodes you can see ordered from top to bottom."
        ),
        "examples": [
            {
                "input": "root = [1, 2, 3, None, 5, None, 4]",
                "output": "[1, 3, 4]",
                "explanation": "The rightmost visible node at each level is 1, then 3, then 4.",
            },
            {
                "input": "root = [1, None, 3]",
                "output": "[1, 3]",
                "explanation": "Root 1 and right child 3 are visible.",
            },
            {
                "input": "root = []",
                "output": "[]",
                "explanation": "Empty tree has no visible nodes.",
            },
        ],
        "constraints": [
            "0 <= number of nodes <= 100",
            "-100 <= Node.val <= 100",
        ],
        "starter_code": (
            "# Definition for a binary tree node (provided by harness):\n"
            "# class TreeNode:\n"
            "#     def __init__(self, val: int = 0, left: Optional['TreeNode'] = None, right: Optional['TreeNode'] = None):\n"
            "#         self.val = val\n"
            "#         self.left = left\n"
            "#         self.right = right\n"
            "\n"
            "class Solution:\n"
            "    def rightSideView(self, root: Optional[TreeNode]) -> list[int]:\n"
            "        pass\n"
        ),
        "method_name": "rightSideView",
        "runner_type": "tree",
        "tree_arg_indices": [0],
        "return_is_tree": False,
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Standard tree", "input": [[1, 2, 3, None, 5, None, 4]], "expected": [1, 3, 4]},
            {"name": "Right child only", "input": [[1, None, 3]], "expected": [1, 3]},
            {"name": "Empty tree", "input": [[]], "expected": []},
        ],
        "hidden_tests": [
            {"name": "Single node", "input": [[7]], "expected": [7]},
            {
                "name": "Left branch deeper than right branch",
                "input": [[1, 2, 3, 4, None, None, None, 5]],
                "expected": [1, 3, 4, 5],
            },
            {
                "name": "Left-skewed tree",
                "input": [[1, 2, None, 3, None, 4]],
                "expected": [1, 2, 3, 4],
            },
            {
                "name": "Rightmost node in left subtree visible at depth 2",
                "input": [[1, 2, 3, 4, 5]],
                "expected": [1, 3, 5],
            },
            {
                "name": "Negative values zigzag",
                "input": [[-1, -2, -3, None, -4, None, None, -5]],
                "expected": [-1, -3, -4, -5],
            },
        ],
        "hints": [
            "Watch out for a common trap: walking only `root.right` misses deeper nodes hanging off the left subtree.",
            "The right side view is simply the **last** node of every level in a left-to-right BFS (or the **first** node seen at each depth in a right-before-left DFS).",
            "In BFS with `deque`, process each level of size `k` and append the value of the `(k - 1)`-th popped node (or peek `q[-1].val` before popping the level).",
        ],
        "solution": {
            "code": (
                "from collections import deque\n"
                "\n"
                "class Solution:\n"
                "    def rightSideView(self, root: Optional[TreeNode]) -> list[int]:\n"
                "        if root is None:\n"
                "            return []\n"
                "        res: list[int] = []\n"
                "        q: deque[TreeNode] = deque([root])\n"
                "        while q:\n"
                "            res.append(q[-1].val)\n"
                "            for _ in range(len(q)):\n"
                "                node = q.popleft()\n"
                "                if node.left is not None:\n"
                "                    q.append(node.left)\n"
                "                if node.right is not None:\n"
                "                    q.append(node.right)\n"
                "        return res\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(w)",
            "explanation": (
                "During left-to-right level-order BFS, the tail element `q[-1]` at the start of every "
                "level is guaranteed to be the rightmost node at that depth."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #55 Count Good Nodes in Binary Tree
    # ------------------------------------------------------------------
    {
        "id": 55,
        "slug": "count-good-nodes-in-binary-tree",
        "title": "Count Good Nodes in Binary Tree",
        "act_slug": "trees",
        "order": 10,
        "difficulty": "Medium",
        "pattern_tags": ["Binary Tree", "Preorder DFS"],
        "statement": (
            "Given a binary tree `root`, a node `X` in the tree is named **good** if, on the path "
            "from `root` to `X`, there are no nodes with a value strictly greater than `X.val`.\n\n"
            "Return the number of good nodes in the binary tree."
        ),
        "examples": [
            {
                "input": "root = [3, 1, 4, 3, None, 1, 5]",
                "output": "4",
                "explanation": "Good nodes are root 3, left-left 3 (path 3->1->3), right 4, and right-right 5.",
            },
            {
                "input": "root = [3, 3, None, 4, 2]",
                "output": "3",
                "explanation": "Nodes 3 (root), 3 (left), and 4 are good; node 2 is blocked by 3.",
            },
            {
                "input": "root = [1]",
                "output": "1",
                "explanation": "The root is always a good node.",
            },
        ],
        "constraints": [
            "1 <= number of nodes <= 10^5",
            "-10^4 <= Node.val <= 10^4",
        ],
        "starter_code": (
            "# Definition for a binary tree node (provided by harness):\n"
            "# class TreeNode:\n"
            "#     def __init__(self, val: int = 0, left: Optional['TreeNode'] = None, right: Optional['TreeNode'] = None):\n"
            "#         self.val = val\n"
            "#         self.left = left\n"
            "#         self.right = right\n"
            "\n"
            "class Solution:\n"
            "    def goodNodes(self, root: TreeNode) -> int:\n"
            "        pass\n"
        ),
        "method_name": "goodNodes",
        "runner_type": "tree",
        "tree_arg_indices": [0],
        "return_is_tree": False,
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Four good nodes", "input": [[3, 1, 4, 3, None, 1, 5]], "expected": 4},
            {"name": "Duplicate values equal to max", "input": [[3, 3, None, 4, 2]], "expected": 3},
            {"name": "Single node", "input": [[1]], "expected": 1},
        ],
        "hidden_tests": [
            {
                "name": "All negative values",
                "input": [[-5, -10, -2, -3, -1, -8, -2]],
                "expected": 5,
            },
            {
                "name": "Strictly decreasing chain",
                "input": [[10, 9, None, 8, None, 7, None, 6]],
                "expected": 1,
            },
            {
                "name": "Strictly increasing chain",
                "input": [[1, None, 2, None, 3, None, 4]],
                "expected": 4,
            },
            {
                "name": "All equal values",
                "input": [[5, 5, 5, 5, 5, 5, 5]],
                "expected": 7,
            },
            {
                "name": "Root is negative minimum",
                "input": [[-10000, -10000, -9999, None, -10000]],
                "expected": 4,
            },
        ],
        "hints": [
            "What information needs to flow downward from `root` to each node `X`?",
            "Pass `max_so_far` (the maximum value observed along the path from `root` to `node`'s parent) as a top-down parameter.",
            "Node `node` is good iff `node.val >= max_so_far`. Update `next_max = max(max_so_far, node.val)` and sum good counts from `left` and `right`. Initialize with `root.val` (not 0!) to handle negative values.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def goodNodes(self, root: TreeNode) -> int:\n"
                "        def dfs(node: Optional[TreeNode], max_so_far: int) -> int:\n"
                "            if node is None:\n"
                "                return 0\n"
                "            is_good = 1 if node.val >= max_so_far else 0\n"
                "            next_max = node.val if node.val > max_so_far else max_so_far\n"
                "            return is_good + dfs(node.left, next_max) + dfs(node.right, next_max)\n"
                "\n"
                "        return dfs(root, root.val)\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(h)",
            "explanation": (
                "Preorder DFS carries the running path maximum downward from the root. Each node is "
                "tested against `max_so_far` in O(1) time."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #56 Validate Binary Search Tree
    # ------------------------------------------------------------------
    {
        "id": 56,
        "slug": "validate-binary-search-tree",
        "title": "Validate Binary Search Tree",
        "act_slug": "trees",
        "order": 11,
        "difficulty": "Medium",
        "pattern_tags": ["BST", "DFS", "Bounds Propagation"],
        "statement": (
            "Given the `root` of a binary tree, determine if it is a valid **binary search tree (BST)**.\n\n"
            "A valid BST is defined as follows:\n"
            "- The left subtree of a node contains only nodes with keys **strictly less** than the node's key.\n"
            "- The right subtree of a node contains only nodes with keys **strictly greater** than the node's key.\n"
            "- Both the left and right subtrees must also be binary search trees."
        ),
        "examples": [
            {
                "input": "root = [2, 1, 3]",
                "output": "True",
                "explanation": "1 < 2 < 3 satisfies strict BST ordering.",
            },
            {
                "input": "root = [5, 1, 4, None, None, 3, 6]",
                "output": "False",
                "explanation": "The root is 5, but its right child is 4 which is not strictly greater than 5.",
            },
        ],
        "constraints": [
            "1 <= number of nodes <= 10^4",
            "-2^31 <= Node.val <= 2^31 - 1",
        ],
        "starter_code": (
            "# Definition for a binary tree node (provided by harness):\n"
            "# class TreeNode:\n"
            "#     def __init__(self, val: int = 0, left: Optional['TreeNode'] = None, right: Optional['TreeNode'] = None):\n"
            "#         self.val = val\n"
            "#         self.left = left\n"
            "#         self.right = right\n"
            "\n"
            "class Solution:\n"
            "    def isValidBST(self, root: Optional[TreeNode]) -> bool:\n"
            "        pass\n"
        ),
        "method_name": "isValidBST",
        "runner_type": "tree",
        "tree_arg_indices": [0],
        "return_is_tree": False,
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Valid 3-node BST", "input": [[2, 1, 3]], "expected": True},
            {"name": "Invalid right child", "input": [[5, 1, 4, None, None, 3, 6]], "expected": False},
        ],
        "hidden_tests": [
            {"name": "Single node", "input": [[0]], "expected": True},
            {"name": "Duplicate values violate strictness", "input": [[2, 2, 2]], "expected": False},
            {
                "name": "Deep ancestor bound violation (right-left < root)",
                "input": [[5, 4, 6, None, None, 3, 7]],
                "expected": False,
            },
            {
                "name": "Deep ancestor bound violation (left-right > root)",
                "input": [[10, 5, 15, None, None, 12, 20]],
                "expected": True,
            },
            {
                "name": "Left-right equals root fails",
                "input": [[10, 5, 15, 2, 10]],
                "expected": False,
            },
            {
                "name": "32-bit integer boundary values",
                "input": [[0, -2147483648, 2147483647]],
                "expected": True,
            },
        ],
        "hints": [
            "Checking only `node.left.val < node.val < node.right.val` is insufficient: every node in the right subtree of `5` must be strictly greater than `5`, even deep down its left branches.",
            "Propagate an exclusive open interval `(lo, hi)` downward: going left narrows `hi = node.val`; going right narrows `lo = node.val`.",
            "Initialize bounds with `(-math.inf, math.inf)` so `-2**31` and `2**31 - 1` pass cleanly. Reject if `not (lo < node.val < hi)`.",
        ],
        "solution": {
            "code": (
                "import math\n"
                "\n"
                "class Solution:\n"
                "    def isValidBST(self, root: Optional[TreeNode]) -> bool:\n"
                "        def dfs(node: Optional[TreeNode], lo: float, hi: float) -> bool:\n"
                "            if node is None:\n"
                "                return True\n"
                "            if not (lo < node.val < hi):\n"
                "                return False\n"
                "            return dfs(node.left, lo, node.val) and dfs(node.right, node.val, hi)\n"
                "\n"
                "        return dfs(root, -math.inf, math.inf)\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(h)",
            "explanation": (
                "Top-down DFS enforces that every node lies strictly inside the open interval `(lo, hi)` "
                "imposed by all of its ancestors."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #57 Kth Smallest Element in a BST
    # ------------------------------------------------------------------
    {
        "id": 57,
        "slug": "kth-smallest-element-in-a-bst",
        "title": "Kth Smallest Element in a BST",
        "act_slug": "trees",
        "order": 12,
        "difficulty": "Medium",
        "pattern_tags": ["BST", "Inorder Traversal", "Stack"],
        "statement": (
            "Given the `root` of a binary search tree and an integer `k`, return the `k`-th smallest "
            "value (**1-indexed**) of all the values of the nodes in the tree."
        ),
        "examples": [
            {
                "input": "root = [3, 1, 4, None, 2], k = 1",
                "output": "1",
                "explanation": "Sorted values are [1, 2, 3, 4]; the 1st smallest is 1.",
            },
            {
                "input": "root = [5, 3, 6, 2, 4, None, None, 1], k = 3",
                "output": "3",
                "explanation": "Sorted values are [1, 2, 3, 4, 5, 6]; the 3rd smallest is 3.",
            },
        ],
        "constraints": [
            "1 <= k <= number of nodes <= 10^4",
            "0 <= Node.val <= 10^4",
        ],
        "starter_code": (
            "# Definition for a binary tree node (provided by harness):\n"
            "# class TreeNode:\n"
            "#     def __init__(self, val: int = 0, left: Optional['TreeNode'] = None, right: Optional['TreeNode'] = None):\n"
            "#         self.val = val\n"
            "#         self.left = left\n"
            "#         self.right = right\n"
            "\n"
            "class Solution:\n"
            "    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:\n"
            "        pass\n"
        ),
        "method_name": "kthSmallest",
        "runner_type": "tree",
        "tree_arg_indices": [0],
        "return_is_tree": False,
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "1st smallest", "input": [[3, 1, 4, None, 2], 1], "expected": 1},
            {"name": "3rd smallest", "input": [[5, 3, 6, 2, 4, None, None, 1], 3], "expected": 3},
        ],
        "hidden_tests": [
            {"name": "Single node k=1", "input": [[42], 1], "expected": 42},
            {"name": "Largest element k=n", "input": [[5, 3, 6, 2, 4, None, None, 1], 6], "expected": 6},
            {"name": "Root is kth smallest", "input": [[4, 2, 6, 1, 3, 5, 7], 4], "expected": 4},
            {"name": "Right-skewed BST", "input": [[1, None, 2, None, 3, None, 4], 3], "expected": 3},
            {"name": "Left-skewed BST", "input": [[4, 3, None, 2, None, 1], 2], "expected": 2},
            {"name": "Contains zero value", "input": [[2, 0, 3, None, 1], 1], "expected": 0},
        ],
        "hints": [
            "An inorder traversal (`left -> node -> right`) of a BST visits nodes in strictly ascending order.",
            "Rather than collecting all `n` values into an array, use an iterative stack inorder traversal so you stop immediately after popping the `k`-th node.",
            "Push nodes while walking `curr = curr.left`; pop `curr`, decrement `k`, return `curr.val` when `k == 0`, then step `curr = curr.right`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:\n"
                "        stack: list[TreeNode] = []\n"
                "        curr = root\n"
                "        while stack or curr is not None:\n"
                "            while curr is not None:\n"
                "                stack.append(curr)\n"
                "                curr = curr.left\n"
                "            curr = stack.pop()\n"
                "            k -= 1\n"
                "            if k == 0:\n"
                "                return curr.val\n"
                "            curr = curr.right\n"
                "        return -1\n"
            ),
            "time_complexity": "O(h + k)",
            "space_complexity": "O(h)",
            "explanation": (
                "Iterative inorder traversal descends to the leftmost node and yields elements in sorted "
                "order, terminating immediately on the `k`-th pop in O(h + k) time."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #58 Construct Binary Tree from Preorder and Inorder Traversal
    # ------------------------------------------------------------------
    {
        "id": 58,
        "slug": "construct-binary-tree-from-preorder-and-inorder-traversal",
        "title": "Construct Binary Tree from Preorder and Inorder Traversal",
        "act_slug": "trees",
        "order": 13,
        "difficulty": "Medium",
        "pattern_tags": ["Binary Tree", "Divide and Conquer", "Hash Map"],
        "statement": (
            "Given two integer arrays `preorder` and `inorder` where `preorder` is the preorder "
            "traversal of a binary tree and `inorder` is the inorder traversal of the same tree, "
            "construct and return the binary tree."
        ),
        "examples": [
            {
                "input": "preorder = [3, 9, 20, 15, 7], inorder = [9, 3, 15, 20, 7]",
                "output": "[3, 9, 20, None, None, 15, 7]",
                "explanation": "Root is 3; left of 3 in inorder is [9], right of 3 is [15, 20, 7].",
            },
            {
                "input": "preorder = [-1], inorder = [-1]",
                "output": "[-1]",
                "explanation": "Single-node tree with value -1.",
            },
        ],
        "constraints": [
            "1 <= len(preorder) <= 3000",
            "len(inorder) == len(preorder)",
            "-3000 <= preorder[i], inorder[i] <= 3000",
            "`preorder` and `inorder` consist of unique values.",
        ],
        "starter_code": (
            "# Definition for a binary tree node (provided by harness):\n"
            "# class TreeNode:\n"
            "#     def __init__(self, val: int = 0, left: Optional['TreeNode'] = None, right: Optional['TreeNode'] = None):\n"
            "#         self.val = val\n"
            "#         self.left = left\n"
            "#         self.right = right\n"
            "\n"
            "class Solution:\n"
            "    def buildTree(self, preorder: list[int], inorder: list[int]) -> Optional[TreeNode]:\n"
            "        pass\n"
        ),
        "method_name": "buildTree",
        "runner_type": "tree",
        "tree_arg_indices": [],
        "return_is_tree": True,
        "comparison_mode": "exact",
        "visible_tests": [
            {
                "name": "Standard 5-node tree",
                "input": [[3, 9, 20, 15, 7], [9, 3, 15, 20, 7]],
                "expected": [3, 9, 20, None, None, 15, 7],
            },
            {"name": "Single node", "input": [[-1], [-1]], "expected": [-1]},
        ],
        "hidden_tests": [
            {
                "name": "Left-skewed tree",
                "input": [[1, 2, 3, 4], [4, 3, 2, 1]],
                "expected": [1, 2, None, 3, None, 4],
            },
            {
                "name": "Right-skewed tree",
                "input": [[1, 2, 3, 4], [1, 2, 3, 4]],
                "expected": [1, None, 2, None, 3, None, 4],
            },
            {
                "name": "Perfect tree of 7 nodes",
                "input": [[1, 2, 4, 5, 3, 6, 7], [4, 2, 5, 1, 6, 3, 7]],
                "expected": [1, 2, 3, 4, 5, 6, 7],
            },
            {
                "name": "Two nodes left child",
                "input": [[1, 2], [2, 1]],
                "expected": [1, 2],
            },
            {
                "name": "Two nodes right child",
                "input": [[1, 2], [1, 2]],
                "expected": [1, None, 2],
            },
            {
                "name": "Negative values asymmetric",
                "input": [[0, -5, -10, 8, 3, 12], [-10, -5, 0, 3, 8, 12]],
                "expected": [0, -5, 8, -10, None, 3, 12],
            },
        ],
        "hints": [
            "The first element of `preorder` is always the root of the current subtree.",
            "Locating that root value in `inorder` partitions `inorder` into the exact left subtree elements and right subtree elements.",
            "Avoid O(n^2) list slicing and `.index()` lookups: precompute `in_pos = {val: idx for idx, val in enumerate(inorder)}` and pass `(in_lo, in_hi)` bounds while advancing a single `pre_idx` pointer.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def buildTree(self, preorder: list[int], inorder: list[int]) -> Optional[TreeNode]:\n"
                "        in_pos = {val: idx for idx, val in enumerate(inorder)}\n"
                "        pre_idx = 0\n"
                "\n"
                "        def build(lo: int, hi: int) -> Optional[TreeNode]:\n"
                "            nonlocal pre_idx\n"
                "            if lo > hi:\n"
                "                return None\n"
                "            root_val = preorder[pre_idx]\n"
                "            pre_idx += 1\n"
                "            mid = in_pos[root_val]\n"
                "            node = TreeNode(root_val)\n"
                "            node.left = build(lo, mid - 1)\n"
                "            node.right = build(mid + 1, hi)\n"
                "            return node\n"
                "\n"
                "        return build(0, len(inorder) - 1)\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(n)",
            "explanation": (
                "Pre-indexing `inorder` gives O(1) split lookup per node, and advancing a single "
                "`pre_idx` cursor in preorder (`root -> left -> right`) avoids copying slices, achieving O(n) time."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #59 Binary Tree Maximum Path Sum
    # ------------------------------------------------------------------
    {
        "id": 59,
        "slug": "binary-tree-maximum-path-sum",
        "title": "Binary Tree Maximum Path Sum",
        "act_slug": "trees",
        "order": 14,
        "difficulty": "Hard",
        "pattern_tags": ["Binary Tree", "Postorder DFS"],
        "statement": (
            "A **path** in a binary tree is a sequence of nodes where each pair of adjacent nodes in "
            "the sequence has an edge connecting them. A node can appear in the sequence **at most once**. "
            "Note that the path does not need to pass through the root.\n\n"
            "The **path sum** of a path is the sum of the node values in the path.\n\n"
            "Given the `root` of a non-empty binary tree, return the maximum path sum of any **non-empty** path."
        ),
        "examples": [
            {
                "input": "root = [1, 2, 3]",
                "output": "6",
                "explanation": "The optimal path is 2 -> 1 -> 3 with sum 2 + 1 + 3 = 6.",
            },
            {
                "input": "root = [-10, 9, 20, None, None, 15, 7]",
                "output": "42",
                "explanation": "The optimal path is 15 -> 20 -> 7 with sum 15 + 20 + 7 = 42.",
            },
        ],
        "constraints": [
            "1 <= number of nodes <= 3 * 10^4",
            "-1000 <= Node.val <= 1000",
        ],
        "starter_code": (
            "# Definition for a binary tree node (provided by harness):\n"
            "# class TreeNode:\n"
            "#     def __init__(self, val: int = 0, left: Optional['TreeNode'] = None, right: Optional['TreeNode'] = None):\n"
            "#         self.val = val\n"
            "#         self.left = left\n"
            "#         self.right = right\n"
            "\n"
            "class Solution:\n"
            "    def maxPathSum(self, root: Optional[TreeNode]) -> int:\n"
            "        pass\n"
        ),
        "method_name": "maxPathSum",
        "runner_type": "tree",
        "tree_arg_indices": [0],
        "return_is_tree": False,
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Three positive nodes", "input": [[1, 2, 3]], "expected": 6},
            {"name": "Optimal path avoids negative root", "input": [[-10, 9, 20, None, None, 15, 7]], "expected": 42},
        ],
        "hidden_tests": [
            {"name": "Single negative node", "input": [[-3]], "expected": -3},
            {"name": "All negative values picks largest", "input": [[-10, -5, -2, -8, -1]], "expected": -1},
            {"name": "Ignore negative children via clamp to 0", "input": [[2, -1, -2]], "expected": 2},
            {
                "name": "Bridge through small negative node",
                "input": [[5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1]],
                "expected": 48,
            },
            {
                "name": "Single positive leaf beats negative parents",
                "input": [[-1, -2, 10, -6, None, -3, -6]],
                "expected": 10,
            },
            {
                "name": "Deep split inside left subtree",
                "input": [[-100, 10, 5, 20, 30]],
                "expected": 60,
            },
        ],
        "hints": [
            "Every path has a unique highest node where it may combine a left downward branch and a right downward branch.",
            "If a child subtree's best downward gain is negative, discard it by clamping `max(0, dfs(child))`.",
            "In postorder DFS: update `best = max(best, node.val + left_gain + right_gain)` (initialize `best = root.val`), and return `node.val + max(left_gain, right_gain)` (only ONE branch can continue upward to the parent).",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def maxPathSum(self, root: Optional[TreeNode]) -> int:\n"
                "        assert root is not None\n"
                "        best = root.val\n"
                "\n"
                "        def max_gain(node: Optional[TreeNode]) -> int:\n"
                "            nonlocal best\n"
                "            if node is None:\n"
                "                return 0\n"
                "            left_gain = max(0, max_gain(node.left))\n"
                "            right_gain = max(0, max_gain(node.right))\n"
                "            through_node = node.val + left_gain + right_gain\n"
                "            if through_node > best:\n"
                "                best = through_node\n"
                "            return node.val + (left_gain if left_gain > right_gain else right_gain)\n"
                "\n"
                "        max_gain(root)\n"
                "        return best\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(h)",
            "explanation": (
                "Postorder DFS separates the global candidate path turning at `node` (`node.val + left_gain + right_gain`) "
                "from the single-branch gain returned to `node`'s parent (`node.val + max(left_gain, right_gain)`), "
                "clamping negative subtree contributions to 0."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #60 Serialize and Deserialize Binary Tree
    # ------------------------------------------------------------------
    {
        "id": 60,
        "slug": "serialize-and-deserialize-binary-tree",
        "title": "Serialize and Deserialize Binary Tree",
        "act_slug": "trees",
        "order": 15,
        "difficulty": "Hard",
        "pattern_tags": ["Binary Tree", "Serialization", "Preorder DFS", "BFS"],
        "statement": (
            "Serialization is the process of converting a data structure into a string representation "
            "so it can be stored or transmitted, and later reconstructed into an identical structure.\n\n"
            "Design an algorithm to serialize and deserialize a binary tree by implementing "
            "`serialize(self, root: Optional[TreeNode]) -> str` and `deserialize(self, data: str) -> Optional[TreeNode]` "
            "on `class Codec`.\n\n"
            "Your implementation must be **stateless**: the test harness instantiates separate `Codec()` "
            "objects for `serialize` and `deserialize`."
        ),
        "examples": [
            {
                "input": "root = [1, 2, 3, None, None, 4, 5]",
                "output": "[1, 2, 3, None, None, 4, 5]",
                "explanation": "Calling Codec().deserialize(Codec().serialize(root)) reconstructs the exact tree.",
            },
            {
                "input": "root = []",
                "output": "[]",
                "explanation": "An empty tree serializes and deserializes back to None.",
            },
        ],
        "constraints": [
            "0 <= number of nodes <= 10^4",
            "-1000 <= Node.val <= 1000",
        ],
        "starter_code": (
            "# Definition for a binary tree node (provided by harness):\n"
            "# class TreeNode:\n"
            "#     def __init__(self, val: int = 0, left: Optional['TreeNode'] = None, right: Optional['TreeNode'] = None):\n"
            "#         self.val = val\n"
            "#         self.left = left\n"
            "#         self.right = right\n"
            "\n"
            "class Codec:\n"
            "    def serialize(self, root: Optional[TreeNode]) -> str:\n"
            "        pass\n"
            "\n"
            "    def deserialize(self, data: str) -> Optional[TreeNode]:\n"
            "        pass\n"
        ),
        "method_name": None,
        "runner_type": "custom_validator",
        "comparison_mode": "exact",
        "validator_code": (
            "def validate(user_module, test_input, expected):\n"
            "    codec_cls = getattr(user_module, 'Codec', None)\n"
            "    if codec_cls is None or not callable(codec_cls):\n"
            "        return False, None, \"Class 'Codec' is not defined.\"\n"
            "    ser_codec = codec_cls()\n"
            "    deser_codec = codec_cls()\n"
            "    if not hasattr(ser_codec, 'serialize') or not hasattr(deser_codec, 'deserialize'):\n"
            "        return False, None, \"Codec must define both 'serialize' and 'deserialize' methods.\"\n"
            "    raw_tree = test_input[0]\n"
            "    if not isinstance(raw_tree, list):\n"
            "        return False, None, 'Input must be a level-order list representing a binary tree.'\n"
            "    orig_root = harness_runtime.build_tree(raw_tree)\n"
            "    canonical = harness_runtime.serialize_tree(orig_root)\n"
            "    orig_ids = set()\n"
            "    if orig_root is not None:\n"
            "        stack = [orig_root]\n"
            "        while stack:\n"
            "            nd = stack.pop()\n"
            "            orig_ids.add(id(nd))\n"
            "            if nd.left is not None:\n"
            "                stack.append(nd.left)\n"
            "            if nd.right is not None:\n"
            "                stack.append(nd.right)\n"
            "    encoded = ser_codec.serialize(orig_root)\n"
            "    if not isinstance(encoded, str):\n"
            "        return False, encoded, f'serialize() must return str, got {type(encoded).__name__}'\n"
            "    decoded = deser_codec.deserialize(encoded)\n"
            "    if decoded is not None and not (hasattr(decoded, 'val') and hasattr(decoded, 'left') and hasattr(decoded, 'right')):\n"
            "        return False, decoded, f'deserialize() must return TreeNode or None, got {type(decoded).__name__}'\n"
            "    if decoded is not None:\n"
            "        seen_dec = set()\n"
            "        stack = [decoded]\n"
            "        while stack:\n"
            "            nd = stack.pop()\n"
            "            if id(nd) in seen_dec:\n"
            "                return False, None, 'Cycle detected in deserialized tree.'\n"
            "            seen_dec.add(id(nd))\n"
            "            if id(nd) in orig_ids:\n"
            "                return False, None, 'Deserialized tree reuses original TreeNode instances (must reconstruct from string).'\n"
            "            if nd.left is not None:\n"
            "                stack.append(nd.left)\n"
            "            if nd.right is not None:\n"
            "                stack.append(nd.right)\n"
            "    actual = harness_runtime.serialize_tree(decoded)\n"
            "    target = canonical if expected is None else expected\n"
            "    if actual != target:\n"
            "        return False, actual, f'Round-trip mismatch: expected {target!r}, got {actual!r}'\n"
            "    return True, actual, None\n"
        ),
        "visible_tests": [
            {
                "name": "Asymmetric 5-node tree",
                "input": [[1, 2, 3, None, None, 4, 5]],
                "expected": [1, 2, 3, None, None, 4, 5],
            },
            {"name": "Empty tree", "input": [[]], "expected": []},
        ],
        "hidden_tests": [
            {"name": "Single node", "input": [[42]], "expected": [42]},
            {
                "name": "Negative and duplicate values",
                "input": [[-1000, 0, 1000, -1000, None, None, 0]],
                "expected": [-1000, 0, 1000, -1000, None, None, 0],
            },
            {
                "name": "Left-skewed tree",
                "input": [[1, 2, None, 3, None, 4, None, 5]],
                "expected": [1, 2, None, 3, None, 4, None, 5],
            },
            {
                "name": "Right-skewed tree",
                "input": [[1, None, 2, None, 3, None, 4]],
                "expected": [1, None, 2, None, 3, None, 4],
            },
            {
                "name": "Complete tree of 7 nodes",
                "input": [[1, 2, 3, 4, 5, 6, 7]],
                "expected": [1, 2, 3, 4, 5, 6, 7],
            },
            {
                "name": "Deep sparse zigzag",
                "input": [[1, 2, None, None, 3, 4, None, None, 5]],
                "expected": [1, 2, None, None, 3, 4, None, None, 5],
            },
        ],
        "hints": [
            "A preorder traversal alone is ambiguous unless you explicitly record null children (e.g., `'#'`).",
            "In `serialize`, emit `str(node.val)` for real nodes and `'#'` for `None` in preorder, then join with `','`.",
            "In `deserialize`, split by `','` and wrap in an iterator `it = iter(tokens)`. Recursively pull `tok = next(it)`: return `None` if `tok == '#'`, else build `TreeNode(int(tok))` with `left = build()` and `right = build()`.",
        ],
        "solution": {
            "code": (
                "class Codec:\n"
                "    def serialize(self, root: Optional[TreeNode]) -> str:\n"
                "        tokens: list[str] = []\n"
                "\n"
                "        def dfs(node: Optional[TreeNode]) -> None:\n"
                "            if node is None:\n"
                "                tokens.append('#')\n"
                "                return\n"
                "            tokens.append(str(node.val))\n"
                "            dfs(node.left)\n"
                "            dfs(node.right)\n"
                "\n"
                "        dfs(root)\n"
                "        return ','.join(tokens)\n"
                "\n"
                "    def deserialize(self, data: str) -> Optional[TreeNode]:\n"
                "        if not data:\n"
                "            return None\n"
                "        it = iter(data.split(','))\n"
                "\n"
                "        def dfs() -> Optional[TreeNode]:\n"
                "            tok = next(it)\n"
                "            if tok == '#':\n"
                "                return None\n"
                "            node = TreeNode(int(tok))\n"
                "            node.left = dfs()\n"
                "            node.right = dfs()\n"
                "            return node\n"
                "\n"
                "        return dfs()\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(n)",
            "explanation": (
                "Preorder traversal with explicit `#` null markers uniquely encodes tree topology. "
                "Consuming the comma-separated stream with a Python iterator reconstructs the exact tree "
                "in a single O(n) pass."
            ),
        },
    },
]
