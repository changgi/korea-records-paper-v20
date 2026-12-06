# CLAUDE.md — SCI 논문 v20 프로젝트 헌법

> 이 파일은 Claude Code가 모든 세션 시작 시 자동으로 읽는 프로젝트 컨텍스트다.
> **여기 적힌 정본 수치와 규칙은 어떤 수정 작업에서도 침해될 수 없다.**

## 프로젝트 정체

- 논문: "An AI-based Systematic Methodology for Discovering and Semantically
  Extracting Korea-related Records from Foreign Archives"
- 저자: 송창기 (국가기록원 기록관리교육센터, [contact redacted])
- 상태: **v20 — 11차 검증·보완 완료** (수치감사→도면OCR→인용교차→DOI전수→외부실재→심사방어).
  검증 이력 전문: `docs/v20_변경안내.md` (14개 섹션). 남은 작업: `docs/투고_최종_체크리스트.md` §B.
- 사용자 선호: **한국어 응답, 긴 코드는 파트 분할**, 서명 "Soli Deo Gloria"

## 디렉토리 맵

| 경로 | 내용 | 규칙 |
|---|---|---|
| `repo/` | GitHub 공개용 korea-records-keywords v1.0.0 | **git init·push 대상.** 수정 후 반드시 `python repo/scripts/verify_counts.py` → 15/15 PASS |
| `submission/` | 논문 v20 + 투고 부속 7종 (docx/png) | docx 수정 시 아래 "docx 편집 규약" 준수 |
| `docs/` | 체크리스트·변경안내·변환가이드·인수인계 | 모든 수정은 변경안내에 이력 추가 |
| `scripts/` | stale_scan.py (구수치 잔존 스캐너) | docx 수정 후 실행 습관화 |

## 정본 수치 (THE CANON — 전 파일이 이와 정합해야 함)

```
공통 22그룹: 등재 412 / 중복제거 403      NARA 8그룹: 140 / 136 (합산 529)
RG 교차: 28 RG × 63 쿼리                  TNA: 14레이어, 1,222(합계)/1,210(고유, 중첩12=T-12↔T-13 구조적)
총계: 602 → 1,824 → +119 = 1,943 (44그룹)
Recall 93.0% (40/43, CI 81.4–97.6)        Precision 93.3% (28/30, CI 78.7–98.2), F1 0.931
AM 승격률 93.0% (199/214, CI 88.8–95.7)   ↔ 감사 정확도 93.3% (28/30) — 두 층위, 절대 혼용 금지
86× / USD 265 per 10K (건당 0.0265, LLM 단가 0.02) / 2.3× (하한 추정)
n=43 = Cumings 11 + MacDonald 12 + Farrar-Hockley 6 + Shaw 8 + DBPO 3 + Park 2 + Jung 1
```

## 확정 사실 (11차 검증으로 못박음 — 되돌리기 금지)

- WO 281 = "War Office: British Commonwealth Division of United Nations Force: War Diaries, Korean War"
- FO 953 = Information **Policy** Dept (IRD 아님; IRD = FO 1110·FO 975)
- FO 371 이중코드: 1906–19년 한국파일은 中Code10·日Code23 하위 / 1920년 이후 FK1015(정치)·FK1661(선전)
- DBPO Series II Vol. IV 편자 = **H. J. Yasamee** & K. A. Hamilton, "Korea, June 1950 – April 1951"
- Shaw 1999 DOI = 10.1177/00220094990340020**6** / Yeo 2007 = American Archivist 70(2), 315–343
- Wang GPT-NER = arXiv:2304.10428 (EMNLP 게재 아님) / Zhang(2024) 인용 = 가공, 삭제됨 → Xie, La Mela & Tell(2025) 대체
- 과기정통부(2024) = 「국가 AI전략 정책방향」 / HO 45/25583·25821 = TNA Discovery 실재 확인
- Bentham(Causer 2018) = 검수·승인 4,364건 (2012.10–2014.6)

## 절대 규칙

1. **수치 하나를 바꾸면 연쇄를 추적하라.** (예: RG 63 변경 → 602→1,824→119 연쇄 + 그림 3 + B-1 캡션 + kw 모듈)
   수정 후 `python scripts/stale_scan.py submission/논문_v20_키워드전수공개.docx` + `python repo/scripts/verify_counts.py` 필수.
2. **가공 인용 절대 금지.** 새 인용은 반드시 DOI/Crossref/실물 카탈로그로 실재 검증 후 삽입. 인용↔참고문헌 양방향 유지.
3. **docx 편집 규약 (python-docx):** 단락 텍스트 교체는
   `p.runs[0].text = p.text.replace(old, new); for r in p.runs[1:]: r.text = ''`
   패턴만 사용 (run 분절로 인한 부분 매칭 실패 방지). 표 셀은 전 단락 run 클리어 후 첫 run에 기입.
   Word에서 최종 열람 확인(Windows 로컬이므로 가능).
4. **repo/ 수정 시**: verify_counts 15/15 + `python repo/keywords/keywords_tna.py`(1,222/1,210) + 패키지 임포트 스모크 3종 통과 후 커밋.
5. **두 층위 지표 혼용 금지**: 초록·본문의 AM은 승격률 93.0%(199/214)가 정본. 93.3%는 Precision 또는 30건 감사 문맥에서만.
6. 변경은 `docs/v20_변경안내.md`에 섹션 추가로 기록 (15번부터).

## 표준 워크플로우

- **DOI 기입** (`Zenodo 발급 후`): submission의 논문 DAS·Reproducibility·repo/CITATION.cff의 `[xxxx]`/`[user]` 치환 → stale_scan → 커밋.
- **Response Letter 작성** (`심사평 수신 시`): docs/투고_최종_체크리스트.md §D 수치 카드 + 논문 7.2절(타당도 4분류)·6.4절(삼각화)·7.2.4(iv)(베이스라인 방어)를 답변 골격으로.
- **Stage 2 파이프라인 공개**: 로컬 원본(2,868 LOC)을 새 `pipeline/` 폴더로 → 정본 수치와 실측 대조 → 별도 저장소 korean-archives-discovery.
- **저널 전환**: `docs/학술지별_변환가이드.md` — Archival Science=Chicago, DSH=Harvard.

## 환경 메모

- 사용자: Windows 11. 경로에 한글 파일명 존재 — PowerShell에서 UTF-8 (`chcp 65001`) 권장.
- python-docx 필요: `pip install python-docx lxml`
- repo/는 표준 라이브러리만 (의존성 0 유지가 공개 저장소의 셀링 포인트 — 새 의존성 추가 금지).

Soli Deo Gloria.
