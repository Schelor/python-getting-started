import requests
import pandas as pd
from io import BytesIO


def check_excel_file(url):
    try:
        # 下载文件
        response = requests.get(url.strip(), timeout=15)
        response.raise_for_status()

        # 读取 Excel
        df = pd.read_excel(BytesIO(response.content), engine="openpyxl")

        # 需要检查的列
        col_link = "渠道商品链接"
        col_ratio_channel = "下单比例-渠道商品"
        col_ratio_qnh = "下单比例-牵牛花商品"
        col_unit = "箱规单位"

        # 检查列是否存在
        for col in [col_link, col_ratio_channel, col_ratio_qnh, col_unit]:
            if col not in df.columns:
                print(f"❌ 文件 {url} 缺少必要列: {col}")
                return False

        # 条件：渠道商品链接为空 & 其他三列有值
        mask = df[col_link].isna() & (
                df[col_ratio_channel].notna() |
                df[col_ratio_qnh].notna() |
                df[col_unit].notna()
        )

        if mask.any():
            return True
        return False

    except Exception as e:
        print(f"⚠️ 处理 {url} 出错: {e}")
        return False


def filter_excel_urls(file_path):
    result = []
    with open(file_path, "r", encoding="utf-8") as f:
        urls = f.readlines()
    for index,url in enumerate(urls):
        print("正在处理第{}个URL".format(index))
        url = url.strip()
        if url and check_excel_file(url):
            result.append(url)
    return result


if __name__ == "__main__":
    # txt 文件路径，每行一个 URL
    input_file = "excel_urls.txt"

    filtered = filter_excel_urls(input_file)
    print("\n✅ 满足条件的文件 URL：")
    for u in filtered:
        print(u)
