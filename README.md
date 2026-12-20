# SCI 논문 v20 — 해외 기록 발굴 방법론 · 정본 수치와 재현 저장소

해외 소장 한국 기록을 찾는 **AI 기반 체계적 방법론** 논문(103쪽, v20)의 투고 패키지와 재현 저장소입니다.

> 수치 하나를 바꾸면 연쇄를 추적한다.

- 라이브 사이트: <https://korea-records-paper-v20.archives.ai.kr/>
- 언어: 상단 **KO / EN** 토글 — 선택은 `?lang=`·`localStorage`로 유지되고, 영문 화면은 UI·수치표·안내·패키지 파일명까지 바뀝니다
- 자료: **통합 자료 패키지(.zip)** — `00-안내.txt` + 논문 요약 `.doc` + 정본 수치 15항·투고 부속·저장소 구성 CSV, 브라우저 안에서 생성(store, UTF-8) · 외부 전송 0B
- 논문: *An AI-based Systematic Methodology for Discovering and Semantically Extracting Korea-related Records from Foreign Archives*
- 재현 저장소: `repo/` — `korea-records-keywords v1.0.0` (표준 라이브러리만, 의존성 0)
- 자동 검증: `./verify.sh` — 정본 수치 15항 + TNA 1,222/1,210 + 패키지 임포트 + 구수치 스캔 + 문서 정합성 (2026-12-07 재확인, 15 PASS / 0 FAIL)

## 정본 수치

```
공통 22그룹: 등재 412 / 중복제거 403      NARA 8그룹: 140 / 136 (합산 529)
RG 교차: 28 RG × 63 쿼리                  TNA: 14레이어 1,222(합계) / 1,210(고유)
총계: 602 → 1,824 → +119 = 1,943 (44그룹)
Recall 93.0% (40/43, CI 81.4–97.6)        Precision 93.3% (28/30, CI 78.7–98.2), F1 0.931
AM 승격률 93.0% (199/214) ↔ 감사 정확도 93.3% (28/30) — 두 층위, 혼용 금지
86× / USD 265 per 10K (건당 0.0265) / 2.3× (하한 추정)
```

## 왜 코드로 세는가

논문에서 가장 위험한 것은 틀린 주장이 아니라 서로 다른 숫자입니다.
키워드 한 줄을 고치면 그룹 합계·중복 제거·교차 결합·총계·그림 캡션·부록 표가 한꺼번에 흔들립니다.
그래서 문서에 숫자를 적어 두는 대신, 생성기 코드에서 다시 세게 했습니다.

```
      ─┬─ 공통 403 + NARA 136 + RG 63 = 602
      ├─ + TNA 1,222 = 1,824
      └─ + 학습분 119 = 1,943 (44그룹)
```

## 구조

| 경로 | 내용 |
|---|---|
| `docs/index.html` | 전시형 안내 페이지 (GitHub Pages) |
| `docs/paper/` | 논문 DOCX + 투고 부속 7종 (Title Page·Cover Letter·Highlights·Graphical Abstract·References·Reproducibility·Response Letter) |
| `repo/` | 공개 재현 저장소 `korea-records-keywords v1.0.0` (`.zenodo.json` 포함) |
| `verify.sh` | 재현성 검증 5단계를 한 번에 (정본 수치·생성기·임포트·구수치 스캔·문서 정합성) |
| `ci/github-actions-verify.yml` | 이 저장소 루트용 GitHub Actions 정의 — `.github/workflows/`로 복사하면 push마다 돕니다 |
| `workspace/CLAUDE.md` | 프로젝트 헌법 — 정본 수치·확정 사실 12·절대 규칙 6 |
| `workspace/.claude/commands/` | `/verify` · `/sync-check` · `/release` |
| `workspace/scripts/stale_scan.py` | 구수치·구표기 잔존 스캐너 (패턴 15종) |
| `workspace/scripts/check_docs.py` | 사이트·재현 저장소 문서 정합성 (KO/EN 키·부속 링크·파일 수·검증 표기) |
| `workspace/docs/` | 변경안내(전체 검증 이력 15섹션) · 투고 체크리스트 · 학술지별 변환가이드 · 세션 인수인계 |

## 열두 번의 보완

| 회차 | 겨냥한 사각지대 |
|---|---|
| 01–03 | 부록 B 신설 · 3장 이론 심화 · 수치 정합 |
| 04–05 | 전면 수치·논리 감사 · TNA 참조 구현 완성 |
| 06 | 시각 요소 정밀 검수 (레이아웃 무결성) |
| 07 | 도면 20장 OCR 전수 스캔 · 도면 3장 픽셀 패치 |
| 08–09 | 층위 간 교차 검증 (인용↔참고문헌 66건 · 약어표 44행) |
| 10–11 | 외부 실재 검증 (DOI·Crossref·소장 카탈로그) · 가공 인용 삭제 |
| 12 | **표 셀 사각지대** — 워크스페이스 구축 중 스캐너가 표 안의 옛 숫자 5건 검출 |

## 검증 방법

```bash
./verify.sh                                                   # 4단계 한 번에 (권장)
python repo/scripts/verify_counts.py                          # 정본 수치 15항
python repo/keywords/keywords_tna.py                          # TNA 1,222 / 고유 1,210
python workspace/scripts/check_docs.py                       # 사이트·재현 저장소 문서 정합성
python workspace/scripts/stale_scan.py docs/paper/*.docx       # 구수치 잔존 스캔 (python-docx 필요)
```

- `repo/`는 표준 라이브러리만 씁니다. `stale_scan.py`만 `.docx`를 읽어 `python-docx`가 필요합니다
  (`pip install -r workspace/requirements-dev.txt`).
- 검증 이력: 2026-12-06 15 PASS / 0 FAIL → 2026-12-07 `./verify.sh`로 재현 (15 PASS / 0 FAIL,
  구수치 스캔 2건은 연도 `1850–1990`·단계 수치 `89`로 문맥 확인된 오탑).

## 🚦 게이트 (자기시험 · 문서 수치)

`.github/workflows/verify.yml` — push·PR `main` 마다 `verify.sh` 5단계 뒤에 게이트 두 단계를 더 돌립니다.

- 게이트 자기시험 — `python3 scripts/gate_selftest.py`: `bash verify.sh` 에 결함을 넣어 실제로 멈추는지 4케이스(깨끗한 상태 1 + TNA 인접 확장 반경 변경 · 투고 부속 파일 삭제 · `repo/` 파일 수 드리프트 3)
- 문서–코드 수치 동기화 — `python3 scripts/verify_doc_sync.py --gate`: README 의 공통 키워드 중복 제거 **403** · 정적 합계 **602** · 총계 **1,943**을 생성기 코드 실물과 대조

## 아직 사람이 정해야 하는 것

- **ORCID** — Title Page 기입 자리
- **DOI** — GitHub 공개 → Zenodo Release 후 논문 DAS·Reproducibility·CITATION.cff에 기입
- **NARA 사진 1건** (`80-G-668791`) — 시리즈·유사 사진 정합까지만 확인, 개별 번호 미확정

## 공개 범위

- 투고 패키지의 **연락처 이메일은 마스킹**했습니다(원본은 비공개 보관). 그 밖의 개인정보·토큰·키는 포함되지 않았습니다.
- `repo/`는 데이터 파일을 포함하지 않습니다(용량·재배포 조건). `data/README.md`에 출처와 재현 방법을 적었습니다.

## 인용

`repo/CITATION.cff` 참조. Soli Deo Gloria.

© 2026 송창기 · 국가기록원 기록관리교육센터
