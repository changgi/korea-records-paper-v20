정본 수치 정합 전수 스캔을 실행하라:
1. `python scripts/stale_scan.py submission/논문_v20_키워드전수공개.docx`
2. submission/ 의 나머지 docx 전부에 대해서도 동일 실행
3. 검출된 항목을 CLAUDE.md "정본 수치"·"확정 사실"과 대조해 실탐/오탐을 개별 판정하라 (문맥 확인 없이 일괄 치환 금지 — 예: 93.3은 Precision 문맥이면 정당)
4. 실탐만 docx 편집 규약(CLAUDE.md 규칙 3)으로 정정하고, docs/v20_변경안내.md 에 이력을 추가하라
