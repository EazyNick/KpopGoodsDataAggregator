"""
다음 접속 -> 케이팝굿즈 검색 -> '뉴스' 선택 -> '최신순' 클릭 -> 화면 캡처 -> 뉴스 데이터 파싱(다음 페이지까지) -> 파싱 데이터 csv, 엑셀로 저장
"""

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
from datetime import datetime
# 수집한 데이터를 테이블 형태로 저장하기 위한 기능. pd는 약칭(alias)
import pandas as pd

# 수집한 데이터를 저장하기 위한 함수. news_lists를 받아서 저장 작업을 수행
# site_name과 timestamp도 전달
def save_news(news_lists, site_name, timestamp):
    # Pandas 패키지의 기능을 활용하여 df라는 이름으로 테이블(데이터프레임) 생성.
    # 칼럼이름을 별도로 설정해줌.
    df = pd.DataFrame(
        news_lists,
        columns=['no','media','published','title','newsurl','summary']
        )
    
    # 위에서 만든 테이블을 csv로 저장. 이 때 추가로 index 생성하는 것을 방지
    df.to_csv(f"{site_name}.csv", encoding='utf-8', index=False)
    print(f'### {site_name}의 뉴스데이터(csv)를 저장했습니다.')

    # 백업 파일(csv) 저장
    df.to_csv(f"backup/{site_name}_{timestamp}.csv", encoding='utf-8', index=False)
    print(f'### {site_name}의 뉴스데이터(csv)를 백업폴더에 저장했습니다.')

    # 백업 파일(xlsx) 저장
    df.to_excel(f"backup/{site_name}_{timestamp}.xlsx", index=False)
    print(f'### {site_name}의 뉴스데이터(xlsx)를 백업폴더에 저장했습니다.')

    return df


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

        news_list = [((page-1)*10)+i+1, media, published, title, newsurl, summary]
        print(news_list)

        news_lists.append(news_list)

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

    for i in range(1, 3):
        print(i)
        if i > 1:
            pager = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "div.inner_paging"))
            )
            next_page = pager.find_element(By.LINK_TEXT, str(i))
            next_page.click()
            time.sleep(0.5)
            
        news_lists = get_contents(driver, news_lists, i)
    # save_news함수에 site_name과 수집한 모든 페이지의 뉴스를 담은 
    # news_lists를 넘겨주고, 저장 요청
    df = save_news(news_lists, site_name, timestamp)

    return df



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

