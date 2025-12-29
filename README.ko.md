# 뉴스 분석 챗봇

이 프로젝트는 주어진 URL의 뉴스 기사를 요약하고 감성 분석을 수행하는 웹 기반 챗봇입니다. Python 기반의 FastAPI 백엔드와 React 프론트엔드로 구성되어 있습니다.

## 기술 스택

-   **백엔드**:
    -   Python 3.10+
    -   FastAPI
    -   Uvicorn
    -   Hugging Face Transformers (요약 및 감성 분석)
    -   Newspaper3k (기사 스크래핑)
    -   KoNLPy (한국어 자연어 처리)
-   **프론트엔드**:
    -   React (TypeScript 사용)
    -   HTML/CSS

## 프로젝트 구조

```
/
|-- backend/
|   |-- app/
|   |   |-- main.py         # FastAPI 앱 및 엔드포인트
|   |   |-- models.py       # Pydantic 데이터 모델
|   |   |-- services/
|   |       |-- nlp_service.py # 핵심 NLP 로직
|   |-- requirements.txt    # Python 의존성
|   |-- venv/               # Python 가상 환경
|
|-- frontend/
|   |-- public/
|   |   |-- index.html      # 메인 HTML 파일
|   |-- src/
|   |   |-- App.tsx         # 메인 React 컴포넌트
|   |   |-- Chat.css        # 챗 UI 스타일
|   |   |-- index.tsx       # React 진입점
|   |-- package.json        # Node.js 의존성
|
|-- README.md               # 이 파일
```

## 설정 및 설치

### 백엔드

1.  **백엔드 디렉토리로 이동:**
    ```bash
    cd backend
    ```

2.  **가상 환경 생성 및 활성화:**
    ```bash
    # 가상 환경 생성 (아직 없는 경우)
    python -m venv venv

    # 가상 환경 활성화
    # Windows
    .\venv\Scripts\activate
    # macOS/Linux
    source venv/bin/activate
    ```

3.  **필요한 Python 패키지 설치:**
    ```bash
    pip install -r requirements.txt
    ```

### 프론트엔드

1.  **프론트엔드 디렉토리로 이동:**
    ```bash
    cd frontend
    ```

2.  **필요한 Node.js 패키지 설치:**
    ```bash
    npm install
    ```

## 애플리케이션 실행 방법

백엔드와 프론트엔드를 위해 각각 하나씩, 총 두 개의 터미널을 열어야 합니다.

### 1. 백엔드 서버 실행

-   첫 번째 터미널에서 `backend` 디렉토리로 이동한 후 다음을 실행합니다:
    ```bash
    uvicorn app.main:app --reload
    ```
-   백엔드 서버가 `http://127.0.0.1:8000`에서 시작됩니다.
-   **참고**: 처음 실행 시 NLP 모델을 다운로드하며, 몇 분 정도 소요될 수 있고 상당한 메모리를 사용할 수 있습니다.

### 2. 프론트엔드 애플리케이션 실행

-   두 번째 터미널에서 `frontend` 디렉토리로 이동한 후 다음을 실행합니다:
    ```bash
    npm start
    ```
-   React 개발 서버가 시작되고 브라우저가 자동으로 `http://localhost:3000`으로 열립니다.

### 3. 챗봇 사용하기

-   브라우저에서 `http://localhost:3000`을 엽니다.
-   입력 상자에 한국어 뉴스 기사 URL을 붙여넣고 Enter 키를 누르거나 보내기 버튼을 클릭합니다.
-   챗봇이 기사 요약 및 감성 분석 결과를 표시합니다.
