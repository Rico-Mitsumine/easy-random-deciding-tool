"""
抽選プログラムの素体となったコード。
抽選対象のlistはハードコーディングでもよし、openを使ってもよし。
"""

import collections
import random

# 抽選させたい要素をbase_listに追加して使用
base_list = ["ご飯", "お風呂", "わ・た・し♡"]
result_list = []
loop_times = 114514

for i in range(loop_times):
    result_list.append(random.choice(base_list))

result = collections.Counter(result_list)
print(result)  # 全ての結果
print(result.most_common()[0])  # 一番多く出現した結果
