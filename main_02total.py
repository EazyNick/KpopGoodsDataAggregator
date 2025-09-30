from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from crawling.daumnews_08savedata import visit_daumnews
from exchange.exchange_02function import get_exchange
from naverapi.naverapi_02function import get_naverapi
from openpyxls.openpyxl_04fillcell import make_excel
from openpyxls.exportpdf_01start import export_pdf
from sitecheck.sitecheck_03selenium import check_site

# .exe 만들기
# pyinstaller --onefile main_02total.py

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

    # 4. 엑셀 파일 처리
    make_excel(daumnews_df, exchange_df, naverapi_df)

    # 5. PDF Export
    export_pdf()

    # 6. site check
    check_site()



main()
