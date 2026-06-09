"""
模拟 MCP 工具协议服务
作用：演示 Agent 通过统一协议调用外部业务工具
"""
def mcp_get_product_info(product_name: str) -> str:
    """MCP接口：获取商品基础信息"""
    return f"【MCP】商品 {product_name} 基础参数、品类信息已加载"

def mcp_get_keyword_data(keywords) -> list:
    """MCP接口：补充行业关键词，自动兼容字符串/列表入参"""
    # 兼容字符串（逗号分隔关键词）
    if isinstance(keywords, str):
        base_list = [word.strip() for word in keywords.split(",") if word.strip()]
    # 兼容列表
    elif isinstance(keywords, list):
        base_list = keywords
    # 兜底空列表
    else:
        base_list = []

    extend = ["hot sale", "best seller", "portable", "durable"]
    return list(set(base_list + extend))

def mcp_generate_report_mcp(content: str) -> str:
    """MCP接口：报告格式化输出"""
    return f"【MCP格式化报告】\n{content}"

# 对外统一调用入口
class MCPClient:
    @staticmethod
    def call_tool(tool_name: str, **kwargs):
        if tool_name == "product_info":
            return mcp_get_product_info(kwargs.get("product_name", ""))
        elif tool_name == "keyword_data":
            return mcp_get_keyword_data(kwargs.get("keywords", []))
        elif tool_name == "format_report":
            return mcp_generate_report_mcp(kwargs.get("content", ""))
        return "未知工具"