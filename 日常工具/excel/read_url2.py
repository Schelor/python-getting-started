# save as check_excels_csv.py
import sys
import subprocess
from io import BytesIO

def ensure_package(pkg_name):
    try:
        __import__(pkg_name)
    except ImportError:
        print(f"依赖 {pkg_name} 未安装，尝试通过 pip 安装...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", pkg_name])
        except subprocess.CalledProcessError:
            print(f"自动安装 {pkg_name} 失败，请手动运行：\n  {sys.executable} -m pip install {pkg_name}")
            sys.exit(1)

# 检查依赖
for pkg in ("openpyxl", "pandas", "requests"):
    ensure_package(pkg)

import requests
import pandas as pd
import csv

def check_excel_file(url):
    try:
        response = requests.get(url.strip(), timeout=20)
        response.raise_for_status()
        df = pd.read_excel(BytesIO(response.content), engine="openpyxl")

        # 去除列名前后空格
        df.columns = df.columns.astype(str).str.strip()

        col_link = "渠道商品链接"
        col_ratio_channel = "下单比例-渠道商品"
        col_ratio_qnh = "下单比例-牵牛花商品"
        col_unit = "箱规单位"

        # 检查列是否存在
        for col in [col_link, col_ratio_channel, col_ratio_qnh, col_unit]:
            if col not in df.columns:
                print(f"❌ 文件 {url} 缺少必要列: {col}")
                return False

        # 条件：渠道商品链接为空 且 其他三列至少有一个非空
        mask = df[col_link].isna() & (
            df[col_ratio_channel].notna() |
            df[col_ratio_qnh].notna() |
            df[col_unit].notna()
        )

        return mask.any()

    except Exception as e:
        print(f"⚠️ 处理 {url} 出错: {e}")
        return False


def filter_excel_urls(file_path):
    result = []
    with open(file_path, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        for row in reader:
            if len(row) < 2:
                print(f"⚠️ 行格式不正确，跳过: {row}")
                continue
            tenant_id, url = row[0].strip(), row[1].strip()
            if not tenant_id or not url:
                continue
            print(f"处理 tenant={tenant_id}, url={url}")
            if check_excel_file(url):
                result.append((tenant_id, url))
    return result


if __name__ == "__main__":
    input_file = "excel_urls.txt"   # CSV 格式：tenantId,url
    out_file = "result.txt"

    filtered = filter_excel_urls(input_file)
    print("\n✅ 满足条件的文件：")
    for tenant, u in filtered:
        print(tenant, u)

    # 保存到 result.txt
    with open(out_file, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(filtered)

    print(f"\n结果已保存到 {out_file}")
