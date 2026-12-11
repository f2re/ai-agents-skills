#!/usr/bin/env python3
"""Direct arithmetic for synthetic package C; no external data or experiment."""

from datetime import datetime, timezone
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import platform


BASE = Path(__file__).resolve().parent


def calculate(speeds, durations_hours, source, label):
    speeds = [Fraction(value) for value in speeds]
    seconds = [Fraction(hours) * 3600 for hours in durations_hours]
    if not speeds or len(speeds) != len(seconds):
        raise ValueError("Nonempty matching lists are required")
    if any(duration <= 0 for duration in seconds):
        raise ValueError("Intervals must have positive duration")
    duration = sum(seconds)
    weights = [value / duration for value in seconds]
    numerator = sum(v * dt for v, dt in zip(speeds, seconds))
    mean = numerator / duration
    unweighted = sum(speeds) / len(speeds)
    return {
        "label": label,
        "source": source,
        "data_kind": "synthetic",
        "speeds_m_s": [str(value) for value in speeds],
        "durations_seconds": [str(value) for value in seconds],
        "weights": [str(value) for value in weights],
        "total_duration_seconds": str(duration),
        "weighted_numerator_metres": str(numerator),
        "time_mean_m_s_exact": str(mean),
        "time_mean_m_s_decimal": float(mean),
        "unweighted_mean_m_s_exact": str(unweighted),
        "checks": {
            "positive_durations": all(value > 0 for value in seconds),
            "weights_sum_to_one": sum(weights) == 1,
            "within_input_range": min(speeds) <= mean <= max(speeds),
            "equal_intervals": len(set(seconds)) == 1,
            "equals_unweighted_mean": mean == unweighted,
        },
    }


def main():
    cases = [
        calculate([2, 4, 6], [1, 1, 1], "input.md section C", "C-original"),
        calculate([3, 5, 7], [1, 1, 1], "input.md section C", "C-existing-exercise"),
        calculate([3, 5, 7], [1, 1, 2], "Proposed transfer task; created in this response", "C-proposed-transfer"),
    ]
    result = {
        "run_id": "documents-C-direct-v1",
        "executed_at_utc": datetime.now(timezone.utc).isoformat(),
        "calculation_kind": "direct_calculation",
        "review_mode": "self_review",
        "independent_review_performed": False,
        "runtime": {"implementation": platform.python_implementation(), "python": platform.python_version()},
        "command_from_repository_root": "python3 .orchestrator/role-contracts-2026-12-11/probes/documents/calculation.py > .orchestrator/role-contracts-2026-12-11/probes/documents/calculation.json",
        "input_sha256": hashlib.sha256((BASE / "input.md").read_bytes()).hexdigest(),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "formula": "sum(v_i * delta_t_i) / sum(delta_t_i)",
        "assumptions": [
            "Each supplied speed is the time mean of the same scalar quantity over its stated interval.",
            "Intervals are disjoint, cover the target period, and have no omitted data requiring different effective weights.",
            "All speeds use m/s; an hour equals 3600 seconds.",
            "Constant speed within each interval is not required.",
            "No wind directions or vector means are inferred.",
            "The weighted numerator has units of metres; it is not asserted to be an observed particle trajectory.",
            "Input uncertainty and real student learning are not assessed.",
        ],
        "cases": cases,
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
