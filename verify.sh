#!/usr/bin/env bash
# verify.sh — 논문 v20 재현성 검증을 한 번에 돌린다.
#
#   ./verify.sh            정본 수치 15항 + TNA 1,222 + 패키지 임포트 + 구수치 스캔
#   ./verify.sh --strict   구수치 스캔에서 '문맥확인' 대기 항목도 실패로 본다
#
# repo/ 는 표준 라이브러리만 쓴다(의존성 0). workspace/scripts/stale_scan.py 는
# .docx 를 읽으므로 python-docx 가 필요하다(workspace/requirements-dev.txt).
set -u
cd "$(dirname "$0")"

fail=0
line() { printf '%s\n' "────────────────────────────────────────────────────────────"; }

line
echo "1/5  정본 수치 15항  (repo/scripts/verify_counts.py)"
line
python3 repo/scripts/verify_counts.py || fail=1

line
echo "2/5  TNA 쿼리 생성기  (1,222 / 고유 1,210)"
line
python3 repo/keywords/keywords_tna.py | tail -6 || fail=1

line
echo "3/5  패키지 임포트 스모크"
line
python3 -c "import sys; sys.path.insert(0,'repo'); import keywords; n=sum(len(q) for _,_,q in keywords.generate_tna_queries()); assert n==1222, n; print('  ✓ import keywords · TNA', n)" || fail=1

line
echo "4/5  구수치 잔존 스캔  (docs/paper/*.docx)"
line
if python3 -c "import docx" 2>/dev/null; then
  scan=$(python3 workspace/scripts/stale_scan.py docs/paper/*.docx)
  printf '%s\n' "$scan" | grep -v '무결 ✓' | grep -v '^$' || true
  pending=$(printf '%s\n' "$scan" | grep -c '문맥확인' || true)
  if [ "${1:-}" = "--strict" ] && [ "$pending" -gt 0 ]; then
    echo "  ✗ 문맥확인 대기 ${pending}건 (--strict)"
    fail=1
  fi
else
  echo "  · python-docx 없음 — 건너뜀 (pip install -r workspace/requirements-dev.txt)"
fi

line
echo "5/5  문서 정합성  (사이트 i18n · 부속 링크 · 저장소 파일 수)"
line
python3 workspace/scripts/check_docs.py || fail=1

line
if [ "$fail" -eq 0 ]; then
  echo "결과: PASS — 정본 수치·생성기·임포트·문서가 모두 기대값과 일치"
else
  echo "결과: FAIL — 위 로그를 확인하십시오"
fi
exit "$fail"
