from __future__ import annotations

import bisect
import collections
from collections import Counter, OrderedDict, defaultdict, deque
import copy
import functools
from functools import cache, lru_cache
import heapq
import inspect
import itertools
import json
import math
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import traceback
import tracemalloc
import types
from typing import Any, Callable, DefaultDict, Deque, Dict, List, Literal, Optional, Set, Tuple

from backend import harness_runtime
from backend.harness_runtime import (
    BoundedStdout,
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
    serialize_graph,
    serialize_linked_list,
    serialize_random_list,
    serialize_tree,
    verify_graph_clone,
    verify_random_list_clone,
)

STDOUT_CHAR_LIMIT = 16384
_DISPLAY_CHAR_LIMIT = 2000
_PROJECT_ROOT = str(Path(__file__).resolve().parent.parent)


class _InputError(Exception):
    """Internal sentinel for user custom-input validation or arity errors."""


def _format_display(value: Any, max_chars: int = _DISPLAY_CHAR_LIMIT) -> str:
    try:
        rendered = json.dumps(value, ensure_ascii=False)
    except (TypeError, ValueError):
        rendered = repr(value)
    if len(rendered) > max_chars:
        return rendered[: max_chars - 15] + "... [truncated]"
    return rendered


def _make_response(
    status: str,
    passed_count: int = 0,
    total_count: int = 0,
    total_runtime_ms: float = 0.0,
    peak_memory_kb: float = 0.0,
    results: list[dict[str, Any]] | None = None,
    error: str | None = None,
) -> dict[str, Any]:
    return {
        "status": status,
        "passed_count": passed_count,
        "total_count": total_count,
        "total_runtime_ms": round(float(total_runtime_ms), 2),
        "peak_memory_kb": round(float(peak_memory_kb), 2),
        "results": results if results is not None else [],
        "error": error,
    }


def _build_subprocess_env() -> dict[str, str]:
    keep = {"SYSTEMROOT", "WINDIR", "TEMP", "TMP", "PATH", "PATHEXT", "COMSPEC"}
    env = {k: v for k, v in os.environ.items() if k.upper() in keep}
    env["PYTHONIOENCODING"] = "utf-8"
    env["PYTHONUTF8"] = "1"
    return env


def _validate_custom_input(problem: dict[str, Any], custom_input: str | None) -> tuple[Any, str | None]:
    if custom_input is None or not custom_input.strip():
        return None, "Custom input is empty. Provide a JSON array of arguments (e.g. [[2, 7, 11, 15], 9])."

    try:
        parsed = json.loads(custom_input)
    except json.JSONDecodeError as exc:
        return None, f"Invalid JSON in custom input: {exc.msg} (line {exc.lineno}, col {exc.colno})."

    if not isinstance(parsed, list):
        return None, "Custom input must be a JSON array of positional arguments (e.g. [[2, 7, 11, 15], 9])."

    runner_type = problem.get("runner_type", "function")

    if runner_type == "design_class":
        if len(parsed) != 2 or not isinstance(parsed[0], list) or not isinstance(parsed[1], list):
            return (
                None,
                'Custom input for design_class must be [methods, args_list], e.g. [["LRUCache","put","get"], [[2],[1,1],[1]]].',
            )
        methods, args_list = parsed[0], parsed[1]
        if not methods:
            return None, "Custom input methods list cannot be empty."
        if len(methods) != len(args_list):
            return None, f"Methods count ({len(methods)}) must match args_list count ({len(args_list)})."
        if not all(isinstance(m, str) and m for m in methods):
            return None, "Every entry in methods must be a non-empty string."
        if not all(isinstance(a, list) for a in args_list):
            return None, "Every entry in args_list must be a JSON array of arguments."

    elif runner_type == "in_place":
        idx = int(problem.get("in_place_arg_index", 0))
        if idx < 0 or idx >= len(parsed):
            return None, f"Expected at least {idx + 1} argument(s) for in-place problem, got {len(parsed)}."

    elif runner_type == "linked_list":
        list_of_lists_indices = problem.get("list_of_lists_arg_indices", [])
        if "list_arg_indices" in problem:
            list_indices = problem["list_arg_indices"]
        elif list_of_lists_indices:
            list_indices = []
        else:
            list_indices = [0]

        for idx in list_indices:
            if idx < 0 or idx >= len(parsed):
                return None, f"Missing linked list argument at index {idx} (got {len(parsed)} argument(s))."
            val = parsed[idx]
            if isinstance(val, dict):
                if not isinstance(val.get("values"), list):
                    return None, f"Linked list cycle spec at index {idx} must include a 'values' list."
            elif not isinstance(val, list):
                return None, f"Argument at index {idx} must be a list of node values (or {{'values': [...], 'pos': k}})."

        for idx in list_of_lists_indices:
            if idx < 0 or idx >= len(parsed):
                return None, f"Missing list-of-linked-lists argument at index {idx}."
            val = parsed[idx]
            if not isinstance(val, list) or any(not isinstance(sub, list) for sub in val):
                return None, f"Argument at index {idx} must be a list of lists."

    elif runner_type == "tree":
        tree_indices = problem.get("tree_arg_indices", [0])
        for idx in tree_indices:
            if idx < 0 or idx >= len(parsed):
                return None, f"Missing tree argument at index {idx} (got {len(parsed)} argument(s))."
            if not isinstance(parsed[idx], list):
                return None, f"Tree argument at index {idx} must be a level-order JSON array."
        for idx in problem.get("tree_node_ref_args", []):
            if idx < 0 or idx >= len(parsed):
                return None, f"Missing target node argument at index {idx} (got {len(parsed)} argument(s))."

    elif runner_type == "graph":
        if len(parsed) != 1 or not isinstance(parsed[0], list):
            return None, "Custom input for graph problem must be a 1-element array containing an adjacency list, e.g. [[[2,4],[1,3],[2,4],[1,3]]]."
        try:
            build_graph(parsed[0])
        except (TypeError, ValueError) as exc:
            return None, f"Invalid graph adjacency list: {exc}"

    elif runner_type == "random_list":
        if len(parsed) != 1 or not isinstance(parsed[0], list):
            return None, "Custom input for random_list problem must be a 1-element array containing [[val, random_idx], ...]."
        try:
            build_random_list(parsed[0])
        except (TypeError, ValueError) as exc:
            return None, f"Invalid random list specification: {exc}"

    return parsed, None


def _run_isolated_payload(
    payload: dict[str, Any], timeout_s: float, fallback_total_count: int
) -> dict[str, Any]:
    with tempfile.TemporaryDirectory(prefix="codex_forge_run_") as tmpdir:
        tmp_path = Path(tmpdir)
        payload_path = tmp_path / "payload.json"
        result_path = tmp_path / "result.json"
        driver_path = tmp_path / "driver.py"

        payload_path.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")

        driver_code = (
            "import sys\n"
            f"sys.path.insert(0, {_PROJECT_ROOT!r})\n"
            "from backend import harness_runtime\n"
            'sys.modules["harness_runtime"] = harness_runtime\n'
            "from backend.runner import _execute_payload_file\n"
            f"_execute_payload_file({str(payload_path)!r}, {str(result_path)!r})\n"
        )
        driver_path.write_text(driver_code, encoding="utf-8")

        try:
            proc = subprocess.run(
                [sys.executable, "-I", str(driver_path)],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=timeout_s,
                env=_build_subprocess_env(),
            )
        except subprocess.TimeoutExpired:
            return _make_response(
                status="timeout",
                passed_count=0,
                total_count=fallback_total_count,
                total_runtime_ms=timeout_s * 1000.0,
                peak_memory_kb=0.0,
                results=[],
                error=f"Time Limit Exceeded ({timeout_s:g}s)",
            )

        if not result_path.exists():
            stderr_snippet = (proc.stderr or "").strip()[:1000]
            msg = f"Execution terminated unexpectedly (exit code {proc.returncode})."
            if stderr_snippet:
                msg = f"{msg}\n{stderr_snippet}"
            return _make_response(
                status="runtime_error",
                passed_count=0,
                total_count=fallback_total_count,
                error=msg,
            )

        try:
            return json.loads(result_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            return _make_response(
                status="runtime_error",
                passed_count=0,
                total_count=fallback_total_count,
                error=f"Internal runner error reading result payload: {exc}",
            )


def run_problem(
    problem: dict[str, Any],
    user_code: str,
    mode: Literal["run", "submit", "custom"],
    custom_input: str | None = None,
) -> dict[str, Any]:
    if mode == "custom":
        parsed_input, err = _validate_custom_input(problem, custom_input)
        if err is not None:
            return _make_response(status="input_error", total_count=1, error=err)
        tests = [{"name": "Custom Input", "input": parsed_input, "expected": None}]
        include_stress = False
    elif mode == "run":
        tests = list(problem.get("visible_tests", []))
        include_stress = False
    elif mode == "submit":
        tests = list(problem.get("visible_tests", [])) + list(problem.get("hidden_tests", []))
        include_stress = bool(problem.get("stress_test_code"))
    else:
        return _make_response(status="input_error", error=f"Unsupported run mode: {mode!r}")

    base_timeout = float(problem.get("timeout_s", 5.0))
    timeout_s = min(base_timeout, 4.0) if include_stress else base_timeout

    runner_problem = {
        "slug": problem.get("slug", ""),
        "method_name": problem.get("method_name"),
        "runner_type": problem.get("runner_type", "function"),
        "comparison_mode": problem.get("comparison_mode", "exact"),
        "in_place_arg_index": problem.get("in_place_arg_index"),
        "list_arg_indices": problem.get("list_arg_indices"),
        "list_of_lists_arg_indices": problem.get("list_of_lists_arg_indices", []),
        "return_is_linked_list": problem.get("return_is_linked_list", True),
        "tree_arg_indices": problem.get("tree_arg_indices", [0]),
        "tree_node_ref_args": problem.get("tree_node_ref_args", []),
        "tree_ref_source_index": problem.get("tree_ref_source_index"),
        "return_is_tree": problem.get("return_is_tree", False),
        "return_is_tree_node_val": problem.get("return_is_tree_node_val", False),
        "validator_code": problem.get("validator_code"),
        "stress_test_code": problem.get("stress_test_code") if include_stress else None,
        "has_list_arg_indices_key": "list_arg_indices" in problem,
        "has_in_place_arg_index_key": "in_place_arg_index" in problem and problem["in_place_arg_index"] is not None,
    }

    payload = {
        "kind": "problem",
        "mode": mode,
        "problem": runner_problem,
        "user_code": user_code,
        "tests": tests,
    }
    return _run_isolated_payload(payload, timeout_s=timeout_s, fallback_total_count=len(tests))


def run_forge_drill(lesson: dict[str, Any], user_code: str) -> dict[str, Any]:
    tests = list(lesson.get("tests", []))
    timeout_s = float(lesson.get("timeout_s", 5.0))
    payload = {
        "kind": "forge_drill",
        "user_code": user_code,
        "tests": tests,
    }
    return _run_isolated_payload(payload, timeout_s=timeout_s, fallback_total_count=len(tests))


# ---------------------------------------------------------------------------
# Subprocess Execution Entry Point (invoked by driver.py under python -I)
# ---------------------------------------------------------------------------


def _make_problem_user_globals(runner_type: str) -> dict[str, Any]:
    return {
        "__name__": "__main__",
        "ListNode": ListNode,
        "TreeNode": TreeNode,
        "RandomNode": RandomNode,
        "Node": RandomNode if runner_type == "random_list" else Node,
        # Standard LeetCode/NeetCode typing & stdlib conveniences
        "List": List,
        "Optional": Optional,
        "Dict": Dict,
        "Set": Set,
        "Tuple": Tuple,
        "Any": Any,
        "Callable": Callable,
        "DefaultDict": DefaultDict,
        "Deque": Deque,
        "collections": collections,
        "defaultdict": defaultdict,
        "deque": deque,
        "Counter": Counter,
        "OrderedDict": OrderedDict,
        "heapq": heapq,
        "bisect": bisect,
        "math": math,
        "inf": math.inf,
        "functools": functools,
        "lru_cache": lru_cache,
        "cache": cache,
        "itertools": itertools,
    }


def _resolve_solution_method(
    user_ns: dict[str, Any], method_name: str | None
) -> Callable[..., Any]:
    sol_cls = user_ns.get("Solution")
    if sol_cls is None or not isinstance(sol_cls, type):
        raise NameError("Class 'Solution' is not defined.")
    sol = sol_cls()
    if method_name:
        if not hasattr(sol, method_name):
            raise AttributeError(f"Solution has no method '{method_name}'.")
        return getattr(sol, method_name)

    public_methods = [
        name
        for name, member in inspect.getmembers(sol, predicate=callable)
        if not name.startswith("_")
    ]
    if len(public_methods) == 1:
        return getattr(sol, public_methods[0])
    raise AttributeError("Could not determine target method on class Solution.")


def _check_custom_arity(fn: Callable[..., Any], args: list[Any], label: str) -> None:
    try:
        sig = inspect.signature(fn)
        sig.bind(*args)
    except TypeError as exc:
        raise _InputError(f"Argument mismatch for {label}: {exc}") from exc


def _convert_linked_list_arg(raw_arg: Any) -> ListNode | None:
    if isinstance(raw_arg, dict):
        return build_linked_list(raw_arg.get("values", []), int(raw_arg.get("pos", -1)))
    if isinstance(raw_arg, list):
        return build_linked_list(raw_arg)
    raise _InputError(f"Invalid linked list argument: {raw_arg!r}")


def _execute_single_problem_case(
    problem: dict[str, Any],
    mode: str,
    user_ns: dict[str, Any],
    user_module: types.ModuleType,
    validator_fn: Callable[..., Any] | None,
    raw_input: Any,
    expected: Any,
) -> tuple[bool, Any, str, str, str | None]:
    """Runs one test case. Returns (passed, actual_value, expected_display, actual_display, error_msg)."""
    runner_type = problem["runner_type"]
    comparison_mode = problem["comparison_mode"]
    method_name = problem.get("method_name")

    args = copy.deepcopy(raw_input)
    expected_copy = copy.deepcopy(expected)
    expected_display = "" if mode == "custom" else _format_display(expected)

    if runner_type == "custom_validator":
        assert validator_fn is not None
        out = validator_fn(user_module, args, expected_copy)
        if not isinstance(out, tuple) or len(out) != 3:
            raise RuntimeError("Custom validator must return a 3-tuple (passed, actual, error_msg).")
        passed, actual, err_msg = out
        return bool(passed), actual, expected_display, _format_display(actual), err_msg

    if runner_type == "design_class":
        methods, args_list = args[0], args[1]
        cls_name = methods[0]
        cls = user_ns.get(cls_name)
        if cls is None or not callable(cls):
            if mode == "custom":
                raise _InputError(f"Class '{cls_name}' is not defined.")
            raise NameError(f"Class '{cls_name}' is not defined.")

        if mode == "custom":
            _check_custom_arity(cls, args_list[0], cls_name)
        instance = cls(*args_list[0])
        outputs: list[Any] = [None]

        for m_name, m_args in zip(methods[1:], args_list[1:]):
            if not hasattr(instance, m_name):
                if mode == "custom":
                    raise _InputError(f"Class '{cls_name}' has no method '{m_name}'.")
                raise AttributeError(f"'{cls_name}' object has no attribute '{m_name}'.")
            fn = getattr(instance, m_name)
            if mode == "custom":
                _check_custom_arity(fn, m_args, f"{cls_name}.{m_name}")
            outputs.append(fn(*m_args))

        passed = True if mode == "custom" else compare_outputs(outputs, expected_copy, comparison_mode)
        return passed, outputs, expected_display, _format_display(outputs), None

    method = _resolve_solution_method(user_ns, method_name)
    call_label = f"Solution.{method_name or getattr(method, '__name__', 'method')}"

    if runner_type == "function":
        if mode == "custom":
            _check_custom_arity(method, args, call_label)
        actual = method(*args)
        passed = True if mode == "custom" else compare_outputs(actual, expected_copy, comparison_mode)
        return passed, actual, expected_display, _format_display(actual), None

    if runner_type == "in_place":
        arg_idx = int(problem["in_place_arg_index"] or 0)
        if mode == "custom":
            _check_custom_arity(method, args, call_label)
        method(*args)
        actual = args[arg_idx]
        passed = True if mode == "custom" else compare_outputs(actual, expected_copy, comparison_mode)
        return passed, actual, expected_display, _format_display(actual), None

    if runner_type == "linked_list":
        list_of_lists_indices = problem.get("list_of_lists_arg_indices", [])
        if problem.get("has_list_arg_indices_key"):
            list_indices = problem["list_arg_indices"] or []
        elif list_of_lists_indices:
            list_indices = []
        else:
            list_indices = [0]

        for idx in list_indices:
            args[idx] = _convert_linked_list_arg(args[idx])
        for idx in list_of_lists_indices:
            args[idx] = [_convert_linked_list_arg(sub) for sub in args[idx]]

        if mode == "custom":
            _check_custom_arity(method, args, call_label)
        ret = method(*args)

        if problem.get("has_in_place_arg_index_key"):
            actual = serialize_linked_list(args[int(problem["in_place_arg_index"])])
        elif problem.get("return_is_linked_list", True):
            if ret is not None and not (hasattr(ret, "val") and hasattr(ret, "next")):
                raise TypeError(f"Expected ListNode or None return value, got {type(ret).__name__}.")
            actual = serialize_linked_list(ret)
        else:
            actual = ret

        passed = True if mode == "custom" else compare_outputs(actual, expected_copy, comparison_mode)
        return passed, actual, expected_display, _format_display(actual), None

    if runner_type == "tree":
        tree_indices = problem.get("tree_arg_indices", [0])
        for idx in tree_indices:
            args[idx] = build_tree(args[idx])

        ref_args = problem.get("tree_node_ref_args", [])
        if ref_args:
            src_idx = problem.get("tree_ref_source_index")
            if src_idx is None:
                src_idx = tree_indices[0] if tree_indices else 0
            source_root = args[src_idx]
            for idx in ref_args:
                target_val = args[idx]
                node_ref = find_tree_node(source_root, target_val)
                if node_ref is None and mode == "custom":
                    raise _InputError(f"Target node value {target_val!r} not found in tree.")
                args[idx] = node_ref

        if mode == "custom":
            _check_custom_arity(method, args, call_label)
        ret = method(*args)

        if problem.get("return_is_tree", False):
            if ret is not None and not (
                hasattr(ret, "val") and hasattr(ret, "left") and hasattr(ret, "right")
            ):
                raise TypeError(f"Expected TreeNode or None return value, got {type(ret).__name__}.")
            actual = serialize_tree(ret)
        elif problem.get("return_is_tree_node_val", False) or isinstance(ret, TreeNode):
            actual = ret.val if ret is not None else None
        else:
            actual = ret

        passed = True if mode == "custom" else compare_outputs(actual, expected_copy, comparison_mode)
        return passed, actual, expected_display, _format_display(actual), None

    if runner_type == "graph":
        adj_list = args[0]
        orig = build_graph(adj_list)
        call_args = [orig]
        if mode == "custom":
            _check_custom_arity(method, call_args, call_label)
        cloned = method(*call_args)
        ok, msg = verify_graph_clone(orig, cloned, adj_list)
        actual_display = _format_display(serialize_graph(cloned)) if ok else msg
        exp_disp = "Deep clone" if mode == "custom" else _format_display(expected if expected is not None else adj_list)
        return ok, cloned, exp_disp, actual_display, (None if ok else msg)

    if runner_type == "random_list":
        spec = args[0]
        orig = build_random_list(spec)
        call_args = [orig]
        if mode == "custom":
            _check_custom_arity(method, call_args, call_label)
        cloned = method(*call_args)
        ok, msg = verify_random_list_clone(orig, cloned, spec)
        actual_display = _format_display(serialize_random_list(cloned)) if ok else msg
        exp_disp = "Deep clone" if mode == "custom" else _format_display(expected if expected is not None else spec)
        return ok, cloned, exp_disp, actual_display, (None if ok else msg)

    raise ValueError(f"Unknown runner_type: {runner_type!r}")


def _run_problem_payload(payload: dict[str, Any]) -> dict[str, Any]:
    problem = payload["problem"]
    mode = payload["mode"]
    user_code = payload["user_code"]
    tests = list(payload["tests"])
    runner_type = problem["runner_type"]

    tracemalloc.start()
    try:
        try:
            compiled = compile(user_code, "<solution>", "exec")
        except SyntaxError as exc:
            _, peak_bytes = tracemalloc.get_traced_memory()
            return _make_response(
                status="syntax_error",
                total_count=len(tests),
                peak_memory_kb=peak_bytes / 1024.0,
                error=format_user_traceback(exc, "<solution>"),
            )

        user_ns = _make_problem_user_globals(runner_type)
        init_stdout = BoundedStdout(STDOUT_CHAR_LIMIT)
        orig_stdout = sys.stdout
        sys.stdout = init_stdout
        try:
            exec(compiled, user_ns)
        except BaseException as exc:
            _, peak_bytes = tracemalloc.get_traced_memory()
            return _make_response(
                status="runtime_error",
                total_count=len(tests),
                peak_memory_kb=peak_bytes / 1024.0,
                error=format_user_traceback(exc, "<solution>"),
            )
        finally:
            sys.stdout = orig_stdout

        # Generate stress tests inside subprocess if requested
        if problem.get("stress_test_code"):
            stress_ns: dict[str, Any] = {"harness_runtime": harness_runtime}
            exec(compile(problem["stress_test_code"], "<stress_tests>", "exec"), stress_ns)
            gen_fn = stress_ns.get("generate_stress_tests")
            if callable(gen_fn):
                generated = gen_fn()
                if isinstance(generated, list):
                    tests.extend(generated)

        # Prepare custom validator if needed
        validator_fn: Callable[..., Any] | None = None
        user_module = types.ModuleType("user_solution")
        user_module.__dict__.update(user_ns)
        if runner_type == "custom_validator":
            v_code = problem.get("validator_code") or ""
            v_ns: dict[str, Any] = {
                "harness_runtime": harness_runtime,
                "ListNode": ListNode,
                "TreeNode": TreeNode,
                "Node": Node,
                "RandomNode": RandomNode,
                "compare_outputs": compare_outputs,
            }
            exec(compile(v_code, "<validator>", "exec"), v_ns)
            validator_fn = v_ns.get("validate")
            if not callable(validator_fn):
                raise RuntimeError("Problem validator_code must define a callable 'validate(user_module, test_input, expected)'.")

        results: list[dict[str, Any]] = []
        passed_count = 0
        has_runtime_error = False

        for idx, tc in enumerate(tests):
            tc_name = tc.get("name") or f"Case {idx + 1}"
            raw_input = tc.get("input")
            expected = tc.get("expected")
            input_display = _format_display(raw_input)
            expected_display = "" if mode == "custom" else _format_display(expected)

            case_stdout = BoundedStdout(STDOUT_CHAR_LIMIT)
            sys.stdout = case_stdout
            t0 = time.perf_counter_ns()
            try:
                passed, _actual, exp_disp, actual_disp, err_msg = _execute_single_problem_case(
                    problem=problem,
                    mode=mode,
                    user_ns=user_ns,
                    user_module=user_module,
                    validator_fn=validator_fn,
                    raw_input=raw_input,
                    expected=expected,
                )
                runtime_ms = round((time.perf_counter_ns() - t0) / 1_000_000.0, 3)
                if passed:
                    passed_count += 1
                results.append(
                    {
                        "index": idx,
                        "name": tc_name,
                        "passed": passed,
                        "input_display": input_display,
                        "expected_display": exp_disp,
                        "actual_display": actual_disp,
                        "stdout": case_stdout.getvalue(),
                        "error": err_msg,
                        "runtime_ms": runtime_ms,
                    }
                )
            except _InputError as exc:
                _, peak_bytes = tracemalloc.get_traced_memory()
                return _make_response(
                    status="input_error",
                    passed_count=0,
                    total_count=len(tests),
                    peak_memory_kb=peak_bytes / 1024.0,
                    results=[],
                    error=str(exc),
                )
            except BaseException as exc:
                runtime_ms = round((time.perf_counter_ns() - t0) / 1_000_000.0, 3)
                has_runtime_error = True
                results.append(
                    {
                        "index": idx,
                        "name": tc_name,
                        "passed": False,
                        "input_display": input_display,
                        "expected_display": expected_display,
                        "actual_display": "",
                        "stdout": case_stdout.getvalue(),
                        "error": format_user_traceback(exc, "<solution>"),
                        "runtime_ms": runtime_ms,
                    }
                )
            finally:
                sys.stdout = orig_stdout

        _, peak_bytes = tracemalloc.get_traced_memory()
        total_runtime_ms = sum(r["runtime_ms"] for r in results)
        total_count = len(tests)

        if has_runtime_error:
            status = "runtime_error"
            first_err = next((r["error"] for r in results if r["error"]), None)
        elif passed_count == total_count:
            status = "accepted"
            first_err = None
        else:
            status = "wrong_answer"
            first_err = None

        return _make_response(
            status=status,
            passed_count=passed_count,
            total_count=total_count,
            total_runtime_ms=total_runtime_ms,
            peak_memory_kb=peak_bytes / 1024.0,
            results=results,
            error=first_err,
        )
    finally:
        tracemalloc.stop()


def _format_forge_assertion_error(exc: AssertionError, test_code: str, test_filename: str) -> str:
    msg = str(exc).strip()
    if msg:
        return f"AssertionError: {msg}"
    frames = traceback.extract_tb(exc.__traceback__) if exc.__traceback__ else []
    test_frames = [f for f in frames if f.filename == test_filename]
    if test_frames:
        lineno = test_frames[-1].lineno
        lines = test_code.splitlines()
        if lineno and 1 <= lineno <= len(lines):
            return f"AssertionError: {lines[lineno - 1].strip()}"
    return "AssertionError: test assertion failed"


def _run_forge_drill_payload(payload: dict[str, Any]) -> dict[str, Any]:
    user_code = payload["user_code"]
    tests = list(payload["tests"])

    tracemalloc.start()
    try:
        try:
            compiled = compile(user_code, "<solution>", "exec")
        except SyntaxError as exc:
            _, peak_bytes = tracemalloc.get_traced_memory()
            return _make_response(
                status="syntax_error",
                total_count=len(tests),
                peak_memory_kb=peak_bytes / 1024.0,
                error=format_user_traceback(exc, "<solution>"),
            )

        user_ns: dict[str, Any] = {"__name__": "__main__"}
        init_stdout = BoundedStdout(STDOUT_CHAR_LIMIT)
        orig_stdout = sys.stdout
        sys.stdout = init_stdout
        try:
            exec(compiled, user_ns)
        except BaseException as exc:
            _, peak_bytes = tracemalloc.get_traced_memory()
            return _make_response(
                status="runtime_error",
                total_count=len(tests),
                peak_memory_kb=peak_bytes / 1024.0,
                error=format_user_traceback(exc, "<solution>"),
            )
        finally:
            sys.stdout = orig_stdout

        results: list[dict[str, Any]] = []
        passed_count = 0
        has_runtime_error = False

        for idx, tc in enumerate(tests):
            tc_name = tc.get("name") or f"Task {idx + 1}"
            tc_code = tc.get("code", "")
            test_filename = f"<drill:{idx + 1}>"

            case_stdout = BoundedStdout(STDOUT_CHAR_LIMIT)
            sys.stdout = case_stdout
            t0 = time.perf_counter_ns()
            try:
                exec(compile(tc_code, test_filename, "exec"), dict(user_ns))
                runtime_ms = round((time.perf_counter_ns() - t0) / 1_000_000.0, 3)
                passed_count += 1
                results.append(
                    {
                        "index": idx,
                        "name": tc_name,
                        "passed": True,
                        "input_display": tc_name,
                        "expected_display": "PASS",
                        "actual_display": "PASS",
                        "stdout": case_stdout.getvalue(),
                        "error": None,
                        "runtime_ms": runtime_ms,
                    }
                )
            except AssertionError as exc:
                runtime_ms = round((time.perf_counter_ns() - t0) / 1_000_000.0, 3)
                results.append(
                    {
                        "index": idx,
                        "name": tc_name,
                        "passed": False,
                        "input_display": tc_name,
                        "expected_display": "PASS",
                        "actual_display": "FAIL",
                        "stdout": case_stdout.getvalue(),
                        "error": _format_forge_assertion_error(exc, tc_code, test_filename),
                        "runtime_ms": runtime_ms,
                    }
                )
            except BaseException as exc:
                runtime_ms = round((time.perf_counter_ns() - t0) / 1_000_000.0, 3)
                has_runtime_error = True
                results.append(
                    {
                        "index": idx,
                        "name": tc_name,
                        "passed": False,
                        "input_display": tc_name,
                        "expected_display": "PASS",
                        "actual_display": "ERROR",
                        "stdout": case_stdout.getvalue(),
                        "error": format_user_traceback(exc, "<solution>"),
                        "runtime_ms": runtime_ms,
                    }
                )
            finally:
                sys.stdout = orig_stdout

        _, peak_bytes = tracemalloc.get_traced_memory()
        total_runtime_ms = sum(r["runtime_ms"] for r in results)
        total_count = len(tests)

        if has_runtime_error:
            status = "runtime_error"
            first_err = next((r["error"] for r in results if r["error"]), None)
        elif passed_count == total_count:
            status = "accepted"
            first_err = None
        else:
            status = "wrong_answer"
            first_err = None

        return _make_response(
            status=status,
            passed_count=passed_count,
            total_count=total_count,
            total_runtime_ms=total_runtime_ms,
            peak_memory_kb=peak_bytes / 1024.0,
            results=results,
            error=first_err,
        )
    finally:
        tracemalloc.stop()


def _execute_payload_file(payload_path: str, result_path: str) -> None:
    payload = json.loads(Path(payload_path).read_text(encoding="utf-8"))
    kind = payload.get("kind")
    if kind == "problem":
        result = _run_problem_payload(payload)
    elif kind == "forge_drill":
        result = _run_forge_drill_payload(payload)
    else:
        result = _make_response(status="runtime_error", error=f"Unknown payload kind: {kind!r}")
    Path(result_path).write_text(json.dumps(result, ensure_ascii=False), encoding="utf-8")
