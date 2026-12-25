from __future__ import annotations

from typing import Any

PROBLEMS: list[dict[str, Any]] = [
    # ------------------------------------------------------------------
    # #61 Implement Trie (Prefix Tree)
    # ------------------------------------------------------------------
    {
        "id": 61,
        "slug": "implement-trie-prefix-tree",
        "title": "Implement Trie (Prefix Tree)",
        "act_slug": "tries",
        "order": 1,
        "difficulty": "Medium",
        "pattern_tags": ["Trie", "Design", "String"],
        "statement": (
            "A **trie** (pronounced as \"try\") or **prefix tree** is a tree data structure used to "
            "efficiently store and retrieve keys in a dataset of strings.\n\n"
            "Implement the `Trie` class:\n"
            "- `Trie()` initializes the trie object.\n"
            "- `insert(self, word: str) -> None` inserts the string `word` into the trie.\n"
            "- `search(self, word: str) -> bool` returns `True` if the string `word` is in the trie "
            "(i.e., was inserted before), and `False` otherwise.\n"
            "- `startsWith(self, prefix: str) -> bool` returns `True` if there is a previously "
            "inserted string `word` that has the prefix `prefix`, and `False` otherwise."
        ),
        "examples": [
            {
                "input": '["Trie", "insert", "search", "search", "startsWith", "insert", "search"], [[], ["apple"], ["apple"], ["app"], ["app"], ["app"], ["app"]]',
                "output": "[None, None, True, False, True, None, True]",
                "explanation": 'After inserting "apple", "app" is a prefix but not a complete word until inserted explicitly.',
            },
            {
                "input": '["Trie", "startsWith", "search", "insert", "search", "startsWith"], [[], ["a"], ["a"], ["a"], ["a"], ["a"]]',
                "output": "[None, False, False, None, True, True]",
                "explanation": "An empty trie returns False for all queries; inserting a single letter satisfies both.",
            },
        ],
        "constraints": [
            "1 <= len(word), len(prefix) <= 2000",
            "`word` and `prefix` consist only of lowercase English letters.",
            "At most 3 * 10^4 calls in total will be made to `insert`, `search`, and `startsWith`.",
        ],
        "starter_code": (
            "class Trie:\n"
            "    def __init__(self) -> None:\n"
            "        pass\n"
            "\n"
            "    def insert(self, word: str) -> None:\n"
            "        pass\n"
            "\n"
            "    def search(self, word: str) -> bool:\n"
            "        pass\n"
            "\n"
            "    def startsWith(self, prefix: str) -> bool:\n"
            "        pass\n"
        ),
        "method_name": None,
        "runner_type": "design_class",
        "comparison_mode": "exact",
        "visible_tests": [
            {
                "name": "Standard apple/app sequence",
                "input": [
                    ["Trie", "insert", "search", "search", "startsWith", "insert", "search"],
                    [[], ["apple"], ["apple"], ["app"], ["app"], ["app"], ["app"]],
                ],
                "expected": [None, None, True, False, True, None, True],
            },
            {
                "name": "Empty trie queries before insert",
                "input": [
                    ["Trie", "startsWith", "search", "insert", "search", "startsWith"],
                    [[], ["a"], ["a"], ["a"], ["a"], ["a"]],
                ],
                "expected": [None, False, False, None, True, True],
            },
        ],
        "hidden_tests": [
            {
                "name": "Duplicate insertions do not break flags",
                "input": [
                    ["Trie", "insert", "insert", "search", "search", "startsWith"],
                    [[], ["code"], ["code"], ["code"], ["cod"], ["cod"]],
                ],
                "expected": [None, None, None, True, False, True],
            },
            {
                "name": "Shared prefixes and branching",
                "input": [
                    ["Trie", "insert", "insert", "insert", "search", "search", "search", "startsWith", "startsWith"],
                    [[], ["car"], ["card"], ["care"], ["ca"], ["card"], ["cart"], ["car"], ["cat"]],
                ],
                "expected": [None, None, None, None, False, True, False, True, False],
            },
            {
                "name": "Shorter word inserted before longer word",
                "input": [
                    ["Trie", "insert", "insert", "search", "search", "search", "startsWith"],
                    [[], ["go"], ["golang"], ["go"], ["golang"], ["gola"], ["gola"]],
                ],
                "expected": [None, None, None, True, True, False, True],
            },
            {
                "name": "Disjoint alphabets",
                "input": [
                    ["Trie", "insert", "insert", "search", "startsWith", "startsWith"],
                    [[], ["xyz"], ["abc"], ["ab"], ["xy"], ["xz"]],
                ],
                "expected": [None, None, None, False, True, False],
            },
            {
                "name": "Query longer than inserted word",
                "input": [
                    ["Trie", "insert", "search", "startsWith"],
                    [[], ["hi"], ["high"], ["high"]],
                ],
                "expected": [None, None, False, False],
            },
        ],
        "hints": [
            "Represent each trie node with a dictionary `children: dict[str, TrieNode]` (mapping each character to a child node) and a boolean `is_end`.",
            "Inserting a word walks character by character from `self.root`, creating missing child nodes along the way, and marks `curr.is_end = True` on the final node.",
            "Share a helper `_traverse(s)` that returns the final node or `None`: `startsWith` returns `node is not None`, while `search` returns `node is not None and node.is_end`.",
        ],
        "solution": {
            "code": (
                "class _TrieNode:\n"
                "    __slots__ = ('children', 'is_end')\n"
                "\n"
                "    def __init__(self) -> None:\n"
                "        self.children: dict[str, _TrieNode] = {}\n"
                "        self.is_end: bool = False\n"
                "\n"
                "\n"
                "class Trie:\n"
                "    def __init__(self) -> None:\n"
                "        self._root = _TrieNode()\n"
                "\n"
                "    def insert(self, word: str) -> None:\n"
                "        curr = self._root\n"
                "        for ch in word:\n"
                "            nxt = curr.children.get(ch)\n"
                "            if nxt is None:\n"
                "                nxt = _TrieNode()\n"
                "                curr.children[ch] = nxt\n"
                "            curr = nxt\n"
                "        curr.is_end = True\n"
                "\n"
                "    def _find_node(self, text: str) -> Optional[_TrieNode]:\n"
                "        curr = self._root\n"
                "        for ch in text:\n"
                "            curr = curr.children.get(ch)\n"
                "            if curr is None:\n"
                "                return None\n"
                "        return curr\n"
                "\n"
                "    def search(self, word: str) -> bool:\n"
                "        node = self._find_node(word)\n"
                "        return node is not None and node.is_end\n"
                "\n"
                "    def startsWith(self, prefix: str) -> bool:\n"
                "        return self._find_node(prefix) is not None\n"
            ),
            "time_complexity": "O(L) per operation (L = word/prefix length)",
            "space_complexity": "O(T) total characters across inserted words",
            "explanation": (
                "Each `_TrieNode` stores a character-to-child dict and an `is_end` flag. A shared "
                "`_find_node` walk handles both `startsWith` and `search` in linear time in the query length."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #62 Design Add and Search Words Data Structure
    # ------------------------------------------------------------------
    {
        "id": 62,
        "slug": "design-add-and-search-words-data-structure",
        "title": "Design Add and Search Words Data Structure",
        "act_slug": "tries",
        "order": 2,
        "difficulty": "Medium",
        "pattern_tags": ["Trie", "DFS", "Backtracking", "Design"],
        "statement": (
            "Design a data structure that supports adding new words and finding if a string matches "
            "any previously added string.\n\n"
            "Implement the `WordDictionary` class:\n"
            "- `WordDictionary()` initializes the object.\n"
            "- `addWord(self, word: str) -> None` adds `word` to the data structure.\n"
            "- `search(self, word: str) -> bool` returns `True` if there is any string in the data "
            "structure that matches `word`, or `False` otherwise. `word` may contain dots `'.'` where "
            "each dot can match **any single letter**."
        ),
        "examples": [
            {
                "input": '["WordDictionary","addWord","addWord","addWord","search","search","search","search"], [[],["bad"],["dad"],["mad"],["pad"],["bad"],[".ad"],["b.."]]',
                "output": "[None, None, None, None, False, True, True, True]",
                "explanation": '".ad" matches "bad"/"dad"/"mad", and "b.." matches "bad".',
            },
            {
                "input": '["WordDictionary","addWord","search","search","search"], [[],["a"],["."],[".."],["a."]]',
                "output": "[None, None, True, False, False]",
                "explanation": "A dot matches exactly one character, so length must still match.",
            },
        ],
        "constraints": [
            "1 <= len(word) <= 25",
            "`word` in `addWord` consists of lowercase English letters.",
            "`word` in `search` consists of `'.'` or lowercase English letters.",
            "There will be at most 2 dots in `word` for `search` queries.",
            "At most 10^4 calls in total will be made to `addWord` and `search`.",
        ],
        "starter_code": (
            "class WordDictionary:\n"
            "    def __init__(self) -> None:\n"
            "        pass\n"
            "\n"
            "    def addWord(self, word: str) -> None:\n"
            "        pass\n"
            "\n"
            "    def search(self, word: str) -> bool:\n"
            "        pass\n"
        ),
        "method_name": None,
        "runner_type": "design_class",
        "comparison_mode": "exact",
        "visible_tests": [
            {
                "name": "Standard wildcard search",
                "input": [
                    ["WordDictionary", "addWord", "addWord", "addWord", "search", "search", "search", "search"],
                    [[], ["bad"], ["dad"], ["mad"], ["pad"], ["bad"], [".ad"], ["b.."]],
                ],
                "expected": [None, None, None, None, False, True, True, True],
            },
            {
                "name": "Single-character dot length check",
                "input": [
                    ["WordDictionary", "addWord", "search", "search", "search"],
                    [[], ["a"], ["."], [".."], ["a."]],
                ],
                "expected": [None, None, True, False, False],
            },
        ],
        "hidden_tests": [
            {
                "name": "Empty dictionary searches return False",
                "input": [
                    ["WordDictionary", "search", "search"],
                    [[], ["."], ["abc"]],
                ],
                "expected": [None, False, False],
            },
            {
                "name": "Prefix is not a full word match",
                "input": [
                    ["WordDictionary", "addWord", "search", "search", "search"],
                    [[], ["apple"], ["app"], ["a.."], ["a..le"]],
                ],
                "expected": [None, None, False, False, True],
            },
            {
                "name": "Backtracking across multiple branches on dot",
                "input": [
                    ["WordDictionary", "addWord", "addWord", "addWord", "search", "search", "search"],
                    [[], ["at"], ["and"], ["an"], ["a"], [".at"], ["a.d"]],
                ],
                "expected": [None, None, None, None, False, False, True],
            },
            {
                "name": "Two dots in different positions",
                "input": [
                    ["WordDictionary", "addWord", "addWord", "search", "search", "search", "search"],
                    [[], ["bat"], ["bet"], ["b.t"], ["..t"], [".e."], ["b..s"]],
                ],
                "expected": [None, None, None, True, True, True, False],
            },
            {
                "name": "Duplicate adds and exact length wildcards",
                "input": [
                    ["WordDictionary", "addWord", "addWord", "search", "search", "search"],
                    [[], ["zz"], ["zz"], [".."], ["."], ["z."]],
                ],
                "expected": [None, None, None, True, False, True],
            },
        ],
        "hints": [
            "Store added words in a standard prefix tree (Trie) with `children: dict[str, Node]` and `is_end: bool`.",
            "In `search(word)`, handle normal characters deterministically by stepping to `node.children[ch]`, and handle `'.'` by recursively trying every child in `node.children.values()`.",
            "Define `dfs(index, node)`: when `index == len(word)`, return `node.is_end`. If `word[index] == '.'`, return `any(dfs(index + 1, child) for child in node.children.values())`.",
        ],
        "solution": {
            "code": (
                "class _Node:\n"
                "    __slots__ = ('children', 'is_end')\n"
                "\n"
                "    def __init__(self) -> None:\n"
                "        self.children: dict[str, _Node] = {}\n"
                "        self.is_end: bool = False\n"
                "\n"
                "\n"
                "class WordDictionary:\n"
                "    def __init__(self) -> None:\n"
                "        self._root = _Node()\n"
                "\n"
                "    def addWord(self, word: str) -> None:\n"
                "        curr = self._root\n"
                "        for ch in word:\n"
                "            nxt = curr.children.get(ch)\n"
                "            if nxt is None:\n"
                "                nxt = _Node()\n"
                "                curr.children[ch] = nxt\n"
                "            curr = nxt\n"
                "        curr.is_end = True\n"
                "\n"
                "    def search(self, word: str) -> bool:\n"
                "        n = len(word)\n"
                "\n"
                "        def dfs(idx: int, node: _Node) -> bool:\n"
                "            for i in range(idx, n):\n"
                "                ch = word[i]\n"
                "                if ch == '.':\n"
                "                    return any(dfs(i + 1, child) for child in node.children.values())\n"
                "                nxt = node.children.get(ch)\n"
                "                if nxt is None:\n"
                "                    return False\n"
                "                node = nxt\n"
                "            return node.is_end\n"
                "\n"
                "        return dfs(0, self._root)\n"
            ),
            "time_complexity": "O(L) for addWord; O(26^d * L) for search (d = number of dots <= 2)",
            "space_complexity": "O(T) total characters stored",
            "explanation": (
                "A Trie supports deterministic O(L) insertion and character matching while branching via "
                "DFS only at `'.'` wildcard positions."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #63 Word Search II
    # ------------------------------------------------------------------
    {
        "id": 63,
        "slug": "word-search-ii",
        "title": "Word Search II",
        "act_slug": "tries",
        "order": 3,
        "difficulty": "Hard",
        "pattern_tags": ["Trie", "Backtracking", "DFS", "Grid"],
        "statement": (
            "Given an `m x n` board of characters and a list of strings `words`, return **all words** "
            "present on the board.\n\n"
            "Each word must be constructed from letters of sequentially adjacent cells, where adjacent "
            "cells are horizontally or vertically neighboring. The same letter cell may not be used "
            "more than once in a single word.\n\n"
            "You may return the found words in any order."
        ),
        "examples": [
            {
                "input": 'board = [["o","a","a","n"],["e","t","a","e"],["i","h","k","r"],["i","f","l","v"]], words = ["oath","pea","eat","rain"]',
                "output": '["eat", "oath"]',
                "explanation": 'Both "oath" and "eat" can be traced via adjacent cells on the board.',
            },
            {
                "input": 'board = [["a","b"],["c","d"]], words = ["abcb"]',
                "output": "[]",
                "explanation": 'Cell "b" cannot be reused to form "abcb".',
            },
        ],
        "constraints": [
            "1 <= m, n <= 12",
            "`board[i][j]` is a lowercase English letter.",
            "1 <= len(words) <= 3 * 10^4",
            "1 <= len(words[i]) <= 10",
            "All strings in `words` are unique and consist of lowercase English letters.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:\n"
            "        pass\n"
        ),
        "method_name": "findWords",
        "runner_type": "function",
        "comparison_mode": "unordered_list",
        "visible_tests": [
            {
                "name": "4x4 grid with multiple words",
                "input": [
                    [
                        ["o", "a", "a", "n"],
                        ["e", "t", "a", "e"],
                        ["i", "h", "k", "r"],
                        ["i", "f", "l", "v"],
                    ],
                    ["oath", "pea", "eat", "rain"],
                ],
                "expected": ["eat", "oath"],
            },
            {
                "name": "Cell reuse forbidden",
                "input": [[["a", "b"], ["c", "d"]], ["abcb"]],
                "expected": [],
            },
        ],
        "hidden_tests": [
            {
                "name": "Single cell board",
                "input": [[["a"]], ["a", "b", "aa"]],
                "expected": ["a"],
            },
            {
                "name": "Overlapping prefix words (prefix and extension both found)",
                "input": [
                    [["o", "a", "b", "n"], ["o", "t", "a", "e"], ["a", "h", "k", "r"], ["a", "f", "l", "v"]],
                    ["oa", "oaa", "oath", "oathk", "oathf", "oathfi", "oathfii", "oathi", "oathii", "oate"],
                ],
                "expected": ["oa", "oaa", "oath", "oathf", "oathk"],
            },
            {
                "name": "No words match",
                "input": [[["a", "a"], ["a", "a"]], ["aaaaa", "b", "ab"]],
                "expected": [],
            },
            {
                "name": "All four directions winding path",
                "input": [
                    [["a", "b", "c"], ["h", "i", "d"], ["g", "f", "e"]],
                    ["abcdefghi", "ihgfedcba", "abide", "cfgh"],
                ],
                "expected": ["abcdefghi", "ihgfedcba", "abide"],
            },
            {
                "name": "Word found via multiple distinct paths deduplicated",
                "input": [
                    [["a", "b"], ["b", "a"]],
                    ["aba", "bab", "ab", "ba"],
                ],
                "expected": ["aba", "bab", "ab", "ba"],
            },
        ],
        "hints": [
            "Running Word Search I independently for every word in `words` repeats identical grid traversals up to 30,000 times.",
            "Insert all `words` into a Trie (storing the full `word` string at each terminal node) and run one DFS from each board cell guided by the Trie edges.",
            "When a word is matched, append `nxt.word` to `res`, clear `nxt.word = None` to prevent duplicates, and prune dead leaf Trie nodes (`if not nxt.children: del node.children[ch]`) so matched branches are never re-explored.",
        ],
        "solution": {
            "code": (
                "class _TrieNode:\n"
                "    __slots__ = ('children', 'word')\n"
                "\n"
                "    def __init__(self) -> None:\n"
                "        self.children: dict[str, _TrieNode] = {}\n"
                "        self.word: Optional[str] = None\n"
                "\n"
                "\n"
                "class Solution:\n"
                "    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:\n"
                "        root = _TrieNode()\n"
                "        for w in words:\n"
                "            curr = root\n"
                "            for ch in w:\n"
                "                nxt = curr.children.get(ch)\n"
                "                if nxt is None:\n"
                "                    nxt = _TrieNode()\n"
                "                    curr.children[ch] = nxt\n"
                "                curr = nxt\n"
                "            curr.word = w\n"
                "\n"
                "        rows, cols = len(board), len(board[0])\n"
                "        res: list[str] = []\n"
                "\n"
                "        def dfs(r: int, c: int, parent: _TrieNode) -> None:\n"
                "            ch = board[r][c]\n"
                "            node = parent.children.get(ch)\n"
                "            if node is None:\n"
                "                return\n"
                "            if node.word is not None:\n"
                "                res.append(node.word)\n"
                "                node.word = None\n"
                "            board[r][c] = '#'\n"
                "            if node.children:\n"
                "                if r > 0 and board[r - 1][c] in node.children:\n"
                "                    dfs(r - 1, c, node)\n"
                "                if r + 1 < rows and board[r + 1][c] in node.children:\n"
                "                    dfs(r + 1, c, node)\n"
                "                if c > 0 and board[r][c - 1] in node.children:\n"
                "                    dfs(r, c - 1, node)\n"
                "                if c + 1 < cols and board[r][c + 1] in node.children:\n"
                "                    dfs(r, c + 1, node)\n"
                "            board[r][c] = ch\n"
                "            if not node.children and node.word is None:\n"
                "                del parent.children[ch]\n"
                "\n"
                "        for r in range(rows):\n"
                "            for c in range(cols):\n"
                "                if board[r][c] in root.children:\n"
                "                    dfs(r, c, root)\n"
                "        return res\n"
            ),
            "time_complexity": "O(m * n * 4 * 3^(L - 1) + sum(len(w)))",
            "space_complexity": "O(sum(len(w)))",
            "explanation": (
                "Building a Trie over `words` lets a single backtracking DFS per cell match all shared "
                "prefixes simultaneously. Marking cells `'#'` in place avoids a visited set, and pruning "
                "exhausted Trie leaves eliminates redundant revisits."
            ),
        },
    },
]
