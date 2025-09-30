"""
다음 접속 -> 케이팝굿즈 검색 -> '뉴스' 선택 -> '최신순' 클릭 -> 화면 캡처 -> 뉴스 데이터 파싱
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
    site_name = 'daumnews'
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

    time.sleep(0.5)
    driver.save_screenshot(f"screenshots/{site_name}_{timestamp}.png")
    print(f'### {site_name}의 Screenshot을 저장했습니다.')

    # 뉴스 덩어리 10개에서 각각 데이터를 추출하도록 10개로 나누어 목록형 변수 news_bodies를 만듬.
    # 일괄 10개를 추출하지 않고, 덩어리를 먼저 추출한 후, 항목을 개별로 추출하는 것이 안정적임
    # 일괄추출하면, 중간에 값이 없는 경우도 있는데, 이 경우 전체 테이블에 오류가 발생함.
    time.sleep(0.5)
    news_bodies = WebDriverWait(driver, 11).until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div.card_comp ul.c-list-basic li"))
    )

    # 뉴스를 담을 바구니(목록형 변수)를 하나 만듬
    news_lists = []
    # 반복문으로 통해 뉴스 덩어리를 하나씩 꺼냄. enumerate를 사용하면 순번(no)를 0부터 자동 생성해줌. 여기서는 i로 받음.
    for i, news_body in enumerate(news_bodies):
        # 추출에 실패하면 아래 continue를 통해 다음 글로 이동.
        # 각 추출 요소마다 try/except 사용하는 것이 더 안정적임.
        try:
            # title이라는 속성(attribute)에 지정된 값을 불러옴
            media = news_body.find_element(By.CSS_SELECTOR, "strong.tit_item").get_attribute('title') # 발행사
            # 해당 영역 하위에 있는 text를 불러옴
            title = news_body.find_element(By.CSS_SELECTOR, "div.item-title strong a").text # 제목
            newsurl = news_body.find_element(By.CSS_SELECTOR, "div.item-title strong a").get_attribute('href') # url
            summary = news_body.find_element(By.CSS_SELECTOR, "div.item-contents p a").text # 요약
            published = news_body.find_element(By.CSS_SELECTOR, "div.item-contents span span").text # 작성일
        except:
            # 위에서 오류가 발생하면 다음 뉴스덩어리로 이동
            continue

        # 수집한 값을 list로 만듬
        news_list = [i+1, media, published, title, newsurl, summary]
        print(news_list)
        # 위에서 만든 뉴스 1개에 대한 수집데이터를 뉴스 전체를 담을 변수에 추가(cf. extend)
        news_lists.append(news_list)
    print(news_lists)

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

