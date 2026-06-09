from app.agent.graph import build_graph

if __name__ == '__main__':
    test_product = {
        "product_name": "Portable Blender",
        "features": ["USB充电", "便携500ml", "食品级杯体"]
    }
    graph = build_graph()
    # 标准传入TypedDict初始化结构
    result = graph.invoke({"product_info": test_product})

    print("=======商品Listing结果=======")
    print("标题：", result["listing_result"]["title"])
    print("五点描述：", result["listing_result"]["bullet_points"])
    print("关键词：", result["listing_result"]["keywords"])

    print("\n=======SEO分析=======")
    print("评分：", result["seo_result"]["score"])
    print("优化建议：", result["seo_result"]["suggestion"])

    print("\n=======完整运营报告=======")
    print(result["final_report"])