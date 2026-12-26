import requests

# 1. 定义你要请求的本地后端 API 网址
# 假设我们要测试数字 100
num = 100
url = f"http://localhost:8000/add_five/{num}"

# 2. 发送 GET 请求
print("正在向 FastAPI 后端发送请求...")
response = requests.get(url)




# 3. 解析返回的 JSON 数据
if response.status_code == 200:
    data = response.json()
    print("======== 请求成功 ========")
    print(f"后端接收到的数字: {data['input_number']}")
    print(f"后端计算出的结果: {data['result']}")
else:
    print(f"请求失败，错误码: {response.status_code}")
