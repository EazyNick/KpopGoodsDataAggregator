"""
다음 접속 -> 검색창에 케이팝굿즈 입력 -> Enter 
"""

from selenium import webdriver
# 셀레니움 기능 중 크롬브라우져 옵션 설정하는 기능을 불러옴
from selenium.webdriver.chrome.options import Options
# 셀레니움 기능 중 브라우져가 로딩되는 것을 기다려주는 기능을 불러옴
from selenium.webdriver.support.ui import WebDriverWait
# 셀레니움 기능 중 브라우져 상태를 확인하는 기능을 불러옴
from selenium.webdriver.support import expected_conditions as EC
# 셀레니움 기능 중 문서의 구성요소를 특정해서 해당 부분을 선택하는 기능을 불러옴
from selenium.webdriver.common.by import By
# 셀레니움 기능 중 키보드 입력을 가능하게 하는 기능을 불러옴
from selenium.webdriver.common.keys import Keys
# 시간관련 기능을 불러옴. time.sleep()으로 대기시간을 주기 위함
import time

# 경고 메시지(오류X) 출력을 제한하는 옵션을 설정
chrome_options = Options()
chrome_options.add_argument("--log-level=3")  # INFO = 0, WARNING = 1, ERROR = 2, FATAL = 3

# 설정한 옵션을 이용해서 브라우져 생성
driver = webdriver.Chrome(options=chrome_options)
# 브라우져 창을 최대화시킴
driver.maximize_window()

url = 'https://www.daum.net/'
driver.get(url)

# 문서 내에 id값이 q인 부분이 클릭 가능한 상태가 될 때까지 10초동안 기다림. 이 영역을 input_box에 저장
input_box = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "#q"))
)
# 0.5초를 무조건 쉬게 함
time.sleep(0.5)
# 위에서 저장한 input_box의 내용을 지움
input_box.clear()
# input_box에 키워드를 입력
input_box.send_keys("케이팝굿즈")
# input_box에 엔터키를 입력
input_box.send_keys(Keys.ENTER)

input("브라우저를 닫지 않게 만듭니다...")