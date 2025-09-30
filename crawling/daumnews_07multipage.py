"""
다음 접속 -> 케이팝굿즈 검색 -> '뉴스' 선택 -> '최신순' 클릭 -> 화면 캡처 -> 뉴스 데이터 파싱(다음 페이지까지)
"""

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
from datetime import datetime

# 여러 페이지를 수집하기 위해 페이지 내용을 수집하는 기능만 따로 함수로 만듬
# 이전까지 수집한 news_lists를 받아서 새로운 페이지의 수집 내용을 추가
# page 번호를 함께 받아서, 글번호가 1부터 다시 시작하지 않도록 처리
def get_contents(driver, news_lists, page):
    
    news_bodies = WebDriverWait(driver, 10).until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div.card_comp ul.c-list-basic li"))
    )
    for i, news_body in enumerate(news_bodies):
        try:
            media = news_body.find_element(By.CSS_SELECTOR, "strong.tit_item").get_attribute('title')
            title = news_body.find_element(By.CSS_SELECTOR, "div.item-title strong a").text
            newsurl = news_body.find_element(By.CSS_SELECTOR, "div.item-title strong a").get_attribute('href')
            summary = news_body.find_element(By.CSS_SELECTOR, "div.item-contents p a").text
            published = news_body.find_element(By.CSS_SELECTOR, "div.item-contents span span").text
        except:
            continue
        # 페이지가 1이면 (1-1)*10이 되어 0 -> i+1만 유효
        # 페이지가 2이면 (2-1)*10이 되어 10 -> 10 + i+1이 계산됨
        news_list = [((page-1)*10)+i+1, media, published, title, newsurl, summary]
        print(news_list)

        news_lists.append(news_list)

    # 현재 페이지까지 수집한 내용을 되돌려주어, 다음 페이지를 요청할 때 넘겨 받음.
    return news_lists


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

    time.sleep(0.5)

    news_lists = []

    # 여러 페이지를 처리하기 위한 반복 처리. 1페이지 부터 2페이지까지. 
    # 대부분 파이썬은 뒤에 나오는 숫자 바로 앞 숫자까지 처리
    for i in range(1, 3):
        print(i)

        # 첫 페이지에 이미 방문한 상태이므로, 두번째 페이지부터 맨 아래 페이지번호를 클릭하도록 처리
        if i > 1:
            # 네비게이션 부분을 찾은 후
            pager = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "div.inner_paging"))
            )
            # 해당 부분 중 페이지 번호의 텍스트에 링크 걸린 것을 선택
            next_page = pager.find_element(By.LINK_TEXT, str(i))
            next_page.click()
            time.sleep(0.5)
        
        # get_contents에 현재까지 수집 내용과 페이지번호를 인자로 넘겨줌.
        # 1페이지일 때는 news_lists에 아무 내용이 없는 [] 공백 상태.
        news_lists = get_contents(driver, news_lists, i)

    # 이 함수를 실행한 후 결과 값으로 모든 페이지의 수집 내용이 담긴 news_lists를 돌려줌.
    return news_lists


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

