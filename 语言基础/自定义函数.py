"""
ef my_func(message):
    print('Got a message: {}'.format(message))

# 调用函数 my_func()
my_func('Hello World')
# 输出
Got a message: Hello World
"""


import re

"""
查找最大元素
"""
def find_largest_element(li):
    if not isinstance(li, list):
        print('input is not type of list')
        return
    if len(li) == 0:
        print('empty input')
        return
    largest_element = li[0]
    for item in li:
        if item > largest_element:
            largest_element = item
    print('largest element is: {}'.format(largest_element)) 

find_largest_element([8, 1,-3, 2, 0])
