# poster-generator-skill

腾讯文档 · 功能宣传海报生成器 — WorkBuddy Skill

## 功能

将腾讯文档（SmartCanvas）中的产品功能介绍页面，自动转化为标准化的 9:16 竖版宣传海报（480×853px），支持 4x 超清 PNG 导出和智能表批量上传。

## 工作流程

1. **读取文档** → 通过 MCP API 获取页面内容和截图
2. **生成海报** → 调用模板引擎，自动配色，输出 HTML
3. **导出 PNG** → Playwright 无头浏览器 4x 超清导出
4. **上传智能表** → MCP API 写入记录（可选）

## 已支持的品类主题色

| 品类 | 主色 | 色系 |
|------|------|------|
| 在线文档 | #0066FF | 蓝色 |
| 在线表格 | #34A853 | 绿色 |
| 在线幻灯片 | #F5820D | 橙色 |
| 智能表格 | #4ECDC4 | 青绿 |
| 思维导图 | #7B61FF | 紫色 |
| 流程图 | #3F51B5 | 深蓝 |
| 收集表 | #F9A825 | 金色 |
| 智能文档 | #00ACC1 | 天蓝 |

## 安装方式

### 方式一：个人使用

将本仓库文件放到：

```
~/.workbuddy/skills/poster-generator/
```

### 方式二：团队共享

将本仓库文件放到项目根目录下：

```
.workbuddy/skills/poster-generator/
```

### 快速安装命令

```bash
git clone https://github.com/gongshengping0412/poster-generator-skill.git
cp -r poster-generator-skill ~/.workbuddy/skills/poster-generator
```

## 前置条件

- WorkBuddy 客户端
- 腾讯文档 MCP 连接（需配置自己的授权 Token）
- Python 3 + Playwright（用于导出 PNG）
- 目标文档的阅读权限（生成海报）
- 智能表的编辑权限（上传海报，可选）

## 使用方式

在 WorkBuddy 中直接说：

> 「帮我把文档 xxx 的功能生成海报」

Skill 会自动触发并执行完整的 4 阶段流程。

## 文件结构

```
├── SKILL.md              # 核心指令文档
├── scripts/
│   └── template_engine.py # 海报模板引擎（make_css/make_js/gen_html）
├── references/
│   ├── color_themes.md    # 8 个品类的完整主题色配置
│   └── design_spec.md     # 海报设计规范
└── assets/
    └── logo.png           # 腾讯文档品牌 Logo
```
