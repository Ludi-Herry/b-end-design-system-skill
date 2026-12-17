# 01 设计系统基石：Tokens 与基础规范 (Tokens & Foundations)

本规范定义 B 端界面中最底层的视觉物理法则与语义 Token。所有上层组件（原子、复合、页面）必须严格继承本规范，严禁硬编码任意色彩、圆角、阴影或边框。

## 顶层极简主义与三效协同哲学 (UX × DX × AX)

1. **The Linear / Apple Notes Standard**：像 Linear 官网或 Apple Notes 一样纯粹克制——**简单目的、简单架构、简单设计、简单实现**。
2. **空间即解释 (Layout as Explanation)**：删除标语、辅助文本和次要标签，避免不必要的辅助说明。让布局、信息密度与视觉层级自身发挥解释作用——**如果一个页面必须靠辅助文案才能看懂，不要加字，去修复布局**。
3. **UX × DX × AX 三效协同铁律**：每个架构或视觉决定都必须同时提升：
   - **UX（用户体验）**：低认知负荷、高扫描效率、零误操作；
   - **DX（开发者体验）**：组件语义唯一、4px 栅格可预测、无散落硬编码；
   - **AX（智能体体验 / Agent Experience）**：外置确定性变量契约（Design Token + `components.manifest.json`）与脚本门禁，让 AI 协作时不靠死记硬背、不漂移、直接拼装即正确。

---

## 一、色彩变量体系 (Color System)

B 端产品追求**长时间工作的低视觉疲劳、极高的信息扫描效率、精准的业务状态识别**。

### 1. 颜色分层架构

| 层次 | 变量前缀 | 说明与用法 |
| --- | --- | --- |
| **基础色盘 (Palette)** | `--color-blue-500` 等 | 物理色值阶梯（100-900），包含冷暖灰度与彩阶。业务代码**禁止直接使用**。 |
| **语义 Token (Semantic)** | `--color-brand-primary` 等 | 将色彩赋予功能职责。业务代码**必须使用**此层。 |
| **组件级 Token (Component)** | `--btn-primary-bg` 等 | 组件内部定制重写时使用，默认引用语义 Token。 |

### 2. 中性色微倾向法则 (Tinted Neutrals)

纯黑灰（`#000000` / `#808080`）在现代界面中显得沉闷死板。**中性色灰阶必须带微弱的主题色倾向**：
- 偏科技蓝品牌：中性色混合 2%–4% 的冷蓝（如 `slate` 或 `zinc` 偏蓝倾向），使文字、背景与主色浑然一体。
- 偏温暖/活力品牌：中性色混合极微弱的暖灰（如 `stone`）。

### 3. 核心语义 Token 清单

```css
:root {
  /* 页面与表面底色 */
  --color-bg-canvas: #f8fafc;       /* 整个 App 页面底色 */
  --color-bg-surface: #ffffff;      /* 卡片、表格、面板等内容承载面 */
  --color-bg-subtle: #f1f5f9;       /* 浅灰底，用于斑马纹、标签背景、输入框悬浮 */
  --color-bg-muted: #e2e8f0;        /* 禁用态背景、次级分割区底色 */

  /* 文字层级（保证对比度 WCAG AA 级以上） */
  --color-text-primary: #0f172a;    /* 主要标题、正文、强强调（Slate 900） */
  --color-text-secondary: #475569;  /* 次要信息、表头、属性标签、说明文案（Slate 600） */
  --color-text-tertiary: #94a3b8;   /* 占位符、图标辅助、不可用提示（Slate 400） */
  --color-text-disabled: #cbd5e1;   /* 禁用文字（Slate 300） */

  /* 边框体系 */
  --color-border-subtle: rgba(226, 232, 240, 0.8); /* 0.5px 精细微边框 */
  --color-border-default: #e2e8f0;                 /* 标准容器外框、输入框默认框 */
  --color-border-hover: #94a3b8;                   /* 悬浮交互态边框 */
  --color-border-focus: #3b82f6;                   /* 聚焦外光圈/主边框 */

  /* 品牌主色 */
  --color-brand-primary: #2563eb;   /* 主行动点、选中高亮、主按键 */
  --color-brand-hover: #1d4ed8;     /* 悬浮加深态 */
  --color-brand-active: #1e40af;    /* 按下激活态 */
  --color-brand-subtle: #eff6ff;    /* 品牌浅底（浅底深字 Badge、选中行背景） */

  /* 状态与语义色（四态） */
  --color-status-success: #16a34a;  /* 成功、正常、已完成、健康 */
  --color-status-success-bg: #f0fdf4;
  --color-status-warning: #ea580c;  /* 预警、待办、审核中、部分异常 */
  --color-status-warning-bg: #fff7ed;
  --color-status-danger: #dc2626;   /* 危险、阻断、错误、严重故障、扣款 */
  --color-status-danger-bg: #fef2f2;
  --color-status-info: #0284c7;     /* 运行中、常规提示、中性系统通知 */
  --color-status-info-bg: #f0f9ff;
}
```

### 4. 深色模式四铁律 (Dark Mode ≠ 简单反色 · EP28)

依据 Apple HIG Dark Mode、Material Design Dark Theme 与 WCAG 2.1，深色模式严禁“黑白简单对调”（纯黑底 + 纯白字），否则卡片与背景糊成一片、写死的深色图标在黑底上消失、白底图片像灯泡一样刺眼。必须严格落实以下四处改造：

1. **背景用深灰，不用纯黑（`#000000`）**：深灰底能让投影仍隐约可见，同时降低高对比浅色文字在纯黑底上带来的眩光与视觉疲劳。
2. **层级靠“越靠前越亮”拉开（Elevation by Luminance）**：浅色模式靠阴影分前后，深色底上阴影几乎隐身，必须靠表面明度递增区分层次——**页面底层背景最暗 $\rightarrow$ 卡片表面亮一档 $\rightarrow$ 弹出的 Popover / Modal / Drawer 再亮一档**。
3. **每个语义色与自定义色单独配深色版**：禁止写死浅色字色或图标色；红/绿/蓝等语义色须分别定义亮版与暗版，正文与背景对比度严守 **$\ge 4.5:1$**（小字与高标准场景争取 **$7:1$**，大字 $\ge 3:1$）。
4. **白底图片适度压暗**：直接放进深色页面的白底图（如商品图、架构白底图）会显得发光扎眼，须通过 `filter: brightness(0.85~0.92)` 或提供暗色适配素材适度压暗。

```css
/* 深色模式表面明度递增示范（越靠前越亮） */
.dark {
  --color-bg-canvas: #0f1419;       /* 最暗：页面基底（深灰非纯黑） */
  --color-bg-surface: #182028;      /* 亮一档：卡片与主容器 */
  --color-bg-elevated: #222c37;     /* 再亮一档：Dropdown / Popover / Modal / Drawer */
}
.dark img.light-bg-media {
  filter: brightness(0.88);         /* 防止白底图片在暗色界面发光刺眼 */
}
```

---

## 二、0.5px 精细微边框规范 (0.5px Micro-Borders)

### 1. 核心设计原则
- **拒绝粗黑边框**：B 端系统最容易被浓重的 `1px solid #ccc` 搞得像上世纪表格。现代高级感的核心是**轻盈、通透、边界分明却不抢视觉重心**。
- **高 DPI 适配**：Retina 屏与 2K/4K 屏幕下，支持真正渲染 0.5px 的分割线与微边框。

### 2. 标准工程实现配方

```css
/* 配方 A：Tailwind / CSS 标准半透明微边框（首选） */
.border-subtle {
  border: 1px solid rgba(226, 232, 240, 0.7); /* 视觉效果等价于高清屏下的细腻边线 */
}

/* 配方 B：Retina 级物理 0.5px 分割线（用于卡片组、列表横线） */
.hairline-b {
  position: relative;
}
.hairline-b::after {
  content: "";
  position: absolute;
  left: 0;
  bottom: 0;
  right: 0;
  height: 1px;
  background-color: var(--color-border-subtle);
  transform: scaleY(0.5);
  transform-origin: 0 100%;
}
```

---

## 三、光学对齐与同心圆角 (Optical Alignment & Concentric Radius)

### 1. 同心圆角几何法则 (Concentric Radius Formula)

外层圆角与内层元素圆角如果相同，会出现内角显得“太尖”或留白不匀的视觉挤压缺陷。**必须严格执行同心圆角法则**：

$$R_{outer} = R_{inner} + Padding$$

例如：
- 外层容器内边距 `p-4`（16px），内部按钮圆角为 `r-md`（6px）时：
  $$R_{outer} = 6\text{px} + 16\text{px} = 22\text{px} \approx 20\text{px} \text{ 或 } 24\text{px}$$
- 卡片（`rounded-xl` 即 12px），卡片内边距 `12px`，内部嵌卡圆角应为 $12 - 12 = 0$（平直）或保留微圆角（4px）。

### 2. 全局圆角变量与连续圆角 (Radius Tokens & Smooth Corners)

所有圆角必须通过全局 CSS 变量（Design Token）统一管理，严禁组件内散落手写 `rounded-[14px]` 等魔术数值；在条件可行且性能无忧时（如桌面大卡或核心容器），优先使用**连续圆角（Smooth Corners / Squircle）**消除纯圆弧转折点的曲率突变。

```css
:root {
  --radius-none: 0px;
  --radius-xs: 2px;
  --radius-sm: 4px;
  --radius-md: 6px;
  --radius-lg: 8px;
  --radius-xl: 12px;
  --radius-2xl: 16px;
  --radius-full: 9999px;
}
```

| Token | 数值 | 适用场景 |
| --- | --- | --- |
| `radius-none` | 0px | 紧贴屏幕的边栏、大屏全屏模块、折叠连体按钮中段 |
| `radius-xs` | 2px | 微型徽标、极小数值指示器 |
| `radius-sm` | 4px | 默认输入框（Input）、下拉框（Select）、表格内部紧凑按钮、代码块 |
| `radius-md` | 6px | 标准按钮（Button）、Toast 通知、气泡卡片（Popover） |
| `radius-lg` | 8px | 模态弹窗（Dialog/Modal）、抽屉（Drawer）内部模块、下拉浮层菜单 |
| `radius-xl` | 12px | 业务内容卡片（Card）、工作台 KPI 指标卡 |
| `radius-2xl` | 16px | 顶层悬浮面板、独立弹窗主容器 |
| `radius-full` | 9999px | 头像（Avatar）、胶囊状态标签（Badge）、开关滑块（Switch） |

### 3. 光学视觉重心法则 (Optical Center vs Mathematical Center · EP27)
- **拒绝机械盒模型居中**：CSS `flex` 居中只计算元素外接矩形的几何中心（$w/2$），不感知图形内部视觉分量的平衡点。以下 3 处必须做光学修正，且最终须缩至实际显示字号下肉眼复核：
  1. **非对称图标按重心居中（如播放三角）**：向右的三角形左边是整条竖边、右边只是一个尖，重心在离竖边 $w/3$ 处，比外框中心 $w/2$ 偏左 $w/6$。直接复用成熟图标库（如 Google Material `play_circle_filled` 与 Lucide `circle-play` 在 24px 网格中，宽 6px 的三角均已向尖端右移 1px 使重心对准圆心）；若是自绘 SVG 或 CSS 三角，必须向尖端方向手动偏移约 $w/6$。
  2. **圆/方同列时的视觉过冲（Overshoot）**：同等外框尺寸下正方形视觉面积大于圆形，同排混排或图标网格中圆形必须画得略大（如 Material 24px 图标网格方形为 18px、圆形直径为 20px；字形设计中圆形字母 O 比 H 顶底各过冲 1%–3%）。
  3. **按钮文字上下居中裁切行高余白（`text-box`）**：即便按钮 `padding-top === padding-bottom`，字体上下自带的半行距空白（每款字体不同）仍会让文字视觉偏离中线。在现代渲染引擎（Chrome 133+ / Safari 18.2+）中可使用 `text-box: trim-both cap alphabetic;` 裁掉字体上下余白后再居中。
- **弹窗垂直对齐**：模态弹窗（Modal）严禁放在屏幕正中垂直 50% 处（会产生“下坠”错觉），必须上浮，垂直位置固定在视口高度的 **38.2% 黄金分割位** 或 `margin-top: max(80px, 15vh)`。

---

## 四、阴影、层级与防裁切余量规范 (Shadows & Overflow Clearance)

### 1. 现代柔和弥散投影配方与四参数铁律 (Layered Soft Shadows · EP29)

常规静态卡片默认纯平（见第七节），仅真实浮层与抬升组件才使用投影；凡使用投影，必须严守四参数与分层规范，杜绝“四周一圈高透明度黑边”的脏手印效果：

1. **偏移（Offset）与单光源统一**：横向 `X = 0`、纵向 `Y > 0`（只向下投）；**全页只当存在一个顶部光源**，所有浮层阴影方向一致，严禁此卡向下、彼卡向右或 `0 0 20px` 四周发黑。
2. **模糊（Blur）大于偏移**：柔和投影须满足 `Blur > Y`（如 Tailwind `shadow-md` 为 `Y=4px, Blur=6px`）；层级抬升越高，`Y` 与 `Blur` 按比例同步增大。
3. **扩散（Spread）不向外撑**：默认 `0` 或使用**负值收紧**（如 Tailwind 第二层用 `-1px / -2px / -4px`），避免把阴影向外撑成一圈灰边。
4. **低不透明度或背景色降明度**：严禁纯黑 50% 等高浓度黑影；纯黑叠层每层不透明度控制在 **$\le 20\%$**（Tailwind 每层 10%、Material 三层 12%–20%）；彩色或带色调底面上优先取背景色同色相降低亮度作为阴影色（Tinted Shadow）。
5. **近清晰远柔和的分层叠加**：浮层推荐 **2 层（Tailwind）或 3 层（Material）叠加**——近层小而清晰贴底锚定，远层大而柔和扩散（单层在四参数调对时也可干净；避免 5+ 层叠加带来过高渲染开销）。

```css
:root {
  /* 0 级：无阴影（常规静态卡片、内嵌模块默认态） */
  --shadow-none: 0 0 #0000;

  /* 1 级：低位微浮（特殊交互卡片抬升、表格冻结列切分） */
  --shadow-card: 0 1px 3px 0 rgba(15, 23, 42, 0.06), 0 1px 2px -1px rgba(15, 23, 42, 0.06);

  /* 2 级：中位交互浮起（Dropdown 下拉菜单、Popover 气泡卡片） */
  --shadow-popover: 0 4px 6px -1px rgba(15, 23, 42, 0.08), 0 2px 4px -2px rgba(15, 23, 42, 0.06);

  /* 3 级：高位悬浮层（Drawer 抽屉、Modal 模态弹窗、BulkActionBar 批量浮条） */
  --shadow-dialog: 0 20px 25px -5px rgba(15, 23, 42, 0.10), 0 8px 10px -6px rgba(15, 23, 42, 0.06);
}
```

### 2. 阴影被裁切的硬门禁 (Shadow Overflow Rule)

> **致命高频 Bug**：带阴影的卡片或浮层被父级 `overflow: hidden`、`overflow: auto` 或 `clip-path` 裁切成半截。

**铁律**：
- 阴影所在元素距离任意具有裁切属性（`overflow != visible`）的祖先容器边缘，其间距必须满足：
  $$\text{Margin/Padding} \ge \text{OffsetY} + \text{Blur} + \text{Spread}$$
- 当容器无法提供足够余量时，**严禁在内层挂深投影**；应将投影移至外层无裁切容器，或将内层降级为纯 `0.5px` 微边框描边区分层级。

---

## 五、间距与空间网格系统 (Spacing & Grid)

全站间距**严格以 4px 的倍数（4px 网格）作为唯一步进标准**，严禁使用 `10px`、`14px`、`18px`、`22px` 等非 4 倍数随机值；根据逻辑嵌套关系（外部隔离 > 内部凝聚）分配元素间距，元素嵌套时在必要场景下保持**上下左右内边距一致（Symmetric Padding）**，确保视觉框线平衡呼吸：

| 间距 Token | 数值 | 语义用法 |
| --- | --- | --- |
| `space-1` | 4px | 图标与文字间隙、内联标签小间距 |
| `space-2` | 8px | 紧凑表单行距、按钮内图标与文本间距、列表项内部元素空隙 |
| `space-3` | 12px | 表单项之间间距、卡片紧凑内边距（Compact Card Padding） |
| `space-4` | 16px | 标准容器内边距（Default Padding）、按钮两端留白、列表列间距 |
| `space-6` | 24px | 卡片与卡片之间间隙、区块（Section）纵向隔离、模态弹窗内边距 |
| `space-8` | 32px | 页面大模块（Section）分隔、空状态（Empty）留白 |
| `space-12` | 48px | 页面级主内容区与导航的大留白 |

---

## 六、排版与字阶 (Typography Hierarchy)

### 1. 字阶标准

| 级别 | 字号 / 行高 | 字重 (Font Weight) | 用途 |
| --- | --- | --- | --- |
| **Page Title** | 20px / 28px | 600 (Semibold) | 页面级一级主标题（PageHeader） |
| **Section Title** | 16px / 24px | 600 (Semibold) | 卡片大标题、模块分类标题、弹窗/抽屉主标题 |
| **Content Body** | 14px / 20px | 400 (Regular) | B 端核心正文、表格单元格数据、表单输入值、常规描述 |
| **Content Bold** | 14px / 20px | 500 (Medium) | 表格列头、关键字段名、高亮数值、主按钮文字 |
| **Caption / Help** | 12px / 16px | 400 (Regular) | 表单下方校验提示、次要辅助说明、时间戳、状态标签文案 |

### 2. 移除不必要 UX 文案与折叠披露 (Zero Fluff & Progressive Disclosure)
- **明确页面定位，只留核心**：先明确当前页面唯一核心定位，页面仅保留主标题与关键键值对（Key-Value）信息。**删除标语、占位式副标题与冗余辅助标签**（如标题是“用户列表”，禁止下面挂灰字“这里展示了所有用户”）。如果一个页面需要解释文字才能让人看懂，直接修复布局结构。
- **书面表达规范**：说明性文本必须符合克制、准确、中立的书面表达规范，**严禁使用营销话术或轻浮口语**（如“快来体验！”、“秒速搞定！”）；输入框占位符仅留必要格式提示。
- **按频次折叠，禁止常驻干扰**：低频业务规则与详细解释不得常驻铺满画面，根据用户可能的使用频率，统一采用 **`Tooltip`（悬停提示）**、**内联可关闭 `Alert`** 或折叠面板方式收纳。

### 3. 排版高阶工程微细节 (Craftsmanship Details)

1. **暗色模式视网膜欺骗术 (Dark Mode Weight Compensation)**：
   - 人眼对“黑底白字”存在天然的光晕扩散错觉（Irradiation Phenomenon），导致深色背景下的字重看起来比浅色模式粗约 10%–15%，极易造成视觉发胖与刺眼疲劳；
   - **大厂规约**：切换为暗色模式（Dark Mode）时，代码层自动将全局主要字重**偷偷下调一档**（例如将 `font-medium (500)` 降为 `font-normal (400)`，`font-semibold (600)` 降为 `font-medium (500)`）。为了让人眼看起来一样粗，故意让代码参数不一样。
2. **等宽数字强制锁死 (Tabular Numerals 防抖)**：
   - B 端监控指标、KPI 看板、数据表格数值列、倒计时与金额统计，**必须全量启用等宽数字**：
     ```css
     .tabular-numbers {
       font-variant-numeric: tabular-nums;
     }
     ```
     在 Tailwind 中直接添加 `tabular-nums`。保证数字 0–9 拥有完全相等的排版物理宽度，彻底消灭数值动态递增、流式推送或筛选刷新时的左右横向乱抖。
3. **排版防孤字成行 (Text Wrap Balancing)**：
   - 页面主标题、卡片标题、表单引导文案统一启用 `text-wrap: balance` 或 `text-wrap: pretty`：
     ```css
     h1, h2, h3, .card-title {
       text-wrap: balance;
     }
     ```
     排版引擎自动平摊各行字数，绝不允许最后一行的末尾孤零零地掉下单字。
4. **行内图标 1/8 字高光学居中 (Inline Icon Optical Baseline)**：
   - 正文与按钮行内嵌图标（如 Lucide / Phosphor 图标）与相邻文字混合排版时，由于字体基线与图标盒模型的差异，图标重心往往偏上；
   - 统一对行内图标施加 `translate-y-[0.125em]` 或 `vertical-align: -0.125em`（即下移 1/8 个字高），使图标视觉质心与文字 x-height 精准咬合。

---

## 七、去 AI 味四大纯粹性铁律 (Anti-AI Taste & Tw93 Craftsmanship)

源自真实生产环境高频踩坑反思（EP20）：AI 自动生成的界面最容易陷入“五颜六色、卡片套卡片、大阴影发光”的廉价模板感，必须严格执行以下四大约束：

### 1. 页面默认平 (Zero Shadow on Cards)
- **页面不平是最大的 AI 味**：AI 最喜欢给每一个卡片都挂一层 `shadow-lg` 甚至外发光，导致页面漂浮杂乱。
- **规约**：页面所有常规卡片、表格容器、表单区域**一律默认纯平**，仅使用 `0.5px` 或 `1px` 微边框（`border border-border/40`）与微灰背景切分层级；
- **阴影的唯一合法归宿**：**阴影只留给离屏真实浮层**（如打开的下拉菜单 Dropdown、气泡卡片 Popover、弹出对话框 Modal、侧边抽屉 Drawer），绝不卡片套卡片。

### 2. 全页仅一个强调色 (Single Accent Rule)
- 严禁在同一屏内同时出现蓝主按钮、紫渐变标题、黄色卡片底纹与红绿混杂的标签；
- **一个界面只允许一个强调色**：用于唯一的主行动按钮（Primary Action），其余所有次要操作、标签、图标一律收敛为暖中性灰（Zinc/Stone）；只有在触发危险警告或成功终态时才允许出现少量的 Semantic 红/绿。

### 3. 灰用暖灰与字号 $\le 4$ 档
- **灰用暖灰**：严禁使用冷青灰（看起来像系统未响应死机）或纯黑底白字；优先采用带微温的暖灰阶（如 Zinc / Stone），呈现如纸张般的呼吸温润感；
- **字号严格 $\le 4$ 档**：坚决消灭只相差 1–2px 的杂乱层级。全页严格限定 4 档：**大数字 (24/28px) $\rightarrow$ 模块标题 (16px) $\rightarrow$ 正文与表格 (14px) $\rightarrow$ 辅助说明与标签 (12px)**。

### 4. 标题纯粹性与数字格式化
- **杜绝无意义悬顶小标签 (No Eyebrow)**：严禁在标题上方加一行无意义的大写灰小字（如 `DASHBOARD`、`ANALYTICS`）；靠排版层级直接说话；
- **杜绝标题内单词突兀着色**：严禁在标题中挑选一个单词刻意标蓝或倾斜（典型 AI 模板套路）；
- **数字必须带格式与物理单位**：所有金额、指标必须带千分位（如 `1,280,000.00`）并紧随单位（如“元”、“QPS”），严禁裸露无格式数字。

---

## 液态玻璃与毛玻璃的使用边界 (Liquid Glass · EP37)

- **两层结构**：下层是内容（表格、卡片、图表），上层是控件与导航（顶栏、侧栏、浮动工具条、弹层）。Apple HIG 把液态玻璃定义为承载控件与导航的功能层，写明**内容层不用液态玻璃**，并要求克制使用、只给最重要的几个功能元素。
- **玻璃是用来分层的**：看到玻璃就知道这层能点、底下是内容。数据卡片也铺玻璃，层级就乱了，底图一花数字也看不清。
- **毛玻璃 ≠ 液态玻璃**：毛玻璃把光打散、背后糊成一片；液态玻璃像透镜，把光折弯聚起来。AI 常给每张卡片加 `backdrop-blur` + 白边，这是毛玻璃滥用。
- **可读性与回退**：玻璃上的文字图标要随底下内容保持对比度（正文 $\ge 4.5:1$）；为 `@media (prefers-reduced-transparency: reduce)` 提供实底回退（浏览器支持有限，按渐进增强处理）。

---

## 八、截断、时间数字与并排对齐 (Layout Vocabulary · 社区)

来源：社区整理的 15 条排版术语（内边距、条目间距、行高、亲密性、键值对齐、字重、标签 +N、渐进式披露已在第五、六节和 04 DescriptionGrid 覆盖）。本节只收剩下 7 条。

1. **多行截断**：卡片描述、列表摘要超过 2–3 行收成省略号，悬停 `title`/Tooltip 或“展开”看全文，卡片高度不被长文案撑开：
   ```css
   .clamp-2 { display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
   ```
   Tailwind 用 `line-clamp-2`。表格单元格单行用 `truncate`，列宽固定。
2. **中间截断**：文件名、路径、长单号保留开头和结尾（扩展名、最后几位），从中间省略：`季度结算报表…终版.xlsx`、`/data/…/2026/12/report.csv`。CSS 做不了中间截断，用 JS 按字符数切，悬停给全文，复制时取完整值。
3. **相对时间**：动态流、评论、通知、最近修改时间用相对时间：`刚刚`（< 1 分钟）→ `N 分钟前` → `N 小时前` → `昨天 HH:mm` → 超过 7 天显示 `MM-DD`，跨年显示 `YYYY-MM-DD`。悬停给完整 `YYYY-MM-DD HH:mm:ss`。审计日志、财务流水、筛选条件和导出数据一律用绝对时间（见 05 时间格式条款）。
4. **长数字分段**：银行账号、卡号、长单号展示时每 4 位空一格（`6222 0212 3456 7890`），配 `tabular-nums`；复制按钮复制无空格原值。输入框可边输边分段，提交前去空格。
5. **并排卡片底对齐**：同一行卡片字数不同时，卡片设 `display:flex; flex-direction:column`，正文区 `flex:1`，底部按钮或价格行 `margin-top:auto`，所有卡片底部操作落在同一条线上。栅格行用 `align-items: stretch` 让卡片等高。
6. **按内容配框宽**：输入框宽度按要填的内容长度给，宽度本身提示该填多长：邮编、验证码、数量窄（约 6–10 字宽），姓名、电话中等，地址、备注占满。短字段在同一行能放下就并排，不全部拉满一整行。
7. **叠加头像组**：多个协作者头像用负间距叠排（如 `-space-x-2`），每个头像加 2px 与背景同色的描边（`ring-2 ring-white`，深色模式跟随底色），最多露 3–5 个，多出的折成同尺寸 `+N` 圆，悬停列出全部成员。
