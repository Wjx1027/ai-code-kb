import os
import requests
key = os.environ["DEEPSEEK_API_KEY"]
url = "https://api.deepseek.com/chat/completions"
headers = {"Authorization" : f"Bearer {key}"}

messages = []
while True:
    message = input("请输入你的问题：").strip()
    if message == "exit":
        break
    messages.append({"role" : "user", "content" : message})
    body = {
        "model" : "deepseek-v4-pro",
        "messages" : messages
    }
    resp = requests.post(url, headers = headers, json = body)
    answer = resp.json()["choices"][0]["message"]["content"]
    print("模型" , answer)
    messages.append({"role" : "assistant", "content" : answer})
