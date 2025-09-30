from selenium import webdriver
from selenium.webdriver.chrome.options import Options
# 다음 뉴스 수집을 위한 파일과 함수를 불러옴.
from crawling.daumnews_08savedata import visit_daumnews
# 환율 수집을 위한 파일과 함수를 불러옴
from exchange.exchange_02function import get_exchange
# 네이버API 쇼핑상품목록 수집을 위한 파일과 함수를 불러옴
from naverapi.naverapi_02function import get_naverapi

chrome_options = Options()
chrome_options.add_argument("--log-level=3")  # INFO = 0, WARNING = 1, ERROR = 2, FATAL = 3


def main():

    query = '케이팝굿즈'

    # 1. 다음 뉴스 수집 함수 호출
    driver = webdriver.Chrome(options=chrome_options)
    driver.maximize_window()

    try:
        daumnews_df = visit_daumnews(driver, query)
        print(daumnews_df.head())
    except Exception as e:
        print(f"[오류] {type(e).__name__}: {e}")
    finally:
        driver.quit()

    # 2. 네이버 환율 수집
    driver = webdriver.Chrome(options=chrome_options)
    driver.maximize_window()
    
    try:
        exchange_df = get_exchange(driver)
        print(exchange_df.head())
    except Exception as e:
        print(f"[오류] {type(e).__name__}: {e}")
    finally:
        driver.quit()

    # 3. 네이버API 쇼핑 상품 목록 수집
    naverapi_df = get_naverapi(query)
    print(naverapi_df.head())



main()
