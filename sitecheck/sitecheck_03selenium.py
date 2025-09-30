"""
📌 사이트 반응형 점검 & 스크린샷 자동화 절차 (daumnews_05screenshot.py)

1. → site_URL.xlsx 불러오기 (점검할 사이트 이름 + URL 목록)
2. → 각 사이트별 기본 통신 체크 (requests 활용)
- reachable 여부, status code, 최종 URL, redirect 횟수, 오류 메시지 기록
3. → 3가지 뷰포트 환경으로 사이트 접속 (desktop, tablet, mobile)
- Selenium으로 창 크기 조절 후 페이지 접속
- 페이지 로딩 완료(wait_complete) 확인
- 스크린샷 저장 (screenshots 폴더에 저장)
- JavaScript 실행으로 화면 정보 수집 (probe_layout)
• 가로 스크롤 여부(hasH), overflow px, viewport 메타 태그, title
- 정보 수집 실패 시 None 처리 및 오류 기록
4. → 사이트별 점검 결과를 row(dict)로 누적
5. → 모든 결과를 DataFrame으로 변환 후 저장
- reports/sitecheck_report.xlsx (최신 결과)
- backup/sitecheck_report_timestamp.xlsx (백업본)
6. → Selenium 드라이버 종료 후 프로그램 종료
"""

# daumnews_05screenshot.py 활용

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import WebDriverException, TimeoutException
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
from datetime import datetime
# site_URL.xlsx를 불러오기 위함
import pandas as pd
import requests


# 결과 파일 저장
def save_results(results, timestamp):
    df = pd.DataFrame(results)

    df.to_excel(f"reports/sitecheck_report.xlsx", index=False)
    print(f'### sitecheck 결과를 리포트 폴더에 저장했습니다.')

    df.to_excel(f"backup/sitecheck_report_{timestamp}.xlsx", index=False)
    print(f'### sitecheck 결과를 백업 폴더에 저장했습니다.')

    print(df.head())

    return


# 화면 이미지 캡쳐
def capture_screenshot(driver, site_name, device, timestamp):
    driver.save_screenshot(f"screenshots/capture_{site_name}_{device}_{timestamp}.png")
    print(f'### {site_name}_{device}의 Screenshot을 저장했습니다.')


# 페이지가 완전히 로딩되기를 기다리는 함수
def wait_complete(driver, timeout=12):
    # 현재 시각에 timeout 12초를 더해서 종료 시각을 구함
    end = time.time() + timeout
    # 종료 시각이 되기 전까지 반복
    while time.time() < end:
        try:
            # 페이지 로딩이 완료되었는지 체크
            if driver.execute_script("return document.readyState") == "complete":
                # 완료되면 True값을 리턴
                return True
        # 실패하면, 0.1초 쉰 후에 다시 시도
        except Exception:
            pass
        time.sleep(0.1)
    # 종료 시각까지 로딩이 되지 않으면 False값을 리턴
    return False


# 자바스크립트를 통해 화면 정보 수집.
def probe_layout(driver):
    # hash : 가로스크롤 여부
    # scrollWidth : 콘텐츠의 가로길이
    # innerWidth : 브라우져의 가로길이. sw > iw면 가로스크롤 생김
    # overflow : sw - iw. 콘텐츠가 몇 pixel 더 큰가를 나타냄
    # mv : viewport태그 존재 여부
    # title : 문서의 title 태크 내용
    js = """
    const b=document.body, h=document.documentElement;
    const sw=Math.max(b?.scrollWidth||0, h?.scrollWidth||0);
    const iw=innerWidth||0;
    const hasH = (sw > iw + 1);
    const mv = !!document.querySelector('meta[name="viewport"]');
    const title = document.title || "";
    return {hasH, overflow: (sw - iw), mv, title};
    """
    return driver.execute_script(js)


# 기본 통신 점검
def check_connect(url):
    TIMEOUT = 10
    try:
        r = requests.get(url, timeout=TIMEOUT, allow_redirects=True)
        # reachable, code, final_url, redirects, err
        return True, r.status_code, r.url, len(r.history), ""
    except Exception as e:
        return False, None, "", 0, f"{type(e).__name__}: {e}"


def init_driver():
    opts = Options()
    # opts.add_argument("--headless=new")
    opts.add_argument("--log-level=3")
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-dev-shm-usage")
    return webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=opts)


def check_site():
    timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
    driver = init_driver()
    df = pd.read_excel('site_URL.xlsx', sheet_name="URL")    
    results = []
    
    try:
        for site_name, url in  zip(df['이름'], df['URL']):
            # 1. request활용 기본 통신 체크
            reachable, code, final_url, redirects, err = check_connect(url)
            row = {
                "site_name" : site_name,
                "url": url,
                "reachable": reachable,
                "status": code,
                "final_url": final_url,
                "redirects": redirects,
                "error": err,
            }


            # 2. 반응형 체크
            VIEWPORTS = [("desktop", 1366, 768), ("tablet", 768, 1024), ("mobile", 375, 812)]
            for device, w, h in VIEWPORTS:
                driver.set_window_size(w, h)
                time.sleep(1)
                try:
                    driver.get(url)
                    loaded = wait_complete(driver, 12)
                    if loaded:
                        capture_screenshot(driver, site_name, device, timestamp)
                        data = probe_layout(driver)
                        row[f"{device}_overflow"] = bool(data["hasH"])
                        row[f"{device}_overflow_px"] = int(data["overflow"])
                        row[f"{device}_meta_viewport"] = bool(data["mv"])
                        row[f"{device}_title"] = data["title"]
                    else:
                        row[f"{device}_overflow"] = None
                        row[f"{device}_overflow_px"] = None
                        row[f"{device}_meta_viewport"] = None
                        row[f"{device}_title"] = ""
                except (TimeoutException, WebDriverException) as e:
                    row[f"{device}_overflow"] = None
                    row[f"{device}_overflow_px"] = None
                    row[f"{device}_meta_viewport"] = None
                    row[f"{device}_title"] = ""
                    row[f"{device}_selenium_error"] = f"{type(e).__name__}: {e}"
                    print(f"[뷰포트 실패] {site_name} {device}: {e}")
                
            print(row)
            results.append(row)
            time.sleep(1)

        save_results(results, timestamp)

    except Exception as e:
        print(f"[오류] {type(e).__name__}: {e}")
    finally:
        driver.quit()
    return

if __name__ == "__main__":
    check_site()

