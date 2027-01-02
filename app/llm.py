import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()





def generate(messages: list[dict[str, str]]) -> str:
    api_key = os.getenv("LLM_API_KEY")
    model = os.getenv("LLM_MODEL")
    base_url = os.getenv("LLM_BASE_URL")
    client = OpenAI(api_key=api_key, base_url=base_url)

    if not api_key or not model or not base_url:
        raise ValueError("缺少必要模型配置，请检查 .env 文件中的 LLM_API_KEY、LLM_BASE_URL 和 LLM_MODEL 是否正确设置。")

    response = client.chat.completions.create(
        model=model,
        messages = messages,
        stream = False
    )
    return response.choices[0].message.content

# 测试
if __name__ == "__main__":
    messages = [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Hello, how are you?"}
    ]
    response = generate(messages)
    print(response)