#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_counts.py — 논문 정본 수치 자동 검증 (Reproducibility Check)
═══════════════════════════════════════════════════════════════
논문 부록 B-4의 산식을 코드 실측으로 재현한다:

  공통 403(중복 제거; 원본 412)
  + NARA 전용 136(중복 제거; 원본 140)
  + RG 교차 결합 쿼리 63
  = 정적 602
  + TNA 생성 쿼리 1,222 (인접 확장 반경 15 기준)
  = 1,824
  + 운영 시 learned/custom 119  →  총 1,943 (ERD KEYWORD 엔티티)

사용법:  python scripts/verify_counts.py
전 항목 PASS 시 exit 0. Soli Deo Gloria.
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "keywords"))

from keywords_common import COMMON_GROUPS
from keywords_nara import NARA_GROUPS, ONLINE_PRIORITY, RG_MAP
from keywords_tna import TNA_LAYERS, generate

PASS = FAIL = 0
def check(name, actual, expected):
    global PASS, FAIL
    ok = actual == expected
    print(f"  {'✓' if ok else '✗'} {name:<38} 실측 {actual:>5}  (기대 {expected})")
    PASS, FAIL = PASS + ok, FAIL + (not ok)

print("═" * 62)
print(" 논문 v20 정본 수치 검증 (Appendix B-4)")
print("═" * 62)

# ── 공통 22그룹 ──
common_raw = sum(len(g[4]) for g in COMMON_GROUPS)
common_dedup = len({k.lower() for g in COMMON_GROUPS for k in g[4]})
check("공통 그룹 수", len(COMMON_GROUPS), 22)
check("공통 키워드 원본(등재)", common_raw, 412)
check("공통 키워드 중복 제거", common_dedup, 403)

# ── NARA ──
nara_raw = sum(len(g[3]) for g in NARA_GROUPS) + len(ONLINE_PRIORITY)
nara_all = [k for g in NARA_GROUPS for k in g[3]] + list(ONLINE_PRIORITY)
nara_dedup = len({k.lower() for k in nara_all})
rg_q = sum(len(v[1]) for v in RG_MAP.values())
check("NARA 그룹 수(온라인우선 포함)", len(NARA_GROUPS) + 1, 8)
check("NARA 키워드 원본", nara_raw, 140)
check("NARA 키워드 중복 제거", nara_dedup, 136)
check("공통+NARA 합산(중복 제거)",
      len({k.lower() for g in COMMON_GROUPS for k in g[4]} |
          {k.lower() for k in nara_all}), 529)
check("RG 매핑 수", len(RG_MAP), 28)
check("RG 교차 결합 쿼리", rg_q, 63)

# ── TNA ──
tna_all = [q for _, _, qs in generate() for q in qs]
tna_total = len(tna_all)
check("TNA 전략 레이어", len(TNA_LAYERS), 14)
check("TNA 생성 쿼리(레이어 합계, 반경 15)", tna_total, 1222)
check("TNA 고유 쿼리(전략 간 중첩 12 제외)", len(set(tna_all)), 1210)

# ── 총계 산식 ──
static = common_dedup + nara_dedup + rg_q
check("정적 합계 (403+136+63)", static, 602)
check("정적+생성 (602+1,222)", static + tna_total, 1824)
print(f"  ·  운영 학습분(learned/custom) 119건 가산 시 총 {static + tna_total + 119} "
      f"— 논문 ERD 보고치 1,943 {'✓' if static + tna_total + 119 == 1943 else '✗'}")
check("그룹 총수 (22+8+14)", len(COMMON_GROUPS) + len(NARA_GROUPS) + 1 + len(TNA_LAYERS), 44)

print("─" * 62)
print(f" 결과: {PASS} PASS / {FAIL} FAIL")
sys.exit(0 if FAIL == 0 else 1)
