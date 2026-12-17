#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Regression test runner for basancorp-explain.

Skill: basancorp-explain
Author: Mr Dương - Basancorp
Version: 1.0.0
License: MIT
"""
from __future__ import annotations

import json
import pathlib
import sys

SCRIPT_DIR = pathlib.Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
sys.path.insert(0, str(SCRIPT_DIR))

import audit_explain_output as aeo


def main() -> int:
    data = json.loads((SKILL_DIR / "evals/evals.json").read_text(encoding="utf-8"))
    passed = 0
    total = len(data["cases"])
    for case in data["cases"]:
        findings = aeo.audit(case["text"])
        scoring = aeo.compute_score(findings)
        rules = {f.rule for f in findings}
        ok = True
        if case.get("must_pass") is True and findings:
            ok = False
        if case.get("must_pass") is False and not findings:
            ok = False
        for exp_r in case.get("expect_rules", []):
            if exp_r not in rules:
                ok = False
        print(f"[{'PASS' if ok else 'FAIL'}] {case['id']} -> score={scoring['score']}/100, rules={sorted(rules)}")
        if ok:
            passed += 1

    print(f"\nRegression Summary: {passed}/{total} cases passed.")
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main())
