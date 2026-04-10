---
name: poster-generator
description: "This skill generates feature promotion posters from Tencent Docs content documents. It should be used when users want to create standardized 9-16 vertical posters for product features, including reading document content via MCP API, downloading screenshots, generating HTML posters with parameterized theme colors, exporting 4x PNG, and uploading to smartsheet. Trigger phrases include generating posters, feature posters, highlight posters, or any poster creation request."
---

# 腾讯文档 · 功能宣传海报生成器

## 概述

本 Skill 将腾讯文档智能文档（SmartCanvas）中的产品功能介绍页面，自动转化为标准化的 9:16 竖版宣传海报（480×853px），支持 4x 超清导出和智能表批量上传。

## 前置条件

- 腾讯文档 MCP 连接可用（端点: `https://docs.qq.com/openapi/mcp`）
- Python 3 环境，已安装 `playwright`（用于无头浏览器导出 PNG）
- 用户提供目标文档的 `file_id`

## 核心工作流（4 阶段）

### 阶段 1：读取文档内容 + 下载截图

**输入**：文档 `file_id`、目标品类的父页面 ID（或自动从顶层页面发现）

**操作流程**：

1. 调用 `smartcanvas.get_top_level_pages` 获取文档顶层结构
2. 定位目标品类页面，获取其子页面列表
3. 对每个子页面调用 `smartcanvas.read`（支持分页 `next_token`），读取 MDX 内容
4. 从 MDX 中提取：
   - **标题**：匹配 `title:` 字段
   - **功能简介**：`功能简介`/`功能介绍` section 下的段落
   - **操作步骤**：`操作流程`/`操作步骤` section 下的内容
   - **应用场景**：`应用场景`/`使用场景` section 下的内容
   - **截图 URL**：匹配 `Image src="..." /` 标签和 `![](url)` markdown 图片
5. 下载每个功能最佳 2 张截图到 `assets/` 目录，需带 `Referer: https://docs.qq.com/` 头

**输出**：`{category}_pages.json`（页面数据）、`{category}_images.json`（截图映射）、`assets/` 下的截图文件

参考脚本逻辑：`scripts/fetch_doc_pages.py`

### 阶段 2：生成海报 HTML

**输入**：页面数据 JSON、截图文件、主题色配置

**操作流程**：

1. 读取 `scripts/template_engine.py` 中的三个核心函数：
   - `make_css(main, main2, dark, darkest, glow_rgb, diamond_rgb, hl_light, hl_lighter, pill_dot, pill_dot_shadow, op_color, op_color2, op_dark, sc_color, sc_color2, sc_dark, sc_bg, sc_border, shadow_rgb, bg_end)` — 生成参数化 CSS
   - `make_js(hl_color, sc_grad0, sc_grad1)` — 生成导出修复 JS
   - `gen_html(css, js, config)` — 生成完整 HTML 海报

2. 为每个功能编写 `config` 字典，字段说明见 `references/poster_config_spec.md`

3. 根据品类从 `references/color_themes.md` 选取主题色参数

4. 调用 `gen_html()` 生成 HTML 文件，命名格式：`poster-{prefix}-{序号}-{功能名}.html`

**关键设计规范**：

- 海报尺寸：480×853px（9:16 竖版）
- 三段式布局：标题区 → 操作路径卡片（含截图）→ 应用场景 + Footer
- 操作路径和应用场景使用不同的配色做区分
- 价值点数量：2-3 个，避免重复用词（如"1键"、"ALL"）
- 场景条目：2-3 条，每条含 emoji + 标题 + 描述 + 价值标签
- 完整设计规范见 `references/design_spec.md`

**输出**：`poster-{prefix}-*.html` 文件

### 阶段 3：导出 4x 超清 PNG

**操作流程**：

1. 启动本地 HTTP 服务器（`python3 -m http.server 8899`）
2. 使用 Playwright 无头浏览器逐个打开海报 HTML
3. 在页面中执行导出修复链（必须按顺序）：
   - `fixGradientText`：将 `background-clip:text` 渐变文字临时替换为纯色
   - `replaceScValWithCanvas`：将 `.sc-val` 场景标签用 Canvas 重绘
   - `replaceImgsWithCanvas`：将截图用高清 Canvas 重绘
4. 调用 `html2canvas` 导出 4x PNG（`scale:4, width:480, height:853`）
5. 保存到 `exports/` 目录

**注意**：不同品类的 `hl_color`（高亮替换色）和 `sc_grad`（场景标签渐变色）不同，需从主题色配置中获取。

参考脚本逻辑：`scripts/export_upload.py`

### 阶段 4：上传到智能表

**操作流程**：

1. 将导出的 PNG 转为 base64，调用 `upload_image` MCP 工具上传
2. 获取返回的 `image_id`
3. 调用 `smartsheet.add_records` 写入记录，字段格式：
   - `版本`：`[{"text": "企微私有化"}]`
   - `类别`：`[{"text": "品类名称", "type": "text"}]`
   - `日期`：毫秒时间戳字符串
   - `功能标题`：`[{"text": "标题", "type": "text"}]`
   - `图片`：`[{"imageID": "xxx"}]`

**默认智能表**：`file_id: LNEyfbXemqGd`，`sheet_id: t00i2h`

## 海报配置字段说明

每张海报的 `config` 字典包含以下字段：

| 字段 | 类型 | 说明 |
|------|------|------|
| `cat` | str | 品类名称（如"在线文档"） |
| `short` | str | 功能简称（如"智能链接"） |
| `hl` | str | 主标题 HTML，高亮词用 `span class="hl"` 包裹 |
| `sub1` | str | 副标题第一行 |
| `sub2` | str | 副标题第二行 |
| `pill` | str | 胶囊标签文字（如"效率新功能"） |
| `stats` | list | 价值点数据，2-3 个元组 `(数字, 单位, 标签)` |
| `tags` | list | 3 个标签文字 |
| `s1t` / `s1d` | str | 步骤 1 标题 / 描述 |
| `s2t` / `s2d` | str | 步骤 2 标题 / 描述 |
| `imgs` | list | 截图文件名列表（1-2 个） |
| `tips` | list | 截图底部说明文字 |
| `scenes` | list | 场景条目，元组 `(emoji, 标题, 描述, 价值标签)` |
| `footer` | list | Footer 图标，元组 `(emoji, 文字)` |
| `btn2_c1/btn2_c2/btn2_shadow` | str | 第二个导出按钮颜色 |

当只有 1 张截图时，还可提供 `side` 字段（侧边栏图标列表）来填充空间。

## 文案编写规范

- 价值点不反复使用相同前缀词（如"1键"、"ALL"），每张海报使用不同的描述词
- 同一张海报内不重复使用相同词语
- 场景描述真实具体，不夸大数据指标
- 操作路径描述优先单行展示
- emoji 图标：操作路径用 ⚡，应用场景用 🎯

## 用户交互指引

当用户请求生成海报时，按以下步骤交互：

1. 确认文档 `file_id`（必须）
2. 确认品类名称和主题色（可选，参考 `references/color_themes.md`）
3. 确认是否需要上传到智能表（可选）
4. 执行 4 阶段工作流
5. 生成后打开全部 HTML 预览供用户检查
6. 用户确认后执行导出和上传
