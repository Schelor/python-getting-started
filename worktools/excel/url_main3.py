# save as collect_relation_ids.py
import sys
import subprocess
from io import BytesIO
import pandas as pd
import requests
import csv

def ensure_package(pkg_name):
    try:
        __import__(pkg_name)
    except ImportError:
        print(f"依赖 {pkg_name} 未安装，尝试通过 pip 安装...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", pkg_name])

# 确保依赖
for pkg in ("openpyxl", "pandas", "requests"):
    ensure_package(pkg)


def collect_relation_ids(result_file):
    all_ids = set()
    with open(result_file, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        for row in reader:
            if len(row) < 2:
                continue
            tenant_id, url = row[0].strip(), row[1].strip()
            try:
                print(f"读取 {tenant_id}, {url}")
                response = requests.get(url, timeout=20)
                response.raise_for_status()
                df = pd.read_excel(BytesIO(response.content), engine="openpyxl")

                # 去掉列名前后空格
                df.columns = df.columns.astype(str).str.strip()

                # 检查网采关系ID列
                if "网采关系ID" not in df.columns:
                    print(f"⚠️ 文件 {url} 缺少列 '网采关系ID'")
                    continue

                #ids = df["网采关系ID"].dropna().astype(str).str.strip()
                # 去掉空值、去掉小数点 .0
                ids = df["网采关系ID"].dropna().astype(str).str.replace(r"\.0$", "", regex=True)
                all_ids.update(ids)

            except Exception as e:
                print(f"⚠️ 处理 {url} 出错: {e}")
                continue

    return all_ids


if __name__ == "__main__":
    result_file = "result.txt"  # 前一步生成的文件
    ids = collect_relation_ids(result_file)
    print("\n✅ 去重后的网采关系ID数量:", len(ids))
    ##print("部分ID示例:", list(ids)[:10])

    # 保存到文件
    with open("relation_ids.txt", "w", encoding="utf-8") as f:
        for rid in sorted(ids):
            f.write(rid + "\n")
    print("所有去重后的网采关系ID 已保存到 relation_ids.txt")
