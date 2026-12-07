"""Command line entry point.

    python -m req_trace parse samples/charging_pad_spec.pdf
    python -m req_trace report samples/charging_pad_spec.docx samples/tests.json
    python -m req_trace diff samples/charging_pad_spec.json samples/charging_pad_spec_v2.json
    python -m req_trace generate samples/charging_pad_spec.docx --out out/tests.json
"""

import argparse
import json
import sys

from req_trace.models import TestCase
from req_trace.parsers import parse_file


def load_tests(path: str) -> list[TestCase]:
    """Read a JSON array of test cases (like samples/tests.json) into TestCase objects."""
    with open(path, encoding="utf-8") as f:
        return [TestCase(**item) for item in json.load(f)]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="req-trace")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("parse", help="print the requirements found in a spec")
    p.add_argument("spec")

    p = sub.add_parser("report", help="coverage report for a spec and a tests file")
    p.add_argument("spec")
    p.add_argument("tests")

    p = sub.add_parser("diff", help="compare two versions of a spec")
    p.add_argument("old")
    p.add_argument("new")

    p = sub.add_parser("generate", help="draft test cases with Claude")
    p.add_argument("spec")
    p.add_argument("--out", default="out/tests.json")

    args = parser.parse_args(argv)

    if args.command == "parse":
        for req in parse_file(args.spec):
            print(f"{req.id}  [{req.section}]  {req.text}")
        return 0

    if args.command == "report":
        from req_trace.trace import coverage_report, format_report
        report = coverage_report(parse_file(args.spec), load_tests(args.tests))
        print(format_report(report))                                  # the readable version of the report
        return 0

    if args.command == "diff":
        from req_trace.trace import diff_requirements
        result = diff_requirements(parse_file(args.old), parse_file(args.new))
        print(json.dumps(result, indent=2))
        return 0
    #                     wrapped in with_retry(); write all test cases to --out as JSON
    print(f"'{args.command}' is not implemented yet", file=sys.stderr)
    return 1
