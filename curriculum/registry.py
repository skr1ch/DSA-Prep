from __future__ import annotations

import importlib
import sys
from collections import deque
from pathlib import Path
from typing import Any

from curriculum.acts_meta import ACTS_META
from curriculum.forge_lessons import FORGE_LESSONS

_PROBLEMS_DIR = Path(__file__).resolve().parent / "problems"


class CurriculumRegistry:
    """In-memory validated index over Act 0 Forge lessons, Acts 1-18, and loaded problems."""

    def __init__(
        self,
        forge_lessons: list[dict[str, Any]],
        acts: list[dict[str, Any]],
        problems: list[dict[str, Any]],
    ) -> None:
        self._validate_forge(forge_lessons)
        self._validate_acts(acts)

        self.forge_lessons: list[dict[str, Any]] = sorted(
            forge_lessons, key=lambda item: item["order"]
        )
        self.acts: list[dict[str, Any]] = sorted(acts, key=lambda item: item["order"])

        self._forge_by_slug: dict[str, dict[str, Any]] = {
            lesson["slug"]: lesson for lesson in self.forge_lessons
        }
        self._forge_index: dict[str, int] = {
            lesson["slug"]: idx for idx, lesson in enumerate(self.forge_lessons)
        }
        self._act_by_slug: dict[str, dict[str, Any]] = {
            act["slug"]: act for act in self.acts
        }
        self._act_order: dict[str, int] = {
            act["slug"]: act["order"] for act in self.acts
        }

        self._validate_problems(problems)
        self.problems: list[dict[str, Any]] = sorted(
            problems,
            key=lambda p: (self._act_order[p["act_slug"]], p["order"], p["id"]),
        )
        self._problem_by_slug: dict[str, dict[str, Any]] = {
            p["slug"]: p for p in self.problems
        }
        self._problem_index: dict[str, int] = {
            p["slug"]: idx for idx, p in enumerate(self.problems)
        }
        self._problems_by_act: dict[str, list[dict[str, Any]]] = {
            act["slug"]: [] for act in self.acts
        }
        for prob in self.problems:
            self._problems_by_act[prob["act_slug"]].append(prob)

    @staticmethod
    def _validate_forge(forge_lessons: list[dict[str, Any]]) -> None:
        seen_slugs: set[str] = set()
        seen_orders: set[int] = set()
        for lesson in forge_lessons:
            slug = lesson.get("slug")
            order = lesson.get("order")
            if not slug or slug in seen_slugs:
                raise ValueError(f"Invalid or duplicate forge lesson slug: {slug!r}")
            if not isinstance(order, int) or order in seen_orders:
                raise ValueError(f"Invalid or duplicate forge lesson order: {order!r}")
            seen_slugs.add(slug)
            seen_orders.add(order)

    @staticmethod
    def _validate_acts(acts: list[dict[str, Any]]) -> None:
        seen_slugs: set[str] = set()
        seen_orders: set[int] = set()
        for act in acts:
            slug = act.get("slug")
            order = act.get("order")
            if not slug or slug in seen_slugs:
                raise ValueError(f"Invalid or duplicate act slug: {slug!r}")
            if not isinstance(order, int) or order in seen_orders:
                raise ValueError(f"Invalid or duplicate act order: {order!r}")
            seen_slugs.add(slug)
            seen_orders.add(order)

        # Verify prerequisite DAG is valid and acyclic
        in_degree: dict[str, int] = {act["slug"]: 0 for act in acts}
        adj: dict[str, list[str]] = {act["slug"]: [] for act in acts}
        for act in acts:
            for prereq in act.get("prerequisites", []):
                if prereq not in seen_slugs:
                    raise ValueError(f"Unknown prerequisite {prereq!r} in act {act['slug']!r}")
                if prereq == act["slug"]:
                    raise ValueError(f"Self-prerequisite in act {act['slug']!r}")
                adj[prereq].append(act["slug"])
                in_degree[act["slug"]] += 1

        q = deque([s for s, deg in in_degree.items() if deg == 0])
        visited = 0
        while q:
            cur = q.popleft()
            visited += 1
            for nxt in adj[cur]:
                in_degree[nxt] -= 1
                if in_degree[nxt] == 0:
                    q.append(nxt)
        if visited != len(acts):
            raise ValueError("Act prerequisite graph contains a cycle.")

    def _validate_problems(self, problems: list[dict[str, Any]]) -> None:
        seen_ids: set[int] = set()
        seen_slugs: set[str] = set()
        seen_act_orders: set[tuple[str, int]] = set()
        for prob in problems:
            pid = prob.get("id")
            slug = prob.get("slug")
            act_slug = prob.get("act_slug")
            order = prob.get("order")

            if pid in seen_ids:
                raise ValueError(f"Duplicate problem id: {pid!r}")
            if not slug or slug in seen_slugs:
                raise ValueError(f"Duplicate problem slug: {slug!r}")
            if act_slug not in self._act_by_slug:
                raise ValueError(f"Invalid act_slug {act_slug!r} for problem {slug!r}")
            if not isinstance(order, int) or order < 1:
                raise ValueError(f"Invalid order {order!r} for problem {slug!r}")
            if (act_slug, order) in seen_act_orders:
                raise ValueError(
                    f"Duplicate problem order {order} in act {act_slug!r} (problem {slug!r})"
                )

            seen_ids.add(pid)
            seen_slugs.add(slug)
            seen_act_orders.add((act_slug, order))

    def get_forge(self, slug: str) -> dict[str, Any] | None:
        return self._forge_by_slug.get(slug)

    def get_act(self, slug: str) -> dict[str, Any] | None:
        return self._act_by_slug.get(slug)

    def get_problem(self, slug: str) -> dict[str, Any] | None:
        return self._problem_by_slug.get(slug)

    def problems_for_act(self, act_slug: str) -> list[dict[str, Any]]:
        return list(self._problems_by_act.get(act_slug, []))

    def ordered_all_units(self) -> list[dict[str, Any]]:
        units: list[dict[str, Any]] = [
            {**lesson, "kind": "forge"} for lesson in self.forge_lessons
        ]
        units.extend({**prob, "kind": "problem"} for prob in self.problems)
        return units

    def next_problem_slug(self, slug: str) -> str | None:
        idx = self._problem_index.get(slug)
        if idx is None or idx + 1 >= len(self.problems):
            return None
        return self.problems[idx + 1]["slug"]

    def prev_problem_slug(self, slug: str) -> str | None:
        idx = self._problem_index.get(slug)
        if idx is None or idx - 1 < 0:
            return None
        return self.problems[idx - 1]["slug"]

    def next_forge_slug(self, slug: str) -> str | None:
        idx = self._forge_index.get(slug)
        if idx is None or idx + 1 >= len(self.forge_lessons):
            return None
        return self.forge_lessons[idx + 1]["slug"]

    def prev_forge_slug(self, slug: str) -> str | None:
        idx = self._forge_index.get(slug)
        if idx is None or idx - 1 < 0:
            return None
        return self.forge_lessons[idx - 1]["slug"]


def _discover_problems(force_reload: bool = False) -> list[dict[str, Any]]:
    if not _PROBLEMS_DIR.is_dir():
        return []

    problem_files = sorted(_PROBLEMS_DIR.glob("act*.py"), key=lambda p: p.name)
    loaded: list[dict[str, Any]] = []

    for path in problem_files:
        mod_name = f"curriculum.problems.{path.stem}"
        if force_reload and mod_name in sys.modules:
            module = importlib.reload(sys.modules[mod_name])
        else:
            module = importlib.import_module(mod_name)

        if hasattr(module, "PROBLEMS"):
            items = getattr(module, "PROBLEMS")
        elif hasattr(module, "get_problems") and callable(getattr(module, "get_problems")):
            items = module.get_problems()
        else:
            raise ValueError(
                f"Problem module {mod_name!r} must define PROBLEMS list or get_problems()."
            )

        if not isinstance(items, list):
            raise ValueError(f"Problem module {mod_name!r} did not return a list of problems.")
        loaded.extend(items)

    return loaded


_CACHED_REGISTRY: CurriculumRegistry | None = None


def get_curriculum(force_reload: bool = False) -> CurriculumRegistry:
    global _CACHED_REGISTRY
    if _CACHED_REGISTRY is None or force_reload:
        problems = _discover_problems(force_reload=force_reload)
        _CACHED_REGISTRY = CurriculumRegistry(FORGE_LESSONS, ACTS_META, problems)
    return _CACHED_REGISTRY
