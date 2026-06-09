import requests

# Ollama 默认本地接口地址，无需改动
OLLAMA_URL = "http://localhost:11434/api/chat"
# 你本地已下载的模型名（从 ollama list 复制）
MODEL_NAME = "qwen3:8b"

def qwen_chat(prompt: str) -> str:
    """调用本地 Ollama Qwen3 模型生成内容"""
    payload = {
        "model": MODEL_NAME,
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "stream": False,
        "temperature": 0.7
    }

    try:
        resp = requests.post(OLLAMA_URL, json=payload, timeout=120)
        resp.raise_for_status()
        result = resp.json()
        return result["message"]["content"]
    except Exception as e:
        return f"模型调用异常：{str(e)}"