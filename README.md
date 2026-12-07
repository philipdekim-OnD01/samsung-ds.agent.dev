# Claude Code 실전 활용 — AI Agent·RAG·MCP 개발

[웹에서 학습하기](https://philipdekim-ond01.github.io/samsung-ds.agent.dev/) · [전체 ZIP 다운로드](https://github.com/philipdekim-OnD01/samsung-ds.agent.dev/archive/refs/heads/main.zip) · [독학 실습 안내](docs/labs/README.md)

## 학습 순서

- [시작하기 · 설치와 실습 환경](docs/s0.html) — 16장
- [Claude Code 명령어와 작업 흐름](docs/s9.html) — 37장
- [AI Agent와 Context Window](docs/s1.html) — 49장
- [RAG 기초 · 청킹과 검색](docs/s2.html) — 44장
- [Advanced RAG · 검색 품질 개선](docs/s3.html) — 40장
- [Tool Calling · 도구와 실행 권한](docs/s4.html) — 48장
- [MCP · 외부 도구와 검색 연결](docs/s5.html) — 43장
- [Multi-Agent · 판정과 조사](docs/s6.html) — 43장
- [나만의 AI 프로젝트 설계](docs/s7.html) — 42장
- [프로젝트 검증과 문서화](docs/s8.html) — 11장

기존 원본 앱과 PDF는 저장소에 없으므로 별도 독학용 예제와 가상 데이터를 추가했습니다. 실제 API, MCP 서버, 벡터 임베딩은 구현하지 않은 출발점입니다.

## 재빌드

기존 Python 생성 소스는 변경 이력과 출처 보존을 위해 유지합니다. 반드시 두 명령을 순서대로 실행합니다.

```sh
python3 src/build.py
node src/renew.mjs
```

원본: [TunaLee/samsung-ds](https://github.com/TunaLee/samsung-ds). 원저작자를 존중하며 사용·배포 전에 원본 라이선스와 공개 권한을 확인하세요.
