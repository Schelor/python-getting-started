import pandas as pd
import json

def excel_to_json(input_file, output_file):
    # 1. 读取Excel文件
    df = pd.read_excel(input_file)

    # 2. 检查列是否存在
    if not {'product_id', 'shop_id'}.issubset(df.columns):
        raise ValueError("Excel文件中必须包含 'product_id' 和 'shop_id' 两列")

    # 3. 转换为JSON对象列表
    result = []
    for _, row in df.iterrows():
        item = {
            "channelId": 1,
            "channelGoodsId": str(row["product_id"]),
            "changeType": 2,
            "createSource": 0,
            "shopId": str(row["shop_id"])
        }
        result.append(item)

    # 4. 写入到文件（格式化输出）
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    print(f"✅ 已成功生成 JSON 文件：{output_file}")


def excel_to_json_lines(input_file, output_file):
    # 1. 读取Excel文件
    df = pd.read_excel(input_file)

    # 2. 检查是否包含所需列
    if not {'product_id', 'shop_id'}.issubset(df.columns):
        raise ValueError("Excel文件中必须包含 'product_id' 和 'shop_id' 两列")

    # 3. 打开输出文件
    with open(output_file, "w", encoding="utf-8") as f:
        # 4. 遍历每一行生成JSON对象并逐行写入
        for _, row in df.iterrows():
            shop_id = str(row["shop_id"]).strip()
            # ✅ 跳过 shop_id = 5 的行
            if shop_id  in ("3531","4636"):
                continue
            item = {
                "channelId": 1,
                "channelGoodsId": str(row["product_id"]),
                "changeType": 2,
                "createSource": 0,
                "shopId": str(row["shop_id"])
            }
            f.write(json.dumps(item, ensure_ascii=False) + "\n")

    print(f"✅ 已成功生成文本文件：{output_file}（每行一个JSON对象）")

if __name__ == "__main__":
    excel_to_json_lines("productid_shopid.xlsx", "productid_json.txt")
