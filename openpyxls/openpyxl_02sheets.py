"""
📌 주간 리포트 자동 생성 절차
1. → 기존 '주간리포트_전주.xlsx' 파일을 backup 폴더에 백업
2. → '주간리포트_원본.xlsx' 파일에서 '업체목록' 시트를 DataFrame으로 불러오기
3. → '주간리포트_원본.xlsx' 파일에서 '리포트' 시트를 템플릿으로 가져오기
4. → 업체목록의 각 '업체명'을 반복하며:
- '리포트' 시트를 복사
- 시트 이름을 '리포트_업체명'으로 변경
5. → 모든 작업을 마친 후 '주간리포트_전주.xlsx' 파일에 저장
"""

from openpyxl import load_workbook
import shutil
import pandas as pd
from datetime import datetime


def make_excel():

    timestamp = datetime.now().strftime('%Y%m%d%H%M%S')

    report_raw = 'reports/주간리포트_원본.xlsx'
    report_prev = 'reports/주간리포트_전주.xlsx'

    # 전주 리포트 파일을 백업
    shutil.copy(report_prev, f'backup/주간리포트_백업_{timestamp}.xlsx')
    print("주간리포트_전주.xlsx 백업 완료")

    # 업체목록 테이블을 DataFrame으로 저장
    df = pd.read_excel(report_raw, sheet_name="업체목록")

    # 새로운 리포트 파일을 만들기 위해 원본을 불러옴
    wb = load_workbook(report_raw)

    try:
        # 리포트 시트를 지정
        ws_template = wb["리포트"]
        # df 전체를 가져와서, 한 행씩 반복처리.
        for i, row in df.iterrows():
            # 시트명으로 사용할 이름으로 변경
            name = '리포트_'+str(row['업체명'])
            # 리포트 시트를 리포트_업체명 시트로 복사
            ws_new = wb.copy_worksheet(ws_template)
            # 복사한 리포트 시트의 이름을 리포트_업체명으로 변경
            ws_new.title = name

        # 작업 내용을 주간리포트_전주.xlsx로 저장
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