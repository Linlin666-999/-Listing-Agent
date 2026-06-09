from langgraph.graph import StateGraph, START, END
from app.agent.state import AgentState
from app.rag.retriever import query_rag_context
from app.tools.listing_tool import generate_listing
from app.tools.seo_tool import seo_analyze
from app.tools.report_tool import generate_report
from app.tools.mcp_server import MCPClient

# 节点1：RAG检索知识库
def node_rag(state: AgentState) -> AgentState:
    product_info = state["product_info"]
    product_name = product_info["product_name"]
    question = f"跨境商品 {product_name} Listing 撰写规范、SEO运营技巧"
    rag_text = query_rag_context(question)
    # 如果检索返回None，替换成空字符串，保证一定是str
    state["context"] = rag_text or ""
    MCPClient.call_tool("product_info", product_name=product_name)
    return state

# 节点2：生成Listing
def node_listing(state: AgentState) -> AgentState:
    product_info = state["product_info"]
    res = generate_listing(
        product_info["product_name"],
        product_info["features"],
        state["context"]
    )
    # MCP补充关键词
    res["keywords"] = MCPClient.call_tool("keyword_data", keywords=res["keywords"])
    state["listing_result"] = res
    return state

# 节点3：SEO分析
def node_seo(state: AgentState) -> AgentState:
    listing = state["listing_result"]
    res = seo_analyze(
        title=listing["title"],
        keywords=listing["keywords"]
    )
    state["seo_result"] = res
    return state

# 节点4：生成最终运营报告
def node_report(state: AgentState) -> AgentState:
    product_name = state["product_info"]["product_name"]
    listing = state["listing_result"] or {}
    seo = state["seo_result"] or {}
    raw_report = generate_report(
        product_name=product_name,
        listing=listing,
        seo=seo
    )
    final_report = MCPClient.call_tool("format_report", content=raw_report)
    state["final_report"] = final_report
    return state

# 构建 LangGraph 工作流
builder = StateGraph(AgentState)

# 注册所有节点
builder.add_node("rag_node", node_rag)
builder.add_node("listing_node", node_listing)
builder.add_node("seo_node", node_seo)
builder.add_node("report_node", node_report)

# 定义执行流程链路
builder.add_edge(START, "rag_node")
builder.add_edge("rag_node", "listing_node")
builder.add_edge("listing_node", "seo_node")
builder.add_edge("seo_node", "report_node")
builder.add_edge("report_node", END)

# 编译图
graph = builder.compile()

# 对外统一入口函数（给FastAPI调用）
def build_graph():
    return graph

def run_agent(product_input):
    """
    接收前端入参，执行完整Agent流程并返回结构化结果
    """
    init_state = AgentState(product_info=product_input)
    final_state = graph.invoke(init_state)

    return {
        "title": final_state["listing_result"]["title"],
        "bullet_points": final_state["listing_result"]["bullet_points"],
        "keywords": final_state["listing_result"]["keywords"],
        "seo_score": final_state["seo_result"]["score"],
        "seo_suggestion": final_state["seo_result"]["suggestion"],
        "report": final_state["final_report"]
    }