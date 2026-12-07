# data/ — 준거 데이터 안내

이 디렉토리는 논문 Data Availability Statement의 다음 자산이 배치될 위치입니다.
운영 원본에서 복사해 넣으십시오. 저장소 루트 `.gitignore`가 아래 두 경로를 **기본으로 제외**하므로
(운영 JSON·로그의 실수 공개 방지), 공개를 결정한 파일은 `.gitignore`에서 해당 줄을 지운 뒤 추가합니다.

| 파일 | 내용 | 논문 대응 | `.gitignore` |
|---|---|---|---|
| `validation_43.json` | 인용 역추적 준거 43건 (Cumings 11 · MacDonald 12 · Farrar-Hockley 6 · Shaw 8 · Yasamee & Hamilton 3 · Park 2 · Jung 1) | §4.4, n=43 | 기본 제외 |
| `EXTRACTION_LOG/` | 의미 추출 영구 기록 (재현 가능성 3요건) | §7.4.3 | 기본 제외 |

수집 파이프라인 본체(2,868 LOC)는 별도 저장소/릴리스로 공개 예정입니다.

## 재현 확인

데이터 없이도 `verify_counts.py`와 `keywords_tna.py`는 그대로 돌아갑니다
(정본 수치 15항은 코드에 정의된 키워드 모듈에서 다시 셉니다).
