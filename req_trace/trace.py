"""Traceability: which requirements are tested, and what changed. Practice problems 2 and 4."""

from req_trace.models import Requirement, TestCase


def coverage_report(requirements: list[Requirement], tests: list[TestCase]) -> dict:
    ids = {r.id for r in requirements}
    matrix = {r.id: [] for r in sorted(requirements, key=lambda r: r.id)}

    for t in tests:
        if t.req_id in matrix:
            matrix[t.req_id].append(t.title)

    untested = sorted(k for k, v in matrix.items() if not v)
    unknown_refs = sorted({t.req_id for t in tests} - ids)
    total = len(ids)
    covered = total - len(untested)
    pct = round(100 * covered / total, 1) if total else 0.0

    return {"total": total, "covered": covered, "coverage_pct": pct,
            "untested": untested, "unknown_refs": unknown_refs, "matrix": matrix}


def diff_requirements(old: list[Requirement], new: list[Requirement]) -> dict:
    o = {r.id: r.text for r in old}
    n = {r.id: r.text for r in new}
    added = sorted(n.keys() - o.keys())
    removed = sorted(o.keys() - n.keys())
    changed = sorted(k for k in o.keys() & n.keys() if o[k] != n[k])
    return {"added": added, "removed": removed, "changed": changed}


def format_report(report: dict) -> str:
    lines = [f"Coverage: {report['covered']}/{report['total']} ({report['coverage_pct']}%)"]
    lines.append("Untested: " + (", ".join(report["untested"]) or "none"))
    lines.append("Unknown references: " + (", ".join(report["unknown_refs"]) or "none"))
    lines.append("")
    lines.append("Requirement -> tests:")
    for req_id, titles in report["matrix"].items():
        flag = "  <- untested" if not titles else ""
        lines.append(f"  {req_id}: {len(titles)} test(s){flag}")
    return "\n".join(lines)