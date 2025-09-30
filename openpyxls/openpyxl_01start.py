"""
기존에 엑셀에 작성된 값들에서, 합계를 추가함
"""

# 파이썬에서 엑셀을 다루기 위한 패키지로 openpyxl을 사용. openpyxl의 load_workbook 기능을 불러옴.
from openpyxl import load_workbook

# 엑셀은 워크북(파일) > 워크시트(시트) > 셀의 구조로 되어 있음
# 위에서 import openpyxl을 했다면, wb = openpyxl.load_workbook()으로 워크북을 불러옴
wb = load_workbook(r'C:\Users\User\Desktop\python\KpopGoodsDataAggregator\openpyxl\openpyxl_01start.xlsx')

# 이전에 저장한 워크북(wb)의 활성 시트를 선택하여 ws 변수에 할당
# 또는 이름을 지정 : ws = wb["Sheet1"]
ws = wb.active

# B2셀의 값을 country1에 입력.
country1 = ws['B2'].value
country2 = ws['B3'].value
country3 = ws['B4'].value
total = country1 + country2 + country3

# total값을 B5셀에 입력
ws['B5'] = total

# 결과를 저장
wb.save('openpyxl_01start_result.xlsx')
print('합계가 반영된 엑셀파일을 저장했습니다.')