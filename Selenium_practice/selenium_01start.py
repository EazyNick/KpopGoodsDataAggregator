from selenium import webdriver

driver = webdriver.Chrome()
driver.get("http://selenium.dev")
# driver.quit() # 창 닫기
input("브라우저를 닫지 않게 만듭니다...") # 이거 없으면 프로그램 종료되서 닫침