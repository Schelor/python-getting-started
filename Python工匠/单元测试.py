import unittest

class TestStringUpper(unittest.TestCase):
    def test_normal(self):
        self.assertEqual('foo'.upper(), 'FOO')


def string_upper(s: str) -> str:
    """将某个字符串里的所有英文字母由小写转换为大写"""
    chars = []
    for ch in s:
        # 32 是小写字母与大写字母在ASCII 码表中的距离
        chars.append(chr(ord(ch) - 32))
    return ''.join(chars)


def test_string_upper():
    assert string_upper('foo') == 'FO'

if __name__== '__main__':
    unittest.main()