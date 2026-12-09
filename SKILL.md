---
name: b-end-design-system
description: "B端工业级设计系统与组件规范执行Skill。将资深UI/UX设计系统、组件选型否定判据(avoidWhen/doNot)、弹窗抽屉模态解耦、六大业务页面模板骨架、0.5px微边框与光学同心圆角转化为可执行的AI生成与审查约束。用于B端页面设计、组件搭建、代码审查与高保真原型还原。"
version: 1.0.0
tags: [design-system, ui-ux, b-end, components, rules, archetypes]
---

# B端设计系统与组件规范 AI 执行引擎 (Ludi Design System Skill)

本 Skill 是面向 AI 编程助手（Agent、Claude Code、Cursor、Windsurf、Codex 等）的可执行设计系统指令层。一切向 **Linear 官网与 Apple Notes 的极致简洁**看齐：简单目的、简单架构、简单设计、简单实现；每个决策必须同时提升 **UX（用户体验）、DX（开发者体验）与 AX（智能体体验）**。

---

## 核心执行工作流 (Standard Workflow)

每当接收到任何 B 端界面生成、修改或审查需求时，按以下六步顺序执行：

```
[步骤 1: 需求解构] ──► 抽取实体角色、核心对象、操作频次与生命周期状态
        │
[步骤 2: 模板匹配] ──► 从六大页面骨架中唯一确定页面形态 (references/05)
        │
[步骤 3: 布局骨架] ──► 搭建 PageHeader -> FilterPanel -> DataSection -> BulkActionBar
        │
[步骤 4: 选型判据] ──► 执行 7 大否定判据，确定 Modal vs Drawer vs Page (references/03 & 06)
        │
[步骤 5: 原子约束] ──► 坚守 Button 6 态与唯一主操作、Badge 浅底深字、4px 栅格 (references/01 & 02)
        │
[步骤 6: 闭环走查] ──► 运行 34 项设计系统硬门禁与五态检查 (references/07)
```

---

## 必须遵守的三大底层硬红线 (Non-Negotiable Redlines)

1. **绝对禁止粗黑边框与机器居中**：
   - 分割线与卡片边框优先采用 **0.5px 精细微边框**（如 `border: 1px solid rgba(226, 232, 240, 0.7)`）。
   - 外层与内层元素必须满足**同心圆角几何法则**：$R_{outer} = R_{inner} + Padding$。
   - 图标+文字按钮做光学重心微调，模态弹窗垂直位置固定于视口 38.2% 黄金分割位。

2. **操作区与业务状态严肃性**：
   - **主操作唯一**：一个独立操作区域（页头、表格工具栏、弹窗底栏）**最多只能有 1 个 Primary 主按钮**。
   - **审批与责任二选一中立**：“审批通过”与“驳回”均采用次级按钮样式，严禁用视觉色差诱导用户。
   - **Badge 80% 浅底深字黄金法则**：严禁无业务语义的彩虹乱配色；严禁用深色刺眼底色；必须带明确业务文案。

3. **浮层防丢失与破坏性阻力**：
   - **弹窗防手滑丢失**：含录入表单的 Dialog/Modal 必须显式设置 `maskClosable={false}`。
   - **模态 ≠ 阻断**：查看详情优先使用**侧边抽屉 (Drawer)** 或同页展开，保留列表背景上下文；需要独立协同分享时使用独立整页；避免无脑使用居中阻断弹窗。
   - **高危操作阻力**：删除、清空、扣费必须使用 `ConfirmDialog`，标题中立交代对象，描述交代不可逆后果，按钮采用明确动宾文案（如“彻底删除”）。

4. **出海国际化与高级排版硬约束**：
   - **短词膨胀防护**：欧系语言短词翻 2–3 倍，严禁对操作按钮写死 `w-20` 等固定像素，必须弹性自适应；出海表单首选 Top-Label 上下结构。
   - **音标防削顶与 RTL 逻辑属性**：多语言行高 $\ge 1.5$ 且杜绝滥用 `overflow: hidden` 削掉泰语/阿语音标；阿语界面用 CSS 逻辑属性，但进度条与数字强制保持 LTR。
   - **等宽数字与防孤字成行**：指标看板、倒计时与表格数值锁死 `tabular-nums` 防抖；关键标题启用 `text-wrap: balance`。

5. **数据界面四大骨架与去 AI 味纯粹性**：
   - **查询分层与按钮防卡死**：高频筛选平铺 3–4 个靠左，大数据量/慢查询必须提供查询按钮，严禁每改一字全局卡死转圈；时间区间胶囊 Pills 外露，双日历设置最大跨度防呆；树形标签按父级收拢防炸框。
   - **页面默认平 (Zero Shadow on Cards)**：常规卡片默认纯平，采用 0.5px 微边框切分，阴影只留给离屏真实浮层，禁止卡片套卡片与滥用发光。
   - **单一强调色与字号 $\le 4$ 档**：全页仅 1 个彩色行动按钮，其余中性暖灰；字号严格限定 4 档；清除无意义 eyebrow 悬顶小标签。

6. **极简去 AI Slop 五指令与原子 6 态（EP21/22/24）**：
   - **空间即解释与按频次折叠 UX 文案**：删除标语、辅助文本与次要标签，让布局本身发挥解释作用；低频说明用 `Tooltip`/`Alert` 折叠收纳，不常驻显示，文案严禁营销感或轻浮口语。
   - **全局变量 + 4px 对称网格**：圆角、色彩全部收敛为全局 CSS Token，条件允许且性能无忧时采用连续圆角；所有间距严格使用 4 的倍数，元素嵌套必要时上下左右四边内边距一致。
   - **按钮 6 种完整状态**：Default / Hover / Active / Disabled / **Loading（转圈+锁点击防重复付款）** / **Focus-visible（Tab 聚焦外框，严禁 `outline: none`）**，并附组件 Do/Don't 范例。
   - **AI 协作防死循环协议（AX）**：外置 `Design Token` 与页面模板组装，不靠对话口头约定；同一问题反复修改超过 5 轮未果时，立即开新窗口并只投喂最小充分切片上下文（避免注意力稀释与中途迷失）。

7. **表单语义三分法、光学/深色/阴影精微门禁与标准区块术语（EP25/27/28/29/30/32）**：
   - **Switch / Checkbox / Radio 严格三分（EP25）**：拨即生效用 **Switch**（严禁塞入需点击“保存”的长表单，标签写开启态正向陈述、禁用问句）；多选或需点提交的单项确认用 **Checkbox**（单项协议默认不勾、点击旁边文字 `<label>` 同步勾选、全选部分子项支持半选态 `indeterminate`）；2+ 互斥选项用 **Radio**（必设默认选中项，允许不选须显式加“不需要”选项）。
   - **光学居中 3 处修正（EP27）**：播放三角按视觉重心居中（向右三角右移约 $w/6$，优先用成熟图标库）；圆/方同列时圆形做视觉过冲（如 24px 网格方 18px、圆 20px）；按钮文字用 CSS `text-box: trim-both cap alphabetic` 裁切字体上下余白后再居中。
   - **深色模式 4 铁律（EP28）**：背景用深灰不用纯黑；层级按“越靠前越亮”拉开（背景最暗 → 卡片亮一档 → 浮层再亮一档）；所有语义与自定义色单独配深色版且正文对比度 $\ge 4.5:1$（小字争取 $7:1$）；白底图片适度压暗防发光刺眼。
   - **浮层阴影 4 参数防“脏手印”（EP29）**：常规卡片默认纯平，仅真实浮层用投影；全页统一顶部单一光源（`X = 0`、`Y > 0`）、`Blur > Y`、`Spread ≤ 0` 不外撑、单层黑色不透明度 $\le 20\%$（或采用背景色同色相降明度），可 2–3 层近清晰远柔和叠加。
   - **标准区块语义与加载/空态边界（EP30/32）**：SaaS 落地页与产品入口对齐 10 大标准区块术语及 `<header>`/`<nav>`/`<footer>` 语义标签（Hero 仅放顶区且 CTA $\le 2$、动作动词开头），消灭人机对话指代歧义；整页加载用骨架屏、局部单模块用转圈、`< 1s` 不显示 loading、`> 10s` 用进度条；空状态严禁留白，必给说明与第一步按钮。

8. **液态玻璃分层、上下文菜单与表单键盘语义（EP33/36/37）**：
   - **玻璃只给导航与浮层（EP37）**：Apple HIG 把液态玻璃定义为浮在内容之上、承载控件与导航（标签栏、侧边栏）的功能层，并写明内容层不用、要克制使用。B 端数据卡片、表格、KPI 卡一律纯平；需要玻璃时只用于顶栏、侧栏、浮动工具条与弹层，玻璃上的文字随底下内容保证对比度，并为 `prefers-reduced-transparency: reduce` 回退实底。“模糊 + 白边铺满卡片”是毛玻璃滥用，也是典型 AI 味。
   - **右键 / 长按上下文菜单（EP33）**：只放与当前对象相关的操作；菜单平时看不见，表格行的常用操作（编辑、删除、复制）必须在操作列、详情或批量浮条里也能找到，不能只藏在右键菜单。
   - **字母索引（EP33）**：客户、成员等超长名录可在右侧放 A–Z 索引，点字母跳组；有索引时行尾不再放箭头等尾部控件，避免误点。
   - **表单字段键盘语义（EP36）**：工号、邮编、证件号、验证码等数字串用 `type="text"` + `inputmode="numeric"`，**禁用 `type="number"`**（出现加减步进按钮、吞掉开头的 0）；验证码加 `autocomplete="one-time-code"`。会在手机上打开的表单，给每个输入框配 `enterkeyhint`（中间框 `next`、最后一框 `go` 或 `done`、搜索框 `search`），让软键盘右下角键预告真实动作。`inputmode` 只决定键盘类型，不做校验。

---

## 深度参考规范库导航 (References Index)

遇到具体设计决策时，精准查阅 `references/` 目录下的专门手册：

- **基石与视觉法则**：[01-design-tokens-and-foundations.md](./references/01-design-tokens-and-foundations.md)
  - 色彩语义四层分级、深色模式四铁律 (EP28)、0.5px 微边框、同心圆角与光学居中三处修正 (EP27)、浮层阴影四参数 (EP29)、去 AI 味四大纯粹性铁律、液态玻璃使用边界 (EP37)。
- **基础原子组件**：[02-primitive-components.md](./references/02-primitive-components.md)
  - Button 五层视觉阶梯与 6 态规范、主操作判定五步法、Badge 业务映射表、Switch/Checkbox/Radio 三分法与半选/默认项规范 (EP25)、数字串字段与键盘语义 (EP36)。
- **浮层与反馈系统**：[03-overlays-dialog-drawer.md](./references/03-overlays-dialog-drawer.md)
  - 模态与阻断解耦、Modal vs Drawer 选型决策树、三档推荐尺寸与三分屏高度、从列表进入详情四大判据、右键上下文菜单与字母索引 (EP33)。
- **复合组件与数据结构**：[04-composite-components.md](./references/04-composite-components.md)
  - DataGrid 表格列三向对齐、FilterPanel 三态、DescriptionGrid 四层区隔、BulkActionBar、五态覆盖法。
- **六大页面模板骨架**：[05-page-templates-and-archetypes.md](./references/05-page-templates-and-archetypes.md)
  - 列表页 5 种形态、数据界面查询与时间检索四大骨架、复杂图表跨端响应式断点、看板 KPI 约束。
- **组件选型 7 大否定判据与反模式**：[06-component-priority-and-anti-patterns.md](./references/06-component-priority-and-anti-patterns.md)
  - 量级/频次/时长/重要性/语义/结构错配的退出机制、40+ 条高频避坑红线。
- **交付前自查硬清单**：[07-design-system-audit-checklist.md](./references/07-design-system-audit-checklist.md)
  - 34 项视觉与交互门禁走查表。

---

## 开箱即用实战模板 (Templates)

生成真实代码时，可直接参考或复制 `templates/` 目录中的标准工程代码：

这些参考组件需要已有 React + TypeScript 应用，并安装 `lucide-react`、配置 Tailwind CSS。安装 Skill 不会安装前端依赖或配置构建流程，复制组件前请阅读[模板使用前提](./templates/README.md)。

- `templates/list-page-template.tsx`：标准查询表格 + 批量浮条 + 抽屉轻编辑 + 确认删除弹窗。
- `templates/form-page-template.tsx`：Top-aligned 标签置顶 + 卡片语义分组 + 离开防丢脏检查。
- `templates/detail-page-template.tsx`：DetailHeader + DescriptionGrid + Tabs 辅助页签 + 审计时间线。
- `templates/dashboard-page-template.tsx`：问候语 + 4个核心 KPI 趋势卡片 + 轻量原生柱状图 + 快捷直通。

---

## 自动化校验脚本 (Lint Script)

使用 Python 3 运行随包提供的审计脚本。请根据当前 `SKILL.md` 所在目录定位脚本，不要相对于业务项目的工作目录查找。将下方两个绝对路径分别替换为 Skill 安装目录和待扫描源码目录：

```bash
python3 "/absolute/path/to/b-end-design-system/scripts/audit-design-rules.py" "/absolute/path/to/your/project"
```

支持 `.tsx`、`.jsx`、`.vue`、`.html` 文件。递归扫描目录时不进入符号链接目录；请按需单独指定其实际目录。

退出码：`0` 表示已检查源码且未检测到违规，`1` 表示检测到违规或文件/目录读取失败，`2` 表示目标不存在、文件类型不受支持，或目录中没有受支持的源码文件。此正则检查仅覆盖已实现的规则，通过检查不能替代完整设计走查。
