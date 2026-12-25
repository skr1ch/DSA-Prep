from __future__ import annotations

import json
import pytest

from backend.models import RunResponse
from backend.harness_runtime import (
    ListNode,
    Node,
    RandomNode,
    TreeNode,
    build_graph,
    build_linked_list,
    build_random_list,
    build_tree,
    compare_outputs,
    find_tree_node,
    format_user_traceback,
    serialize_linked_list,
    serialize_tree,
    verify_graph_clone,
    verify_random_list_clone,
)
from backend.runner import STDOUT_CHAR_LIMIT, run_forge_drill, run_problem


# ---------------------------------------------------------------------------
# harness_runtime unit tests
# ---------------------------------------------------------------------------


def test_linked_list_build_and_serialize_acyclic_and_cyclic():
    assert build_linked_list([]) is None
    assert serialize_linked_list(None) == []

    head = build_linked_list([1, 2, 3, 4])
    assert isinstance(head, ListNode)
    assert serialize_linked_list(head) == [1, 2, 3, 4]

    cyclic = build_linked_list([3, 2, 0, -4], pos=1)
    assert cyclic is not None
    assert cyclic.next.next.next.next is cyclic.next
    serialized_cyclic = serialize_linked_list(cyclic, max_nodes=20)
    assert serialized_cyclic[:4] == [3, 2, 0, -4]
    assert serialized_cyclic != [3, 2, 0, -4]  # must not falsely equal acyclic list


def test_tree_build_serialize_and_find_node():
    assert build_tree([]) is None
    assert build_tree([None]) is None
    assert serialize_tree(None) == []

    root = build_tree([1, None, 2, 3])
    assert isinstance(root, TreeNode)
    assert root.val == 1
    assert root.left is None
    assert root.right is not None and root.right.val == 2
    assert root.right.left is not None and root.right.left.val == 3
    assert serialize_tree(root) == [1, None, 2, 3]

    found = find_tree_node(root, 3)
    assert found is root.right.left
    assert find_tree_node(root, 99) is None


def test_graph_build_and_verify_clone():
    assert build_graph([]) is None
    ok, _ = verify_graph_clone(None, None, [])
    assert ok

    adj = [[2, 4], [1, 3], [2, 4], [1, 3]]
    orig = build_graph(adj)
    assert isinstance(orig, Node)
    assert orig.val == 1
    assert [n.val for n in orig.neighbors] == [2, 4]

    # Shallow copy fails
    ok, msg = verify_graph_clone(orig, orig, adj)
    assert not ok
    assert "shallow" in msg.lower() or "original" in msg.lower()

    # Proper deep clone passes
    cloned = build_graph(adj)
    ok, _ = verify_graph_clone(orig, cloned, adj)
    assert ok

    # Wrong edges fail
    bad_clone = build_graph([[2], [1, 3], [2, 4], [3]])
    ok, _ = verify_graph_clone(orig, bad_clone, adj)
    assert not ok


def test_random_list_build_and_verify_clone():
    assert build_random_list([]) is None
    ok, _ = verify_random_list_clone(None, None, [])
    assert ok

    spec = [[7, None], [13, 0], [11, 4], [10, 2], [1, 0]]
    orig = build_random_list(spec)
    assert isinstance(orig, RandomNode)
    assert orig.val == 7
    assert orig.random is None
    assert orig.next.random is orig

    # Shallow copy fails
    ok, msg = verify_random_list_clone(orig, orig, spec)
    assert not ok
    assert "shallow" in msg.lower() or "original" in msg.lower()

    # Proper deep clone passes
    cloned = build_random_list(spec)
    ok, _ = verify_random_list_clone(orig, cloned, spec)
    assert ok

    # Random pointer pointing to original node fails
    mixed = build_random_list(spec)
    mixed.next.random = orig
    ok, _ = verify_random_list_clone(orig, mixed, spec)
    assert not ok


def test_compare_outputs_modes():
    # exact: strict bool vs int
    assert compare_outputs(1, 1, "exact") is True
    assert compare_outputs(True, True, "exact") is True
    assert compare_outputs(True, 1, "exact") is False
    assert compare_outputs(False, 0, "exact") is False
    assert compare_outputs([True, 2], [1, 2], "exact") is False
    assert compare_outputs({"a": True}, {"a": 1}, "exact") is False

    # unordered_list: handles unhashable inner lists & multiplicity
    assert compare_outputs([3, 1, 2], [1, 2, 3], "unordered_list") is True
    assert compare_outputs([[2, 3], [1, 2]], [[1, 2], [2, 3]], "unordered_list") is True
    assert compare_outputs([[3, 2], [1, 2]], [[1, 2], [2, 3]], "unordered_list") is False
    assert compare_outputs([1, 2, 2], [1, 1, 2], "unordered_list") is False

    # unordered_nested: order-independent outer and inner lists
    assert compare_outputs(
        [["tan", "nat"], ["bat"], ["eat", "tea", "ate"]],
        [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]],
        "unordered_nested",
    ) is True
    assert compare_outputs([[1, 2], [3]], [[2, 1], [4]], "unordered_nested") is False

    # float_tol
    assert compare_outputs(2.500001, 2.5, "float_tol") is True
    assert compare_outputs(2.501, 2.5, "float_tol") is False
    assert compare_outputs(True, 1.0, "float_tol") is False


def test_format_user_traceback_strips_internal_frames():
    code = "def f():\n    return 1 / 0\n\nf()\n"
    try:
        exec(compile(code, "<solution>", "exec"), {})
    except ZeroDivisionError as exc:
        formatted = format_user_traceback(exc, "<solution>")
    assert "Line 2" in formatted
    assert "ZeroDivisionError" in formatted
    assert "test_runner.py" not in formatted


# ---------------------------------------------------------------------------
# runner.run_problem tests
# ---------------------------------------------------------------------------


TWO_SUM_PROBLEM = {
    "slug": "two-sum",
    "method_name": "twoSum",
    "runner_type": "function",
    "comparison_mode": "exact",
    "visible_tests": [
        {"name": "Basic", "input": [[2, 7, 11, 15], 9], "expected": [0, 1]},
        {"name": "Middle", "input": [[3, 2, 4], 6], "expected": [1, 2]},
    ],
    "hidden_tests": [
        {"name": "Duplicates", "input": [[3, 3], 6], "expected": [0, 1]},
    ],
}


def test_function_pass_wrong_answer_and_stdout():
    good_code = """
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        print("checking", target)
        seen = {}
        for i, n in enumerate(nums):
            if target - n in seen:
                return [seen[target - n], i]
            seen[n] = i
        return []
"""
    res = run_problem(TWO_SUM_PROBLEM, good_code, mode="run")
    validated = RunResponse.model_validate(res)
    assert validated.status == "accepted"
    assert validated.passed_count == 2
    assert validated.total_count == 2
    assert validated.peak_memory_kb >= 0.0
    assert "checking 9" in validated.results[0].stdout
    assert "checking 6" in validated.results[1].stdout

    res_submit = run_problem(TWO_SUM_PROBLEM, good_code, mode="submit")
    validated_submit = RunResponse.model_validate(res_submit)
    assert validated_submit.status == "accepted"
    assert validated_submit.passed_count == 3
    assert validated_submit.total_count == 3

    bad_code = """
class Solution:
    def twoSum(self, nums, target):
        return [0, 0]
"""
    res_bad = run_problem(TWO_SUM_PROBLEM, bad_code, mode="run")
    assert res_bad["status"] == "wrong_answer"
    assert res_bad["passed_count"] == 0
    assert res_bad["total_count"] == 2
    assert res_bad["results"][0]["passed"] is False


def test_in_place_runner():
    problem = {
        "slug": "reverse-string",
        "method_name": "reverseString",
        "runner_type": "in_place",
        "in_place_arg_index": 0,
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Hello", "input": [["h", "e", "l", "l", "o"]], "expected": ["o", "l", "l", "e", "h"]},
        ],
        "hidden_tests": [],
    }
    code = """
class Solution:
    def reverseString(self, s):
        s.reverse()
"""
    res = run_problem(problem, code, mode="run")
    assert res["status"] == "accepted"
    assert res["passed_count"] == 1
    assert '"h", "e", "l", "l", "o"' in res["results"][0]["input_display"]


def test_linked_list_runner_standard_cycle_and_list_of_lists():
    rev_problem = {
        "slug": "reverse-linked-list",
        "method_name": "reverseList",
        "runner_type": "linked_list",
        "list_arg_indices": [0],
        "return_is_linked_list": True,
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Five", "input": [[1, 2, 3, 4, 5]], "expected": [5, 4, 3, 2, 1]},
            {"name": "Empty", "input": [[]], "expected": []},
        ],
        "hidden_tests": [],
    }
    rev_code = """
class Solution:
    def reverseList(self, head):
        prev = None
        curr = head
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        return prev
"""
    res = run_problem(rev_problem, rev_code, mode="run")
    assert res["status"] == "accepted"
    assert res["passed_count"] == 2

    cycle_problem = {
        "slug": "linked-list-cycle",
        "method_name": "hasCycle",
        "runner_type": "linked_list",
        "list_arg_indices": [0],
        "return_is_linked_list": False,
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Has cycle", "input": [{"values": [3, 2, 0, -4], "pos": 1}], "expected": True},
            {"name": "No cycle", "input": [{"values": [1, 2], "pos": -1}], "expected": False},
        ],
        "hidden_tests": [],
    }
    cycle_code = """
class Solution:
    def hasCycle(self, head):
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                return True
        return False
"""
    res_cycle = run_problem(cycle_problem, cycle_code, mode="run")
    assert res_cycle["status"] == "accepted"
    assert res_cycle["passed_count"] == 2

    merge_k_problem = {
        "slug": "merge-k-sorted-lists",
        "method_name": "mergeKLists",
        "runner_type": "linked_list",
        "list_of_lists_arg_indices": [0],
        "return_is_linked_list": True,
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Three lists", "input": [[[1, 4, 5], [1, 3, 4], [2, 6]]], "expected": [1, 1, 2, 3, 4, 4, 5, 6]},
        ],
        "hidden_tests": [],
    }
    merge_k_code = """
class Solution:
    def mergeKLists(self, lists):
        vals = []
        for head in lists:
            while head:
                vals.append(head.val)
                head = head.next
        vals.sort()
        dummy = ListNode(0)
        curr = dummy
        for v in vals:
            curr.next = ListNode(v)
            curr = curr.next
        return dummy.next
"""
    res_k = run_problem(merge_k_problem, merge_k_code, mode="run")
    assert res_k["status"] == "accepted"


def test_tree_runner_return_tree_and_node_refs():
    invert_problem = {
        "slug": "invert-binary-tree",
        "method_name": "invertTree",
        "runner_type": "tree",
        "tree_arg_indices": [0],
        "return_is_tree": True,
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Standard", "input": [[4, 2, 7, 1, 3, 6, 9]], "expected": [4, 7, 2, 9, 6, 3, 1]},
        ],
        "hidden_tests": [],
    }
    invert_code = """
class Solution:
    def invertTree(self, root):
        if not root:
            return None
        root.left, root.right = self.invertTree(root.right), self.invertTree(root.left)
        return root
"""
    res = run_problem(invert_problem, invert_code, mode="run")
    assert res["status"] == "accepted"

    lca_problem = {
        "slug": "lowest-common-ancestor-of-a-binary-search-tree",
        "method_name": "lowestCommonAncestor",
        "runner_type": "tree",
        "tree_arg_indices": [0],
        "tree_node_ref_args": [1, 2],
        "return_is_tree": False,
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Root LCA", "input": [[6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 2, 8], "expected": 6},
            {"name": "Subtree LCA", "input": [[6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 2, 4], "expected": 2},
        ],
        "hidden_tests": [],
    }
    lca_code = """
class Solution:
    def lowestCommonAncestor(self, root, p, q):
        assert isinstance(p, TreeNode) and isinstance(q, TreeNode)
        curr = root
        while curr:
            if p.val < curr.val and q.val < curr.val:
                curr = curr.left
            elif p.val > curr.val and q.val > curr.val:
                curr = curr.right
            else:
                return curr
        return None
"""
    res_lca = run_problem(lca_problem, lca_code, mode="run")
    assert res_lca["status"] == "accepted"
    assert res_lca["passed_count"] == 2


def test_graph_clone_runner():
    problem = {
        "slug": "clone-graph",
        "method_name": "cloneGraph",
        "runner_type": "graph",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Square", "input": [[[2, 4], [1, 3], [2, 4], [1, 3]]], "expected": [[2, 4], [1, 3], [2, 4], [1, 3]]},
            {"name": "Empty", "input": [[]], "expected": []},
        ],
        "hidden_tests": [],
    }
    good_code = """
class Solution:
    def cloneGraph(self, node):
        if not node:
            return None
        clones = {}
        def dfs(n):
            if n in clones:
                return clones[n]
            copy = Node(n.val)
            clones[n] = copy
            for nei in n.neighbors:
                copy.neighbors.append(dfs(nei))
            return copy
        return dfs(node)
"""
    res = run_problem(problem, good_code, mode="run")
    assert res["status"] == "accepted"

    shallow_code = """
class Solution:
    def cloneGraph(self, node):
        return node
"""
    res_shallow = run_problem(problem, shallow_code, mode="run")
    assert res_shallow["status"] == "wrong_answer"
    assert res_shallow["results"][0]["passed"] is False


def test_random_list_clone_runner():
    problem = {
        "slug": "copy-list-with-random-pointer",
        "method_name": "copyRandomList",
        "runner_type": "random_list",
        "comparison_mode": "exact",
        "visible_tests": [
            {
                "name": "Example 1",
                "input": [[[7, None], [13, 0], [11, 4], [10, 2], [1, 0]]],
                "expected": [[7, None], [13, 0], [11, 4], [10, 2], [1, 0]],
            },
        ],
        "hidden_tests": [],
    }
    good_code = """
class Solution:
    def copyRandomList(self, head):
        if not head:
            return None
        old_to_new = {None: None}
        curr = head
        while curr:
            old_to_new[curr] = Node(curr.val)
            curr = curr.next
        curr = head
        while curr:
            old_to_new[curr].next = old_to_new[curr.next]
            old_to_new[curr].random = old_to_new[curr.random]
            curr = curr.next
        return old_to_new[head]
"""
    res = run_problem(problem, good_code, mode="run")
    assert res["status"] == "accepted"

    shallow_code = """
class Solution:
    def copyRandomList(self, head):
        return head
"""
    res_bad = run_problem(problem, shallow_code, mode="run")
    assert res_bad["status"] == "wrong_answer"


def test_design_class_runner():
    problem = {
        "slug": "lru-cache",
        "runner_type": "design_class",
        "comparison_mode": "exact",
        "visible_tests": [
            {
                "name": "LRU sequence",
                "input": [
                    ["LRUCache", "put", "put", "get", "put", "get"],
                    [[2], [1, 1], [2, 2], [1], [3, 3], [2]],
                ],
                "expected": [None, None, None, 1, None, -1],
            }
        ],
        "hidden_tests": [],
    }
    code = """
from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.od = OrderedDict()

    def get(self, key: int) -> int:
        if key not in self.od:
            return -1
        self.od.move_to_end(key)
        return self.od[key]

    def put(self, key: int, value: int) -> None:
        if key in self.od:
            self.od.move_to_end(key)
        self.od[key] = value
        if len(self.od) > self.cap:
            self.od.popitem(last=False)
"""
    res = run_problem(problem, code, mode="run")
    assert res["status"] == "accepted"
    assert res["passed_count"] == 1


def test_custom_validator_runner():
    problem = {
        "slug": "encode-and-decode-strings",
        "runner_type": "custom_validator",
        "validator_code": """
def validate(user_module, test_input, expected):
    sol = user_module.Solution()
    strs = test_input[0]
    encoded = sol.encode(list(strs))
    if not isinstance(encoded, str):
        return False, encoded, "encode() must return str"
    decoded = sol.decode(encoded)
    return decoded == expected, decoded, None
""",
        "visible_tests": [
            {"name": "Roundtrip", "input": [["lint", "code", "love", "you"]], "expected": ["lint", "code", "love", "you"]},
            {"name": "Delimiters", "input": [["a#b", "", "3#x"]], "expected": ["a#b", "", "3#x"]},
        ],
        "hidden_tests": [],
    }
    code = """
class Solution:
    def encode(self, strs):
        return "".join(f"{len(s)}#{s}" for s in strs)

    def decode(self, s):
        res, i = [], 0
        while i < len(s):
            j = s.index("#", i)
            length = int(s[i:j])
            res.append(s[j + 1 : j + 1 + length])
            i = j + 1 + length
        return res
"""
    res = run_problem(problem, code, mode="run")
    assert res["status"] == "accepted"
    assert res["passed_count"] == 2


def test_stress_tests_only_run_on_submit():
    problem = {
        "slug": "stress-demo",
        "method_name": "solve",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Small", "input": [[1, 2, 3]], "expected": 6},
        ],
        "hidden_tests": [],
        "stress_test_code": """
def generate_stress_tests():
    arr = list(range(1000))
    return [{"name": "Stress 1k", "input": [arr], "expected": sum(arr)}]
""",
    }
    code = """
class Solution:
    def solve(self, nums):
        return sum(nums)
"""
    res_run = run_problem(problem, code, mode="run")
    assert res_run["total_count"] == 1
    assert res_run["status"] == "accepted"

    res_submit = run_problem(problem, code, mode="submit")
    assert res_submit["total_count"] == 2
    assert res_submit["status"] == "accepted"


# ---------------------------------------------------------------------------
# Review Focus #1: Input deep-copy, 100KB stdout cap, timeout
# ---------------------------------------------------------------------------


def test_input_mutation_isolation_and_stdout_truncation():
    problem = {
        "slug": "mutate-and-spam",
        "method_name": "process",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Mutate", "input": [[10, 20, 30]], "expected": 3},
        ],
        "hidden_tests": [],
    }
    code = """
class Solution:
    def process(self, nums):
        n = len(nums)
        nums.clear()
        nums.append(999999)
        print("A" * 100000)
        return n
"""
    res = run_problem(problem, code, mode="run")
    validated = RunResponse.model_validate(res)
    assert validated.status == "accepted"
    # Input display must reflect original unmutated input [10, 20, 30], NOT [999999]
    assert "10" in validated.results[0].input_display
    assert "20" in validated.results[0].input_display
    assert "999999" not in validated.results[0].input_display
    # Stdout truncated cleanly at <= 16KB without breaking JSON IPC
    assert len(validated.results[0].stdout) <= STDOUT_CHAR_LIMIT
    assert "truncated" in validated.results[0].stdout.lower()


def test_infinite_loop_timeout():
    problem = {
        "slug": "infinite-loop",
        "method_name": "run",
        "runner_type": "function",
        "timeout_s": 0.6,
        "visible_tests": [{"name": "Loop", "input": [1], "expected": 1}],
        "hidden_tests": [],
    }
    code = """
class Solution:
    def run(self, x):
        while True:
            pass
"""
    res = run_problem(problem, code, mode="run")
    validated = RunResponse.model_validate(res)
    assert validated.status == "timeout"
    assert validated.passed_count == 0
    assert validated.error is not None and "time" in validated.error.lower()


# ---------------------------------------------------------------------------
# Syntax error & runtime error reporting
# ---------------------------------------------------------------------------


def test_syntax_error_and_runtime_error_line_numbers():
    syntax_code = """
class Solution:
    def twoSum(self, nums, target)
        return []
"""
    res_syn = run_problem(TWO_SUM_PROBLEM, syntax_code, mode="run")
    assert res_syn["status"] == "syntax_error"
    assert res_syn["error"] is not None
    assert "Line 3" in res_syn["error"] or "3" in res_syn["error"]

    runtime_code = """
class Solution:
    def twoSum(self, nums, target):
        x = 1 / 0
        return [x]
"""
    res_rt = run_problem(TWO_SUM_PROBLEM, runtime_code, mode="run")
    assert res_rt["status"] == "runtime_error"
    assert res_rt["results"][0]["error"] is not None
    assert "Line 4" in res_rt["results"][0]["error"]
    assert "ZeroDivisionError" in res_rt["results"][0]["error"]


# ---------------------------------------------------------------------------
# Review Focus #2: Custom input validation & arity mismatch
# ---------------------------------------------------------------------------


def test_custom_input_valid_malformed_and_wrong_arity():
    code = """
class Solution:
    def twoSum(self, nums, target):
        print("custom_run")
        return [0, 1]
"""
    # Valid custom input
    res_ok = run_problem(TWO_SUM_PROBLEM, code, mode="custom", custom_input="[[10, 20], 30]")
    assert res_ok["status"] == "accepted"
    assert res_ok["total_count"] == 1
    assert res_ok["results"][0]["actual_display"] == "[0, 1]"
    assert "custom_run" in res_ok["results"][0]["stdout"]

    # Malformed JSON
    res_bad_json = run_problem(TWO_SUM_PROBLEM, code, mode="custom", custom_input="[bad")
    assert res_bad_json["status"] == "input_error"
    assert res_bad_json["error"] is not None and "json" in res_bad_json["error"].lower()

    # Non-list JSON
    res_non_list = run_problem(TWO_SUM_PROBLEM, code, mode="custom", custom_input='{"nums": [1, 2]}')
    assert res_non_list["status"] == "input_error"

    # Wrong arity (too few args)
    res_arity_low = run_problem(TWO_SUM_PROBLEM, code, mode="custom", custom_input="[[1, 2]]")
    assert res_arity_low["status"] == "input_error"
    assert res_arity_low["error"] is not None

    # Wrong arity (too many args)
    res_arity_high = run_problem(TWO_SUM_PROBLEM, code, mode="custom", custom_input="[[1, 2], 3, 4]")
    assert res_arity_high["status"] == "input_error"

    # Internal TypeError inside user function body must still be runtime_error, not input_error
    type_err_code = """
class Solution:
    def twoSum(self, nums, target):
        return 1 + "oops"
"""
    res_internal_te = run_problem(TWO_SUM_PROBLEM, type_err_code, mode="custom", custom_input="[[1, 2], 3]")
    assert res_internal_te["status"] == "runtime_error"


# ---------------------------------------------------------------------------
# Forge drill runner tests
# ---------------------------------------------------------------------------


def test_run_forge_drill_pass_fail_and_errors():
    lesson = {
        "slug": "forge-01-core",
        "tests": [
            {"name": "Reverse string", "code": "assert reverse_str('codex') == 'xedoc'"},
            {"name": "Integer floor division", "code": "assert mid_index(7) == 3 and mid_index(8) == 4"},
        ],
    }

    good_code = """
def reverse_str(s: str) -> str:
    return s[::-1]

def mid_index(n: int) -> int:
    return n // 2
"""
    res_pass = run_forge_drill(lesson, good_code)
    validated = RunResponse.model_validate(res_pass)
    assert validated.status == "accepted"
    assert validated.passed_count == 2
    assert validated.total_count == 2

    partial_code = """
def reverse_str(s: str) -> str:
    return s[::-1]

def mid_index(n: int) -> int:
    return n / 2
"""
    res_fail = run_forge_drill(lesson, partial_code)
    assert res_fail["status"] == "wrong_answer"
    assert res_fail["passed_count"] == 1
    assert res_fail["total_count"] == 2
    assert res_fail["results"][0]["passed"] is True
    assert res_fail["results"][1]["passed"] is False
    assert res_fail["results"][1]["error"] is not None

    syntax_bad = "def reverse_str(s)\n    return s\n"
    res_syn = run_forge_drill(lesson, syntax_bad)
    assert res_syn["status"] == "syntax_error"
    assert res_syn["error"] is not None

    runtime_bad = """
def reverse_str(s):
    return s[::-1]

def mid_index(n):
    return n // 0
"""
    res_rt = run_forge_drill(lesson, runtime_bad)
    assert res_rt["status"] == "runtime_error"
    assert res_rt["passed_count"] == 1
    assert "ZeroDivisionError" in (res_rt["results"][1]["error"] or "")

    timeout_lesson = {
        "slug": "forge-timeout",
        "timeout_s": 0.5,
        "tests": [{"name": "Loop", "code": "assert spin() == 1"}],
    }
    res_to = run_forge_drill(timeout_lesson, "def spin():\n    while True:\n        pass\n")
    assert res_to["status"] == "timeout"


def test_linked_list_in_place_and_accidental_cycle_fails():
    reorder_problem = {
        "slug": "reorder-list",
        "method_name": "reorderList",
        "runner_type": "linked_list",
        "list_arg_indices": [0],
        "in_place_arg_index": 0,
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Four nodes", "input": [[1, 2, 3, 4]], "expected": [1, 4, 2, 3]},
        ],
        "hidden_tests": [],
    }
    good_code = """
class Solution:
    def reorderList(self, head):
        if not head or not head.next:
            return
        nodes = []
        curr = head
        while curr:
            nodes.append(curr)
            curr = curr.next
        l, r = 0, len(nodes) - 1
        while l < r:
            nodes[l].next = nodes[r]
            l += 1
            if l == r:
                break
            nodes[r].next = nodes[l]
            r -= 1
        nodes[l].next = None
"""
    res = run_problem(reorder_problem, good_code, mode="run")
    assert res["status"] == "accepted"

    cyclic_bug_code = """
class Solution:
    def reorderList(self, head):
        if head and head.next:
            head.next.next = head
"""
    res_cyc = run_problem(reorder_problem, cyclic_bug_code, mode="run")
    assert res_cyc["status"] == "wrong_answer"
    assert "<cycle>" in res_cyc["results"][0]["actual_display"]


def test_design_class_custom_input_validation_and_utf8_sysexit():
    lru_problem = {
        "slug": "lru-cache",
        "runner_type": "design_class",
        "visible_tests": [],
        "hidden_tests": [],
    }
    code = """
class LRUCache:
    def __init__(self, cap):
        self.cap = cap
    def get(self, key):
        return -1
    def put(self, key, value):
        pass
"""
    res_ok = run_problem(
        lru_problem,
        code,
        mode="custom",
        custom_input='[["LRUCache", "put", "get"], [[2], [1, 10], [1]]]',
    )
    assert res_ok["status"] == "accepted"
    assert res_ok["results"][0]["actual_display"] == "[null, null, -1]"

    res_bad_shape = run_problem(lru_problem, code, mode="custom", custom_input='[["LRUCache"]]')
    assert res_bad_shape["status"] == "input_error"

    res_bad_arity = run_problem(
        lru_problem,
        code,
        mode="custom",
        custom_input='[["LRUCache", "put"], [[2], [1]]]',
    )
    assert res_bad_arity["status"] == "input_error"

    # sys.exit inside user code is caught cleanly as runtime_error; UTF-8 stdout works
    utf8_code = """
class Solution:
    def twoSum(self, nums, target):
        print("α → β ✓")
        return [0, 1]
"""
    res_utf8 = run_problem(TWO_SUM_PROBLEM, utf8_code, mode="custom", custom_input="[[1, 2], 3]")
    assert res_utf8["status"] == "accepted"
    assert "α → β ✓" in res_utf8["results"][0]["stdout"]

    exit_code = """
import sys
class Solution:
    def twoSum(self, nums, target):
        sys.exit(1)
"""
    res_exit = run_problem(TWO_SUM_PROBLEM, exit_code, mode="run")
    assert res_exit["status"] == "runtime_error"
    assert "SystemExit" in (res_exit["results"][0]["error"] or "")


def test_forge_drill_inner_scope_comprehension_and_per_test_isolation():
    lesson = {
        "slug": "forge-02-comprehensions",
        "tests": [
            {
                "name": "Local var in generator, comprehension, lambda, and nested def",
                "code": (
                    "out = make_grid(3, 4)\n"
                    "assert all(out[i] is not out[j] for i in range(3) for j in range(i + 1, 3))\n"
                    "assert [len(out[i]) for i in range(3)] == [4, 4, 4]\n"
                    "check = lambda idx: out[idx][0] == 0\n"
                    "assert check(0)\n"
                    "def helper():\n"
                    "    return len(out)\n"
                    "assert helper() == 3\n"
                ),
            },
            {
                "name": "Per-test namespace isolation",
                "code": (
                    "assert 'out' not in globals()\n"
                    "assert 'helper' not in globals()\n"
                    "assert make_grid(1, 2) == [[0, 0]]\n"
                ),
            },
        ],
    }
    code = """
def make_grid(rows: int, cols: int) -> list[list[int]]:
    return [[0] * cols for _ in range(rows)]
"""
    res = run_forge_drill(lesson, code)
    validated = RunResponse.model_validate(res)
    assert validated.status == "accepted"
    assert validated.passed_count == 2
    assert validated.total_count == 2


