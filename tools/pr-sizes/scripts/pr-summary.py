#!/usr/bin/env python3
"""Put the --json output of several pr-sizes.py runs in one Markdown table. Requires Python 3.10+.

Usage: pr-summary.py [--stack NAME=FILE[,FILE...]] [--files] FILE [FILE ...]

Each FILE is one run of pr-sizes.py. A row is that run's stack as one
diff. --stack adds a row of totals over the runs it names, and --files
lists the changed files of each run.

This script reads JSON only. It runs no git and no gh.
"""

import argparse
import json
from pathlib import Path
import sys


GROUPS = ("tests", "code", "readme", "docs", "generated", "unassigned")
LABEL = {"readme": "README", "docs": "Docs", "code": "Code", "tests": "Tests",
         "generated": "Generated", "unassigned": "Unassigned"}
SUBSTANTIVE = ("code", "tests")
KEYS = ("files", "added", "removed", "substantive", "tests_added", "tests_removed")


class Error(Exception):
    pass


def load(path):
    try:
        data = json.loads(Path(path).expanduser().read_text())
    except (OSError, json.JSONDecodeError) as e:
        raise Error(f"{path}: {e}")
    if "total" not in data or "stack" not in data:
        raise Error(f"{path}: not the --json output of pr-sizes.py")
    return data


def name(data):
    repo = Path(data["repo"]).name
    labels = [i["label"] for i in data["stack"]]
    if all(l.startswith("#") for l in labels):
        return repo + ", ".join(labels)
    return f"{repo} {', '.join(labels)}"


def totals(runs):
    out = {g: dict.fromkeys(KEYS, 0) for g in GROUPS}
    for data in runs:
        for g in GROUPS:
            for k in KEYS:
                out[g][k] += data["total"]["groups"].get(g, {}).get(k, 0)
    return out


def cell(g, counts):
    c = counts[g]
    if not c["files"]:
        return ""
    text = f"{c['added']} / {c['removed']}"
    return text + f" ({c['substantive']})" if g in SUBSTANTIVE else text


def test_calls(counts):
    return f"{counts['tests']['tests_added'] - counts['tests']['tests_removed']:+d}"


def ratio(counts):
    code, tests = counts["code"]["substantive"], counts["tests"]["substantive"]
    return f"{tests / code:.1f}" if code else "n/a"


def table(header, rows, right):
    lines = ["| " + " | ".join(header) + " |",
             "| " + " | ".join("---:" if i in right else "---" for i in range(len(header))) + " |"]
    lines += ["| " + " | ".join(str(c) for c in row) + " |" for row in rows]
    return "\n".join(lines)


def render(runs, stacks, files):
    shown = [g for g in GROUPS if g != "unassigned"
             or any(d["total"]["groups"].get(g, {}).get("files") for d in runs.values())]
    header = [LABEL[g] for g in shown] + ["Test calls", "Test lines per code line"]
    right = set(range(2, len(header) + 2))
    out = ["# Sizes", "",
           "Each cell is lines added / removed. In parentheses: added lines that are not blank "
           "and not only a comment. Test calls is the net count of lines that declare a test. "
           "Test lines per code line divides the two counts in parentheses.", ""]

    rows = []
    for data in runs.values():
        counts = totals([data])
        title = data["stack"][-1]["title"] if len(data["stack"]) == 1 else ""
        rows.append([name(data), title] + [cell(g, counts) for g in shown] + [test_calls(counts), ratio(counts)])
    out += [table(["Item", "Title"] + header, rows, right), ""]

    if stacks:
        rows = []
        for label, paths in stacks:
            counts = totals([runs[p] for p in paths])
            rows.append([label] + [cell(g, counts) for g in shown] + [test_calls(counts), ratio(counts)])
        out += ["## Stacks", "", table(["Stack"] + header, rows, set(range(1, len(header) + 1))), ""]

    if files:
        for data in runs.values():
            changed = sorted(data["total"]["files"], key=lambda r: (-(r["added"] + r["removed"]), r["path"]))
            out += [f"## {name(data)}", ""]
            out += [table(["File", "Group", "Added", "Removed", "Substantive", "Test calls"],
                          [[f"`{r['path']}`", LABEL[r["group"]], r["added"], r["removed"], r["substantive"],
                            f"{r['tests_added'] - r['tests_removed']:+d}" if r["tests_added"] or r["tests_removed"] else ""]
                           for r in changed], {2, 3, 4, 5}), ""]
    return "\n".join(out)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("paths", nargs="*", metavar="FILE", help="the --json output of a pr-sizes.py run")
    parser.add_argument("--stack", action="append", default=[], metavar="NAME=FILE[,FILE...]",
                        help="a row of totals over these runs; a FILE not given alone is read too")
    parser.add_argument("--files", action="store_true", help="list the changed files of each run")
    parser.add_argument("--out", help="write the Markdown here (default: stdout)")
    args = parser.parse_args(argv)

    try:
        stacks = []
        for spec in args.stack:
            label, sep, paths = spec.partition("=")
            if not sep or not label or not paths:
                raise Error(f"--stack {spec!r}: use NAME=FILE[,FILE...]")
            stacks.append((label, [p for p in paths.split(",") if p]))
        paths = list(dict.fromkeys(args.paths + [p for _, ps in stacks for p in ps]))
        if not paths:
            raise Error("no FILE given")
        runs = {p: load(p) for p in paths}
        report = render(runs, stacks, args.files) + "\n"
    except Error as e:
        print(f"pr-summary: {e}", file=sys.stderr)
        return 1

    if args.out:
        Path(args.out).expanduser().write_text(report)
    else:
        sys.stdout.write(report)
    return 0


if __name__ == "__main__":
    sys.exit(main())
