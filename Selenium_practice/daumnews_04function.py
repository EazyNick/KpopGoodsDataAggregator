"""
함수화
다음 접속 -> 케이팝굿즈 검색 -> '뉴스' 선택 -> '최신순' 클릭
"""

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time


def visit_daumnews(driver, query):
    """
    다음 뉴스 방문하는 함수
    """
    url = 'https://www.daum.net/'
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
    sort_options[1].click() # 최신순

    return


# 프로세스 전체를 관리할 수 있도록 main 함수를 만들어 줌.
def main():
    chrome_options = Options()
    chrome_options.add_argument("--log-level=3")  # INFO = 0, WARNING = 1, ERROR = 2, FATAL = 3
    driver = webdriver.Chrome(options=chrome_options)
    driver.maximize_window()

    # 오류가 발생해도 프로세스를 중지시키지 않게 예외처리하기 위해 try, except를 사용
    # try는 오류가 발생하는지 체크해서 오류가 발생하면 except이하를 실행
    try:
        query = '케이팝굿즈'
        visit_daumnews(driver, query)
    except Exception as e:
        # 오류 타입을 출력
        print(f"[오류] {type(e).__name__}: {e}")
    finally:
        # 브라우저 종료시키기. 종료시키지 않으면 백그라운드에 남아있을 수 있음
        driver.quit()

    return


# 파일을 직접 실행할 때만 동작하는 코드
if __name__ == "__main__":
    main()


