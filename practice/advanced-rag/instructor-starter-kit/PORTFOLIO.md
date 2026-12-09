# My Safety RAG Portfolio



## Chapter 01 — Basic RAG baseline



- 서비스 목적과 대상 사용자: 작업자와 안전관리자가 산업안전 질문의 관련 문서와 페이지를 찾도록 돕는 교육용 도구.

- 전체 아키텍처와 오늘 확인한 흐름: React → FastAPI → LangGraph → 개인 PostgreSQL 벡터 검색 → 모델 답변. MOCK 요청과 개인 DB의 합성 조각 저장·검색·롤백을 확인했다.

- 직접 수정한 기능 및 파일: `src.jsx`에서 제목을 `My Safety AI Assistant`로 바꾸고, 검색 후보의 문서명·페이지와 빈 목록 안내를 추가했다. `vite.config.js`에서 로컬 API 프록시 포트를 8000으로 맞췄다.

- 데이터셋 버전 / 모델 / 임베딩 / Top-K: 오프라인 `fixture-v1`은 Top-3. LIVE 코드 설정은 `gpt-6-luna`, `text-embedding-3-small`(1536차원), Top-4이며 실제 LIVE 사용은 미검증.

- 실제 측정한 지표와 한계: 로컬 MOCK API 응답 시간 중앙값 약 0.015초(5회). MOCK 화면에서 HTTP 200, 빈 검색 후보 안내, 기존 JSON 출력을 확인했다. 실제 PDF 적재, LIVE 출처 표시, LIVE 응답 시간·비용·Trace는 `NOT_RUN`.

- 테스트 / 빌드 결과: 개인 DB용 수정본 회귀 테스트 350개 통과. 오프라인 평가 5/5, 단위 테스트 7/7 통과. React 빌드 성공(마지막 414ms).

- Preview URL: `NOT_RUN`.

- 다음 Chapter에서 개선할 점: 승인된 실제 문서를 적재하고, 화면에 나온 후보의 문서명과 페이지를 원본과 대조한다.

