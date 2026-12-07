# Korea-Records Discovery Keywords — 해외 아카이브 한국 관련 기록 발굴 키워드 프레임워크

> Companion repository for the paper
> **"An AI-based Systematic Methodology for Discovering and Semantically Extracting Korea-related Records from Foreign Archives"**
> (National Archives of Korea, Records Management Education Center)

[![Verify Counts](https://img.shields.io/badge/verify__counts-15%2F15%20PASS-brightgreen)](scripts/verify_counts.py)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue)]()
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow)]()

---

## 개요 (Overview)

미국 NARA와 영국 TNA에 산재한 한국 관련 기록을 체계적으로 발굴하기 위한
**계층적 키워드 프레임워크(총 44개 그룹, 1,943개 항목)**의 정적 모듈 전수 공개본입니다.
논문 3장(설계 근거)과 부록 B(전수 목록)에 대응합니다.

This repository publishes the complete static keyword framework (44 groups,
1,943 entries) described in Section 3 and Appendix B of the paper — a
hierarchical vocabulary system for discovering Korea-related records
scattered across the U.S. National Archives (NARA) and the U.K. National
Archives (TNA).

| 모듈 | 논문 대응 | 내용 | 규모 |
|---|---|---|---|
| `keywords/keywords_common.py` | §3.3 / 표 B-1 계열 | 아카이브 중립 공통 어휘 22그룹 | 원본 412 / 중복 제거 **403** |
| `keywords/keywords_nara.py` | §3.4 / 부록 B-2 | NARA 전용 7그룹+온라인 우선, RG 28 교차 매핑 | 원본 140 / 중복 제거 **136** + 교차 쿼리 **63** |
| `keywords/keywords_tna.py` | §3.5 / 부록 B-3 | TNA 14개 전략 레이어 + 쿼리 생성기(참조 구현) | 생성 쿼리 **1,222** (인접 확장 반경 15) |
| `scripts/verify_counts.py` | 부록 B-4 | 논문 정본 수치 자동 검증 | 15개 assert |

**산식** (Appendix B-4): 403 + 136 + 63 = 정적 **602** → +1,222 = **1,824**
→ + 운영 학습분(learned/custom) 119 = **1,943** (논문 ERD `KEYWORD` 엔티티 보고치)

> TNA 1,222는 **레이어별 합계** 기준입니다 (고유 1,210 — T-12 인용 시드가
> T-13 인접-확장 반경-0에 구조적으로 재등장하는 의도적 중첩 12건 포함;
> 실행 단계에서 수집기가 dedup). `verify_counts.py`가 두 값을 모두 검증합니다.

---

## 빠른 시작 (Quick Start)

```bash
git clone https://github.com/changgi/korea-records-paper-v20.git
cd korea-records-paper-v20/repo

# 논문 수치 재현 검증 — 15/15 PASS 확인
python scripts/verify_counts.py

# TNA 쿼리 1,222건 생성 (레이어별 분포 출력)
python keywords/keywords_tna.py
```

```python
# 라이브러리로 사용
import sys; sys.path.insert(0, "keywords")
from keywords_common import COMMON_GROUPS      # 22 groups
from keywords_nara import RG_MAP               # 28 Record Groups × keywords
from keywords_tna import generate              # → [(layer_id, type, [queries])]

for layer_id, strategy_type, queries in generate():
    print(layer_id, strategy_type, len(queries))
```

의존성 없음 — **표준 라이브러리만** 사용합니다 (Python 3.10+).

---

## 설계 원리 (Design Rationale — 논문 §3 요약)

- **3차원 편성** (§3.3.1): 각 공통 그룹은 *언어적 변이*(Corea/Chosen/Fusan…),
  *분류학적*(RG·시리즈 구조), *기술 관행*(당대 카탈로그 어휘) 차원 중 하나에 속합니다.
- **분리와 공유** (§3.1.1): 아카이브 중립층(공통)과 기관 특화층(NARA/TNA)의 분리로
  제3의 아카이브 확장 시 공통층을 그대로 재사용합니다.
- **RG 교차 정밀 검색** (§3.4, 그림 3): 28개 Record Group × 차등 배정 키워드(평균 2.25)
  = 63개 결합 쿼리 — 정밀도가 보장된 부분집합 내 검색으로 Precision 90%+ 유지.
- **FO 371 이중 코드 체계** (§3.5): 1906–1919년 한국 파일은 중국 Code 10·일본 Code 23
  아래 분류(분류의 정치), 1920년 이후는 FK 등록코드(FK1015 정치, FK1661 선전) —
  T-04 레이어는 두 체계를 병용합니다.
- **인용 역추적** (T-12/T-13): Farrar-Hockley 공간사·DBPO(Yasamee & Hamilton 1991)가
  인용한 참조코드를 시드로 인접 piece를 순회(Adaptive Mining 입력).

## 검증 상태 (Verification Status)

본 저장소의 수치는 논문 v20 기준 **8차 검증**(수치·논리 감사, Wilson CI 재계산,
도면 OCR 전수, 인용-참고문헌 양방향 교차, DOI 13건 전수 실검, 아카이브 시리즈명
TNA Discovery 대조)을 통과한 정본과 일치하며, `scripts/verify_counts.py`가
이를 언제든 기계적으로 재확인합니다.

## 저장소에 없는 것 (What is NOT here — honesty note)

논문의 수집 파이프라인 본체(2,868 LOC), 준거 데이터 `validation_43.json`,
`EXTRACTION_LOG`는 운영 원본으로 별도 공개 예정입니다 — `data/README.md` 참조.
`keywords_tna.py`의 생성기는 논문 규칙의 **참조 구현(reference implementation)**입니다.

## 인용 (Citation)

`CITATION.cff` 참조. 논문 게재 확정 후 DOI가 갱신됩니다. Zenodo 릴리스용 메타데이터는 `.zenodo.json`에 있습니다.

## License

MIT © 2026 Song, Chang-Gi (송창기) — National Archives of Korea.

*Soli Deo Gloria.*
