# Claude Code 독학 실습

원본 rag-sim, agent-sim, line-sim 앱과 PDF는 저장소에 없습니다. 별도로 만든 가상 반도체 데이터 기반 최소 예제입니다. Python 3.8 이상, 표준 라이브러리만 필요합니다. API 키 없이 실행할 수 있습니다.

```sh
git clone https://github.com/philipdekim-OnD01/samsung-ds.agent.dev.git
cd samsung-ds.agent.dev/docs/labs
python3 study.py selftest
python3 study.py search "etch pressure" --method bm25
python3 study.py search "etch pressure" --method hybrid
python3 study.py tool LOT-002
python3 study.py factory
```

Windows에서는 python 명령을 사용하세요. Claude Code는 [공식 문서](https://code.claude.com/docs/)에 따라 설치하고 claude --version으로 확인 후 이 폴더에서 claude를 실행합니다. Claude Code 이용 요금·권한은 별도입니다.

| 주제 | Claude Code에 입력할 요청 |
|---|---|
| 기본 | study.py와 materials.json의 구조와 테스트를 설명해줘. 먼저 변경하지 마. |
| RAG | BM25 계산식을 설명하고 검색 근거 ID와 검색 실패 처리를 추가해줘. |
| Advanced RAG | lexical 검색과 임베딩 검색의 차이를 설명하고 RRF 결합 계획과 테스트를 제안해줘. |
| Tool Calling | lot_lookup의 JSON 스키마와 허용 목록을 설계하고 잘못된 입력을 검증해줘. |
| MCP | search와 lot_lookup을 읽기 전용 MCP 도구로 연결하는 계획을 공식 SDK 문서 기준으로 작성해줘. |
| Multi-Agent | 판정과 조사 역할을 분리하고 중지 조건과 승인 지점을 설계해줘. |
| 프로젝트 | 목적·입력·출력·실패 사례를 README에 기록하고 실제 테스트를 실행해줘. |

hybrid는 단어 겹침과 BM25를 단순 결합한 것으로 벡터 기반 하이브리드 검색이 아닙니다. 도구 및 생산라인 판단도 규칙 기반 모의 실행이며 실제 LLM 호출이나 MCP 서버는 아직 구현하지 않았습니다. 모든 데이터 및 임계값은 가상이며 실제 공정 판단에 사용하지 마세요. API 키, 내부 정보, 개인정보를 커밋하거나 외부 AI에 입력하지 마세요.
