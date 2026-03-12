import json
import random
from dataclasses import dataclass, asdict

# 1. 类型注解
class Duck:
    """鸭子类

    :param color: 鸭子颜色
    """

    def __init__(self, color):
        self.color = color

    def quack(self):
        print(f"Hi, I'm a {self.color} duck!")


def create_random_ducks(number):
    """创建一批随机颜色的鸭子

    :param number: 需要创建的鸭子数量
    """
    ducks = []
    for _ in number:
        color = random.choice(['yellow', 'white', 'gray'])
        ducks.append(Duck(color=color))
    return ducks

from typing import List

"""
❶给函数参数加上类型注解
❷通过->给返回值加上类型注解
❸你可以用typing模块的特殊对象List来标注列表成员的具体类型，注意，这里用的是[​]符号，而不是()
❹声明变量时，也可以为其加上类型注解
❺类型注解是可选的，非常自由，比如这里的color变量就没加类型注解typing是类型注解用到的主要模块，除了List以外，该模块内还有许多与类型有关的特殊对象，
举例如下。
· Dict：字典类型，例如Dict[str, int]代表键为字符串，值为整型的字典。
· Callable：可调用对象，例如Callable[[str, str],List[str]]表示接收两个字符串作为参数，返回字符串列表的可调用对象。
· TextIO：使用文本协议的类文件类型，相应地，还有二进制类型BinaryIO。
· Any：代表任何类型。
"""
@dataclass
class DuckWithType:
    color: str
    def __init__(self, color: str):
        self.color = color

    def quack(self) -> None:
        print(f"Hi, I'm a {self.color} duck!")

    def __str__(self):
        return f"Hi, I'm a {self.color} duck!"

    ## 打印当前对象
    # def __repr__(self):
    #     return f"Hi, I'm a {self.color} duck!"

def create_random_ducks2(number: int) -> List[DuckWithType]:
    ducks: List[DuckWithType] = []
    for _ in range(number):
        color = random.choice(['yellow', 'white', 'gray'])
        ducks.append(DuckWithType(color=color))
    return ducks

if __name__ == "__main__":
    ducks_ = create_random_ducks2(10)
    print(json.dumps(ducks_, default=lambda o: o.__dict__, ensure_ascii=False, indent=2))
    print(json.dumps([asdict(d) for d in ducks_], ensure_ascii=False, indent=2))
