"""
给定下面两个列表attributes和values，要求针对values中每一组子列表value，输出其和attributes中的键对应后的字典，最后返回字典组成的列表。

attributes = ['name', 'dob', 'gender']
values = [['jason', '2000-01-01', 'male'], 
['mike', '1999-01-01', 'male'],
['nancy', '2001-02-01', 'female']
]

# expected output:
[{'name': 'jason', 'dob': '2000-01-01', 'gender': 'male'}, 
{'name': 'mike', 'dob': '1999-01-01', 'gender': 'male'}, 
{'name': 'nancy', 'dob': '2001-02-01', 'gender': 'female'}]
你能分别用一行和多行条件循环语句，来实现这个功能吗？
"""

attributes = ['name', 'dob', 'gender']
values = [
    ['jason', '2000-01-01', 'male'],
    ['mike', '1999-01-01', 'male'],
    ['nancy', '2001-02-01', 'female']
]

# 方法1：一行列表推导式
result1 = [dict(zip(attributes, value)) for value in values]
# 方法2：多行循环语句
result2 = []
for value in values:
    person_dict = {}
    for i, attr in enumerate(attributes):
        person_dict[attr] = value[i]
    result2.append(person_dict)
# 验证结果
print("方法1结果:", result1)
print("方法2结果:", result2)
print("结果是否相同:", result1 == result2)
