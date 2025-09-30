"""
다음 접속 -> 케이팝굿즈 검색 -> '뉴스' 선택 -> '최신순' 클릭
"""

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

chrome_options = Options()
chrome_options.add_argument("--log-level=3")  # INFO = 0, WARNING = 1, ERROR = 2, FATAL = 3
driver = webdriver.Chrome(options=chrome_options)
driver.maximize_window()

url = 'https://www.daum.net/'
driver.get(url)

input_box = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "#q"))
)
time.sleep(0.5)
input_box.clear()
input_box.send_keys("케이팝굿즈")
input_box.send_keys(Keys.ENTER)

time.sleep(0.5)

# 페이지에서 링크의 텍스트가 '뉴스'인 요소들을 모두 선택하여 news_menu에 저장
news_menu = WebDriverWait(driver, 10).until(
    EC.presence_of_all_elements_located((By.LINK_TEXT, "뉴스"))
)
# 링크가 달린 텍스트중 '뉴스'인 요소들 중 0번째 것 클릭
# 파이썬은 번호가 0부터 시작
news_menu[0].click()

# div 태그 중 class가 c-sub.sort인 부분 아래에 있는 a태그 영역을 선택
time.sleep(0.5)
sort_options = WebDriverWait(driver, 10).until(
    EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div.c-sub-sort a"))
)
# a태그 중 2번째(최신순)을 클릭
sort_options[1].click()

input("브라우저를 닫지 않게 만듭니다...")