저장소 무결성 전체 검증을 실행하라:
1. `python repo/scripts/verify_counts.py` — 15/15 PASS 확인
2. `python repo/keywords/keywords_tna.py` — 합계 1,222 / 고유 1,210 확인
3. 패키지 임포트 스모크: `python -c "import sys; sys.path.insert(0,'repo'); import keywords; assert sum(len(q) for _,_,q in keywords.generate_tna_queries())==1222; print('OK')"`
하나라도 실패하면 원인을 진단하고 CLAUDE.md 정본 수치와 대조해 보고하라. 절대 정본 수치 쪽을 코드에 맞춰 바꾸지 마라.
