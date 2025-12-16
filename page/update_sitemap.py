#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sitemap Generator for ed9e.net
自动生成和更新sitemap.xml的脚本

使用方法:
    python3 update_sitemap.py

配置:
    修改 BASE_URL 变量来更改主域名
"""

import json
import os
from datetime import datetime
from pathlib import Path


# ==================== 配置区域 ====================
BASE_URL = "https://ed9e.net"  # 主域名配置
GAMES_JSON_PATH = "./data/games.json"  # games.json 路径（相对于脚本所在目录）
SITEMAP_OUTPUT_PATH = "./sitemap.xml"  # sitemap.xml 输出路径（相对于脚本所在目录）

# 静态页面配置
STATIC_PAGES = [
    {
        "url": "/",
        "priority": "1.0",
        "changefreq": "daily",
        "comment": "Homepage",
        "multilang": True
    },
    {
        "url": "/about",
        "priority": "0.6",
        "changefreq": "monthly",
        "comment": "About Us",
        "multilang": False
    },
    {
        "url": "/privacy-policy",
        "priority": "0.5",
        "changefreq": "monthly",
        "comment": "Privacy Policy",
        "multilang": False
    },
    {
        "url": "/terms-of-service",
        "priority": "0.5",
        "changefreq": "monthly",
        "comment": "Terms of Service",
        "multilang": False
    }
]

# 游戏页面配置
GAME_PAGE_CONFIG = {
    "priority": "0.8",
    "changefreq": "weekly",
    "multilang": True
}
# ==================== 配置区域结束 ====================


def load_games_data(json_path):
    """
    加载并解析 games.json 文件
    
    Args:
        json_path (str): games.json 文件路径
        
    Returns:
        list: 游戏数据列表
    """
    try:
        with open(json_path, 'r', encoding='utf-8') as f:
            games = json.load(f)
        print(f"✅ 成功加载 {len(games)} 个游戏数据")
        return games
    except FileNotFoundError:
        print(f"❌ 错误: 找不到文件 {json_path}")
        return []
    except json.JSONDecodeError as e:
        print(f"❌ 错误: JSON 解析失败 - {e}")
        return []


def get_current_date():
    """
    获取当前日期（ISO格式）
    
    Returns:
        str: 当前日期，格式为 YYYY-MM-DD
    """
    return datetime.now().strftime('%Y-%m-%d')


def create_url_entry(url, lastmod, changefreq, priority, comment=None, multilang=False):
    """
    创建单个 URL 条目的 XML
    
    Args:
        url (str): URL 路径
        lastmod (str): 最后修改日期
        changefreq (str): 更新频率
        priority (str): 优先级
        comment (str, optional): 注释
        multilang (bool): 是否包含多语言链接
        
    Returns:
        str: XML 格式的 URL 条目
    """
    full_url = f"{BASE_URL}{url}" if url != "/" else BASE_URL + "/"
    
    xml_lines = []
    
    # 添加注释
    if comment:
        xml_lines.append(f"  <!-- {comment} -->")
    
    xml_lines.append("  <url>")
    xml_lines.append(f"    <loc>{full_url}</loc>")
    xml_lines.append(f"    <lastmod>{lastmod}</lastmod>")
    xml_lines.append(f"    <changefreq>{changefreq}</changefreq>")
    xml_lines.append(f"    <priority>{priority}</priority>")
    
    # 添加多语言链接
    if multilang:
        lang_suffix = "?lang=zh" if url != "/" else "?lang=zh"
        xml_lines.append(f'    <xhtml:link rel="alternate" hreflang="en" href="{full_url}" />')
        xml_lines.append(f'    <xhtml:link rel="alternate" hreflang="zh" href="{full_url}{lang_suffix}" />')
    
    xml_lines.append("  </url>")
    xml_lines.append("")  # 空行
    
    return "\n".join(xml_lines)


def generate_sitemap(games_data):
    """
    生成完整的 sitemap.xml 内容
    
    Args:
        games_data (list): 游戏数据列表
        
    Returns:
        str: 完整的 sitemap XML 内容
    """
    current_date = get_current_date()
    
    # XML 头部
    xml_content = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"',
        '        xmlns:xhtml="http://www.w3.org/1999/xhtml">',
        ''
    ]
    
    # 添加静态页面
    for page in STATIC_PAGES:
        url_entry = create_url_entry(
            url=page["url"],
            lastmod=current_date,
            changefreq=page["changefreq"],
            priority=page["priority"],
            comment=page["comment"],
            multilang=page.get("multilang", False)
        )
        xml_content.append(url_entry)
    
    # 添加游戏页面
    for game in games_data:
        game_id = game.get("id", "")
        if not game_id:
            continue
            
        game_name_en = game.get("name", {}).get("en", game_id)
        game_name_zh = game.get("name", {}).get("zh", game_name_en)
        
        # 使用中英文名称作为注释
        comment = f"Game: {game_name_en}"
        if game_name_zh != game_name_en:
            comment += f" / {game_name_zh}"
        
        url_entry = create_url_entry(
            url=f"/play/{game_id}",
            lastmod=current_date,
            changefreq=GAME_PAGE_CONFIG["changefreq"],
            priority=GAME_PAGE_CONFIG["priority"],
            comment=comment,
            multilang=GAME_PAGE_CONFIG["multilang"]
        )
        xml_content.append(url_entry)
    
    # XML 结尾
    xml_content.append('</urlset>')
    xml_content.append('')  # 文件末尾空行
    
    return "\n".join(xml_content)


def save_sitemap(content, output_path):
    """
    保存 sitemap.xml 文件
    
    Args:
        content (str): XML 内容
        output_path (str): 输出文件路径
        
    Returns:
        bool: 是否成功保存
    """
    try:
        # 确保输出目录存在
        output_dir = os.path.dirname(output_path)
        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"✅ Sitemap 已成功保存到: {output_path}")
        return True
    except Exception as e:
        print(f"❌ 错误: 保存文件失败 - {e}")
        return False


def print_summary(games_count, output_path):
    """
    打印生成摘要
    
    Args:
        games_count (int): 游戏数量
        output_path (str): 输出文件路径
    """
    total_urls = len(STATIC_PAGES) + games_count
    
    print("\n" + "="*60)
    print("📊 Sitemap 生成摘要")
    print("="*60)
    print(f"🌐 主域名: {BASE_URL}")
    print(f"📅 更新日期: {get_current_date()}")
    print(f"📄 静态页面: {len(STATIC_PAGES)} 个")
    print(f"🎮 游戏页面: {games_count} 个")
    print(f"📝 总URL数: {total_urls} 个")
    print(f"💾 输出文件: {output_path}")
    print("="*60)
    
    # 列出静态页面
    print("\n📄 静态页面列表:")
    for page in STATIC_PAGES:
        url = BASE_URL + page["url"]
        print(f"  - {page['comment']}: {url}")
    
    print(f"\n🎮 游戏页面: {games_count} 个游戏已添加")
    print("\n✨ 更新完成！")


def main():
    """
    主函数
    """
    print("🚀 开始生成 Sitemap...")
    print(f"📂 读取游戏数据: {GAMES_JSON_PATH}")
    
    # 加载游戏数据
    games_data = load_games_data(GAMES_JSON_PATH)
    
    if not games_data:
        print("⚠️  警告: 未找到游戏数据，将只生成静态页面")
    
    # 生成 sitemap
    print(f"\n🔨 生成 Sitemap XML...")
    sitemap_content = generate_sitemap(games_data)
    
    # 保存文件
    print(f"💾 保存到: {SITEMAP_OUTPUT_PATH}")
    success = save_sitemap(sitemap_content, SITEMAP_OUTPUT_PATH)
    
    if success:
        # 打印摘要
        print_summary(len(games_data), SITEMAP_OUTPUT_PATH)
    else:
        print("\n❌ Sitemap 生成失败！")
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())

