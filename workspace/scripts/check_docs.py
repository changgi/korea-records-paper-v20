#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""check_docs.py — 논문 사이트(docs/index.html)와 재현 저장소의 문서 정합성 검사.

논문의 주제가 "수치 하나를 바꾸면 연쇄를 추적한다"이므로, 문서 쪽도 같은
방식으로 기계 검증한다. 표준 라이브러리만 사용.

  1) KO/EN i18n 키 집합이 같은가 (한쪽에만 있는 문구 = 언어 전환 시 한국어/영어 잔존)
  2) HTML이 쓰는 data-i18n·data-i18n-html 키가 두 사전에 모두 있는가
  3) 문서에서 링크한 투고 부속 파일이 실제로 있는가
  4) 사이트가 말하는 재현 저장소 파일 수 == repo/ 실제 파일 수
  5) verify_counts.py 결과(15 PASS / 0 FAIL)와 사이트 표기가 같은가

사용:  python workspace/scripts/check_docs.py
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent   # 저장소 루트
DOCS = ROOT / "docs"
SITE = DOCS / "index.html"
REPO = ROOT / "repo"
PASS = FAIL = 0


def check(name, ok, detail=""):
    global PASS, FAIL
    PASS, FAIL = PASS + bool(ok), FAIL + (not ok)
    print(f"  {'✓' if ok else '✗'} {name}" + (f"  — {detail}" if detail else ""))


def object_block(text, marker):
    """`"ko": {` 부터 짝이 맞는 `}` 까지 잘라낸다."""
    i = text.index(marker)
    depth = 0
    for j in range(i, len(text)):
        if text[j] == "{":
            depth += 1
        elif text[j] == "}":
            depth -= 1
            if depth == 0:
                return text[i:j + 1]
    raise ValueError("unbalanced object")


def repo_files():
    return sorted(
        p for p in REPO.rglob("*")
        if p.is_file()
        and "__pycache__" not in p.parts
        and p.suffix != ".pyc"
        and ".git" not in p.parts
    )


def main():
    print("═" * 66)
    print(" 논문 사이트 · 재현 저장소 문서 정합성")
    print("═" * 66)
    html = SITE.read_text(encoding="utf-8")

    ko = object_block(html, '"ko": {')
    en = object_block(html, '"en": {')
    ko_keys = set(re.findall(r'"([A-Za-z0-9_.]+)"\s*:', ko)) - {"ko"}
    en_keys = set(re.findall(r'"([A-Za-z0-9_.]+)"\s*:', en)) - {"en"}
    check(f"KO/EN 키 수 같음 ({len(ko_keys)} / {len(en_keys)})", ko_keys == en_keys,
          f"KO만 {sorted(ko_keys - en_keys)[:4]} · EN만 {sorted(en_keys - ko_keys)[:4]}"
          if ko_keys != en_keys else "")

    used = set(re.findall(r'data-i18n(?:-html)?="([^"]+)"', html))
    missing = sorted(k for k in used if k not in ko_keys or k not in en_keys)
    check(f"HTML이 쓰는 i18n 키가 두 사전에 모두 있음 ({len(used)}개)", not missing,
          ", ".join(missing[:6]))

    linked = sorted(set(re.findall(r'href="(paper/[^"]+)"', html)))
    absent = [h for h in linked if not (DOCS / h).exists()]
    check(f"투고 부속 링크 {len(linked)}개 → 파일 존재", not absent, ", ".join(absent))

    n_repo = len(repo_files())
    claims = re.findall(r"재현 저장소 \((\d+)파일\)", html) + \
             re.findall(r"Reproducibility repository \((\d+) files\)", html)
    bad = sorted({c for c in claims if int(c) != n_repo})
    check(f"재현 저장소 파일 수 표기 == 실제 {n_repo}개", not bad and bool(claims),
          f"문서 표기 {bad}" if bad else ("" if claims else "표기 없음"))

    run = subprocess.run([sys.executable, str(REPO / "scripts/verify_counts.py")],
                         capture_output=True, text=True)
    out = run.stdout
    check("verify_counts.py 15 PASS / 0 FAIL",
          run.returncode == 0 and "15 PASS / 0 FAIL" in out,
          out.strip().splitlines()[-1] if out.strip() else run.stderr[:80])
    check("사이트의 검증 표기와 일치",
          "15/15 PASS" in html and "15 PASS / 0 FAIL" in html)

    print("─" * 66)
    print(f" 결과: {PASS} PASS / {FAIL} FAIL")
    return 0 if FAIL == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
