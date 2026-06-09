import sys
from pathlib import Path
# 把项目根目录加入搜索路径
root_path = Path(__file__).parent.parent.parent
sys.path.insert(0, str(root_path))

from fastapi import FastAPI
from pydantic import BaseModel
from app.agent.graph import build_graph

app = FastAPI(title="跨境电商Listing智能Agent")

class ProductRequest(BaseModel):
    product_name: str
    features: list[str]

graph = build_graph()

@app.post("/agent/run")
def api_run_agent(req: ProductRequest):
    input_dict = {
        "product_name": req.product_name,
        "features": req.features
    }
    result = graph.invoke({
        "product_info": input_dict,
        "context": ""
    })

    return {
        "商品名称": result["product_info"]["product_name"],
        "Listing标题": result["listing_result"]["title"],
        "五点描述": result["listing_result"]["bullet_points"],
        "关键词列表": result["listing_result"]["keywords"],
        "SEO评分": result["seo_result"]["score"],
        "SEO优化建议": result["seo_result"]["suggestion"],
        "完整运营报告": result["final_report"]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, loop="asyncio")