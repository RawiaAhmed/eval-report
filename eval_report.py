"""Summarise a postmatch eval run: accuracy per field and every failed check."""

import argparse
import json
from collections import defaultdict


def load_results(path):
    with open(path, encoding="utf-8") as file:
        return json.load(file)


def failures_by_field(run):
    """Group failed checks by field name."""
    failures = defaultdict(list)
    for posting in run["results"]:
        for check in posting["fields"]:
            if not check["passed"]:
                failures[check["field"]].append(
                    (posting["company"], check["expected"], check["actual"])
                )
    return failures


def print_report(run):
    accuracy = run["accuracy"]
    print(f"Model: {run['model']}   Postings: {accuracy['postings']}")
    print(f"Overall accuracy: {accuracy['overall']:.1%}")
    print(f"Quote faithfulness: {accuracy['quoteFaithfulness']:.1%}\n")

    print("Accuracy by field (weakest first):")
    for field, score in sorted(accuracy["byField"].items(), key=lambda item: item[1]):
        print(f"  {field:<22} {score:.0%}")

    print("\nFailed checks:")
    for field, misses in failures_by_field(run).items():
        print(f"  {field}")
        for company, expected, actual in misses:
            print(f"    {company}: expected {expected!r}, got {actual!r}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("results", nargs="?", default="sample_results.json")
    print_report(load_results(parser.parse_args().results))
