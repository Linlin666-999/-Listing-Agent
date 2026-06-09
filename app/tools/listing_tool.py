import json
from app.llm.llm_client import qwen_chat

def generate_listing(product_name: str, features: list, context: str) -> dict:
    """生成亚马逊Listing：标题、五点描述、关键词"""
    prompt = f"""
你是资深Amazon跨境运营专家，严格参考以下平台规则与运营知识：
{context}

产品名称：{product_name}
产品核心卖点：{features}

请生成符合亚马逊北美站规范的英文内容，要求：
1. 标准商品标题
2. 5条英文五点描述
3. 10个高热度SEO搜索关键词

输出严格使用JSON格式，仅返回JSON，key固定为：title、bullet_points、keywords
**强制要求：keywords必须是英文单词字符串数组（list），不能是逗号拼接字符串**
"""
    res = qwen_chat(prompt)
    # 清洗并解析JSON
    try:
        data = json.loads(res)
        # 强制校验转换keywords为列表
        raw_key = data.get("keywords", [])
        if isinstance(raw_key, str):
            # LLM输出字符串就切割转列表
            data["keywords"] = [k.strip() for k in raw_key.split(",") if k.strip()]
        elif not isinstance(raw_key, list):
            # 其他异常类型兜底空列表
            data["keywords"] = []
    except Exception as e:
        # 兜底处理，直接给列表
        data = {
            "title": f"Premium {product_name}",
            "bullet_points": [f"{f}" for f in features],
            "keywords": features.copy()
        }
    return data