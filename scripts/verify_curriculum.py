from __future__ import annotations

import argparse
import sys
from pathlib import Path

_PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(_PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(_PROJECT_ROOT))

from backend.runner import run_forge_drill, run_problem  # noqa: E402
from curriculum.registry import get_curriculum  # noqa: E402


def _parse_act_range(spec: str) -> tuple[int, int]:
    spec = spec.strip()
    if "-" in spec:
        parts = spec.split("-", 1)
        start, end = int(parts[0]), int(parts[1])
    else:
        start = end = int(spec)
    if start < 1 or end > 18 or start > end:
        raise ValueError(f"Act range must satisfy 1 <= start <= end <= 18, got {spec!r}")
    return start, end


def _verify_forge(reg) -> tuple[int, int]:
    passed = 0
    failed = 0
    print(f"=== Verifying Act 0 Python Forge ({len(reg.forge_lessons)} lessons) ===")
    for lesson in reg.forge_lessons:
        res = run_forge_drill(lesson, lesson["solution_code"])
        ok = res["status"] == "accepted" and res["passed_count"] == res["total_count"]
        tag = "PASS" if ok else "FAIL"
        print(
            f"  [{tag}] Forge {lesson['order']:02d} {lesson['slug']} "
            f"({res['passed_count']}/{res['total_count']}, {res['total_runtime_ms']:.1f}ms)"
        )
        if ok:
            passed += 1
        else:
            failed += 1
            if res.get("error"):
                print(f"         error: {res['error']}")
            for tc in res.get("results", []):
                if not tc.get("passed"):
                    print(f"         case '{tc['name']}': {tc.get('error')}")
    return passed, failed


def _verify_acts(reg, start: int, end: int) -> tuple[int, int]:
    passed = 0
    failed = 0
    target_acts = [a for a in reg.acts if start <= a["order"] <= end]
    print(f"=== Verifying Acts {start}..{end} ===")
    for act in target_acts:
        act_probs = reg.problems_for_act(act["slug"])
        expected = act["expected_count"]
        print(f"  Act {act['order']:02d}: {act['title']} ({len(act_probs)}/{expected} problems)")
        if len(act_probs) != expected:
            print(
                f"  [FAIL] Act {act['order']:02d} ({act['slug']}) count mismatch: "
                f"loaded {len(act_probs)}, expected {expected}"
            )
            failed += 1
        for prob in act_probs:
            sol_code = prob.get("solution", {}).get("code", "")
            res = run_problem(prob, sol_code, mode="submit")
            ok = res["status"] == "accepted" and res["passed_count"] == res["total_count"]
            tag = "PASS" if ok else "FAIL"
            print(
                f"    [{tag}] #{prob['id']:03d} {prob['slug']} "
                f"({res['passed_count']}/{res['total_count']}, {res['total_runtime_ms']:.1f}ms)"
            )
            if ok:
                passed += 1
            else:
                failed += 1
                if res.get("error"):
                    print(f"           error: {res['error']}")
                for tc in res.get("results", []):
                    if not tc.get("passed"):
                        print(
                            f"           case '{tc['name']}': expected={tc.get('expected_display')} "
                            f"actual={tc.get('actual_display')} err={tc.get('error')}"
                        )
    return passed, failed


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Verify Codex Forge Act 0 lessons and Acts 1-18 reference solutions."
    )
    parser.add_argument("--forge", action="store_true", help="Verify all 10 Act 0 Forge lessons.")
    parser.add_argument(
        "--acts",
        type=str,
        default=None,
        help="Verify problem solutions for act range START-END (e.g. 1-6, 7-12, 13-18).",
    )
    parser.add_argument(
        "--all",
        action="store_true",
        help="Verify all 10 Forge lessons and all 150 problems across Acts 1-18.",
    )
    args = parser.parse_args(argv)

    if not (args.forge or args.acts or args.all):
        parser.print_help()
        return 2

    reg = get_curriculum(force_reload=True)
    total_passed = 0
    total_failed = 0

    if args.all:
        if len(reg.forge_lessons) != 10:
            print(f"[FAIL] Expected 10 Forge lessons, found {len(reg.forge_lessons)}")
            total_failed += 1
        if len(reg.problems) != 150:
            print(f"[FAIL] Expected 150 NeetCode problems, found {len(reg.problems)}")
            total_failed += 1

        fp, ff = _verify_forge(reg)
        total_passed += fp
        total_failed += ff
        ap, af = _verify_acts(reg, 1, 18)
        total_passed += ap
        total_failed += af
    else:
        if args.forge:
            fp, ff = _verify_forge(reg)
            total_passed += fp
            total_failed += ff
        if args.acts:
            try:
                start, end = _parse_act_range(args.acts)
            except ValueError as exc:
                print(f"[FAIL] {exc}", file=sys.stderr)
                return 2
            ap, af = _verify_acts(reg, start, end)
            total_passed += ap
            total_failed += af

    print(f"\nSummary: {total_passed} passed, {total_failed} failed.")
    return 0 if total_failed == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
