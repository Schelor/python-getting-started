from io import StringIO

## 鸭子类型,直接用鸭子的行为
def count_vowels(fp):
    """统计某个文件中元音字母（aeiou）的数量"""
    VOWELS_LETTERS = {'a', 'e', 'i', 'o', 'u'}
    count = 0
    for line in fp:
        for char in line:
            if char.lower() in VOWELS_LETTERS:
                count += 1
    return count

# 直接调用
print(count_vowels("aeiou"))
print(count_vowels(StringIO("hello")))

# 合法的调用方式：传入一个可读的文件对象
# with open('small_file.txt') as fp:
#     print(count_vowels(fp))

## 要定义一个抽象类，你需要继承ABC类或使用abc.ABCMeta元类
from abc import ABC
class Validator(ABC):
    """校验器抽象类"""
    @classmethod
    def __subclasshook__(cls, C):
        """任何提供了validate 方法的类，都被当作 Validator 的子类"""
        # C.__mro__代表C的类派生路线上的所有类
        if any("validate" in B.__dict__ for B in C.__mro__):
            return True
        return NotImplemented
    def validate(self, value):
        raise NotImplementedError


"""
在Validator类中，__subclasshook__方法的逻辑是：所有实现了validate方法的类都是我的子类。
"""
class StringValidator:
    def validate(self, value):
        pass
print(isinstance(StringValidator(), Validator))
# 输出：True

## 元类
"""
元类通常会继承基础元类type对象
❷元类的__new__方法会在创建类时被调用
❸将非私有方法转换为属性对象❹调用type()完成真正的类创建
❺元类的__call__方法，负责创建与初始化类实例
"""
import time
import types
class AutoPropertyMeta(type):
    """元类：
    - 把所有类方法变成动态属性
    - 为所有实例增加创建时间属性
    """
    def __new__(cls, name, bases, attrs):
        for key, value in attrs.items():
            if isinstance(value, types.FunctionType) and not key.startswith('_'):
               attrs[key] = property(value)
        return super().__new__(cls, name, bases, attrs)
    def __call__(cls, *args, **kwargs):
        inst = super().__call__(*args, **kwargs)
        inst.created_at = time.time()
        return inst

import random
class Cat(metaclass=AutoPropertyMeta):
    def __init__(self, name):
        self.name = name
    def sound(self):
        repeats = random.randrange(1, 10)
        return ' '.join(['Meow'] * repeats)

milo = Cat('milo')
print(f'{milo.sound},{milo.created_at}')


#来自 requests.api模块
