from fastapi import FastAPI

# 1. 初始化 FastAPI 应用
app = FastAPI()

# 2. 定义一个 GET 接口，接收一个名为 num 的整数路径参数
# : int 会自动帮你把输入的文本转成整数，如果用户输入的不是整数，会自动报错返回提示
@app.get("/add_five/{num}")
def add_five(num: int):
    # 3. 计算结果并返回
    result = num + 5
    return {
        "input_number": num,
        "result": result
    }
