"""
다음(daum) 웹 페이지 접속
"""

# 셀레니움 중 웹브라우져를 띄우는 기능을 불러옴
from selenium import webdriver

# 크롬브라우져와 같은 일을 하는 기능을 driver라는 이름으로 만듬
driver = webdriver.Chrome()

# url을 지정
url = 'https://www.daum.net/'

# 브라우져가 url을 방문
driver.get(url)

# driver.quit()
input("브라우저를 닫지 않게 만듭니다...")