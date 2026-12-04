import collections
import random

# 抽選させたい要素をbase_listに追加する
base_list = []
result_list = []

for i in range(114514):
    result_list.append(random.choice(base_list))

print(collections.Counter(result_list))
# CounterインスタンスはList内の出現数が多い順でデータを持つ
