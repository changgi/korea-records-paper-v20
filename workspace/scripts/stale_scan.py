#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""stale_scan.py — 정본(v20) 대비 구수치·구표기 잔존 스캐너.
사용: python scripts/stale_scan.py <파일.docx|.md> [...]
판정은 사람이(또는 Claude가 문맥 보고) — 본 도구는 검출만 한다."""
import re, sys

STALE = [
    (r'(?<![\d.,])370(?![\d.,])', '370(구 공통수→403)'),
    (r'(?<![\d.,])557(?![\d.,])', '557(구 NARA합→136)'),
    (r'(?<![\d.,3])89(?![\d.,%])', '89(구 RG교차→63; 문맥확인)'),
    (r'(?<![\d.,])628(?![\d.,])', '628(구 정적합→602)'),
    (r'1,?850', '1,850(구 총합→1,824)'),
    (r'93\.3\s*%?\s*(promotion|승격)', 'AM 93.3(→승격률 93.0)'),
    (r'F\. ?A\. ?K\. Yasamee', 'F.A.K.(→H. J. Yasamee)'),
    (r'Archivaria,? 63', 'Yeo 구서지(→Am. Archivist 70(2))'),
    (r'002200949903400205', 'Shaw 구DOI(→...206)'),
    (r'(Lei )?Zhang,? et al\.?,? ?\(?2024\)?', 'Zhang 가공인용(→Xie 2025)'),
    (r'Diplomatic and Operational Records', 'WO281 구명칭'),
    (r'Information Research Department: Records on Korean War propaganda', 'FO953 오귀속'),
    (r'32,000\s*(건|manuscripts|pages)', 'Bentham 구수치(→4,364)'),
    (r'인공지능\(AI\) 국가전략 및 소버린', '과기부 창작제목(→국가 AI전략 정책방향)'),
    (r'(?<![\d.,])52\s*(개 그룹| ?groups)', '52그룹(→44)'),
]

def text_of(path):
    if path.lower().endswith('.docx'):
        from docx import Document
        d = Document(path)
        parts = [p.text for p in d.paragraphs]
        parts += [c.text for t in d.tables for r in t.rows for c in r.cells]
        return '\n'.join(parts)
    return open(path, encoding='utf-8').read()

total = 0
for path in sys.argv[1:]:
    try:
        txt = text_of(path)
    except Exception as e:
        print(f'[{path}] 열기 실패: {e}'); continue
    hits = []
    for pat, label in STALE:
        for m in re.finditer(pat, txt):
            ctx = re.sub(r'\s+', ' ', txt[max(0, m.start()-35):m.end()+35])
            hits.append((label, ctx))
    total += len(hits)
    print(f'\n=== {path}: {"무결 ✓" if not hits else str(len(hits))+"건 검출"} ===')
    for label, ctx in hits[:20]:
        print(f'  [{label}] …{ctx}…')
sys.exit(0 if total == 0 else 1)
