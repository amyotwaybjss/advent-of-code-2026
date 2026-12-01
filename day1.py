import pandas as pd
# import openpyxl as xl

df = pd.read_excel('input/day1.xlsx', sheet_name='Puzzle')
ids = df['ID'].tolist()

all_ids = []

for i in ids:
    if i not in all_ids:
        all_ids.append(i)

id_count = {}

for a in all_ids:
    x = ids.count(a)
    id_count[a] = x

id_count_sorted = dict(sorted(id_count.items(), key=lambda item: item[1], reverse=True))
# print(id_count_sorted)

top_three_product = (list(id_count_sorted.keys())[0] * list(id_count_sorted.keys())[1] * list(id_count_sorted.keys())[2])
print(top_three_product)

bottom_three_product = (list(id_count_sorted.keys())[-1] * list(id_count_sorted.keys())[-2] * list(id_count_sorted.keys())[-3])
print(bottom_three_product)
