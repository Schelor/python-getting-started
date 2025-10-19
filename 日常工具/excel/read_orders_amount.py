import pandas as pd
from decimal import Decimal, InvalidOperation


def stat_order(input_file):
    # 1. 读取Excel文件
    df = pd.read_excel(input_file)

    # 2. 检查列是否存在
    if not {'牵牛花订单号', '订单金额'}.issubset(df.columns):
        raise ValueError("Excel文件中必须包含 '牵牛花订单号' 和 '订单金额' 两列")

    # 3. 转换为JSON对象列表
    result = []
    for _, row in df.iterrows():
        item = {
            "orderId": str(row["牵牛花订单号"]),
            "orderAmount": str(row["订单金额"])
        }
        result.append(item)

    # 4. 统计
    print(f"total order count：{len(result)}")
    # sum = Decimal(0.0)
    # for order in result:
    #     try:
    #         sum += Decimal(order['orderAmount'])
    #     except (InvalidOperation, ValueError) as e:
    #         print(e)

    total_amount = sum(
        Decimal(str(x)) for x in df['订单金额']
        if pd.notna(x) and str(x).strip() != ''
    )
    # 420807.82
    print(f"total order amount：{total_amount}")

def analyze_orders(file_path):
    # 1. 读取Excel文件
    df = pd.read_excel(file_path)

    # 2. 检查必要列是否存在
    required_cols = {'牵牛花订单号', '订单金额'}
    if not required_cols.issubset(df.columns):
        raise ValueError(f"Excel文件中必须包含以下列：{required_cols}")

    # 3. 统计订单数量（非空订单号）
    order_count = df['牵牛花订单号'].dropna().nunique()  # 去重计数

    # 4. 统计订单金额总和（使用 Decimal 确保精度）
    total_amount = sum(
        Decimal(str(x))
        for x in df['订单金额']
        if pd.notna(x) and str(x).strip() != ''
    )

    print(f"✅ 订单总数：{order_count}")
    print(f"💰 订单金额总和：{total_amount}")


if __name__ == "__main__":
    stat_order("977987213330022416.xlsx")
    analyze_orders("977987213330022416.xlsx")
