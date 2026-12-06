# data/ — 준거 데이터 안내

이 디렉토리는 논문 Data Availability Statement의 다음 자산이 배치될 위치입니다.
운영 원본에서 복사해 넣으십시오 (`.gitignore`가 JSON·로그를 기본 제외하므로,
공개 결정 시 `.gitignore`에서 해당 줄을 삭제하십시오):

| 파일 | 내용 | 논문 대응 |
|---|---|---|
| `validation_43.json` | 인용 역추적 준거 43건 (Cumings 11 · MacDonald 12 · Farrar-Hockley 6 · Shaw 8 · Yasamee & Hamilton 3 · Park 2 · Jung 1) | §4.4, n=43 |
| `EXTRACTION_LOG/` | 의미 추출 영구 기록 (재현 가능성 3요건) | §7.4.3 |

수집 파이프라인 본체(2,868 LOC)는 별도 저장소/릴리스로 공개 예정입니다.
