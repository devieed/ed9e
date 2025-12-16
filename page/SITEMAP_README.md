# 🗺️ Sitemap 自动更新脚本

## 📝 简介

`update_sitemap.py` 是一个用于自动生成和更新 `sitemap.xml` 的 Python 3 脚本。它会读取 `games.json` 文件，自动为所有游戏页面以及静态页面生成符合搜索引擎标准的站点地图。

## ✨ 功能特性

- ✅ **纯 Python 3** - 无需安装任何第三方库
- ✅ **自动读取游戏** - 从 `./public/data/games.json` 自动解析所有游戏
- ✅ **多语言支持** - 为首页和游戏页面自动添加中英文链接
- ✅ **自动更新时间** - lastmod 自动设置为当前日期
- ✅ **可配置域名** - 主域名可在脚本中轻松配置
- ✅ **完整页面覆盖** - 包含首页、游戏页面、关于我们、隐私政策、服务条款

## 🚀 使用方法

### 基本使用

**在 `public` 目录下运行脚本**：

```bash
# 源码环境（开发时）
cd public
python3 update_sitemap.py

# 或者直接运行
cd /path/to/ed9e/public && python3 update_sitemap.py
```

**在编译后的环境运行**：

```bash
# 编译后（dist/根目录）
cd dist  # 或编译输出目录
python3 update_sitemap.py
```

> 💡 **智能路径设计**: 脚本放在 `public` 目录下，使用相对路径 `./data/games.json` 和 `./sitemap.xml`。
> 
> - **源码环境**: `public/data/games.json` → `public/sitemap.xml`
> - **编译环境**: `dist/data/games.json` → `dist/sitemap.xml`
> 
> 无需修改配置，自动适配两种环境！

### 运行输出示例

```
🚀 开始生成 Sitemap...
📂 读取游戏数据: ./public/data/games.json
✅ 成功加载 26 个游戏数据

🔨 生成 Sitemap XML...
💾 保存到: ./public/sitemap.xml
✅ Sitemap 已成功保存到: ./public/sitemap.xml

============================================================
📊 Sitemap 生成摘要
============================================================
🌐 主域名: https://ed9e.net
📅 更新日期: 2025-10-13
📄 静态页面: 4 个
🎮 游戏页面: 26 个
📝 总URL数: 30 个
💾 输出文件: ./public/sitemap.xml
============================================================

📄 静态页面列表:
  - Homepage: https://ed9e.net/
  - About Us: https://ed9e.net/about
  - Privacy Policy: https://ed9e.net/privacy-policy
  - Terms of Service: https://ed9e.net/terms-of-service

🎮 游戏页面: 26 个游戏已添加

✨ 更新完成！
```

## ⚙️ 配置说明

### 修改主域名

编辑 `update_sitemap.py` 文件，找到配置区域：

```python
# ==================== 配置区域 ====================
BASE_URL = "https://ed9e.net"  # 修改这里的域名
```

### 修改文件路径

```python
GAMES_JSON_PATH = "./data/games.json"  # games.json 路径（相对于脚本所在目录）
SITEMAP_OUTPUT_PATH = "./sitemap.xml"  # sitemap.xml 输出路径（相对于脚本所在目录）
```

> 📁 脚本位于 `public` 目录，路径是相对于脚本位置的

### 静态页面配置

在 `STATIC_PAGES` 列表中配置静态页面：

```python
STATIC_PAGES = [
    {
        "url": "/",
        "priority": "1.0",           # SEO 优先级
        "changefreq": "daily",       # 更新频率
        "comment": "Homepage",       # 注释
        "multilang": True            # 是否支持多语言
    },
    # ... 更多页面
]
```

### 游戏页面配置

```python
GAME_PAGE_CONFIG = {
    "priority": "0.8",       # 所有游戏页面的优先级
    "changefreq": "weekly",  # 更新频率
    "multilang": True        # 多语言支持
}
```

## 📊 生成的 Sitemap 结构

### 首页示例

```xml
<!-- Homepage -->
<url>
  <loc>https://ed9e.net/</loc>
  <lastmod>2025-10-13</lastmod>
  <changefreq>daily</changefreq>
  <priority>1.0</priority>
  <xhtml:link rel="alternate" hreflang="en" href="https://ed9e.net/" />
  <xhtml:link rel="alternate" hreflang="zh" href="https://ed9e.net/?lang=zh" />
</url>
```

### 游戏页面示例

```xml
<!-- Game: Ghost Archer / 幽灵射击 -->
<url>
  <loc>https://ed9e.net/play/ghost</loc>
  <lastmod>2025-10-13</lastmod>
  <changefreq>weekly</changefreq>
  <priority>0.8</priority>
  <xhtml:link rel="alternate" hreflang="en" href="https://ed9e.net/play/ghost" />
  <xhtml:link rel="alternate" hreflang="zh" href="https://ed9e.net/play/ghost?lang=zh" />
</url>
```

### 静态页面示例

```xml
<!-- Privacy Policy -->
<url>
  <loc>https://ed9e.net/privacy-policy</loc>
  <lastmod>2025-10-13</lastmod>
  <changefreq>monthly</changefreq>
  <priority>0.5</priority>
</url>
```

## 📋 页面优先级说明

| 页面类型 | 优先级 | 更新频率 | 说明 |
|---------|--------|---------|------|
| 首页 | 1.0 | daily | 最高优先级，每天更新 |
| 游戏页面 | 0.8 | weekly | 高优先级，每周更新 |
| 关于我们 | 0.6 | monthly | 中等优先级，每月更新 |
| 隐私政策 | 0.5 | monthly | 普通优先级，每月更新 |
| 服务条款 | 0.5 | monthly | 普通优先级，每月更新 |

## 🔄 自动化部署

### 添加到部署脚本

**方案1: 编译前更新（推荐）**

```bash
#!/bin/bash
# 编译前更新 sitemap（在 public 目录）
cd public && python3 update_sitemap.py && cd ..

# 编译项目（sitemap 会被复制到 dist）
npm run build
```

**方案2: 编译后更新**

```bash
#!/bin/bash
# 先编译
npm run build

# 在编译输出目录更新 sitemap
cd dist && python3 update_sitemap.py && cd ..
```

### Git Hook 示例

创建 `.git/hooks/pre-commit`：

```bash
#!/bin/bash
# 提交前自动更新 sitemap
cd public && python3 update_sitemap.py && cd ..
git add public/sitemap.xml
```

### Cron 定时任务

每天自动更新 sitemap：

```bash
# 编辑 crontab
crontab -e

# 源码环境（每天凌晨 2 点更新）
0 2 * * * cd /path/to/ed9e/public && python3 update_sitemap.py

# 或编译环境
0 2 * * * cd /path/to/dist && python3 update_sitemap.py
```

## 📁 文件结构

### 源码环境

```
ed9e/
├── public/
│   ├── update_sitemap.py      # 主脚本 ⭐
│   ├── SITEMAP_README.md      # 文档
│   ├── data/
│   │   └── games.json         # 游戏数据（输入）
│   └── sitemap.xml            # 生成的站点地图（输出）
└── ... 其他源码文件
```

### 编译后环境

```
dist/  (或其他输出目录)
├── update_sitemap.py          # 脚本随编译被复制到这里 ⭐
├── SITEMAP_README.md          # 文档
├── data/
│   └── games.json             # 游戏数据
├── sitemap.xml                # 站点地图
└── ... 其他静态文件
```

> ✨ **自动适配**: 脚本使用相对路径，在两种环境下都能正常工作！

## 🐛 常见问题

### Q: 运行脚本提示找不到 games.json？

**A:** 确保在 `public` 目录（或编译后的根目录）运行脚本。脚本会在同级目录的 `data/games.json` 查找游戏数据。

```bash
# ✅ 正确
cd public && python3 update_sitemap.py

# ❌ 错误（在项目根目录）
python3 update_sitemap.py
```

### Q: 如何验证生成的 sitemap 是否有效？

**A:** 使用以下工具验证：
- [Google Search Console](https://search.google.com/search-console)
- [XML Sitemap Validator](https://www.xml-sitemaps.com/validate-xml-sitemap.html)

### Q: 添加新游戏后需要重新运行脚本吗？

**A:** 是的，每次修改 `games.json` 后都需要重新运行脚本更新 sitemap。

### Q: 可以自定义某个游戏的优先级吗？

**A:** 目前所有游戏使用统一配置。如需自定义，可在 `games.json` 中添加优先级字段，并修改脚本代码。

## 📈 SEO 优化建议

1. **定期更新** - 建议每周或添加新游戏后更新 sitemap
2. **提交到搜索引擎**：
   - [Google Search Console](https://search.google.com/search-console)
   - [Bing Webmaster Tools](https://www.bing.com/webmasters)
3. **robots.txt 配置** - 在 `public/robots.txt` 中添加：
   ```
   Sitemap: https://ed9e.net/sitemap.xml
   ```

## 🔧 扩展功能

### 添加新的静态页面

在 `STATIC_PAGES` 列表中添加：

```python
{
    "url": "/contact",
    "priority": "0.7",
    "changefreq": "monthly",
    "comment": "Contact Us",
    "multilang": False
}
```

### 生成 sitemap 索引（多个 sitemap）

如果 URL 超过 50,000 个，可以修改脚本生成 sitemap index：

```python
# 未来可扩展为 sitemap index
# sitemap_index.xml
# ├── sitemap_static.xml
# ├── sitemap_games.xml
# └── sitemap_blog.xml
```

## 📝 更新日志

### v1.0.0 (2025-10-13)
- ✅ 初始版本发布
- ✅ 支持自动读取 games.json
- ✅ 支持多语言链接
- ✅ 自动更新时间戳
- ✅ 完整的静态页面支持

## 📄 许可证

本脚本为 ed9e 项目的一部分，使用与项目相同的许可证。

## 🤝 贡献

如有问题或建议，欢迎提交 Issue 或 Pull Request。

---

**最后更新**: 2025-10-13  
**作者**: ed9e Team  
**网站**: [https://ed9e.net](https://ed9e.net)

