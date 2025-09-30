# Site Check

웹사이트 반응형 점검 및 스크린샷 자동화 예제입니다.

## sitecheck_03selenium.py
사이트 반응형 점검 및 스크린샷 자동화 코드입니다. site_URL.xlsx에 등록된 사이트들을 대상으로 기본 통신 체크와 반응형 테스트를 수행합니다.

### 주요 기능
- site_URL.xlsx에서 점검할 사이트 목록 불러오기
- 기본 통신 체크 (requests 활용)
  - 접속 가능 여부, 상태 코드, 최종 URL, 리다이렉트 횟수, 오류 메시지 기록
- 3가지 뷰포트 환경에서 반응형 테스트 (desktop, tablet, mobile)
  - Selenium으로 창 크기 조절 후 페이지 접속
  - 페이지 로딩 완료 확인
  - 스크린샷 자동 저장
  - JavaScript로 화면 정보 수집 (가로 스크롤 여부, overflow 픽셀, viewport 메타 태그, title)
- 점검 결과를 Excel 파일로 저장 (reports 및 backup 폴더)

### 체크 항목 상세
#### 기본 통신 체크
- **reachable**: 사이트 접속 가능 여부 (True/False)
- **status**: HTTP 상태 코드 (200, 404, 500 등)
- **final_url**: 최종 리다이렉트된 URL
- **redirects**: 리다이렉트 횟수
- **error**: 접속 오류 메시지

#### 반응형 테스트 (각 뷰포트별)
- **desktop**: 1366x768 해상도
- **tablet**: 768x1024 해상도  
- **mobile**: 375x812 해상도

#### 각 뷰포트별 수집 정보
- **overflow**: 가로 스크롤 발생 여부 (True/False)
- **overflow_px**: 콘텐츠가 뷰포트를 초과하는 픽셀 수
- **meta_viewport**: viewport 메타 태그 존재 여부 (True/False)
- **title**: 페이지 제목
- **selenium_error**: Selenium 실행 중 발생한 오류 메시지
