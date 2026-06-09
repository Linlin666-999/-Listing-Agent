from pydantic import BaseModel
from typing import List, Optional, Dict

# 前端传入商品信息
class ProductInput(BaseModel):
    product_name: str
    features: List[str]

# Agent 全局状态
class AgentState(BaseModel):
    product_info: ProductInput
    context: Optional[str] = None
    listing_result: Optional[Dict] = None
    seo_result: Optional[Dict] = None
    final_report: Optional[str] = None

# 接口统一返回结构
class ListingResponse(BaseModel):
    title: str
    bullet_points: List[str]
    keywords: List[str]
    seo_score: int
    seo_suggestion: str
    report: str