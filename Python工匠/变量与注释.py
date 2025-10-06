from typing import List

def remove_invalid(items: List[int]):
    """剔除 items 里面无效的元素"""


class Person:
    class_attr_lang = "en"
    """人

    :param name: 姓名
    :param age: 年龄
    :param favorite_color: 最喜欢的颜色
    """

    def __init__(self, name, age, favorite_color):
        self.name = name
        self.age = age
        self.favorite_color = favorite_color


class Example:
    # 类属性（所有实例共享）
    count = 0

    def __init__(self, name):
        # 实例属性（每个实例独立）
        self.name = name
        Example.count += 1

    # 成员方法（默认）
    def show_name(self):
        print(f"我是实例方法，名字是 {self.name}")

    # 类方法
    @classmethod
    def show_count(cls):
        print(f"我是类方法，目前已经创建了 {cls.count} 个实例")

    # 静态方法
    @staticmethod
    def say_hello():
        print("我是静态方法，只是个工具方法，不依赖实例或类")


# ---------------------------
# 使用演示
# ---------------------------

a = Example("Alice")
b = Example("Bob")

# 1. 成员方法：依赖实例
a.show_name()   # 输出：我是实例方法，名字是 Alice
b.show_name()   # 输出：我是实例方法，名字是 Bob

# 2. 类方法：可通过类或实例调用
Example.show_count()  # 输出：我是类方法，目前已经创建了 2 个实例
a.show_count()        # 实例也能调用，结果一样

# 3. 静态方法：和类/实例无关
Example.say_hello()   # 输出：我是静态方法，只是个工具方法，不依赖实例或类
b.say_hello()         # 实例也能调用，但没用到实例本身

## 请用Python语言实现冒泡排序算法，把较大的数字放在后面。注意：默认所有的偶数都比奇数大。
numbers = [23, 32, 1, 3, 4, 19, 20, 2, 4]

"""
简洁的常规冒泡排序实现
"""

def bubble_sort(numbers):
    """常规冒泡排序：把较大的数字放在后面"""
    n = len(numbers)
    for i in range(n-1):
        swapped = False

        for j in range(n - i - 1):
            if numbers[j] > numbers[j + 1]:
                numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
                swapped = True
        print(f"第 {i + 1} 趟排序结果:", numbers)
        if not swapped:  # 优化：如果没有交换说明已排序
            print("数组已提前有序，结束冒泡")
            break


# 测试
if __name__ == "__main__":
    numbers = [23, 32, 1, 3, 4, 19, 20, 2, 4]

    print("原始数组:", numbers)
    bubble_sort(numbers)
    print("排序结果:", numbers)

    # 结果: [1, 2, 3, 4, 4, 19, 20, 23, 32]


def magic_bubble_sort(numbers: list):
    """
    特殊冒泡排序：所有偶数都比奇数大
    排序规则：
    1. 奇数 < 偶数（所有奇数都排在偶数前面）
    2. 奇数之间按数值大小排序
    3. 偶数之间按数值大小排序
    """
    n = len(numbers)
    
    # 定义比较函数：如果需要交换 a 和 b 的位置，返回 True
    def should_swap(a, b):
        # 如果 a 是偶数，b 是奇数，需要交换（奇数应该在前面）
        if a % 2 == 0 and b % 2 == 1:
            return True
        # 如果 a 是奇数，b 是偶数，不需要交换（奇数本来就应该在前面）
        elif a % 2 == 1 and b % 2 == 0:
            return False
        # 如果都是奇数或都是偶数，按数值大小比较（大的放后面）
        else:
            return a > b

    # 冒泡排序主体
    for i in range(n-1):
        # 标记本轮是否有交换，用于优化
        swapped = False

        for j in range(n - 1 - i):
            # 如果当前元素应该和下一个元素交换位置
            if should_swap(numbers[j], numbers[j + 1]):
                numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
                swapped = True

        # 如果本轮没有交换，说明已经排序完成
        if not swapped:
            break




# 测试原始数据
print("原始数组:", numbers)

# 执行排序
magic_bubble_sort(numbers)
print("排序结果:", numbers)

# 验证排序结果
is_sorted = all(numbers[i] <= numbers[i + 1] for i in range(len(numbers) - 1))
print("排序是否正确:", is_sorted)

# 期望结果: [1, 2, 3, 4, 4, 19, 20, 23, 32]
