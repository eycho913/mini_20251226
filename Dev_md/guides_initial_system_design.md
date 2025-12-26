# 가이드: 초기 시스템 설계 (웹/앱)

본 문서는 파이썬 기반 뉴스 요약 및 감성 분석 프로그램(웹/앱) 개발을 위한 초기 시스템 설계 보고서입니다.

## 1. 프로젝트 개요
### 1.1 개발 목적
본 프로젝트는 온라인 뉴스 데이터를 자동으로 수집하여 핵심 내용 요약 및 기사의 감성(긍정/부정/중립) 분석을 수행하고, 그 결과를 웹 또는 앱 형태로 사용자에게 제공하는 것을 목표로 한다. 이를 통해 사용자는 많은 뉴스 중 핵심 정보만 빠르게 파악할 수 있으며, 여론의 분위기 및 뉴스 성향을 직관적으로 이해할 수 있다.

### 1.2 주요 기능 요약
| 기능     | 설명                               |
| :------- | :--------------------------------- |
| 뉴스 수집  | 뉴스 API 또는 크롤링을 통한 기사 수집   |
| 전처리   | 불필요한 문자 제거, 형태소 분석         |
| 뉴스 요약  | 추출/생성 기반 요약                  |
| 감성 분석  | 긍정·부정·중립 분류                  |
| 결과 시각화 | 웹 UI, 차트, 리스트                  |
| 검색/필터  | 키워드, 날짜, 감성 기준                |

## 2. 전체 시스템 아키텍처
```
[ 사용자(Web/App) ]
        ↓
[ Frontend (React / Flutter) ]
        ↓ REST API
[ Backend (FastAPI / Flask) ]
        ↓
[ NLP 처리 모듈 ]
  ├─ 뉴스 수집
  ├─ 전처리
  ├─ 요약
  └─ 감성 분석
        ↓
[ Database (PostgreSQL / MongoDB) ]
```

## 3. 기술 스택 선정
### 3.1 Backend
| 항목       | 기술                             |
| :--------- | :------------------------------- |
| 언어       | Python 3.10+                     |
| 웹 프레임워크 | FastAPI (비동기, 문서 자동화)      |
| API 통신   | RESTful API                      |
| 인증       | JWT (선택)                       |

### 3.2 NLP / AI 라이브러리
| 목적       | 라이브러리                         |
| :--------- | :------------------------------- |
| 뉴스 수집  | requests, BeautifulSoup, newspaper3k |
| 형태소 분석 | KoNLPy (Okt, Mecab)              |
| 요약       | transformers (BART, T5), sumy    |
| 감성 분석  | HuggingFace Transformers         |
| 토큰화     | nltk, sentencepiece              |

### 3.3 Frontend
| 플랫폼 | 기술                      |
| :----- | :------------------------ |
| 웹     | React + Axios             |
| 앱     | Flutter (선택)            |
| 시각화  | Chart.js, Recharts        |

### 3.4 데이터베이스
| 용도       | 기술                     |
| :--------- | :----------------------- |
| 뉴스 데이터 | MongoDB (문서형)         |
| 사용자 데이터 | PostgreSQL               |
| 캐시       | Redis                    |

## 4. 주요 기능별 상세 설계
### 4.1 뉴스 수집 모듈
-   **수집 방식**: 뉴스 API 사용 (Naver News API, NewsAPI.org), 웹 크롤링 (BeautifulSoup, newspaper3k)
    ```python
    from newspaper import Article
    article = Article(url, language='ko')
    article.download()
    article.parse()
    text = article.text
    ```

### 4.2 텍스트 전처리
-   **처리 단계**: HTML 태그 제거, 특수문자/이모지 제거, 불용어 제거, 형태소 분석
    ```python
    from konlpy.tag import Okt
    okt = Okt()
    tokens = okt.morphs(text, stem=True)
    ```

### 4.3 뉴스 요약 기능
-   **① 추출 기반 요약**: 핵심 문장 점수화 (TF-IDF), 빠르고 가벼움
    ```python
    from sumy.summarizers.text_rank import TextRankSummarizer
    ```
-   **② 생성 기반 요약 (딥러닝)**: BART / T5, 자연스러운 문장
    ```python
    from transformers import pipeline
    summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
    summary = summarizer(text, max_length=120)
    ```

### 4.4 감성 분석 기능
-   **감성 분류**: 긍정 / 부정 / 중립, 확률 기반 결과 제공
    ```python
    sentiment = pipeline(
        "sentiment-analysis",
        model="nlptown/bert-base-multilingual-uncased-sentiment"
    )
    result = sentiment(text)
    ```

## 5. API 설계 예시
### 뉴스 분석 요청
`POST /api/news/analyze`
```json
{
  "url": "https://news.example.com/article"
}
```
### 응답
```json
{
  "title": "기사 제목",
  "summary": "요약된 뉴스 내용",
  "sentiment": "positive",
  "score": 0.87
}
```

## 6. 데이터베이스 설계
### News 컬렉션 (MongoDB)
```json
{
  "title": "string",
  "content": "string",
  "summary": "string",
  "sentiment": "positive",
  "created_at": "datetime"
}
```

## 7. UI/UX 설계 개요
-   **주요 화면**: 뉴스 URL 입력, 분석 버튼, 요약 결과 카드, 감성 표시 (색상/이모지), 감성 통계 차트

## 8. 배포 및 운영 계획
| 항목      | 기술        |
| :-------- | :---------- |
| 컨테이너   | Docker      |
| 서버      | AWS EC2     |
| 모델 서빙  | FastAPI     |
| CI/CD     | GitHub Actions |
| 로그      | ELK Stack   |

## 9. 확장 및 고도화 방안
-   사용자 맞춤 뉴스 추천
-   키워드 기반 트렌드 분석
-   주제별 감성 변화 시계열 분석
-   멀티 뉴스 비교 분석
-   음성 뉴스 요약 (TTS)

## 10. 기대 효과
-   뉴스 소비 시간 단축
-   여론 흐름 직관적 파악
-   AI 기반 정보 요약 서비스 경험
-   NLP·웹·AI 통합 프로젝트 포트폴리오 확보
