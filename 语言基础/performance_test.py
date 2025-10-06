import timeit

# 测试 Option A: 字典字面量
def option_a():
    d = {'name': 'jason', 'age': 20, 'gender': 'male'}
    return d

# 测试 Option B: dict() 构造函数
def option_b():
    d = dict({'name': 'jason', 'age': 20, 'gender': 'male'})
    return d

# 性能测试
if __name__ == "__main__":
    # 测试次数
    test_count = 1000000

    # 测试 Option A
    time_a = timeit.timeit(option_a, number=test_count)
    print(f"Option A (字典字面量): {time_a:.6f} 秒")

    # 测试 Option B
    time_b = timeit.timeit(option_b, number=test_count)
    print(f"Option B (dict构造函数): {time_b:.6f} 秒")

    # 计算性能差异
    if time_a < time_b:
        speedup = time_b / time_a
        print(f"Option A 比 Option B 快 {speedup:.2f} 倍")
    else:
        speedup = time_a / time_b
        print(f"Option B 比 Option A 快 {speedup:.2f} 倍")
