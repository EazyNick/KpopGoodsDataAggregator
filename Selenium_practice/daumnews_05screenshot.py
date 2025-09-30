"""
함수화
다음 접속 -> 케이팝굿즈 검색 -> '뉴스' 선택 -> '최신순' 클릭 -> 화면 캡처 -> .exe 파일로 만들어서 배포
.exe 파일 외 생긴 다른 폴더들은 지워도 됨.
.bat 파일로 자동 실행

pip install pyinstaller
pyinstaller --onefile daumnews_05screenshot.py
"""

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
from datetime import datetime


def visit_daumnews(driver, query):
    url = 'https://www.daum.net/'
    # 스크린샷 저장 파일 이름에 사이트 이름을 사용하기 위해 변수를 만듬
    site_name = 'daumnews'
    # 스크린샷 저장 파일 이름에 타임스탬프를 사용하기 위해 년월일시분초 변수를 만듬
    timestamp = datetime.now().strftime('%Y%m%d%H%M%S')

    driver.get(url)

    input_box = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "#q"))
    )
    time.sleep(0.5)
    input_box.clear()
    input_box.send_keys(query)
    input_box.send_keys(Keys.ENTER)

    time.sleep(0.5)
    news_menu = WebDriverWait(driver, 10).until(
        EC.presence_of_all_elements_located((By.LINK_TEXT, "뉴스"))
    )
    news_menu[0].click()

    time.sleep(0.5)
    sort_options = WebDriverWait(driver, 10).until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div.c-sub-sort a"))
    )
    sort_options[1].click()

    # 뉴스페이지를 최신순으로 고친 다음 스크린샷을 screenshots폴더아래에 저장
    time.sleep(0.5)
    driver.save_screenshot(f"screenshots/{site_name}_{timestamp}.png")
    print(f'### {site_name}의 Screenshot을 저장했습니다.')

    return


def main():
    chrome_options = Options()
    chrome_options.add_argument("--log-level=3")  # INFO = 0, WARNING = 1, ERROR = 2, FATAL = 3
    driver = webdriver.Chrome(options=chrome_options)
    driver.maximize_window()

    try:
        query = '케이팝굿즈'
        visit_daumnews(driver, query)
    except Exception as e:
        print(f"[오류] {type(e).__name__}: {e}")
    finally:
        driver.quit()

    return


if __name__ == "__main__":
    main()

