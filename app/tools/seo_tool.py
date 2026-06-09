def seo_analyze(title: str, keywords: list) -> dict:
    """简易SEO规则评分"""
    # 标题长度打分
    title_len = len(title)
    if 60 <= title_len <= 120:
        length_score = 80
    elif 40 <= title_len < 60 or 120 < title_len <= 150:
        length_score = 60
    else:
        length_score = 40

    # 关键词覆盖率打分
    hit_count = sum(1 for kw in keywords if kw.lower() in title.lower())
    kw_score = int((hit_count / len(keywords)) * 20) if keywords else 0

    total_score = length_score + kw_score

    if total_score >= 80:
        suggestion = "标题长度合理，关键词覆盖充足，SEO表现优秀。"
    elif total_score >= 60:
        suggestion = "基本达标，建议补充核心关键词、微调标题长度。"
    else:
        suggestion = "SEO较差，请优化标题长度并植入更多核心关键词。"

    return {
        "score": total_score,
        "suggestion": suggestion
    }