## 相对项目根目录

from 语言基础.module.proto.mat import Matrix
from 语言基础.module.utils.mat_mul import mat_mul

a = Matrix([[1, 2], [3, 4]])
b = Matrix([[5, 6], [7, 8]])

## 运行逻辑
## /usr/local/bin/python3.12 /Users/xiele/PythonProjects/python-getting-started/module/main.py
print(mat_mul(a, b).data)