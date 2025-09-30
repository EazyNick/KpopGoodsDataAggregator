"""
📌 주간 리포트 자동 생성 절차 (최종 확장 버전)
1. → 전주 판매 실적 파일('판매액_전주.xlsx') 불러오기
- 업체명을 기준으로 판매액 합산 → sales_df 생성
2. → timestamp, datestamp(현재 날짜/시간) 생성
3. → 기존 '주간리포트_전주.xlsx'를 backup 폴더에 백업
4. → '주간리포트_원본.xlsx'의 '업체목록' 불러오기
5. → 수집된 외부 데이터 시트 업데이트
- daumnews_df → '뉴스목록' 시트에 입력
- exchange_df → '환율목록' 시트에 입력
- naverapi_df → '상품목록' 시트에 입력
6. → 업체목록 + 판매실적 + 환율목록 DataFrame 병합
- 불필요한 칼럼 제거(country_name, unit)
- unit_price를 float 변환 & 소수 둘째 자리 반올림
- total_sales(판매액 ÷ 환율) 계산하여 추가
- 최종 merged_df를 '정산내역' 시트에 입력
7. → '리포트' 시트를 템플릿으로 업체별 리포트 생성
- 시트명: '리포트_업체명'
- B3 = 날짜, B4 = 업체명
- A24 = 날짜, C24 = 거래수수료
- E22 = 통화 단위
- B24 = 환율 적용된 total_sales 값
8. → 모든 결과를 '주간리포트_전주.xlsx'에 저장
"""


from openpyxl import load_workbook
import shutil
import pandas as pd
from datetime import datetime
# df를 셀에 입력하기 위한 변환 패키지 기능
from openpyxl.utils.dataframe import dataframe_to_rows


# 리포트에 추가할 df 내용을 받아서 함수를 실행
def make_excel(daumnews_df, exchange_df, naverapi_df):

    # 전주 판매 실적 파일 내용을 불러옴
    sales_raw = pd.read_excel('reports/판매액_전주.xlsx')
    # 업체명을 기준으로 판매액을 합산한 결과를 만듬, 인덱스 기준이 '업체명'인데, 이걸 리셋해서 0, 1, 2로 만듬
    sales_df = sales_raw.groupby("업체명")["판매액"].sum().reset_index()

    timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
    datestamp = datetime.now().strftime('%Y-%m-%d')

    report_raw = 'reports/주간리포트_원본.xlsx'
    report_prev = 'reports/주간리포트_전주.xlsx'

    shutil.copy(report_prev, f'backup/주간리포트_백업_{timestamp}.xlsx')
    print("주간리포트_전주.xlsx 백업 완료")

    company_df = pd.read_excel(report_raw, sheet_name="업체목록")

    wb = load_workbook(report_raw)

    try:
        # 수집한 다음 뉴스를 '뉴스목록' sheet에 입력
        ws_daumnews = wb['뉴스목록']
        # df를 한 행씩 채워 넣음.
        for r in dataframe_to_rows(daumnews_df, index=False, header=True):
            ws_daumnews.append(r)

        # 수집한 환율목록을 '환율목록' sheet에 입력
        ws_exchange = wb['환율목록']
        for r in dataframe_to_rows(exchange_df, index=False, header=True):
            ws_exchange.append(r)

        # 수집한 네이버쇼핑 상품목록을 '상품목록' sheet에 입력
        ws_naverapi = wb['상품목록']
        for r in dataframe_to_rows(naverapi_df, index=False, header=True):
            ws_naverapi.append(r)

        # '업체명'을 기준으로 업체목록 df에 판매실적 df의 값을 붙여줌. 
        merged_df = company_df.merge(sales_df, how='left', on='업체명')
        # 합친 df에 환율목록 df의 값을 붙여줌. 이 때 합친 df의 기준 칼럼은 '통화', 환율목록 df의 기준 칼럼은 'unit'
        merged_df = merged_df.merge(exchange_df, how='left', left_on='통화', right_on='unit')
        # 사용하지 않는 칼럼 2개를 삭제
        merged_df = merged_df.drop(columns=["country_name", "unit"])
        # 합친 df의 unit_price를 실수로 변환하고, 소수 2자리까지 반올림
        merged_df['unit_price'] = merged_df['unit_price'].astype('float').round(2)
        # 합친 df에 판매액을 환율로 나눈 total_sales(해당 나라 환율 적용한 판매액)를 추가
        merged_df['total_sales'] = merged_df['판매액'] / merged_df['unit_price']

        # 위에서 계산한 합친 df를 '정산내역' sheet에 입력
        ws_settlement = wb['정산내역']
        for r in dataframe_to_rows(merged_df, index=False, header=True):
            ws_settlement.append(r)
        

        ws_template = wb["리포트"]

        for i, row in company_df.iterrows():
            name = '리포트_'+str(row['업체명'])
            ws = wb.copy_worksheet(ws_template)
            ws.title = name
            
            ws['B3'] = datestamp
            ws['B4'] = str(row['업체명'])

            ws['A24'] = datestamp
            ws['C24'] = row['거래수수료']

            ws['E22'] = f'(unit:{str(row['통화'])})'

            # 판매액 셀에 위에서 구한 합친df의 업체명이 현재 반복문의 업체명과 동일한 경우의 total_sales(해당국가 환율 적용 판매액)를 입력.
            # values[0]을 통해. 순수 데이터 영역을 추출하고, 이 중 0번째(즉, 제일 처음) 데이터를 추출 -> 숫자만 추출
            ws['B24'] = round(merged_df.loc[merged_df['업체명']==row['업체명'], 'total_sales'].values[0], 0)

        wb.save(report_prev)
    except Exception as e:
        print(f"[오류] {type(e).__name__}: {e}")
    finally:
        wb.close()


def main():
    # 리포트 내용으로 채워 넣을 다음 뉴스 수집 결과를 불러옴
    daumnews_df = pd.read_csv('daumnews.csv', encoding='utf-8')
    # 환율목록을 불러옴
    exchange_df = pd.read_csv('exchange_rates.csv', encoding='utf-8')
    # 네이버 쇼핑 상품목록을 불러옴
    naverapi_df = pd.read_csv('navershopping_product_lists.csv', encoding='utf-8')

    # 위 값을 인자로 전달하여 make_excel을 실행
    make_excel(daumnews_df, exchange_df, naverapi_df)
    return


if __name__ == "__main__":
    main()