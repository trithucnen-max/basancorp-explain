#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Audit & Score (/100) visual explanations & PR outlines (basancorp-explain).

Skill: basancorp-explain
Author: Mr Dương - Basancorp
Version: 1.0.0
License: MIT
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
import unicodedata
from dataclasses import asdict, dataclass
from typing import List, Sequence, Tuple

__author__ = "Mr Dương - Basancorp"
__version__ = "1.0.0"

ERROR = "error"
WARN = "warning"

PREAMBLE_RE = re.compile(
    r"(chắc chắn rồi[!.,]?\s*dưới đây là|dưới đây là (giải thích|phần trình bày|sơ đồ|mô tả)|"
    r"hy vọng (bài viết|giải thích) này (sẽ )?giúp ích|trong bối cảnh (kỷ nguyên|kiến trúc phần mềm))",
    re.IGNORECASE | re.UNICODE,
)
CALQUE_RE = re.compile(r"((?<!dạy\s)\bhọc thêm\b|lời chào tốt nhất|giải pháp một cửa|được thiết kế bởi)", re.IGNORECASE)
OLD_TONE_RE = re.compile(r"(?<![\wÀ-ỹ])(hòa|hóa|xóa|khỏe|thủy|tùy|hủy|tòa|thỏa)(?![\wÀ-ỹ])", re.IGNORECASE)
NEW_TONE_RE = re.compile(r"(?<![\wÀ-ỹ])(hoà|hoá|xoá|khoẻ|thuỷ|tuỳ|huỷ|toà|thoả)(?![\wÀ-ỹ])", re.IGNORECASE)
FENCE_RE = re.compile(r"```[a-zA-Z0-9_-]*\n[\s\S]*?```", re.MULTILINE)
HTML_ARTIFACT_RE = re.compile(r"show-me-[a-z0-9_-]+\.html|mau-html-truc-quan\.html", re.IGNORECASE)


@dataclass
class Finding:
    rule: str
    severity: str
    line: int
    message: str
    hint: str = ""

    def render(self, label: str) -> str:
        tag = "ERROR" if self.severity == ERROR else "WARN "
        out = f"{label}:{self.line}: [{tag}] {self.rule} - {self.message}"
        if self.hint:
            out += f"\n    -> Gợi ý: {self.hint}"
        return out


def _prose_lines(text: str) -> List[Tuple[int, str]]:
    out, fence = [], False
    for i, line in enumerate(text.splitlines(), start=1):
        if line.lstrip().startswith("```"):
            fence = not fence
            continue
        if not fence:
            out.append((i, line))
    return out


def audit(text: str) -> List[Finding]:
    findings: List[Finding] = []
    if unicodedata.normalize("NFC", text) != text:
        findings.append(Finding("NFC", ERROR, 1, "Có ký tự tiếng Việt dạng NFD.", "Dùng --fix-nfc để chuẩn hoá NFC."))

    prose = _prose_lines(text)
    joined_prose = "\n".join(line for _, line in prose)

    for ln, line in prose:
        if m := PREAMBLE_RE.search(line):
            findings.append(Finding("AI_PREAMBLE", ERROR, ln, f"Rào đón kiểu chatbot ('{m.group(0)}').", "Xoá câu dẫn nhập, vào thẳng ý cốt lõi."))
        if m := CALQUE_RE.search(line):
            findings.append(Finding("CALQUE", WARN, ln, f"Cụm dịch thô ('{m.group(0)}').", "Viết lại theo cấu trúc tiếng Việt chủ động."))

    em_count = joined_prose.count("—") + joined_prose.count("–")
    if em_count >= 2:
        findings.append(Finding("AI_EMDASH", WARN, 1, f"Có {em_count} dấu gạch ngang dài '—/–' trong văn xuôi.", "Thay bằng dấu phẩy, ngoặc đơn hoặc tách câu."))

    o_hit, n_hit = OLD_TONE_RE.search(joined_prose), NEW_TONE_RE.search(joined_prose)
    if o_hit and n_hit:
        findings.append(Finding("TONE_MIX", ERROR, 1, f"Trộn dấu thanh cũ '{o_hit.group(0)}' và mới '{n_hit.group(0)}'.", "Thống nhất kiểu mới: hoà, hoá, khoẻ."))

    has_visual = bool(FENCE_RE.search(text) or HTML_ARTIFACT_RE.search(text))
    if not has_visual:
        findings.append(Finding("NO_VISUAL_BLOCK", ERROR, 1, "Thiếu khối trực quan (pseudocode, tree, Mermaid, diff hoặc HTML artifact).", "Thêm ít nhất 1 sơ đồ hoặc khối mã cô đọng thay vì chỉ viết văn xuôi."))

    # Check wall of prose (>6 consecutive non-empty prose lines without headings/lists/code)
    streak = 0
    for ln, line in prose:
        s = line.strip()
        if s and not s.startswith(("#", "-", "*", ">", "|")) and not re.match(r"^\d+\.", s):
            streak += 1
            if streak == 7:
                findings.append(Finding("WALL_OF_TEXT", WARN, ln, "Đoạn văn xuôi dài ≥7 dòng liên tiếp không ngắt nhịp.", "Rút gọn văn xuôi và đặt ngay cạnh sơ đồ minh hoạ."))
        else:
            streak = 0

    return sorted(findings, key=lambda f: f.line)


def compute_score(findings: Sequence[Finding]) -> dict:
    score = 100
    for f in findings:
        score -= 20 if f.severity == ERROR else 10
    score = max(0, score)
    if score >= 85:
        grade, accepted = "A (Đạt chuẩn nghiệm thu)", True
    elif score >= 70:
        grade, accepted = "B (Đạt mức nháp, cần rút gọn)", True
    else:
        grade, accepted = "C (Cần bổ sung sơ đồ / bỏ rào đón)", False
    return {"score": score, "max_score": 100, "grade": grade, "accepted": accepted}


def main(argv: Sequence[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Kiểm định & chấm điểm (/100) giải thích trực quan (Mr Dương - Basancorp).")
    ap.add_argument("path", help="File .md/.txt hoặc '-' để đọc stdin.")
    ap.add_argument("--strict", action="store_true", help="Trả mã 1 khi còn cảnh báo.")
    ap.add_argument("--json", action="store_true", help="Xuất JSON kèm bảng điểm.")
    ap.add_argument("--fix-nfc", action="store_true", help="Chuẩn hoá NFC tại chỗ.")
    ap.add_argument("-V", "--version", action="version", version=f"basancorp-explain audit_explain_output {__version__} ({__author__})")
    args = ap.parse_args(argv)

    if args.path == "-":
        label, text = "<stdin>", sys.stdin.read()
    else:
        p = pathlib.Path(args.path)
        if not p.is_file():
            print(f"Không tìm thấy file: {args.path}", file=sys.stderr)
            return 2
        label, text = str(p), p.read_text(encoding="utf-8")
        if args.fix_nfc:
            fixed = unicodedata.normalize("NFC", text)
            if fixed != text:
                p.write_text(fixed, encoding="utf-8")
                text = fixed

    findings = audit(text)
    scoring = compute_score(findings)
    errs = [f for f in findings if f.severity == ERROR]
    warns = [f for f in findings if f.severity == WARN]

    if args.json:
        print(json.dumps({
            "file": label,
            "error_count": len(errs),
            "warn_count": len(warns),
            **scoring,
            "findings": [asdict(f) for f in findings],
        }, ensure_ascii=False, indent=2))
    elif not findings:
        print(f"OK [{label}]: 100/100 ({scoring['grade']}) — Trực quan, súc tích, chuẩn viet-tu-nhien.")
    else:
        for f in findings:
            print(f.render(label))
        print(f"\nTổng kết [{label}]: {len(errs)} lỗi, {len(warns)} cảnh báo | Điểm: {scoring['score']}/100 ({scoring['grade']})")

    return 1 if errs or (args.strict and warns) else 0


if __name__ == "__main__":
    sys.exit(main())
