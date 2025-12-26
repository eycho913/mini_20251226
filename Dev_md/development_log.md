# 개발 일지 (Development Log)

이 문서는 뉴스 요약 및 감성 분석 챗봇 개발 과정에서 수행된 주요 작업들을 시간 순서대로 기록합니다.

## 2025-12-26 개발 시작

### 1. 백엔드 프로젝트 구조 설정 및 의존성 설치 (완료)
-   `backend` 및 `frontend` 디렉터리 생성: `mkdir backend frontend` (개별 실행으로 해결)
-   `backend` 디렉터리 내 가상 환경 생성: `python -m venv backend/venv`
-   `requirements.txt` 파일 생성 및 내용 추가 (FastAPI, Transformers, Newspaper3k, KoNLPy 등)
-   가상 환경에 의존성 설치: `.\venv\Scripts\pip install -r backend/requirements.txt`
-   FastAPI 앱 기본 디렉터리 및 파일 생성 (`backend/app/`, `backend/app/services/`, `backend/app/apis/`, `__init__.py` 파일들)
-   `backend/app/main.py` 파일 생성 (기본 FastAPI 앱, CORS 미들웨어 포함)
-   `backend/app/models.py` 파일 생성 (Pydantic 모델 `AnalysisRequest`, `AnalysisResponse`)
-   `backend/.env` 빈 파일 생성
-   **확인**: `uvicorn app.main:app --reload` 명령으로 백엔드 서버가 정상적으로 시작됨을 확인. (서버는 백그라운드에서 실행됨)

### 2. 뉴스 스크래핑, 요약, 감성 분석을 위한 NLP 서비스 모듈 구현 (완료)
-   `backend/app/services/nlp_service.py` 파일 생성
-   `NLPService` 클래스 구현:
    -   `__init__`: HuggingFace `transformers` 라이브러리를 사용하여 KoBART 요약 모델 (`gogamza/kobart-summarization`) 및 한국어 감성 분석 모델 (`matthewburke/korean_sentiment`) 초기화 (메모리에 한 번 로드).
    -   `_scrape_article`: `newspaper3k`를 사용하여 URL에서 기사 텍스트를 스크래핑하고 파싱.
    -   `_summarize_text`: 모델 입력 최대 길이에 맞춰 텍스트를 자르고 요약 수행.
    -   `_analyze_sentiment`: 모델 입력 최대 길이에 맞춰 텍스트를 자르고 감성 분석 수행.
    -   `analyze_article`: 스크래핑, 요약, 감성 분석을 통합하여 결과 반환. 예외 처리 포함.
-   `nlp_service` 단일 인스턴스 생성 (API에서 재사용).

### 3. NLP 서비스를 외부로 노출하는 FastAPI 엔드포인트 생성 (완료)
-   `backend/app/main.py` 파일 수정:
    -   `app.models`와 `app.services.nlp_service` 임포트.
    -   `@app.post("/api/analyze")` 엔드포인트 추가:
        -   `AnalysisRequest` Pydantic 모델을 요청 본문으로 받음.
        -   `nlp_service.analyze_article`을 호출하여 뉴스 분석 수행.
        -   분석 결과를 `AnalysisResponse` Pydantic 모델로 반환.
        -   `ValueError`, `RuntimeError`, 일반 `Exception`에 대한 `HTTPException` 처리 추가.

### 4. React 기반 프론트엔드 프로젝트 초기 설정 (완료)
-   `create-react-app` 및 `create-vite`가 대화형 프롬프트로 인해 실패하여 수동으로 프로젝트 구조 생성.
-   `frontend/package.json` 파일 생성 및 React, ReactDOM, TypeScript 및 관련 개발 의존성 추가.
-   `frontend/tsconfig.json` 파일 생성 및 TypeScript 컴파일러 설정 추가.
-   `frontend/public` 디렉터리 생성.
-   `frontend/public/index.html` 파일 생성 (기본 HTML 구조).
-   `frontend/src` 디렉터리 생성.
-   `frontend/src/index.tsx` 파일 생성 (React 애플리케이션 진입점).
-   `frontend/src/App.tsx` 파일 생성 (초기 React 루트 컴포넌트).
-   `frontend/src/index.css` 파일 생성 (기본 앱 전역 스타일).
-   `frontend` 디렉터리에서 `npm install` 명령 실행하여 모든 Node.js 의존성 설치.

### 5. React를 사용하여 챗봇 UI 컴포넌트 구현 (완료)
-   `frontend/src/Chat.css` 파일 생성 및 챗봇 UI 스타일 정의.
-   `frontend/src/App.tsx` 파일 수정:
    -   `Chat.css` 임포트.
    -   `Message` 인터페이스 정의.
    -   `useState`를 사용하여 `messages` (대화 내용) 및 `input` (입력 필드) 상태 관리.
    -   `useRef`를 사용하여 메시지 목록 자동 스크롤 기능 구현.
    -   `handleSubmit` 함수 정의 (초기에는 `setTimeout`을 사용하여 목(mock) 응답 시뮬레이션).
    -   `renderMessageContent` 함수를 사용하여 메시지 유형에 따라 내용 렌더링.
    -   기본적인 챗봇 UI 구조 (헤더, 메시지 목록, 입력 폼) 렌더링.
-   `frontend/src/index.tsx` 파일 수정:
    -   `App.tsx`에서 사용된 `Chat.css` 파일을 임포트하여 스타일이 적용되도록 설정.

### 6. 프론트엔드와 백엔드 API 연동 (완료)
-   `frontend/src/App.tsx` 파일 수정:
    -   `handleSubmit` 함수 내의 `setTimeout` 목(mock) 로직을 실제 백엔드 API 호출로 교체.
    -   `http://127.0.0.1:8000/api/analyze` 엔드포인트로 `POST` 요청을 보내고, `url`을 JSON 본문에 포함.
    -   API 응답을 처리하여 챗봇 메시지 상태 업데이트.
    -   `response.ok`를 확인하여 API 요청 실패 시 `HTTPException`에서 반환된 에러 메시지를 사용자에게 표시하도록 예외 처리.

### 7. 프로젝트 설정 및 실행 방법을 안내하는 README.md 파일 작성 (완료)
-   프로젝트 루트 디렉터리에 `README.md` 파일 생성.
-   프로젝트 개요, 기술 스택, 프로젝트 구조, 백엔드 및 프론트엔드 설정 및 실행 방법에 대한 상세 가이드라인 포함.

---
**다음 단계**: 사용자에게 애플리케이션 실행 방법 안내 및 검증 요청.
