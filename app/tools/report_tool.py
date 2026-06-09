def generate_report(product_name: str, listing: dict, seo: dict) -> str:
    """生成Markdown格式运营报告"""
    bullet_text = "\n".join([f"- {item}" for item in listing["bullet_points"]])
    kw_text = ", ".join(listing["keywords"])

    report = f"""
# {product_name} Listing 优化运营报告
## 一、最终Listing内容
**商品标题**：{listing['title']}

**五点描述**：
{bullet_text}

**SEO关键词**：{kw_text}

## 二、SEO检测结果
综合评分：{seo['score']}/100
优化建议：{seo['suggestion']}
"""
    return report.strip()