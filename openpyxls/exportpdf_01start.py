"""
📌 Excel 파일을 PDF로 변환하는 절차
1. → 현재 시각(timestamp) 생성 → 백업 파일명에 사용
2. → win32com으로 Excel 실행 후 '주간리포트_전주.xlsx' 열기
3. → '업체목록' 시트를 불러와 업체명 리스트 추출
4. → 각 업체명에 대해 반복:
- 해당 '리포트_업체명' 시트를 선택
- backup 폴더에 '주간리포트_리포트_업체명_timestamp.pdf' 저장
- reports 폴더에 '주간리포트_리포트_업체명.pdf' 저장
(이미 존재 시 삭제 후 overwrite)
5. → 모든 작업 완료 후 엑셀 닫기 및 종료
"""

# excel 파일을 pdf로 변환하기 위한 패키지
import win32com.client as win32
import pandas as pd
import os
from pathlib import Path
from datetime import datetime


def export_pdf():
    # backup을 위해 현재시각 생성
    timestamp = datetime.now().strftime('%Y%m%d%H%M%S')

    # Excel 실행 후 파일 열기
    excel = win32.gencache.EnsureDispatch('Excel.Application')
    path = r'C:\Users\User\Desktop\python\KpopGoodsDataAggregator\reports\주간리포트_전주.xlsx'
    wb = excel.Workbooks.Open(path)

    # 업체 목록마다 하나의 PDF를 생성하기 위해 업체목록을 불러옴.
    company_df = pd.read_excel(path, sheet_name="업체목록")

    try:
    # 업체목록에서 업체명을 하나씩 꺼내서 해당 리포트 시트를 PDF로 변환 처리
        for i, row in company_df.iterrows():
            name = '리포트_'+str(row['업체명'])
            ws = wb.Sheets(name)

            # backup 폴더에 파일 저장
            ws.ExportAsFixedFormat(0, f'C:/Users/User/Desktop/python/KpopGoodsDataAggregator/주간리포트_{name}_{timestamp}.pdf')
            print(f'### 주간리포트_{name}_{timestamp}.PDF를 backup 폴더에 저장했습니다.')

            # reorts 폴더에 파일 저장
            out_path = Path(f'C:/project/pythonrpa/reports/주간리포트_{name}.pdf')
            # 기존 PDF 있으면 삭제 → overwrite 효과
            if out_path.exists():
                os.remove(out_path)
            # 파일 저장
            ws.ExportAsFixedFormat(0, str(out_path))
            print(f'### 주간리포트_{name}.PDF를 reports 폴더에 저장했습니다.')
    except Exception as e:
        print(f"[오류] {type(e).__name__}: {e}")
    finally:    
        # 엑셀 닫기
        wb.Close(SaveChanges=False)
        excel.Quit()

    return

if __name__ == "__main__":
    export_pdf()
