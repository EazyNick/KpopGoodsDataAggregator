import requests

# url = 'https://shopee.vn/search?keyword=kpop%20goods'
url = 'https://shopee.vnn/search?keyword=kpop%20goods'

try:
    response = requests.get(url)
    print(response.text)
    print("Response code:", response.status_code)

except requests.exceptions.RequestException as e:
    if hasattr(e, "response") and e.response is not None:
        print("Error with response code:", e.response.status_code)
    else:
        print(f"{type(e).__name__}: {e}")