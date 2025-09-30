"""
📌 주간 리포트 자동 생성 절차 (업데이트 버전)
1. → 현재 날짜(timestamp, datestamp) 생성
2. → '주간리포트_전주.xlsx' 파일을 backup 폴더에 백업
3. → '주간리포트_원본.xlsx' 파일에서 '업체목록' 시트를 DataFrame으로 불러오기
4. → '주간리포트_원본.xlsx' 파일에서 '리포트' 시트를 템플릿으로 가져오기
5. → 업체목록의 각 '업체명'에 대해 반복:
- '리포트' 시트를 복사하고 이름을 '리포트_업체명'으로 변경
- 생성된 리포트 시트에 기본값 입력:
• B3 = 생성일자 (datestamp)
• B4 = 업체명
• A24 = 생성일자 (datestamp)
• C24 = 거래수수료
• E22 = 통화 단위(unit:통화)
6. → 모든 작업 내용을 '주간리포트_전주.xlsx'로 저장
"""

from openpyxl import load_workbook
import shutil
import pandas as pd
from datetime import datetime


def make_excel():

    timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
    # 날짜 변수를 생성
    datestamp = datetime.now().strftime('%Y-%m-%d')

    report_raw = 'reports/주간리포트_원본.xlsx'
    report_prev = 'reports/주간리포트_전주.xlsx'

    shutil.copy(report_prev, f'backup/주간리포트_백업_{timestamp}.xlsx')
    print("주간리포트_전주.xlsx 백업 완료")

    df = pd.read_excel(report_raw, sheet_name="업체목록")

    wb = load_workbook(report_raw)

    try:
        ws_template = wb["리포트"]

        for i, row in df.iterrows():
            name = '리포트_'+str(row['업체명'])
            ws = wb.copy_worksheet(ws_template)
            ws.title = name
            
            # 생성한 리포트에 기본값 입력
            ws['B3'] = datestamp
            ws['B4'] = str(row['업체명'])

            ws['A24'] = datestamp
            ws['C24'] = row['거래수수료']

            ws['E22'] = f'(unit:{str(row['통화'])})'
            

        wb.save(report_prev)
    except Exception as e:
        print(f"[오류] {type(e).__name__}: {e}")
    finally:
        wb.close()



def main():
    make_excel()
    return


if __name__ == "__main__":
    main()