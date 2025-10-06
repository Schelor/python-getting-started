import timeit
import sys

def method1_string_concat(n):
    """方式一：直接字符串拼接"""
    s = ''
    for i in range(n):
        s += str(i)
    return s

def method2_list_join(n):
    """方式二：列表 + join()"""
    l = []
    for i in range(n):
        l.append(str(i))
    return ''.join(l)

def method3_list_comprehension_join(n):
    """方式三：列表推导式 + join()（最优化版本）"""
    return ''.join([str(i) for i in range(n)])

if __name__ == "__main__":
    # 测试不同规模的数据
    test_sizes = [1000, 5000, 10000]

    for size in test_sizes:
        print(f"\n=== 测试规模: {size} ===")

        # 测试方式一（小规模测试，大规模会很慢）
        if size <= 5000:  # 只在小规模时测试，避免等待太久
            time1 = timeit.timeit(lambda: method1_string_concat(size), number=10)
            print(f"方式一 (字符串拼接): {time1:.6f} 秒")
        else:
            print("方式一 (字符串拼接): 跳过测试（太慢）")

        # 测试方式二
        time2 = timeit.timeit(lambda: method2_list_join(size), number=10)
        print(f"方式二 (列表+join): {time2:.6f} 秒")

        # 测试方式三
        time3 = timeit.timeit(lambda: method3_list_comprehension_join(size), number=10)
        print(f"方式三 (列表推导式+join): {time3:.6f} 秒")

        # 计算性能提升
        if size <= 5000:
            speedup = time1 / time2
            print(f"方式二比方式一快 {speedup:.2f} 倍")

        speedup2 = time2 / time3
        print(f"方式三比方式二快 {speedup2:.2f} 倍")

    print("\n=== 内存使用分析 ===")
    print("方式一：每次拼接都创建新字符串，内存使用 O(n²)")
    print("方式二：只存储列表，最后一次性拼接，内存使用 O(n)")
    print("方式三：最优化版本，代码最简洁")
