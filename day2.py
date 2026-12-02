from references import day2_pattern
import pandas as pd

use_case = 'Puzzle'

pattern_path = list(day2_pattern*2)
df = pd.read_csv('input/Day2.csv')
df_dict = dict(zip(df["Key"], df["Input"]))

# print(df_dict[use_case])

count = 0
start_point = pattern_path[0]

for instruction in df_dict[use_case]:
    if start_point == instruction:
        start_point = pattern_path[pattern_path.index(start_point)+1]
        count += 1
    for path in pattern_path[pattern_path.index(start_point):]:
        # print (instruction + path)
        if instruction == path:
            start_point = instruction
            # print(count)
            break
        else: count += 1

print(count)

