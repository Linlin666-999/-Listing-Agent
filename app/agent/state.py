from typing import TypedDict, Optional, Dict, List

class ProductInfo(TypedDict):
    product_name: str
    features: List[str]

class AgentState(TypedDict):
    product_info: ProductInfo
    context: Optional[str]
    listing_result: Optional[Dict]
    seo_result: Optional[Dict]
    final_report: Optional[str]