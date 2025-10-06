from itertools import product

# 1.使用product()扁平化多层嵌套循环

p1 = list(product([1, 2], [3, 4]))
print(type(p1))
print(p1) # [(1, 3), (1, 4), (2, 3), (2, 4)]
def find_twelve_v2(num_list1, num_list2, num_list3):
    for num1, num2, num3 in product(num_list1, num_list2, num_list3):
        if num1 + num2 + num3 == 12:
            return num1, num2, num3


# 2.使用islice()实现循环内隔行处理
"""
python-guide: Python best practices guidebook, written for humans.
---
Python 2 Death Clock
---
Run any Python Script with an Alexa Voice Command
---
<... ...>
"""
def parse_titles(filename):
    """从隔行数据文件中读取 Reddit 主题名称
    """
    with open(filename, 'r') as fp:
        for i, line in enumerate(fp):
            # 跳过无意义的--- 分隔符
            if i % 2 == 0:
                yield line.strip()

from itertools import islice
def parse_titles_v2(filename):
    with open(filename, 'r') as fp:
        # 设置 step=2，跳过无意义的--- 分隔符
        for line in islice(fp, 0, None, 2):
            yield line.strip()