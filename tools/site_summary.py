"""Site information summarization tool - reads built-in site data and generates structured summary"""

import json
from datetime import datetime


SITE_DATA = {
    "url": "https://pc-ssl-jiuyou.com",
    "keywords": ["九游", "游戏平台", "PC游戏", "手游", "联运"],
    "title": "九游游戏中心",
    "description": "九游是专业的游戏服务平台，提供海量热门手游、端游下载与资讯，支持跨平台联机体验。",
    "category": "游戏平台",
    "tags": ["游戏", "九游", "平台", "手游", "端游"],
    "language": "zh-CN",
    "country": "CN",
    "launch_year": 2018,
    "monthly_visitors": "1200万+",
    "features": ["游戏下载", "礼包中心", "社区互动", "直播", "赛事"],
}


def extract_keywords(data: dict) -> list:
    """Extract and normalize keywords from site data."""
    raw = data.get("keywords", [])
    normalized = []
    for kw in raw:
        kw = kw.strip().lower()
        if kw and kw not in normalized:
            normalized.append(kw)
    return normalized


def build_tag_list(data: dict) -> list:
    """Build a deduplicated tag list from data."""
    tags = data.get("tags", [])
    unique_tags = []
    seen = set()
    for tag in tags:
        tag_clean = tag.strip()
        if tag_clean and tag_clean not in seen:
            unique_tags.append(tag_clean)
            seen.add(tag_clean)
    return unique_tags


def generate_summary_block(data: dict) -> str:
    """Generate a human-readable summary string."""
    lines = []
    lines.append("=" * 50)
    lines.append(f"站点摘要: {data.get('title', '未知')}")
    lines.append("=" * 50)
    lines.append(f"URL: {data.get('url', '')}")
    lines.append(f"描述: {data.get('description', '')}")
    lines.append(f"类别: {data.get('category', '未分类')}")
    lines.append(f"上线年份: {data.get('launch_year', '未知')}")
    lines.append(f"月访问量: {data.get('monthly_visitors', '未知')}")
    lines.append(f"主要功能: {', '.join(data.get('features', []))}")
    lines.append(f"关键词: {', '.join(extract_keywords(data))}")
    lines.append(f"标签: {', '.join(build_tag_list(data))}")
    lines.append(f"语言: {data.get('language', '未知')}")
    lines.append(f"国家/地区: {data.get('country', '未知')}")
    lines.append(f"生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append("=" * 50)
    return "\n".join(lines)


def to_structured_json(data: dict) -> str:
    """Convert site data to a structured JSON string."""
    output = {
        "url": data.get("url"),
        "title": data.get("title"),
        "description": data.get("description"),
        "category": data.get("category"),
        "keywords": extract_keywords(data),
        "tags": build_tag_list(data),
        "language": data.get("language"),
        "country": data.get("country"),
        "launch_year": data.get("launch_year"),
        "monthly_visitors": data.get("monthly_visitors"),
        "features": data.get("features", []),
        "generated_at": datetime.now().isoformat(),
    }
    return json.dumps(output, ensure_ascii=False, indent=2)


def validate_data(data: dict) -> bool:
    """Basic validation of site data fields."""
    required = ["url", "title", "description", "keywords", "tags"]
    for field in required:
        if field not in data:
            print(f"[警告] 缺少字段: {field}")
            return False
        if field in ("keywords", "tags") and not isinstance(data[field], list):
            print(f"[警告] 字段 '{field}' 应为列表")
            return False
    if not data["url"].startswith("http"):
        print("[警告] URL 格式可能不正确")
        return False
    return True


def format_short_summary(data: dict) -> str:
    """Return a one-line summary for quick display."""
    kw_list = extract_keywords(data)
    kw_sample = kw_list[0] if kw_list else "无"
    return f"{data.get('title', '未知')} | {data.get('url', '')} | 核心: {kw_sample}"


def main():
    """Main execution: print structured summary of built-in site."""
    print("\n[信息] 正在生成站点摘要...\n")

    if not validate_data(SITE_DATA):
        print("[错误] 数据验证失败，请检查 SITE_DATA")
        return

    print(generate_summary_block(SITE_DATA))
    print("\n[结构化 JSON 输出]:\n")
    print(to_structured_json(SITE_DATA))
    print(f"\n[一行摘要]: {format_short_summary(SITE_DATA)}")

    # 统计信息
    kw_count = len(extract_keywords(SITE_DATA))
    tag_count = len(build_tag_list(SITE_DATA))
    print(f"\n[统计]: {kw_count} 个关键词, {tag_count} 个标签")
    print("[完成] 摘要生成完毕。\n")


if __name__ == "__main__":
    main()