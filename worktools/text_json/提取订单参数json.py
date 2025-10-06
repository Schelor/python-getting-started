import re
import json

def extract_all_orders(log_text: str):
    # 找出所有 order:{...} error: 之间的内容
    matches = re.findall(r'order:(\{.*?\})\s+error:', log_text, re.DOTALL)
    results = []
    for raw_json in matches:
        fixed_json = raw_json.replace('""', '"')
        try:
            parsed = json.loads(fixed_json)
            results.append(parsed)
        except json.JSONDecodeError:
            results.append(fixed_json)  # 如果解析失败，保留原始内容
    return results


if __name__ == "__main__":
    # 模拟读取日志文件
    with open("order_error_logs.txt", "r", encoding="utf-8") as f:
        log_text = f.read()

    orders = extract_all_orders(log_text)

    for i, order in enumerate(orders, 1):
        #print(f"---- Order {i} ----")
        if isinstance(order, dict):
            print(json.dumps(order, ensure_ascii=False))
        # else:
        #     print(order)
