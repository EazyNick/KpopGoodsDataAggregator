# pip install pandas

import pandas as pd
from python_02function import add_number

age = 19
weight = 70.5

# 외부 모듈(파일)의 함수를 사용
sum_num = add_number(age, weight)
print(f'03basic파일에서 02function으로 요청한 결과 : {sum_num}')

# 외부 모듈을 전부 가져와서 사용
import python_02function
sum_num2 = python_02function.add_number(age, weight)
print(f'from을 사용하지 않고 function을 호출한 결과: {sum_num2}')
print("="*100)

# csv 불러오기
df = pd.read_csv(r'C:\Users\User\Desktop\python\KpopGoodsDataAggregator\navershopping_product_lists.csv')
print(df.head()) # 가장 상위 5개 확인
print(type(df))
print("="*100)

# cf) DataFrame, Series
print(df['title']) # title 열 확인
print(type(df['title']))
print("="*100)

# columns, values, 슬라이싱
print(df.columns)
# print(df.values)
print(df[:3].values)
print("="*100)

# 인덱싱
print(df.values[0])
print(type(df.values[0]))
print(type(list(df.values[0])))
print("="*100)

# loc
print(df['title'][0])
print(type(df['title'][0]))
print("="*100)
print(df.loc[0,'title'])
print(df.loc[0:2, ('title', 'lprice')])
print("="*100)
print(df.loc[df['lprice']>70000,])
print("="*100)

# groupby
# df_grp = df.groupby('mall_name', as_index=False)['lprice'].mean()
df_grp = df.groupby('mall_name', as_index=False).agg(lprice = ('lprice', 'mean'), count = ('lprice', 'count'))
print(df_grp)
print("="*100)
df_grp_srt = df_grp.sort_values('count', ascending=False)
print(df_grp_srt)
print("="*100)

# 반복문4
for idx, row in df[1:3].iterrows():
    print(row)
print("="*100)

# 반복문5
for idx, row in df[:3].iterrows():
    print(row['title'])
print("="*100)

# 반복문6
for i, title in enumerate(df['title']):
    if i > 2:
        break
    print(title)
print("="*100)

# 반복문7
i = 0
while i < len(df['title']):
    if i > 2:
        break
    print(df.loc[i, 'title'])
    i += 1
print("="*100)

# df 저장
print(df['lprice'].head())
df_add = df.copy()
df_add['lprice'] = df['lprice'] + 10000
print(df_add['lprice'].head())
print("="*100)

df_add.to_csv('navershopping_product_lists_add.csv', encoding='utf-8')


# excel 불러오기
df_xls = pd.read_excel(r'C:\Users\User\Desktop\python\KpopGoodsDataAggregator\site_URL.xlsx')
print(df_xls)
df_xls['status'] = 1
print(df_xls)
df_xls.to_excel('site_URL_status.xlsx', index=False)