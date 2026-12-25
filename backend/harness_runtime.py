from __future__ import annotations

from collections import deque
import math
import traceback
from typing import Any


# ---------------------------------------------------------------------------
# LeetCode / NeetCode-compatible Data Structures
# ---------------------------------------------------------------------------


class ListNode:
    def __init__(self, val: int = 0, next: ListNode | None = None):
        self.val = val
        self.next = next

    def __repr__(self) -> str:
        return f"ListNode({self.val!r})"


class TreeNode:
    def __init__(
        self,
        val: int = 0,
        left: TreeNode | None = None,
        right: TreeNode | None = None,
    ):
        self.val = val
        self.left = left
        self.right = right

    def __repr__(self) -> str:
        return f"TreeNode({self.val!r})"


class Node:
    def __init__(self, val: int = 0, neighbors: list[Node] | None = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []

    def __repr__(self) -> str:
        return f"Node({self.val!r})"


class RandomNode:
    def __init__(
        self,
        x: int = 0,
        next: RandomNode | None = None,
        random: RandomNode | None = None,
    ):
        self.val = int(x)
        self.next = next
        self.random = random

    def __repr__(self) -> str:
        return f"RandomNode({self.val!r})"


# ---------------------------------------------------------------------------
# Bounded Stdout Capture
# ---------------------------------------------------------------------------


class BoundedStdout:
    """Memory-safe stdout stream that caps output at `limit` characters."""

    encoding = "utf-8"

    def __init__(self, limit: int = 16384):
        self.limit = max(64, int(limit))
        self._chunks: list[str] = []
        self._len = 0
        self.truncated = False

    def write(self, s: str) -> int:
        if not isinstance(s, str):
            s = str(s)
        n = len(s)
        if n == 0:
            return 0
        if self._len < self.limit:
            remaining = self.limit - self._len
            if n <= remaining:
                self._chunks.append(s)
                self._len += n
            else:
                self._chunks.append(s[:remaining])
                self._len += remaining
                self.truncated = True
        else:
            self.truncated = True
        return n

    def writelines(self, lines: Any) -> None:
        for line in lines:
            self.write(line)

    def flush(self) -> None:
        pass

    def isatty(self) -> bool:
        return False

    def getvalue(self) -> str:
        out = "".join(self._chunks)
        if self.truncated:
            marker = "\n... [stdout truncated at 16KB]"
            if len(out) + len(marker) > self.limit:
                out = out[: max(0, self.limit - len(marker))] + marker
            else:
                out = out + marker
        return out


# ---------------------------------------------------------------------------
# Builders & Serializers
# ---------------------------------------------------------------------------


def build_linked_list(values: list[Any], pos: int = -1) -> ListNode | None:
    if not values:
        return None
    nodes = [ListNode(v) for v in values]
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    if pos is not None and 0 <= pos < len(nodes):
        nodes[-1].next = nodes[pos]
    return nodes[0]


def serialize_linked_list(head: ListNode | None, max_nodes: int = 10000) -> list[Any]:
    result: list[Any] = []
    seen: set[int] = set()
    curr = head
    while curr is not None:
        node_id = id(curr)
        if node_id in seen:
            result.append("<cycle>")
            break
        if len(result) >= max_nodes:
            result.append("<truncated>")
            break
        seen.add(node_id)
        result.append(curr.val)
        curr = curr.next
    return result


def build_tree(values: list[Any]) -> TreeNode | None:
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue: deque[TreeNode] = deque([root])
    i = 1
    n = len(values)
    while queue and i < n:
        node = queue.popleft()
        if i < n and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < n and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root


def serialize_tree(root: TreeNode | None, max_nodes: int = 10000) -> list[Any]:
    if root is None:
        return []
    result: list[Any] = []
    queue: deque[TreeNode | None] = deque([root])
    seen: set[int] = set()
    visited_nodes = 0
    while queue:
        node = queue.popleft()
        if node is None:
            result.append(None)
            continue
        node_id = id(node)
        if node_id in seen:
            result.append("<cycle>")
            continue
        if visited_nodes >= max_nodes:
            result.append("<truncated>")
            break
        seen.add(node_id)
        visited_nodes += 1
        result.append(node.val)
        queue.append(node.left)
        queue.append(node.right)
    while result and result[-1] is None:
        result.pop()
    return result


def find_tree_node(root: TreeNode | None, val: Any) -> TreeNode | None:
    if root is None:
        return None
    queue: deque[TreeNode] = deque([root])
    seen: set[int] = set()
    while queue:
        node = queue.popleft()
        node_id = id(node)
        if node_id in seen:
            continue
        seen.add(node_id)
        if _strict_equal(node.val, val):
            return node
        if node.left is not None:
            queue.append(node.left)
        if node.right is not None:
            queue.append(node.right)
    return None


def build_graph(adj_list: list[list[int]]) -> Node | None:
    if not adj_list:
        return None
    n = len(adj_list)
    nodes = {i + 1: Node(i + 1) for i in range(n)}
    for i, neighbors in enumerate(adj_list):
        resolved: list[Node] = []
        for nei_val in neighbors:
            if not isinstance(nei_val, int) or isinstance(nei_val, bool) or not (1 <= nei_val <= n):
                raise ValueError(
                    f"Invalid graph neighbor {nei_val!r} for node {i + 1}; expected 1..{n}"
                )
            resolved.append(nodes[nei_val])
        nodes[i + 1].neighbors = resolved
    return nodes[1]


def serialize_graph(node: Node | None, max_nodes: int = 10000) -> list[list[int]]:
    if node is None:
        return []
    visited: dict[int, Node] = {}
    queue: deque[Node] = deque([node])
    seen_ids: set[int] = {id(node)}
    while queue and len(visited) < max_nodes:
        curr = queue.popleft()
        visited[curr.val] = curr
        for nei in curr.neighbors:
            if id(nei) not in seen_ids:
                seen_ids.add(id(nei))
                queue.append(nei)
    if not visited:
        return []
    max_val = max(visited.keys())
    return [
        [nei.val for nei in visited[v].neighbors] if v in visited else []
        for v in range(1, max_val + 1)
    ]


def verify_graph_clone(
    orig: Node | None, cloned: Node | None, adj_list: list[list[int]]
) -> tuple[bool, str]:
    if not adj_list:
        if cloned is None:
            return True, "Empty graph cloned cleanly"
        return False, f"Expected None for empty graph, got {cloned!r}"

    if cloned is None:
        return False, "Expected cloned graph Node, got None"

    # Collect original node identities
    orig_ids: set[int] = set()
    if orig is not None:
        q_orig: deque[Any] = deque([orig])
        orig_ids.add(id(orig))
        while q_orig:
            curr = q_orig.popleft()
            for nei in getattr(curr, "neighbors", []) or []:
                if id(nei) not in orig_ids:
                    orig_ids.add(id(nei))
                    q_orig.append(nei)

    n = len(adj_list)
    visited_by_id: dict[int, Any] = {}
    visited_by_val: dict[int, Any] = {}
    queue: deque[Any] = deque([cloned])

    while queue:
        curr = queue.popleft()
        curr_id = id(curr)
        if curr_id in visited_by_id:
            continue

        if not (hasattr(curr, "val") and hasattr(curr, "neighbors")):
            return False, f"Cloned object {curr!r} is missing .val or .neighbors"

        if curr_id in orig_ids:
            return False, f"Shallow copy detected: node {curr.val} is an original Node instance"

        val = curr.val
        if not isinstance(val, int) or isinstance(val, bool) or not (1 <= val <= n):
            return False, f"Invalid cloned node value {val!r}; expected integer in 1..{n}"

        if val in visited_by_val:
            return False, f"Duplicate cloned node created for value {val}"

        neighbors = curr.neighbors
        if not isinstance(neighbors, list):
            return False, f"Node {val} .neighbors must be a list, got {type(neighbors).__name__}"

        visited_by_id[curr_id] = curr
        visited_by_val[val] = curr

        if len(visited_by_id) > n:
            return False, f"Cloned graph contains more than {n} nodes"

        for nei in neighbors:
            if nei is None:
                return False, f"Node {val} contains None in .neighbors"
            if id(nei) not in visited_by_id:
                queue.append(nei)

    if len(visited_by_val) != n:
        return False, f"Expected {n} cloned nodes, found {len(visited_by_val)}"

    for val in range(1, n + 1):
        node = visited_by_val[val]
        actual_nei_vals = sorted(nei.val for nei in node.neighbors)
        expected_nei_vals = sorted(adj_list[val - 1])
        if actual_nei_vals != expected_nei_vals:
            return (
                False,
                f"Adjacency mismatch for node {val}: expected {expected_nei_vals}, got {actual_nei_vals}",
            )

    return True, "Deep graph clone verified"


def build_random_list(spec: list[list[int | None]]) -> RandomNode | None:
    if not spec:
        return None
    n = len(spec)
    nodes: list[RandomNode] = []
    for i, item in enumerate(spec):
        if not isinstance(item, list) or len(item) != 2:
            raise ValueError(f"Invalid random list entry at index {i}: expected [val, random_index]")
        val, rand_idx = item
        if not isinstance(val, int) or isinstance(val, bool):
            raise ValueError(f"Invalid node value at index {i}: {val!r}")
        if rand_idx is not None:
            if not isinstance(rand_idx, int) or isinstance(rand_idx, bool) or not (0 <= rand_idx < n):
                raise ValueError(
                    f"Invalid random pointer index {rand_idx!r} at index {i}; expected None or 0..{n - 1}"
                )
        nodes.append(RandomNode(val))

    for i in range(n - 1):
        nodes[i].next = nodes[i + 1]
    for i, item in enumerate(spec):
        rand_idx = item[1]
        if rand_idx is not None:
            nodes[i].random = nodes[rand_idx]
    return nodes[0]


def serialize_random_list(head: RandomNode | None, max_nodes: int = 10000) -> list[Any]:
    nodes: list[Any] = []
    index_by_id: dict[int, int] = {}
    curr = head
    while curr is not None:
        curr_id = id(curr)
        if curr_id in index_by_id:
            return [[n.val, index_by_id.get(id(n.random)) if n.random is not None else None] for n in nodes] + ["<cycle>"]
        if len(nodes) >= max_nodes:
            return [[n.val, index_by_id.get(id(n.random)) if n.random is not None else None] for n in nodes] + ["<truncated>"]
        index_by_id[curr_id] = len(nodes)
        nodes.append(curr)
        curr = curr.next

    out: list[Any] = []
    for n in nodes:
        if n.random is None:
            r_idx: Any = None
        elif id(n.random) in index_by_id:
            r_idx = index_by_id[id(n.random)]
        else:
            r_idx = "<external>"
        out.append([n.val, r_idx])
    return out


def verify_random_list_clone(
    orig: RandomNode | None, cloned: RandomNode | None, spec: list[list[int | None]]
) -> tuple[bool, str]:
    if not spec:
        if cloned is None:
            return True, "Empty random list cloned cleanly"
        return False, f"Expected None for empty list, got {cloned!r}"

    if cloned is None:
        return False, "Expected cloned head node, got None"

    orig_ids: set[int] = set()
    curr_orig = orig
    while curr_orig is not None and id(curr_orig) not in orig_ids:
        orig_ids.add(id(curr_orig))
        curr_orig = getattr(curr_orig, "next", None)

    cloned_nodes: list[Any] = []
    cloned_index_by_id: dict[int, int] = {}
    curr = cloned
    while curr is not None:
        if not (hasattr(curr, "val") and hasattr(curr, "next") and hasattr(curr, "random")):
            return False, f"Cloned node {curr!r} is missing .val, .next, or .random"

        curr_id = id(curr)
        if curr_id in cloned_index_by_id:
            return False, "Cycle detected in cloned list .next pointers"
        if curr_id in orig_ids:
            return False, f"Shallow copy detected at index {len(cloned_nodes)}: node is an original instance"
        if len(cloned_nodes) >= len(spec):
            return False, f"Cloned list is longer than expected ({len(spec)} nodes)"

        cloned_index_by_id[curr_id] = len(cloned_nodes)
        cloned_nodes.append(curr)
        curr = curr.next

    if len(cloned_nodes) != len(spec):
        return False, f"Length mismatch: expected {len(spec)}, got {len(cloned_nodes)}"

    for i, (node, expected_item) in enumerate(zip(cloned_nodes, spec)):
        expected_val, expected_rand_idx = expected_item[0], expected_item[1]
        if not _strict_equal(node.val, expected_val):
            return False, f"Value mismatch at index {i}: expected {expected_val!r}, got {node.val!r}"
        if expected_rand_idx is None:
            if node.random is not None:
                return False, f"Random pointer mismatch at index {i}: expected None, got {node.random!r}"
        else:
            if node.random is None:
                return False, f"Random pointer mismatch at index {i}: expected index {expected_rand_idx}, got None"
            rand_id = id(node.random)
            if rand_id in orig_ids:
                return False, f"Shallow copy detected at index {i}: .random points to an original node"
            if rand_id not in cloned_index_by_id:
                return False, f"Random pointer at index {i} points outside the cloned list"
            actual_rand_idx = cloned_index_by_id[rand_id]
            if actual_rand_idx != expected_rand_idx:
                return (
                    False,
                    f"Random pointer mismatch at index {i}: expected index {expected_rand_idx}, got index {actual_rand_idx}",
                )

    return True, "Deep random list clone verified"


# ---------------------------------------------------------------------------
# Output Comparators
# ---------------------------------------------------------------------------


def _strict_equal(a: Any, b: Any) -> bool:
    if isinstance(a, bool) or isinstance(b, bool):
        return type(a) is type(b) and a == b
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(_strict_equal(x, y) for x, y in zip(a, b))
    if isinstance(a, tuple) and isinstance(b, tuple):
        return len(a) == len(b) and all(_strict_equal(x, y) for x, y in zip(a, b))
    if isinstance(a, dict) and isinstance(b, dict):
        if len(a) != len(b):
            return False
        b_items = list(b.items())
        used = [False] * len(b_items)
        for ak, av in a.items():
            matched = False
            for idx, (bk, bv) in enumerate(b_items):
                if not used[idx] and _strict_equal(ak, bk) and _strict_equal(av, bv):
                    used[idx] = True
                    matched = True
                    break
            if not matched:
                return False
        return True
    if isinstance(a, set) and isinstance(b, set):
        if len(a) != len(b):
            return False
        return _strict_equal(
            sorted(a, key=_canonical_key),
            sorted(b, key=_canonical_key),
        )
    return a == b


def _canonical_key(val: Any) -> tuple[Any, ...]:
    if val is None:
        return (0, 0)
    if isinstance(val, bool):
        return (1, int(val))
    if isinstance(val, (int, float)):
        if isinstance(val, float) and math.isnan(val):
            return (2, 1, 0.0)
        return (2, 0, float(val))
    if isinstance(val, str):
        return (3, val)
    if isinstance(val, list):
        return (4, tuple(_canonical_key(x) for x in val))
    if isinstance(val, tuple):
        return (5, tuple(_canonical_key(x) for x in val))
    if isinstance(val, dict):
        items = sorted((_canonical_key(k), _canonical_key(v)) for k, v in val.items())
        return (6, tuple(items))
    return (7, type(val).__name__, repr(val))


def compare_outputs(actual: Any, expected: Any, mode: str = "exact") -> bool:
    if mode == "exact":
        return _strict_equal(actual, expected)

    if mode == "unordered_list":
        if not isinstance(actual, list) or not isinstance(expected, list):
            return False
        if len(actual) != len(expected):
            return False
        return _strict_equal(
            sorted(actual, key=_canonical_key),
            sorted(expected, key=_canonical_key),
        )

    if mode == "unordered_nested":
        if not isinstance(actual, list) or not isinstance(expected, list):
            return False
        if len(actual) != len(expected):
            return False
        if any(not isinstance(sub, list) for sub in actual):
            return False
        if any(not isinstance(sub, list) for sub in expected):
            return False
        norm_actual = sorted(
            (sorted(sub, key=_canonical_key) for sub in actual),
            key=_canonical_key,
        )
        norm_expected = sorted(
            (sorted(sub, key=_canonical_key) for sub in expected),
            key=_canonical_key,
        )
        return _strict_equal(norm_actual, norm_expected)

    if mode == "float_tol":
        if isinstance(actual, bool) or isinstance(expected, bool):
            return False
        if isinstance(actual, (int, float)) and isinstance(expected, (int, float)):
            if math.isnan(actual) or math.isnan(expected):
                return False
            if actual == expected:
                return True
            return abs(actual - expected) <= 1e-5
        if isinstance(actual, list) and isinstance(expected, list):
            return len(actual) == len(expected) and all(
                compare_outputs(a, b, "float_tol") for a, b in zip(actual, expected)
            )
        return False

    raise ValueError(f"Unknown comparison mode: {mode!r}")


# ---------------------------------------------------------------------------
# Traceback Formatting
# ---------------------------------------------------------------------------


def format_user_traceback(exc: BaseException, user_filename: str = "<solution>") -> str:
    if isinstance(exc, SyntaxError):
        lineno = exc.lineno
        msg = exc.msg or str(exc)
        header = f"Line {lineno}: {type(exc).__name__}: {msg}" if lineno else f"{type(exc).__name__}: {msg}"
        if exc.text:
            src_line = exc.text.rstrip("\r\n")
            if exc.offset and exc.offset > 0:
                caret = " " * (exc.offset - 1) + "^"
                return f"{header}\n  {src_line}\n  {caret}"
            return f"{header}\n  {src_line}"
        return header

    tb_frames = traceback.extract_tb(exc.__traceback__) if exc.__traceback__ else []
    user_frames = [f for f in tb_frames if f.filename == user_filename]

    exc_line = f"{type(exc).__name__}: {exc}"
    if not user_frames:
        return exc_line

    lines: list[str] = []
    for frame in user_frames:
        loc = f"Line {frame.lineno}" if frame.name == "<module>" else f"Line {frame.lineno} in {frame.name}"
        if frame.line:
            lines.append(f"{loc}: {frame.line}")
        else:
            lines.append(loc)
    lines.append(exc_line)
    return "\n".join(lines)
