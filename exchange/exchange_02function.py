"""
함수화
환율 조회 및 csv로 저장
"""

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import pandas as pd
from datetime import datetime


def get_exchange(driver):
    unit_lists = []

    url = "https://finance.naver.com/marketindex/exchangeList.naver"
    driver.get(url)
    timestamp = datetime.now().strftime('%Y%m%d%H%M%S')

    try:
        rate_trs = WebDriverWait(driver, 10).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, "tbody tr"))
        )

        for rate_tr in rate_trs:
            unit_name = rate_tr.find_element(By.CSS_SELECTOR, "td.tit a").text.replace('남아프리카 공화국', '남아프리카공화국')
            unit_name_list = unit_name.split(' ')
            country_name = unit_name_list[0]
            unit = unit_name_list[1]
            unit_price = rate_tr.find_element(By.CSS_SELECTOR, "td.sale").text
            unit_list = [country_name, unit, unit_price]
            unit_lists.append(unit_list)

    except Exception as e:
        print(f"[오류] {type(e).__name__}: {e}")

    df = pd.DataFrame(unit_lists, columns=['country_name', 'unit', 'unit_price'])
    df.to_csv(f'exchange_rates.csv', index=False)
    df.to_csv(f'backup/exchange_rates_{timestamp}.csv', index=False)

    return df


def main():
    chrome_options = Options()
    chrome_options.add_argument("--log-level=3")  # INFO = 0, WARNING = 1, ERROR = 2, FATAL = 3
    driver = webdriver.Chrome(options=chrome_options)
    driver.maximize_window()

    try:
        get_exchange(driver)
    except Exception as e:
        print(f"[오류] {type(e).__name__}: {e}")
    finally:
        driver.quit()

    return


if __name__ == "__main__":
    main()