import string
from collections import Counter
import os

# 获取当前脚本所在目录的绝对路径
script_dir = os.path.dirname(os.path.abspath(__file__))
print(script_dir)

# 拼接文件路径
input_file_path = os.path.join(script_dir, 'input.txt')
# 读取文件
with open(input_file_path, 'r') as file:
    text = file.read()

# 去除标点符号和换行符，并将所有大写变成小写
translator = str.maketrans('', '', string.punctuation + '\n')
cleaned_text = text.translate(translator).lower()

# 分割文本成单词
words = cleaned_text.split()

# 统计每个词出现的频率
word_counts = Counter(words)

# 按照词频从大到小排序
sorted_word_counts = word_counts.most_common()

# 将结果写入 output.txt 文件
with open('out.txt', 'w') as output_file:
    for word, count in sorted_word_counts:
        output_file.write(f"{word}: {count}\n")

print("词频统计结果已写入 out.txt")
