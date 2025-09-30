import requests

url = 'https://shopee.vn/search?keyword=kpop%20goods'

try:
    response = requests.get(url)
    print(response.text)
    print("Response code:", response.status_code)

except Exception as e:
    print(f"{type(e).__name__}: {e}")