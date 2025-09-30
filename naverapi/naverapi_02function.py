"""
함수화
네이버페이 api 연동해서 csv로 저장
"""

from requests import get
import json
import pandas as pd
from datetime import datetime


def get_naverapi(query):
    product_lists = []

    timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
    client_id = "입력하세요"
    client_secret = "입력하세요"

    user_agent = "Mozilla/5.0 (Windows NT 10.0; WOW64) "\
        "AppleWebKit/537.36 (KHTML, like Gecko) " \
        "Chrome/51.0.2704.103 Safari/537.36"
    headers = {"User-Agent": user_agent,
        "X-Naver-Client-Id": client_id,
        "X-Naver-Client-Secret": client_secret}

    url = f"https://openapi.naver.com/v1/search/shop?query={query}&display=100"

    try:
        response = get(url, headers=headers)
        elements = json.loads(response.text)['items']
    except Exception as e:
        print(f"[오류] {type(e).__name__}: {e}")

    for i, elm in enumerate(elements):
        title = elm['title'].replace('<b>','').replace('</b>','')
        link = elm['link']
        thumbnail = elm['image']
        lprice = elm['lprice']
        mall_name = elm['mallName']
        product_lists.append([i+1, query, title, link, thumbnail, lprice, mall_name])
        print(([i+1, query, title, link, thumbnail, lprice, mall_name]))

    df = pd.DataFrame(product_lists, columns=['no', 'query', 'title', 'link', 'thumbnail', 'lprice', 'mall_name'])
    df.to_csv(f'navershopping_product_lists.csv', index=False)
    df.to_csv(f'backup/navershopping_product_lists_{timestamp}.csv', index=False)
        
    return df


def main():
    try:
        query = "케이팝굿즈"
        get_naverapi(query)
    except Exception as e:
        print(f"[오류] {type(e).__name__}: {e}")

    return


if __name__ == "__main__":
    main()

