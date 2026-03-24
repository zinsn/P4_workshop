import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("VOLC_API_KEY"),
    base_url=os.getenv("VOLC_BASE_URL"),
)

model_name = os.getenv("VOLC_MODEL")
print(f"正在连接模型：{model_name}...")

try:
    response = client.chat.completions.create(
        model=model_name,
        messages=[
            {"role": "system", "content": "你是一个专业的 AI 编程助手。"},
            {"role": "user", "content": "你好，请简单介绍一下你自己。"}
        ],
        temperature=0.7,
    )
    print("\n--- AI 回复 ---")
    print(response.choices[0].message.content)
    print("\n--- 结束 ---")
    
except Exception as e:
    print(f"发生错误：{e}")