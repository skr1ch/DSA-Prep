from __future__ import annotations

from typing import Any

PROBLEMS: list[dict[str, Any]] = [
    # ------------------------------------------------------------------
    # #35 Reverse Linked List
    # ------------------------------------------------------------------
    {
        "id": 35,
        "slug": "reverse-linked-list",
        "title": "Reverse Linked List",
        "act_slug": "linked-list",
        "order": 1,
        "difficulty": "Easy",
        "pattern_tags": ["Linked List", "Pointer Reversal"],
        "statement": (
            "Given the `head` of a singly linked list, reverse the list in place and return the new head."
        ),
        "examples": [
            {
                "input": "head = [1, 2, 3, 4, 5]",
                "output": "[5, 4, 3, 2, 1]",
                "explanation": "Every next pointer is reversed so 5 becomes the head and 1 points to None.",
            },
            {
                "input": "head = [1, 2]",
                "output": "[2, 1]",
                "explanation": "Two-node list reverses to 2 -> 1.",
            },
            {
                "input": "head = []",
                "output": "[]",
                "explanation": "An empty list remains empty (None).",
            },
        ],
        "constraints": [
            "0 <= number of nodes <= 5000",
            "-5000 <= Node.val <= 5000",
        ],
        "starter_code": (
            "# Definition for singly-linked list (provided by harness):\n"
            "# class ListNode:\n"
            "#     def __init__(self, val: int = 0, next: Optional['ListNode'] = None):\n"
            "#         self.val = val\n"
            "#         self.next = next\n"
            "\n"
            "class Solution:\n"
            "    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:\n"
            "        pass\n"
        ),
        "method_name": "reverseList",
        "runner_type": "linked_list",
        "list_arg_indices": [0],
        "return_is_linked_list": True,
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Five nodes", "input": [[1, 2, 3, 4, 5]], "expected": [5, 4, 3, 2, 1]},
            {"name": "Two nodes", "input": [[1, 2]], "expected": [2, 1]},
            {"name": "Empty list", "input": [[]], "expected": []},
        ],
        "hidden_tests": [
            {"name": "Single node", "input": [[42]], "expected": [42]},
            {"name": "Negative values", "input": [[-3, -2, -1, 0]], "expected": [0, -1, -2, -3]},
            {"name": "Duplicate values", "input": [[1, 1, 2, 1]], "expected": [1, 2, 1, 1]},
            {"name": "Palindrome list", "input": [[1, 2, 3, 2, 1]], "expected": [1, 2, 3, 2, 1]},
            {"name": "Even length six nodes", "input": [[10, 20, 30, 40, 50, 60]], "expected": [60, 50, 40, 30, 20, 10]},
        ],
        "hints": [
            "Reversing a singly linked list iteratively requires tracking the previously reversed head alongside the current node.",
            "Before overwriting `curr.next = prev`, always save `nxt = curr.next` so you do not lose the rest of the list.",
            "Initialize `prev, curr = None, head`. Loop `while curr`: save `nxt = curr.next`, point `curr.next = prev`, shift `prev = curr` and `curr = nxt`. Return `prev`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:\n"
                "        prev: Optional[ListNode] = None\n"
                "        curr = head\n"
                "        while curr is not None:\n"
                "            nxt = curr.next\n"
                "            curr.next = prev\n"
                "            prev = curr\n"
                "            curr = nxt\n"
                "        return prev\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(1)",
            "explanation": (
                "Three-pointer iterative reversal (`prev`, `curr`, `nxt`) rewires every edge in a "
                "single pass with constant auxiliary space."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #36 Merge Two Sorted Lists
    # ------------------------------------------------------------------
    {
        "id": 36,
        "slug": "merge-two-sorted-lists",
        "title": "Merge Two Sorted Lists",
        "act_slug": "linked-list",
        "order": 2,
        "difficulty": "Easy",
        "pattern_tags": ["Linked List", "Dummy Sentinel", "Two Pointers"],
        "statement": (
            "You are given the heads of two sorted linked lists `list1` and `list2`.\n\n"
            "Merge the two lists into one **sorted** list by splicing together the nodes of the "
            "first two lists, and return the head of the merged linked list."
        ),
        "examples": [
            {
                "input": "list1 = [1, 2, 4], list2 = [1, 3, 4]",
                "output": "[1, 1, 2, 3, 4, 4]",
                "explanation": "Nodes from both lists are interleaved in non-decreasing order.",
            },
            {
                "input": "list1 = [], list2 = []",
                "output": "[]",
                "explanation": "Merging two empty lists produces an empty list.",
            },
            {
                "input": "list1 = [], list2 = [0]",
                "output": "[0]",
                "explanation": "An empty list merged with [0] yields [0].",
            },
        ],
        "constraints": [
            "0 <= number of nodes in each list <= 50",
            "-100 <= Node.val <= 100",
            "Both `list1` and `list2` are sorted in non-decreasing order.",
        ],
        "starter_code": (
            "# Definition for singly-linked list (provided by harness):\n"
            "# class ListNode:\n"
            "#     def __init__(self, val: int = 0, next: Optional['ListNode'] = None):\n"
            "#         self.val = val\n"
            "#         self.next = next\n"
            "\n"
            "class Solution:\n"
            "    def mergeTwoLists(\n"
            "        self, list1: Optional[ListNode], list2: Optional[ListNode]\n"
            "    ) -> Optional[ListNode]:\n"
            "        pass\n"
        ),
        "method_name": "mergeTwoLists",
        "runner_type": "linked_list",
        "list_arg_indices": [0, 1],
        "return_is_linked_list": True,
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Interleaved sorted lists", "input": [[1, 2, 4], [1, 3, 4]], "expected": [1, 1, 2, 3, 4, 4]},
            {"name": "Both empty", "input": [[], []], "expected": []},
            {"name": "First empty", "input": [[], [0]], "expected": [0]},
        ],
        "hidden_tests": [
            {"name": "Second empty", "input": [[1, 2, 3], []], "expected": [1, 2, 3]},
            {"name": "Disjoint ranges", "input": [[1, 2, 3], [4, 5, 6]], "expected": [1, 2, 3, 4, 5, 6]},
            {"name": "Negative values", "input": [[-10, -5, 0], [-7, -5, 2]], "expected": [-10, -7, -5, -5, 0, 2]},
            {"name": "Uneven lengths", "input": [[5], [1, 2, 3, 4, 6, 7]], "expected": [1, 2, 3, 4, 5, 6, 7]},
            {"name": "All duplicate values", "input": [[2, 2], [2, 2, 2]], "expected": [2, 2, 2, 2, 2]},
        ],
        "hints": [
            "Using a dummy sentinel node eliminates all special cases for initializing the head of the merged list.",
            "Maintain a `tail` pointer initialized to `dummy = ListNode()`. Repeatedly attach whichever of `list1` or `list2` has the smaller `.val`.",
            "Once either list becomes `None`, attach the entire remaining non-empty list in O(1) (`tail.next = list1 or list2`) and return `dummy.next`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def mergeTwoLists(\n"
                "        self, list1: Optional[ListNode], list2: Optional[ListNode]\n"
                "    ) -> Optional[ListNode]:\n"
                "        dummy = ListNode()\n"
                "        tail = dummy\n"
                "        while list1 is not None and list2 is not None:\n"
                "            if list1.val <= list2.val:\n"
                "                tail.next = list1\n"
                "                list1 = list1.next\n"
                "            else:\n"
                "                tail.next = list2\n"
                "                list2 = list2.next\n"
                "            tail = tail.next\n"
                "        tail.next = list1 if list1 is not None else list2\n"
                "        return dummy.next\n"
            ),
            "time_complexity": "O(m + n)",
            "space_complexity": "O(1)",
            "explanation": (
                "A dummy sentinel and advancing `tail` pointer splice existing nodes from both lists in "
                "sorted order in O(m + n) time and O(1) extra space."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #37 Linked List Cycle
    # ------------------------------------------------------------------
    {
        "id": 37,
        "slug": "linked-list-cycle",
        "title": "Linked List Cycle",
        "act_slug": "linked-list",
        "order": 3,
        "difficulty": "Easy",
        "pattern_tags": ["Linked List", "Fast/Slow Pointers", "Floyd Cycle"],
        "statement": (
            "Given `head`, the head of a linked list, determine if the linked list has a cycle in it.\n\n"
            "A cycle exists if some node in the list can be reached again by continuously following the "
            "`next` pointer. Return `True` if there is a cycle, or `False` otherwise.\n\n"
            "Can you solve it using **O(1)** constant extra memory?"
        ),
        "examples": [
            {
                "input": 'head = {"values": [3, 2, 0, -4], "pos": 1}',
                "output": "True",
                "explanation": "The tail (-4) links back to index 1 (value 2), forming a cycle.",
            },
            {
                "input": 'head = {"values": [1, 2], "pos": 0}',
                "output": "True",
                "explanation": "The tail (2) links back to index 0 (value 1).",
            },
            {
                "input": 'head = {"values": [1], "pos": -1}',
                "output": "False",
                "explanation": "No cycle exists (pos = -1).",
            },
        ],
        "constraints": [
            "0 <= number of nodes <= 10^4",
            "-10^5 <= Node.val <= 10^5",
            "`pos` is `-1` (no cycle) or a valid 0-indexed node position.",
        ],
        "starter_code": (
            "# Definition for singly-linked list (provided by harness):\n"
            "# class ListNode:\n"
            "#     def __init__(self, val: int = 0, next: Optional['ListNode'] = None):\n"
            "#         self.val = val\n"
            "#         self.next = next\n"
            "\n"
            "class Solution:\n"
            "    def hasCycle(self, head: Optional[ListNode]) -> bool:\n"
            "        pass\n"
        ),
        "method_name": "hasCycle",
        "runner_type": "linked_list",
        "list_arg_indices": [0],
        "return_is_linked_list": False,
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Cycle to middle node", "input": [{"values": [3, 2, 0, -4], "pos": 1}], "expected": True},
            {"name": "Two-node cycle to head", "input": [{"values": [1, 2], "pos": 0}], "expected": True},
            {"name": "Single node no cycle", "input": [{"values": [1], "pos": -1}], "expected": False},
        ],
        "hidden_tests": [
            {"name": "Empty list", "input": [{"values": [], "pos": -1}], "expected": False},
            {"name": "Single node self-loop", "input": [{"values": [1], "pos": 0}], "expected": True},
            {"name": "Long acyclic list", "input": [{"values": [1, 2, 3, 4, 5, 6], "pos": -1}], "expected": False},
            {"name": "Tail self-loop", "input": [{"values": [1, 2, 3, 4], "pos": 3}], "expected": True},
            {"name": "Duplicate values acyclic", "input": [{"values": [5, 5, 5, 5], "pos": -1}], "expected": False},
            {"name": "Cycle returning to head on odd length", "input": [{"values": [10, 20, 30, 40, 50], "pos": 0}], "expected": True},
        ],
        "hints": [
            "Using a visited set works in O(n) space, but you can achieve O(1) space using two runners at different speeds.",
            "Advance `slow` by 1 step and `fast` by 2 steps on every iteration (Floyd's Tortoise and Hare).",
            "Loop `while fast and fast.next`: move `slow = slow.next` and `fast = fast.next.next`. If `slow is fast`, return `True`; if `fast` reaches `None`, return `False`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def hasCycle(self, head: Optional[ListNode]) -> bool:\n"
                "        slow = fast = head\n"
                "        while fast is not None and fast.next is not None:\n"
                "            slow = slow.next\n"
                "            fast = fast.next.next\n"
                "            if slow is fast:\n"
                "                return True\n"
                "        return False\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(1)",
            "explanation": (
                "If the list is acyclic, `fast` reaches `None`. If a cycle exists, `fast` closes the "
                "gap by 1 node per step inside the loop and is guaranteed to meet `slow` in O(n) time."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #38 Reorder List
    # ------------------------------------------------------------------
    {
        "id": 38,
        "slug": "reorder-list",
        "title": "Reorder List",
        "act_slug": "linked-list",
        "order": 4,
        "difficulty": "Medium",
        "pattern_tags": ["Linked List", "Fast/Slow Pointers", "Pointer Reversal"],
        "statement": (
            "You are given the head of a singly linked list:\n\n"
            "`L0 -> L1 -> ... -> Ln-1 -> Ln`\n\n"
            "Reorder the list **in place** into the following form:\n\n"
            "`L0 -> Ln -> L1 -> Ln-1 -> L2 -> Ln-2 -> ...`\n\n"
            "You may not modify node values; only node links may be changed. Do not return anything."
        ),
        "examples": [
            {
                "input": "head = [1, 2, 3, 4]",
                "output": "[1, 4, 2, 3]",
                "explanation": "Reorders 1->2->3->4 into 1->4->2->3.",
            },
            {
                "input": "head = [1, 2, 3, 4, 5]",
                "output": "[1, 5, 2, 4, 3]",
                "explanation": "Reorders 1->2->3->4->5 into 1->5->2->4->3.",
            },
        ],
        "constraints": [
            "1 <= number of nodes <= 5 * 10^4",
            "1 <= Node.val <= 1000",
        ],
        "starter_code": (
            "# Definition for singly-linked list (provided by harness):\n"
            "# class ListNode:\n"
            "#     def __init__(self, val: int = 0, next: Optional['ListNode'] = None):\n"
            "#         self.val = val\n"
            "#         self.next = next\n"
            "\n"
            "class Solution:\n"
            "    def reorderList(self, head: Optional[ListNode]) -> None:\n"
            "        pass\n"
        ),
        "method_name": "reorderList",
        "runner_type": "linked_list",
        "list_arg_indices": [0],
        "in_place_arg_index": 0,
        "return_is_linked_list": False,
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Even length 4 nodes", "input": [[1, 2, 3, 4]], "expected": [1, 4, 2, 3]},
            {"name": "Odd length 5 nodes", "input": [[1, 2, 3, 4, 5]], "expected": [1, 5, 2, 4, 3]},
        ],
        "hidden_tests": [
            {"name": "Single node", "input": [[1]], "expected": [1]},
            {"name": "Two nodes", "input": [[1, 2]], "expected": [1, 2]},
            {"name": "Three nodes", "input": [[1, 2, 3]], "expected": [1, 3, 2]},
            {"name": "Six nodes", "input": [[1, 2, 3, 4, 5, 6]], "expected": [1, 6, 2, 5, 3, 4]},
            {"name": "Seven nodes", "input": [[10, 20, 30, 40, 50, 60, 70]], "expected": [10, 70, 20, 60, 30, 50, 40]},
            {"name": "Empty list", "input": [[]], "expected": []},
        ],
        "hints": [
            "Break the transformation into three classic O(1)-space linked list operations: split at midpoint, reverse second half, interleave.",
            "Use `slow = head, fast = head.next` until `fast` hits the end; `slow` stops at the tail of the first half. Detach with `second = slow.next; slow.next = None` to prevent a cycle.",
            "Reverse `second` in place to get `prev`, then alternate links between `first = head` and `second = prev` while `second` is not `None`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def reorderList(self, head: Optional[ListNode]) -> None:\n"
                "        if head is None or head.next is None:\n"
                "            return\n"
                "        # 1) Find end of first half\n"
                "        slow, fast = head, head.next\n"
                "        while fast is not None and fast.next is not None:\n"
                "            slow = slow.next\n"
                "            fast = fast.next.next\n"
                "\n"
                "        # 2) Detach and reverse second half\n"
                "        curr = slow.next\n"
                "        slow.next = None\n"
                "        prev: Optional[ListNode] = None\n"
                "        while curr is not None:\n"
                "            nxt = curr.next\n"
                "            curr.next = prev\n"
                "            prev = curr\n"
                "            curr = nxt\n"
                "\n"
                "        # 3) Interleave first and reversed second halves\n"
                "        first, second = head, prev\n"
                "        while second is not None:\n"
                "            tmp1, tmp2 = first.next, second.next\n"
                "            first.next = second\n"
                "            second.next = tmp1\n"
                "            first, second = tmp1, tmp2\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(1)",
            "explanation": (
                "Three O(n) passes with O(1) space: locate the midpoint via slow/fast pointers, "
                "null-terminate the first half and reverse the second half, then weave both halves together."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #39 Remove Nth Node From End of List
    # ------------------------------------------------------------------
    {
        "id": 39,
        "slug": "remove-nth-node-from-end-of-list",
        "title": "Remove Nth Node From End of List",
        "act_slug": "linked-list",
        "order": 5,
        "difficulty": "Medium",
        "pattern_tags": ["Linked List", "Two Pointers", "Dummy Sentinel"],
        "statement": (
            "Given the `head` of a linked list, remove the `n`-th node from the end of the list "
            "and return its head.\n\n"
            "Aim to accomplish this in a single pass."
        ),
        "examples": [
            {
                "input": "head = [1, 2, 3, 4, 5], n = 2",
                "output": "[1, 2, 3, 5]",
                "explanation": "The 2nd node from the end is 4; removing it leaves [1, 2, 3, 5].",
            },
            {
                "input": "head = [1], n = 1",
                "output": "[]",
                "explanation": "Removing the only node produces an empty list.",
            },
            {
                "input": "head = [1, 2], n = 1",
                "output": "[1]",
                "explanation": "Removing the last node leaves [1].",
            },
        ],
        "constraints": [
            "1 <= number of nodes <= 30",
            "0 <= Node.val <= 100",
            "1 <= n <= number of nodes",
        ],
        "starter_code": (
            "# Definition for singly-linked list (provided by harness):\n"
            "# class ListNode:\n"
            "#     def __init__(self, val: int = 0, next: Optional['ListNode'] = None):\n"
            "#         self.val = val\n"
            "#         self.next = next\n"
            "\n"
            "class Solution:\n"
            "    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:\n"
            "        pass\n"
        ),
        "method_name": "removeNthFromEnd",
        "runner_type": "linked_list",
        "list_arg_indices": [0],
        "return_is_linked_list": True,
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Remove 2nd from end", "input": [[1, 2, 3, 4, 5], 2], "expected": [1, 2, 3, 5]},
            {"name": "Remove only node", "input": [[1], 1], "expected": []},
            {"name": "Remove tail of two nodes", "input": [[1, 2], 1], "expected": [1]},
        ],
        "hidden_tests": [
            {"name": "Remove head of two nodes", "input": [[1, 2], 2], "expected": [2]},
            {"name": "Remove head of five nodes", "input": [[1, 2, 3, 4, 5], 5], "expected": [2, 3, 4, 5]},
            {"name": "Remove tail of five nodes", "input": [[1, 2, 3, 4, 5], 1], "expected": [1, 2, 3, 4]},
            {"name": "Remove middle node", "input": [[10, 20, 30], 2], "expected": [10, 30]},
            {"name": "Duplicate values", "input": [[7, 7, 7, 7], 3], "expected": [7, 7, 7]},
        ],
        "hints": [
            "Maintain a fixed gap of `n` nodes between two pointers so that when the leading pointer hits the end, the trailing pointer sits right before the target node.",
            "Attach `dummy = ListNode(0, head)` so removing the head node (`n == length`) requires no special-case branch.",
            "Start `slow = dummy`, `fast = head`. Advance `fast` `n` times, then advance both `slow` and `fast` together until `fast` is `None`. Unlink via `slow.next = slow.next.next` and return `dummy.next`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:\n"
                "        dummy = ListNode(0, head)\n"
                "        slow = dummy\n"
                "        fast = head\n"
                "        for _ in range(n):\n"
                "            fast = fast.next\n"
                "        while fast is not None:\n"
                "            slow = slow.next\n"
                "            fast = fast.next\n"
                "        slow.next = slow.next.next\n"
                "        return dummy.next\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(1)",
            "explanation": (
                "Separating `fast` and `slow` by `n` steps guarantees `slow` lands directly on the "
                "predecessor of the target node when `fast` reaches `None`. The dummy sentinel handles "
                "head removal seamlessly."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #40 Copy List with Random Pointer
    # ------------------------------------------------------------------
    {
        "id": 40,
        "slug": "copy-list-with-random-pointer",
        "title": "Copy List with Random Pointer",
        "act_slug": "linked-list",
        "order": 6,
        "difficulty": "Medium",
        "pattern_tags": ["Linked List", "Hash Map", "Deep Copy"],
        "statement": (
            "A linked list of length `n` is given such that each node contains an additional `random` "
            "pointer, which could point to any node in the list or `None`.\n\n"
            "Construct a **deep copy** of the list. Every node in the copied list must be a brand-new "
            "`Node` instance whose `val`, `next`, and `random` pointers mirror the structure of the "
            "original list without referencing any original node.\n\n"
            "Return the head of the copied linked list."
        ),
        "examples": [
            {
                "input": "head = [[7, None], [13, 0], [11, 4], [10, 2], [1, 0]]",
                "output": "[[7, None], [13, 0], [11, 4], [10, 2], [1, 0]]",
                "explanation": "Each pair [val, random_index] specifies a node's value and the 0-based index its random pointer targets.",
            },
            {
                "input": "head = [[1, 1], [2, 1]]",
                "output": "[[1, 1], [2, 1]]",
                "explanation": "Both nodes' random pointers target index 1 (self-loop on node 1).",
            },
            {
                "input": "head = [[3, None], [3, 0], [3, None]]",
                "output": "[[3, None], [3, 0], [3, None]]",
                "explanation": "Duplicate values are distinguished by node identity, not value.",
            },
        ],
        "constraints": [
            "0 <= n <= 1000",
            "-10^4 <= Node.val <= 10^4",
            "`Node.random` is `None` or points to a node in the linked list.",
        ],
        "starter_code": (
            "# Definition for a Node (provided by harness):\n"
            "# class Node:\n"
            "#     def __init__(self, x: int, next: Optional['Node'] = None, random: Optional['Node'] = None):\n"
            "#         self.val = int(x)\n"
            "#         self.next = next\n"
            "#         self.random = random\n"
            "\n"
            "class Solution:\n"
            "    def copyRandomList(self, head: Optional[Node]) -> Optional[Node]:\n"
            "        pass\n"
        ),
        "method_name": "copyRandomList",
        "runner_type": "random_list",
        "comparison_mode": "exact",
        "visible_tests": [
            {
                "name": "Standard 5-node random list",
                "input": [[[7, None], [13, 0], [11, 4], [10, 2], [1, 0]]],
                "expected": [[7, None], [13, 0], [11, 4], [10, 2], [1, 0]],
            },
            {
                "name": "Self-referencing random pointer",
                "input": [[[1, 1], [2, 1]]],
                "expected": [[1, 1], [2, 1]],
            },
            {
                "name": "Duplicate values",
                "input": [[[3, None], [3, 0], [3, None]]],
                "expected": [[3, None], [3, 0], [3, None]],
            },
        ],
        "hidden_tests": [
            {"name": "Empty list", "input": [[]], "expected": []},
            {"name": "Single node random None", "input": [[[42, None]]], "expected": [[42, None]]},
            {"name": "Single node random self", "input": [[[-5, 0]]], "expected": [[-5, 0]]},
            {
                "name": "All random pointers None",
                "input": [[[1, None], [2, None], [3, None]]],
                "expected": [[1, None], [2, None], [3, None]],
            },
            {
                "name": "Backward and forward random cycle",
                "input": [[[10, 2], [20, 0], [30, 1]]],
                "expected": [[10, 2], [20, 0], [30, 1]],
            },
        ],
        "hints": [
            "A forward random pointer can target a node you have not yet visited during a single pass.",
            "Map each original node object to its newly allocated copy in a dictionary `clones = {None: None}`.",
            "Pass 1 creates `clones[curr] = Node(curr.val)` for every node. Pass 2 wires `clones[curr].next = clones[curr.next]` and `clones[curr].random = clones[curr.random]`, then returns `clones[head]`.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def copyRandomList(self, head: Optional[Node]) -> Optional[Node]:\n"
                "        if head is None:\n"
                "            return None\n"
                "        clones: dict[Optional[Node], Optional[Node]] = {None: None}\n"
                "        curr = head\n"
                "        while curr is not None:\n"
                "            clones[curr] = Node(curr.val)\n"
                "            curr = curr.next\n"
                "        curr = head\n"
                "        while curr is not None:\n"
                "            copy_node = clones[curr]\n"
                "            copy_node.next = clones[curr.next]\n"
                "            copy_node.random = clones[curr.random]\n"
                "            curr = curr.next\n"
                "        return clones[head]\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(n)",
            "explanation": (
                "Two linear passes using an original-to-clone identity map ensure every target node "
                "exists before wiring `next` and `random`, producing a complete deep copy."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #41 Add Two Numbers
    # ------------------------------------------------------------------
    {
        "id": 41,
        "slug": "add-two-numbers",
        "title": "Add Two Numbers",
        "act_slug": "linked-list",
        "order": 7,
        "difficulty": "Medium",
        "pattern_tags": ["Linked List", "Math", "Carry Propagation"],
        "statement": (
            "You are given two **non-empty** linked lists representing two non-negative integers. "
            "The digits are stored in **reverse order**, and each node contains a single digit.\n\n"
            "Add the two numbers and return the sum as a linked list in the same reverse-digit order. "
            "Neither number contains any leading zeros, except the number `0` itself."
        ),
        "examples": [
            {
                "input": "l1 = [2, 4, 3], l2 = [5, 6, 4]",
                "output": "[7, 0, 8]",
                "explanation": "342 + 465 = 807, represented in reverse as [7, 0, 8].",
            },
            {
                "input": "l1 = [0], l2 = [0]",
                "output": "[0]",
                "explanation": "0 + 0 = 0.",
            },
            {
                "input": "l1 = [9, 9, 9, 9, 9, 9, 9], l2 = [9, 9, 9, 9]",
                "output": "[8, 9, 9, 9, 0, 0, 0, 1]",
                "explanation": "9999999 + 9999 = 10009998.",
            },
        ],
        "constraints": [
            "1 <= number of nodes in each list <= 100",
            "0 <= Node.val <= 9",
            "Lists represent numbers without leading zeros.",
        ],
        "starter_code": (
            "# Definition for singly-linked list (provided by harness):\n"
            "# class ListNode:\n"
            "#     def __init__(self, val: int = 0, next: Optional['ListNode'] = None):\n"
            "#         self.val = val\n"
            "#         self.next = next\n"
            "\n"
            "class Solution:\n"
            "    def addTwoNumbers(\n"
            "        self, l1: Optional[ListNode], l2: Optional[ListNode]\n"
            "    ) -> Optional[ListNode]:\n"
            "        pass\n"
        ),
        "method_name": "addTwoNumbers",
        "runner_type": "linked_list",
        "list_arg_indices": [0, 1],
        "return_is_linked_list": True,
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Standard 3-digit sum", "input": [[2, 4, 3], [5, 6, 4]], "expected": [7, 0, 8]},
            {"name": "Zero plus zero", "input": [[0], [0]], "expected": [0]},
            {
                "name": "Uneven lengths with cascading carry",
                "input": [[9, 9, 9, 9, 9, 9, 9], [9, 9, 9, 9]],
                "expected": [8, 9, 9, 9, 0, 0, 0, 1],
            },
        ],
        "hidden_tests": [
            {"name": "Final carry creates extra node", "input": [[5], [5]], "expected": [0, 1]},
            {"name": "Add zero to multi-digit", "input": [[1, 2, 3], [0]], "expected": [1, 2, 3]},
            {"name": "First shorter than second", "input": [[1], [9, 9]], "expected": [0, 0, 1]},
            {"name": "No carries anywhere", "input": [[1, 2, 3], [4, 5, 6]], "expected": [5, 7, 9]},
            {"name": "Carry across zeros", "input": [[9, 0, 9], [1, 0, 1]], "expected": [0, 1, 0, 1]},
        ],
        "hints": [
            "Because digits are stored least-significant first, you can simulate grade-school addition directly from left to right.",
            "Keep a `carry = 0` variable and continue looping while `l1` is not `None` OR `l2` is not `None` OR `carry != 0`.",
            "In each step, add `v1 + v2 + carry`, compute `carry, digit = divmod(total, 10)`, append `ListNode(digit)` to a dummy sentinel's `tail`, and advance any non-`None` pointers.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def addTwoNumbers(\n"
                "        self, l1: Optional[ListNode], l2: Optional[ListNode]\n"
                "    ) -> Optional[ListNode]:\n"
                "        dummy = ListNode()\n"
                "        tail = dummy\n"
                "        carry = 0\n"
                "        while l1 is not None or l2 is not None or carry:\n"
                "            v1 = l1.val if l1 is not None else 0\n"
                "            v2 = l2.val if l2 is not None else 0\n"
                "            carry, digit = divmod(v1 + v2 + carry, 10)\n"
                "            tail.next = ListNode(digit)\n"
                "            tail = tail.next\n"
                "            if l1 is not None:\n"
                "                l1 = l1.next\n"
                "            if l2 is not None:\n"
                "                l2 = l2.next\n"
                "        return dummy.next\n"
            ),
            "time_complexity": "O(max(m, n))",
            "space_complexity": "O(max(m, n)) for output list",
            "explanation": (
                "Including `or carry` in the loop guard naturally emits the final carry digit when "
                "the sum overflows the longer input length."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #42 Find the Duplicate Number
    # ------------------------------------------------------------------
    {
        "id": 42,
        "slug": "find-the-duplicate-number",
        "title": "Find the Duplicate Number",
        "act_slug": "linked-list",
        "order": 8,
        "difficulty": "Medium",
        "pattern_tags": ["Floyd Cycle", "Fast/Slow Pointers", "Array"],
        "statement": (
            "Given an array of integers `nums` containing `n + 1` integers where each integer is in "
            "the range `[1, n]` inclusive, there is **only one repeated number** in `nums` (though it "
            "may appear two or more times).\n\n"
            "Return this repeated number.\n\n"
            "You must solve the problem **without modifying the array `nums`** and using only **O(1)** "
            "extra space."
        ),
        "examples": [
            {
                "input": "nums = [1, 3, 4, 2, 2]",
                "output": "2",
                "explanation": "2 is the only repeated value.",
            },
            {
                "input": "nums = [3, 1, 3, 4, 2]",
                "output": "3",
                "explanation": "3 appears twice.",
            },
            {
                "input": "nums = [3, 3, 3, 3, 3]",
                "output": "3",
                "explanation": "The repeated value may occur more than twice.",
            },
        ],
        "constraints": [
            "1 <= n <= 10^5",
            "len(nums) == n + 1",
            "1 <= nums[i] <= n",
            "Exactly one integer appears two or more times.",
        ],
        "starter_code": (
            "class Solution:\n"
            "    def findDuplicate(self, nums: list[int]) -> int:\n"
            "        pass\n"
        ),
        "method_name": "findDuplicate",
        "runner_type": "function",
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "Duplicate 2", "input": [[1, 3, 4, 2, 2]], "expected": 2},
            {"name": "Duplicate 3", "input": [[3, 1, 3, 4, 2]], "expected": 3},
            {"name": "All identical elements", "input": [[3, 3, 3, 3, 3]], "expected": 3},
        ],
        "hidden_tests": [
            {"name": "Minimum array size n = 1", "input": [[1, 1]], "expected": 1},
            {"name": "Duplicate is n", "input": [[1, 2, 3, 4, 4]], "expected": 4},
            {"name": "Duplicate is 1 in shuffled order", "input": [[4, 3, 1, 2, 1]], "expected": 1},
            {"name": "Repeated three times", "input": [[2, 2, 2, 2, 2]], "expected": 2},
            {"name": "Multi-component permutation graph", "input": [[2, 5, 9, 6, 9, 3, 8, 9, 7, 1]], "expected": 9},
        ],
        "hints": [
            "Model the array as a directed functional graph where each index `i` has a single outgoing pointer to `nums[i]`.",
            "Since values are in `1..n`, index `0` has in-degree 0 (it cannot be part of any cycle), while the duplicated value has in-degree >= 2 and forms the exact entry node of the cycle reachable from index `0`.",
            "Phase 1: run Floyd's `slow = nums[slow]`, `fast = nums[nums[fast]]` starting from `0` until they intersect. Phase 2: reset a second slow pointer `p = 0` and step both by 1 (`p = nums[p]`, `slow = nums[slow]`) until they meet at the duplicate.",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def findDuplicate(self, nums: list[int]) -> int:\n"
                "        slow = fast = 0\n"
                "        while True:\n"
                "            slow = nums[slow]\n"
                "            fast = nums[nums[fast]]\n"
                "            if slow == fast:\n"
                "                break\n"
                "        finder = 0\n"
                "        while finder != slow:\n"
                "            finder = nums[finder]\n"
                "            slow = nums[slow]\n"
                "        return finder\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(1)",
            "explanation": (
                "Treating `i -> nums[i]` as a linked list turns the duplicate value into the unique "
                "cycle entrance reachable from index 0. Floyd's two-phase algorithm locates that entrance "
                "in O(n) time and O(1) space without mutating `nums`."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #43 LRU Cache
    # ------------------------------------------------------------------
    {
        "id": 43,
        "slug": "lru-cache",
        "title": "LRU Cache",
        "act_slug": "linked-list",
        "order": 9,
        "difficulty": "Medium",
        "pattern_tags": ["Doubly Linked List", "Hash Map", "Design"],
        "statement": (
            "Design a data structure that follows the constraints of a **Least Recently Used (LRU) cache**.\n\n"
            "Implement the `LRUCache` class:\n"
            "- `LRUCache(capacity: int)` initializes the cache with positive integer `capacity`.\n"
            "- `get(key: int) -> int` returns the value of `key` if present, otherwise returns `-1`. "
            "Accessing a key marks it as most recently used.\n"
            "- `put(key: int, value: int) -> None` updates the value of `key` if it exists, or inserts "
            "the key-value pair. If inserting causes the number of keys to exceed `capacity`, evict "
            "the **least recently used** key.\n\n"
            "Both `get` and `put` must run in **O(1)** average time complexity."
        ),
        "examples": [
            {
                "input": '["LRUCache","put","put","get","put","get","put","get","get","get"], [[2],[1,1],[2,2],[1],[3,3],[2],[4,4],[1],[3],[4]]',
                "output": "[None, None, None, 1, None, -1, None, -1, 3, 4]",
                "explanation": "get(1) refreshes key 1 so put(3,3) evicts key 2; put(4,4) then evicts key 1.",
            },
            {
                "input": '["LRUCache","put","put","get","put","get"], [[1],[2,1],[2,2],[2],[3,3],[2]]',
                "output": "[None, None, None, 2, None, -1]",
                "explanation": "Updating key 2 overwrites its value without evicting; inserting key 3 evicts key 2.",
            },
        ],
        "constraints": [
            "1 <= capacity <= 3000",
            "0 <= key <= 10^4",
            "0 <= value <= 10^5",
            "At most 2 * 10^5 calls will be made to `get` and `put`.",
        ],
        "starter_code": (
            "class LRUCache:\n"
            "    def __init__(self, capacity: int) -> None:\n"
            "        pass\n"
            "\n"
            "    def get(self, key: int) -> int:\n"
            "        pass\n"
            "\n"
            "    def put(self, key: int, value: int) -> None:\n"
            "        pass\n"
        ),
        "method_name": None,
        "runner_type": "design_class",
        "comparison_mode": "exact",
        "visible_tests": [
            {
                "name": "Standard LRU eviction sequence",
                "input": [
                    ["LRUCache", "put", "put", "get", "put", "get", "put", "get", "get", "get"],
                    [[2], [1, 1], [2, 2], [1], [3, 3], [2], [4, 4], [1], [3], [4]],
                ],
                "expected": [None, None, None, 1, None, -1, None, -1, 3, 4],
            },
            {
                "name": "Capacity 1 overwrite and evict",
                "input": [
                    ["LRUCache", "put", "put", "get", "put", "get"],
                    [[1], [2, 1], [2, 2], [2], [3, 3], [2]],
                ],
                "expected": [None, None, None, 2, None, -1],
            },
        ],
        "hidden_tests": [
            {
                "name": "Get on empty cache returns -1",
                "input": [["LRUCache", "get"], [[2], [1]]],
                "expected": [None, -1],
            },
            {
                "name": "Update existing key promotes it to MRU",
                "input": [
                    ["LRUCache", "put", "put", "put", "put", "get", "get"],
                    [[2], [1, 10], [2, 20], [1, 15], [3, 30], [2], [1]],
                ],
                "expected": [None, None, None, None, None, -1, 15],
            },
            {
                "name": "Re-insert previously evicted key",
                "input": [
                    ["LRUCache", "put", "put", "put", "put", "get", "get", "get"],
                    [[2], [1, 1], [2, 2], [3, 3], [1, 100], [2], [3], [1]],
                ],
                "expected": [None, None, None, None, None, -1, 3, 100],
            },
            {
                "name": "Zero values and keys handled distinctly from -1",
                "input": [
                    ["LRUCache", "put", "get", "put", "get"],
                    [[2], [0, 0], [0], [1, 0], [1]],
                ],
                "expected": [None, None, 0, None, 0],
            },
            {
                "name": "Capacity 3 multi-eviction order",
                "input": [
                    ["LRUCache", "put", "put", "put", "get", "put", "get", "get", "get", "get"],
                    [[3], [1, 1], [2, 2], [3, 3], [1], [4, 4], [2], [1], [3], [4]],
                ],
                "expected": [None, None, None, None, 1, None, -1, 1, 3, 4],
            },
        ],
        "hints": [
            "O(1) key lookup requires a hash map, while O(1) recency promotion and eviction of the oldest entry requires a doubly linked list.",
            "Keep dummy `head` (LRU side) and `tail` (MRU side) sentinel nodes in the doubly linked list so every `_remove(node)` and `_insert_mru(node)` writes only 4 pointer assignments with zero null checks.",
            "On `get(key)`: look up `node` in `cache`, move it to MRU, and return `node.val`. On `put(key, val)`: update or create `node`, move to MRU, and if `len(cache) > capacity`, remove `head.next` and delete its key from `cache`.",
        ],
        "solution": {
            "code": (
                "class _DNode:\n"
                "    __slots__ = ('key', 'val', 'prev', 'next')\n"
                "\n"
                "    def __init__(self, key: int = 0, val: int = 0) -> None:\n"
                "        self.key = key\n"
                "        self.val = val\n"
                "        self.prev: Optional[_DNode] = None\n"
                "        self.next: Optional[_DNode] = None\n"
                "\n"
                "\n"
                "class LRUCache:\n"
                "    def __init__(self, capacity: int) -> None:\n"
                "        self._cap = capacity\n"
                "        self._cache: dict[int, _DNode] = {}\n"
                "        self._head = _DNode()  # LRU sentinel\n"
                "        self._tail = _DNode()  # MRU sentinel\n"
                "        self._head.next = self._tail\n"
                "        self._tail.prev = self._head\n"
                "\n"
                "    def _remove(self, node: _DNode) -> None:\n"
                "        p, n = node.prev, node.next\n"
                "        p.next = n\n"
                "        n.prev = p\n"
                "\n"
                "    def _append_mru(self, node: _DNode) -> None:\n"
                "        prev = self._tail.prev\n"
                "        prev.next = node\n"
                "        node.prev = prev\n"
                "        node.next = self._tail\n"
                "        self._tail.prev = node\n"
                "\n"
                "    def get(self, key: int) -> int:\n"
                "        node = self._cache.get(key)\n"
                "        if node is None:\n"
                "            return -1\n"
                "        self._remove(node)\n"
                "        self._append_mru(node)\n"
                "        return node.val\n"
                "\n"
                "    def put(self, key: int, value: int) -> None:\n"
                "        node = self._cache.get(key)\n"
                "        if node is not None:\n"
                "            node.val = value\n"
                "            self._remove(node)\n"
                "            self._append_mru(node)\n"
                "            return\n"
                "        new_node = _DNode(key, value)\n"
                "        self._cache[key] = new_node\n"
                "        self._append_mru(new_node)\n"
                "        if len(self._cache) > self._cap:\n"
                "            lru = self._head.next\n"
                "            self._remove(lru)\n"
                "            del self._cache[lru.key]\n"
            ),
            "time_complexity": "O(1) get and put",
            "space_complexity": "O(capacity)",
            "explanation": (
                "Combining a hash map (`key -> _DNode`) with a sentinel-bounded doubly linked list "
                "supports O(1) lookup, promotion to MRU, and eviction of the LRU node at `head.next`."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #44 Merge K Sorted Lists
    # ------------------------------------------------------------------
    {
        "id": 44,
        "slug": "merge-k-sorted-lists",
        "title": "Merge K Sorted Lists",
        "act_slug": "linked-list",
        "order": 10,
        "difficulty": "Hard",
        "pattern_tags": ["Linked List", "Heap / Priority Queue", "Divide and Conquer"],
        "statement": (
            "You are given an array of `k` linked lists `lists`, where each linked list is sorted in "
            "ascending order.\n\n"
            "Merge all `k` linked lists into one sorted linked list and return its head."
        ),
        "examples": [
            {
                "input": "lists = [[1, 4, 5], [1, 3, 4], [2, 6]]",
                "output": "[1, 1, 2, 3, 4, 4, 5, 6]",
                "explanation": "Merging 1->4->5, 1->3->4, and 2->6 produces 1->1->2->3->4->4->5->6.",
            },
            {
                "input": "lists = []",
                "output": "[]",
                "explanation": "Empty list of lists produces an empty linked list.",
            },
            {
                "input": "lists = [[]]",
                "output": "[]",
                "explanation": "A single empty linked list produces an empty linked list.",
            },
        ],
        "constraints": [
            "0 <= k <= 10^4",
            "0 <= len(lists[i]) <= 500",
            "-10^4 <= lists[i][j] <= 10^4",
            "Total number of nodes across all lists will not exceed 10^4.",
        ],
        "starter_code": (
            "# Definition for singly-linked list (provided by harness):\n"
            "# class ListNode:\n"
            "#     def __init__(self, val: int = 0, next: Optional['ListNode'] = None):\n"
            "#         self.val = val\n"
            "#         self.next = next\n"
            "\n"
            "class Solution:\n"
            "    def mergeKLists(self, lists: list[Optional[ListNode]]) -> Optional[ListNode]:\n"
            "        pass\n"
        ),
        "method_name": "mergeKLists",
        "runner_type": "linked_list",
        "list_of_lists_arg_indices": [0],
        "return_is_linked_list": True,
        "comparison_mode": "exact",
        "visible_tests": [
            {
                "name": "Three sorted lists",
                "input": [[[1, 4, 5], [1, 3, 4], [2, 6]]],
                "expected": [1, 1, 2, 3, 4, 4, 5, 6],
            },
            {"name": "Empty outer list", "input": [[]], "expected": []},
            {"name": "Single empty inner list", "input": [[[]]], "expected": []},
        ],
        "hidden_tests": [
            {"name": "Multiple empty inner lists", "input": [[[], [], []]], "expected": []},
            {
                "name": "Mix of empty and non-empty lists",
                "input": [[[], [2, 5], [], [-1, 3], []]],
                "expected": [-1, 2, 3, 5],
            },
            {"name": "Single non-empty list", "input": [[[1, 2, 3]]], "expected": [1, 2, 3]},
            {
                "name": "All single-node lists with ties",
                "input": [[[5], [1], [3], [1], [2]]],
                "expected": [1, 1, 2, 3, 5],
            },
            {
                "name": "Negative values across 4 lists",
                "input": [[[-10, -5], [-8, 0, 4], [-5, 2], [-1]]],
                "expected": [-10, -8, -5, -5, -1, 0, 2, 4],
            },
        ],
        "hints": [
            "Merging lists sequentially one by one degrades to O(N * k). Instead, pick the globally smallest frontier node in O(log k) using a min-heap (or merge pairwise in O(N log k)).",
            "In Python, `ListNode` does not define `<`, so pushing `(node.val, node)` onto `heapq` raises `TypeError` on equal values.",
            "Push `(node.val, idx, node)` with a unique tie-breaker index `idx` for each non-empty head. Repeatedly pop the minimum node, attach it to `tail`, and if `node.next` exists push `(node.next.val, idx, node.next)`.",
        ],
        "solution": {
            "code": (
                "import heapq\n"
                "\n"
                "class Solution:\n"
                "    def mergeKLists(self, lists: list[Optional[ListNode]]) -> Optional[ListNode]:\n"
                "        heap: list[tuple[int, int, ListNode]] = []\n"
                "        for idx, head in enumerate(lists):\n"
                "            if head is not None:\n"
                "                heapq.heappush(heap, (head.val, idx, head))\n"
                "        dummy = ListNode()\n"
                "        tail = dummy\n"
                "        while heap:\n"
                "            _, idx, node = heapq.heappop(heap)\n"
                "            tail.next = node\n"
                "            tail = tail.next\n"
                "            if node.next is not None:\n"
                "                heapq.heappush(heap, (node.next.val, idx, node.next))\n"
                "        return dummy.next\n"
            ),
            "time_complexity": "O(N log k)",
            "space_complexity": "O(k)",
            "explanation": (
                "A min-heap of size at most `k` holds the current head of each active list keyed by "
                "`(node.val, list_idx, node)`. Each of the `N` total nodes is pushed and popped once in O(log k)."
            ),
        },
    },
    # ------------------------------------------------------------------
    # #45 Reverse Nodes in K-Group
    # ------------------------------------------------------------------
    {
        "id": 45,
        "slug": "reverse-nodes-in-k-group",
        "title": "Reverse Nodes in K-Group",
        "act_slug": "linked-list",
        "order": 11,
        "difficulty": "Hard",
        "pattern_tags": ["Linked List", "Pointer Reversal", "Dummy Sentinel"],
        "statement": (
            "Given the `head` of a linked list, reverse the nodes of the list `k` at a time, and "
            "return the modified list.\n\n"
            "`k` is a positive integer less than or equal to the length of the linked list. If the "
            "number of remaining nodes is not a multiple of `k`, then the left-out nodes at the end "
            "must remain in their original order.\n\n"
            "You may not alter the values in the list's nodes; only nodes themselves may be changed. "
            "Aim for **O(1)** extra memory."
        ),
        "examples": [
            {
                "input": "head = [1, 2, 3, 4, 5], k = 2",
                "output": "[2, 1, 4, 3, 5]",
                "explanation": "Groups [1,2] and [3,4] reverse; trailing [5] has length < 2 so stays untouched.",
            },
            {
                "input": "head = [1, 2, 3, 4, 5], k = 3",
                "output": "[3, 2, 1, 4, 5]",
                "explanation": "Group [1,2,3] reverses; trailing [4,5] has length < 3 so stays untouched.",
            },
        ],
        "constraints": [
            "1 <= k <= number of nodes <= 5000",
            "0 <= Node.val <= 1000",
        ],
        "starter_code": (
            "# Definition for singly-linked list (provided by harness):\n"
            "# class ListNode:\n"
            "#     def __init__(self, val: int = 0, next: Optional['ListNode'] = None):\n"
            "#         self.val = val\n"
            "#         self.next = next\n"
            "\n"
            "class Solution:\n"
            "    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:\n"
            "        pass\n"
        ),
        "method_name": "reverseKGroup",
        "runner_type": "linked_list",
        "list_arg_indices": [0],
        "return_is_linked_list": True,
        "comparison_mode": "exact",
        "visible_tests": [
            {"name": "k = 2 with remainder 1", "input": [[1, 2, 3, 4, 5], 2], "expected": [2, 1, 4, 3, 5]},
            {"name": "k = 3 with remainder 2", "input": [[1, 2, 3, 4, 5], 3], "expected": [3, 2, 1, 4, 5]},
        ],
        "hidden_tests": [
            {"name": "k = 1 leaves list unchanged", "input": [[1, 2, 3, 4], 1], "expected": [1, 2, 3, 4]},
            {"name": "k equals exact list length", "input": [[1, 2, 3, 4], 4], "expected": [4, 3, 2, 1]},
            {"name": "Exact multiple of k", "input": [[1, 2, 3, 4, 5, 6], 3], "expected": [3, 2, 1, 6, 5, 4]},
            {"name": "Single node k = 1", "input": [[9], 1], "expected": [9]},
            {"name": "Two nodes k = 2", "input": [[1, 2], 2], "expected": [2, 1]},
            {"name": "k = 2 exact multiple of 6", "input": [[10, 20, 30, 40, 50, 60], 2], "expected": [20, 10, 40, 30, 60, 50]},
        ],
        "hints": [
            "Before reversing a block, walk `k` steps ahead from `group_prev` to locate `kth`; if fewer than `k` nodes remain, stop immediately so the tail stays untouched.",
            "Track four boundary pointers for each full group: `group_prev` (node before group), `group_head = group_prev.next`, `kth` (last node of group), and `group_next = kth.next`.",
            "Reverse nodes starting at `curr = group_head` with initial `prev = group_next` until `curr is group_next`! Then connect `group_prev.next = kth` and advance `group_prev = group_head` (which is now the tail of the reversed group).",
        ],
        "solution": {
            "code": (
                "class Solution:\n"
                "    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:\n"
                "        if k <= 1 or head is None:\n"
                "            return head\n"
                "        dummy = ListNode(0, head)\n"
                "        group_prev = dummy\n"
                "        while True:\n"
                "            kth = group_prev\n"
                "            for _ in range(k):\n"
                "                kth = kth.next\n"
                "                if kth is None:\n"
                "                    return dummy.next\n"
                "            group_next = kth.next\n"
                "            prev = group_next\n"
                "            curr = group_prev.next\n"
                "            while curr is not group_next:\n"
                "                nxt = curr.next\n"
                "                curr.next = prev\n"
                "                prev = curr\n"
                "                curr = nxt\n"
                "            new_group_tail = group_prev.next\n"
                "            group_prev.next = kth\n"
                "            group_prev = new_group_tail\n"
            ),
            "time_complexity": "O(n)",
            "space_complexity": "O(1)",
            "explanation": (
                "For each verified `k`-node chunk, initializing `prev = group_next` automatically links "
                "the new group tail to the next chunk during standard in-place reversal, running in "
                "O(n) time and O(1) extra space."
            ),
        },
    },
]
