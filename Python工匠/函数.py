## functools 模块工具函数

### partial

### lru_cache



## 正则
import re
def mosaic_string(s):
    """用* 替换输入字符串里面所有的连续数字"""
    return re.sub(r'\d+', '*', s)


"""用作repl参数的函数必须接收一个参数：matchobj，它的值是当前匹配到的对象。"""
def mosaic_matchobj(matchobj):
    """将匹配到的模式替换为等长星号字符串"""
    length = len(matchobj.group())
    return '*' * length

last_symbol = "*"
"""用作repl参数的函数必须接收一个参数：matchobj，它的值是当前匹配到的对象。"""
def mosaic_matchobjv2(matchobj):
    """将匹配到的模式替换为等长星号字符串"""
    length = len(matchobj.group())
    global last_symbol
    cur = last_symbol
    if last_symbol == '*':
        last_symbol = 'x'
    else:
        last_symbol = '*'
    return cur * length


_mosaic_char_index = 0

def mosaic_global_var(matchobj):
    """
    将匹配到的模式替换为其他字符，使用全局变量实现轮换字符效果
    """
    global _mosaic_char_index
    mosaic_chars = ['*', 'x']
    char = mosaic_chars[_mosaic_char_index]
    # 递增马赛克字符索引值
    _mosaic_char_index = (_mosaic_char_index + 1) % len(mosaic_chars)
    length = len(matchobj.group())
    return char * length

def mosaic_stringv2(s):
    """用等长的* 替换输入字符串里面所有的连续数字"""
    return re.sub(r'\d+', mosaic_global_var, s)

def mosaic_stringv3(s):
    """用等长的* 替换输入字符串里面所有的连续数字"""
    return re.sub(r'\d+', make_cyclic_mosaic(), s)

def make_cyclic_mosaic():
    """
    将匹配到的模式替换为其他字符，使用闭包实现轮换字符效果
    """
    char_index = 0
    mosaic_chars = ['*', 'x']
    def _mosaic(matchobj):
        nonlocal char_index
        char = mosaic_chars[char_index]
        char_index = (char_index + 1) % len(mosaic_chars)
        length = len(matchobj.group())
        return char * length
    return _mosaic


def mosaic_stringv4(s):
    """用等长的* 替换输入字符串里面所有的连续数字"""
    return re.sub(r'\d+', CyclicMosaic().generate, s)

class CyclicMosaic:
    """使用会轮换的屏蔽字符，基于类实现"""
    _chars = ['*', 'x']
    def __init__(self):
        self._char_index = 0
    def generate(self, matchobj):
        char = self._chars[self._char_index]
        self._char_index = (self._char_index + 1) % len(self._chars)
        length = len(matchobj.group())
        return char * length

if __name__ == '__main__':
    text = "商店共100个苹果，小明以12元每斤的价格买走了8个"
    #print(mosaic_string(text))
    print(mosaic_stringv2(text))
    print(mosaic_stringv2(text))
    print(mosaic_stringv3(text))
    print(mosaic_stringv3(text))
    print(mosaic_stringv4(text))