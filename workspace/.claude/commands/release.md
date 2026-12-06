GitHub/Zenodo 공개 절차를 진행하라 ($ARGUMENTS = GitHub 계정명):
1. repo/ 에서 README.md 의 `<YOUR-ID>` 와 Reproducibility 문서의 `[user]` 를 $ARGUMENTS 로 치환
2. /verify 를 먼저 통과시켜라
3. `cd repo && git init && git add -A && git commit -m "v1.0.0: keyword framework (paper v20 canon)"` 후 사용자에게 `git remote add` + push 명령을 안내
4. push 후 사용자가 해야 할 일을 순서대로 출력: Actions 녹색 확인 → Zenodo 연동 → Release v1.0.0 → DOI 수신
5. DOI를 받으면 submission/ 논문 DAS·Reproducibility_Package·repo/CITATION.cff 의 [xxxx] 를 일괄 치환하고 /sync-check 로 마무리
