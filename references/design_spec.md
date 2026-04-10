# 腾讯文档 · 功能宣传海报 — 完整设计提示词

> **用途**：制作下一张腾讯文档功能宣传海报时，将此提示词完整发给 AI，确保整体风格与「智能链接」海报保持一致。

---

## 一、总体要求

请用**纯 HTML + CSS + 内联 JS** 制作一张腾讯文档功能宣传海报，要求：

- 单文件 `.html`，无需任何构建工具
- 页面打开即可预览海报效果
- 页面上方提供**两个导出按钮**（高清 3x / 超清 4x），点击可导出 PNG
- 使用 html2canvas（CDN 引入）实现截图导出
- 图片资源放在同级 `assets/` 目录下

---

## 二、海报尺寸与基础参数

| 参数 | 值 |
|------|------|
| 宽度 | 480px |
| 高度 | 1080px |
| 比例 | 4:9（竖版海报） |
| 圆角 | 16px |
| 外阴影 | `0 40px 100px rgba(0,80,255,0.3), 0 0 0 1px rgba(255,255,255,0.05)` |

---

## 三、字体系统

```css
font-family: 'Noto Sans SC', -apple-system, BlinkMacSystemFont, "PingFang SC", "Microsoft YaHei", sans-serif;
```

通过 Google Fonts 引入：
```css
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@300;400;500;600;700;900&display=swap');
```

### 字号层级

| 元素 | 字号 | 字重 | 颜色 |
|------|------|------|------|
| 主标题 h1 | 28px | 900 | #FFFFFF |
| 主标题高亮词 .hl | 28px | 900 | 渐变 #5CC8FF → #A8E4FF（background-clip:text） |
| 副标题 | 11.5px | 400 | rgba(255,255,255,0.65) |
| 品牌名 | 14px | 700 | #FFFFFF |
| 品牌副文字 | 10.5px | 400 | rgba(255,255,255,0.6) |
| 胶囊标签文字 | 10.5px | 500 | rgba(255,255,255,0.85) |
| 亮点数字 | 20px | 900 | #FFFFFF |
| 亮点数字单位 small | 11px | 600 | opacity 0.8 |
| 亮点标签 | 9px | 500 | rgba(255,255,255,0.50) |
| 类型标签 .tag | 10.5px | 500 | rgba(255,255,255,0.80) |
| 卡片标题 | 14px | 700 | #111 |
| 步骤标题 | 12px | 600 | #1a1a2e |
| 步骤描述 | 10.5px | 400 | #555 |
| 快捷键 .kbd | 9.5px | 600 | #0052CC（等宽字体） |
| 场景标题 | 11.5px | 600 | #111 |
| 场景描述 | 10px | 400 | #666 |
| 场景价值标签 | 9px | 600 | #FFFFFF |
| 截图说明 | 9px | 500 | #666 |
| Footer 图标文字 | 8.5px | 500 | rgba(255,255,255,0.55) |
| Footer 标语 | 8.5px | 400 | rgba(255,255,255,0.38) |

---

## 四、配色体系

### 背景色（深蓝渐变）

```css
background:
  radial-gradient(ellipse 130% 50% at 90% 5%, rgba(56,152,255,0.35) 0%, transparent 55%),
  radial-gradient(ellipse 80% 40% at 50% 50%, rgba(30,100,220,0.15) 0%, transparent 60%),
  radial-gradient(ellipse 70% 50% at 10% 90%, rgba(0,60,180,0.40) 0%, transparent 50%),
  linear-gradient(170deg, #0B55E0 0%, #0044BB 28%, #003399 52%, #001F66 100%);
```

### 功能色

| 用途 | 色值 |
|------|------|
| 主色（蓝） | #0066FF |
| 主色渐变 | `linear-gradient(135deg, #0066FF, #3388FF)` |
| 操作卡片顶部色条 | `linear-gradient(90deg, #0066FF, #38A1FF)` |
| 场景色（绿） | #00B86B |
| 场景渐变 | `linear-gradient(135deg, #00B86B, #009955)` |
| 场景卡片顶部色条 | `linear-gradient(90deg, #00B86B, #00D68F)` |
| 标题高亮渐变 | `linear-gradient(90deg, #5CC8FF, #A8E4FF)` |
| 导出时高亮替代色 | #8AD8FF（纯色，用于 html2canvas 兼容） |
| 胶囊绿点 | #00E676 |
| 快捷键背景 | #EBF3FF |
| 快捷键文字 | #0052CC |
| 快捷键边框 | #D0E2FF |

### 白色卡片

```css
background: rgba(255,255,255,0.97);
border-radius: 14px;
box-shadow: 0 8px 30px rgba(0,0,0,0.10), 0 1px 2px rgba(0,0,0,0.04);
```

卡片顶部有 3px 高的渐变色条（`::before` 伪元素），不同卡片用不同色系。

---

## 五、背景装饰元素体系

所有装饰不可喧宾夺主，透明度控制在 2%~16%。

### 1. 网格底纹
- 36×36px 白色网格线，opacity 0.035

### 2. 光晕（glow）
- **右上光晕**：340×340px，`rgba(80,170,255,0.22)`，top:-100px，right:-120px
- **左下光晕**：280×280px，`rgba(0,120,255,0.14)`，bottom:60px，left:-110px
- **中部柔光**：260×260px，`rgba(50,140,255,0.10)`，top:380px，right:-60px

### 3. 浮动圆环（ring）
- 4 个不同大小（90px/48px/64px/36px）的半透明边框圆环
- 均有 `drift` 缓动飘浮动画（6~10s 不等周期，带延迟错开）

### 4. 小菱形（diamond）
- 4 个不同大小（16px/10px/12px/8px），旋转 45°
- 浅蓝色半透明填充，`drift` 动画

### 5. SVG 装饰层
- **柔和贝塞尔曲线**：5 条白色极淡曲线（stroke 0.02~0.035），连接上下板块
- **节点光点**：曲线交汇处的小圆点（r=1.8~2.5px）
- **十字星**：3 个不同位置的微型十字星（opacity 0.05~0.08）
- **主题图标**：与功能主题相关的图标装饰（如链接功能用链条图标），opacity 0.04~0.07
- 所有 SVG 装饰使用 viewBox="0 0 480 1080"，覆盖整个海报

### 6. 小点矩阵（dots）
- 4 组点阵，分布在海报四角/四边
- 每个点 3×3px，白色 opacity 0.10
- 使用 CSS Grid 排列，间距 7px

### 7. 分隔光线（divider-glow）
- 两条水平极淡光线，标记板块过渡位置
- `linear-gradient(90deg, transparent, rgba(100,180,255,0.12), transparent)`
- 左右各缩进 30px

### 8. 动画

```css
@keyframes drift {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-10px); }
}
@keyframes pulse {
  0%, 100% { opacity: 0.6; }
  50% { opacity: 1; }
}
```

---

## 六、三段式内容布局结构

海报内容区使用 `flex-direction: column` 纵向排列，分为三大板块：

### 板块一：标题区（flex: 0 0 auto，约占 1/5）

padding: `20px 24px 14px`

按顺序包含以下内容：

1. **Logo 栏**（`.header`）
   - 左侧：白色 32×32px 圆角容器（border-radius:8px），内嵌腾讯文档 logo 图片（`assets/logo.png`，22×22px）
   - 品牌名「腾讯文档」14px 白色粗体
   - 竖线分隔符
   - 副标题「功能指南」10.5px 半透明白色
   - margin-bottom: 12px

2. **主标题区**（`.hero`）居中对齐
   - 胶囊标签：毛玻璃效果（`backdrop-filter:blur(6px)`），绿色呼吸小圆点 + 标签文字（如「效率新功能」）
   - h1 标题：白色 + 高亮词用 `background-clip:text` 渐变
   - 副标题：两行居中描述文案
   - margin-bottom: 10px

3. **亮点数据条**（`.highlight-bar`）居中
   - 3 个数据项横排，每个包含大号数字 + 小号单位 + 标签
   - 数据内容根据功能特性变化

4. **类型标签**（`.tags`）居中
   - 3 个标签横排，带 emoji + 文字
   - 半透明白色背景 + 边框

### 板块二：操作路径（flex: 1 1 0，占剩余空间）

padding: `0 24px`

- 一张白色圆角卡片（`.card-op`），内部 flex:1 撑满
- 卡片顶部 3px 蓝色渐变色条
- 图标 + 标题「操作路径」
- 2 个操作步骤（编号圆圈 + 标题 + 描述文案）
- **截图展示区**（`.ui-demo`）：flex:1 撑满卡片剩余空间
  - 两张截图并排，各自在圆角容器中（border + shadow）
  - 图片 object-fit:contain 居中
  - 底部有说明文字

### 板块三：应用场景 + 底部（flex: 0 0 auto）

padding: `12px 24px 16px`

1. **场景卡片**（`.card-sc`）
   - 卡片顶部 3px 绿色渐变色条
   - 图标 + 标题「应用场景」
   - 2 个场景条目：emoji 图标 + 标题 + 描述 + 价值标签（绿色胶囊）

2. **Footer**
   - 4 个功能图标横排（半透明容器 + emoji + 文字）
   - 渐变分隔线
   - 底部标语「腾讯文档 · 让协作更高效」（不放网址）

---

## 七、导出功能技术规范

### 导出按钮

- 两个按钮：3x 高清（蓝色）/ 4x 超清（绿色）
- 放在海报上方，不包含在海报截图范围内
- 点击时显示 loading 动画，禁止重复点击

### html2canvas 配置

```javascript
html2canvas(poster, {
  scale: exportScale,    // 3 或 4
  useCORS: true,
  allowTaint: true,
  backgroundColor: null,
  width: 480,
  height: 1080,
  logging: false
});
```

### 已知问题与修复

#### 1. `background-clip:text` 不兼容
html2canvas 不支持 `background-clip:text`，导出时渐变文字变成色块。

**解决方案**：导出前调用 `fixGradientText()` 函数，临时将渐变替换为纯色 `#8AD8FF`，导出后恢复。

#### 2. 图片模糊
img 标签在高倍导出时分辨率不够。

**解决方案**：导出前调用 `replaceImgsWithCanvas()` 函数，将每个 img 替换为物理像素 = CSS尺寸 × exportScale 的 canvas，手动绘制高清图像，导出后恢复。

### 导出文件名格式
```
腾讯文档-[功能名]海报@[倍率]x.png
```

---

## 八、页面整体结构（body）

```
body（#111827 深灰背景，居中）
├── .export-bar（导出按钮区）
│   ├── 导出高清 PNG（3x）
│   └── 导出超清 PNG（4x）
├── .poster（海报主体 480×1080）
│   ├── .poster-bg（多层渐变背景）
│   ├── .grid-bg（网格底纹）
│   ├── .deco × N（光晕/圆环/菱形装饰）
│   ├── .deco.link-deco（SVG 装饰层）
│   ├── .deco.dots × 4（点矩阵）
│   ├── .divider-glow × 2（分隔光线）
│   └── .content（内容层 z-index:10）
│       ├── .section-title（板块一：标题区）
│       ├── .section-operation（板块二：操作路径）
│       └── .section-scene（板块三：场景 + Footer）
└── .export-tip（底部提示文字）
```

---

## 九、制作下一张海报时需要替换的内容

制作新功能海报时，保持以上所有样式/布局/配色/装饰/导出逻辑不变，只替换以下内容：

| 需要替换的内容 | 位置 | 说明 |
|---------------|------|------|
| `<title>` | head | 改为新功能名称 |
| 胶囊标签文字 | `.hero-pill span` | 如「效率新功能」「协作新体验」等 |
| h1 主标题 | `.hero h1` | 新功能标题，高亮词用 `<span class="hl">` 包裹 |
| 副标题 | `.hero-sub` | 两行功能描述 |
| 亮点数据 | `.highlight-bar` | 3 个关键数据指标 |
| 类型标签 | `.tags` | 3 个功能分类标签（emoji + 文字） |
| 操作步骤 | `.step` | 修改步骤内容、数量可调整 |
| 截图图片 | `.ui-demo img` | 替换为新功能的截图（放 assets/ 下） |
| 截图说明 | `.ui-box-cap` | 修改截图底部文字 |
| 场景条目 | `.sc` | 修改场景标题、描述、价值标签 |
| SVG 主题图标 | `.link-deco` 内 | 将链条图标替换为与新功能相关的图标（如表格、图表等） |
| 导出文件名 | JS `link.download` | 修改为新功能名 |
| Footer 图标 | `.footer-icons` | 4 个功能亮点（可保持或调整） |

---

## 十、关键设计原则（必须遵守）

1. **不要有大面积空白区域**，各板块间距紧凑，装饰元素填充过渡空间
2. **装饰元素低调不花哨**，所有装饰的透明度控制在 2%~16%，不可喧宾夺主
3. **卡片内容饱满**，操作路径卡片使用 flex:1 撑满中间区域，截图区自适应
4. **高亮词使用渐变文字**（`background-clip:text`），但导出时必须临时替换为纯色
5. **图片导出必须高清**，使用 canvas 手绘替换 img 的方案
6. **Logo 使用真实图片**（`assets/logo.png`），不使用 SVG 手绘
7. **底部不放网址**，只保留品牌标语
8. **整体视觉层级**：深蓝背景 → 半透明装饰层 → 白色内容卡片 → 白色文字信息
