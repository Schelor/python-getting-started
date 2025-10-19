import pandas as pd
import requests
from io import BytesIO

def get_unique_ids(file_list_path="result.txt"):
    unique_ids = set()

    with open(file_list_path, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]

    for line in lines:
        tenantId, url = line.split(",", 1)
        try:
            resp = requests.get(url, timeout=20)
            resp.raise_for_status()
            excel_data = BytesIO(resp.content)

            # 强制把“网采关系ID”列读取为字符串
            df = pd.read_excel(excel_data, dtype={"网采关系ID": str})

            if "网采关系ID" not in df.columns:
                print(f"文件 {url} 缺少 '网采关系ID' 列，跳过")
                continue

            # 去掉空值、去掉小数点 .0
            ids = df["网采关系ID"].dropna().astype(str).str.replace(r"\.0$", "", regex=True)

            unique_ids.update(ids)
        except Exception as e:
            print(f"处理 {url} 出错: {e}")

    print(f"总共找到 {len(unique_ids)} 个唯一的网采关系ID")
    return unique_ids

if __name__ == "__main__":
    ids = get_unique_ids("result.txt")
    print(ids)
