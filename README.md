# Kpop Goods Data Aggregator

케이팝굿즈 관련 데이터를 수집하고 분석하여 주간 리포트를 자동 생성하는 프로젝트입니다.

## 완성된 리포트 미리보기

![완성된 PDF 리포트](assets/preview.png)

## 주요 기능

### 데이터 수집
- **다음 뉴스 크롤링**: '케이팝굿즈' 키워드로 뉴스 검색 및 최신순 정렬하여 데이터 수집
- **환율 정보 수집**: 네이버 금융에서 각국 통화별 환율 정보 크롤링
- **네이버 쇼핑 API**: 쇼핑 상품 정보 수집 (제목, 가격, 쇼핑몰명 등)

### 데이터 처리 및 리포트 생성
- **ChatGPT API 연동**: 수집된 뉴스 데이터를 ChatGPT로 영어 3줄 요약 생성
- **Excel 파일 처리**: 수집된 데이터와 판매실적을 결합하여 업체별 주간 리포트 생성
- **PDF 변환**: 생성된 Excel 리포트를 업체별 PDF 파일로 자동 변환
- **사이트 점검**: 웹사이트 반응형 테스트 및 스크린샷 자동화

### 실행 방법
```bash
python main_02total.py
```

## 폴더 구조
- `Basic_Python_Syntax/`: 파이썬 기본 문법 학습 예제
- `Selenium_practice/`: Selenium 웹 자동화 연습
- `crawling/`: 웹 크롤링 데이터 수집
- `exchange/`: 환율 정보 수집
- `naverapi/`: 네이버 API 연동
- `openpyxls/`: Excel 파일 처리 및 PDF 변환
- `sitecheck/`: 웹사이트 반응형 점검
- `chatgpt/`: ChatGPT API 연동
- `reports/`: 생성된 리포트 파일
- `backup/`: 백업 파일 저장