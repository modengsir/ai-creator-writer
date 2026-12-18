# ai-creator-writer

一套专为 **AI 赛道自媒体创作者、一人公司与开发者** 打造的实战写作 Skill——**开箱即用支持 Antigravity（反重力）和 Claude Code**（同样原生兼容 OpenClaw / Cursor）。

把 **第一性原理写前拆解 + 土豆姐（@poteto）`pstack` 严谨写作与自动化体检脚本 + 10× 小号离群值挖题 + 高收藏 X 长文策略（4.8:1 留存构件） + 去 AI 味活人口吻 + 好莱坞叙事工程 + 全平台自媒体合规 & X Ads 投流审查 + 本地暖米纸手绘墨线 & X `5:2` 商业杂志封面配图** 封装成一个干净的 Skill，装好就能直接出“深度够狠、账号安全、图文齐备、拿来就能发就能投”的高质量内容。

---

## 内置自动配图效果（零 AI 生图额度 · 零中文错字）

长文定稿后自动生成 **暖米纸 `#FAF3E6` + 炭黑手绘墨线 + 朱砂红单点强调** 的 `1520×860` 高清概念图，纯本地 Python + 浏览器渲染，无需任何付费 API 或第三方 Python 依赖：

| 对比 / 破局路径图 | 双栏对照插画图 | 椭圆飞轮闭环图 |
| :---: | :---: | :---: |
| ![](examples/01_loop_vs_direct.png) | ![](examples/02_ai_vs_human.png) | ![](examples/03_mvp_flywheel.png) |

---

## 核心能力（6 步全自动闭环）

1. **第一性原理写前拆解 + 10× 小号离群值挖题 + A / B 双模式门禁**：
   - **第一性原理 3 步拆解**：动笔前 2 分钟剥掉“全网共识废话”，下钻到「经济账 / 工程瓶颈 / 人性阻力 / 平台算法」最小基元重建反常识判断（思考用第一性原理，表达用大白话，绝不喊口号）；
   - **写前找离群值（内置挖题 Prompt + EAAR 复利测试）**：先锁定粉丝 < 2 万的小号 `单篇浏览 ≥ 10 × 自身中位数` 的自然流爆款，拆出「钩子 + 形态 + 切角」三要素再动笔；
   - **A / B 双模式**：A 选项死磕单一垂直行业深度信任；B 选项覆盖 X 五大活跃人群（AI 副业 / AI 视频创作者 / 一人公司 / 程序员 / 企业老板），输出 **2,000–3,000 字高密度涨粉版**。
2. **「AI 问，你说」素材挖矿 + 事实零幻觉**：缺一手经历或数据时先问 3–4 个短问题，严禁编造或冒充亲历。
3. **去 AI 味 + 土豆姐 `pstack` 严谨写作 + 好莱坞叙事工程 + 4.8:1 高藏赞比 5 构件**：融合 `@poteto` 开源 `pstack` 核心法则（`unslop` 10 刀、`sharpen` 4 问、挑战隐藏前提、解释每个数字、先减后加）与好莱坞叙事工程；装配开头黄金 4 件套、跨界具象类比、每步 5 分钟小作业、强制「这套方法做不到什么」反脆弱边界与无痛软广 4 步法（60%–75% 独立干货前置）。
4. **全平台自媒体内容合规 + X Ads / Boost 投流 + 本地零依赖自动体检脚本（Poteto 信任倒金字塔）**：
   - **能用脚本拦，绝不只靠提示词念经**：内置 `scripts/lint_article.py`，成稿后一键扫描 X Ads 暴富/敏感词（连同 `.svg` 配图 OCR 一起扫）、《广告法》极限词、小红书/抖音硬导流词、AI 味黑话、X 原生表格与本地图片断链；
   - **全平台防封防限流**：拦截违法黑灰产、无来源造谣与商业诋毁、未授权肖像/声音克隆、无资质医金承诺，提醒 AI 生成声明与多平台导流清理（内置 X / 公众号 / 小红书 / 抖音视频号一稿多发切换表）；
   - **X Ads 稳过审**：自动交付 **版本 A（0 Emoji / 0 `#Hashtag` 稳过审投流短推）** + **版本 B（自然流短推）** + **纯文本置顶首评**（也可按需只交付「首页图 + 长文 + 插图」精简包）。
5. **自动暖米纸手绘概念配图 + X `5:2` 商业杂志封面 + 一键归档**：自动生成 `2000×800`（严格对齐手机端 `2:1` 裁切安全区）封面图与 2–4 张 `1520×860` 暖米纸手绘概念图，按 `./图片和附件/` 相对路径插回长文并打包归档。

---

## 10 秒安装指南

### 1. 安装到 Antigravity（反重力）

```bash
git clone https://github.com/modengsir/ai-creator-writer.git ~/.agents/skills/ai-creator-writer
```
> 或者直接下载本项目 ZIP 解压，把 `ai-creator-writer` 文件夹拖进 `~/.agents/skills/` 即可，开新对话自动生效。

### 2. 安装到 Claude Code

```bash
git clone https://github.com/modengsir/ai-creator-writer.git ~/.claude/skills/ai-creator-writer
```
> 也可以只放进单个项目的 `.claude/skills/ai-creator-writer/` 目录中按项目启用。

### 3. 其他工具（同样直接可用）
- **OpenClaw**：放进 `~/.openclaw/skills/ai-creator-writer` 或 `~/.agents/skills/ai-creator-writer` 即可识别。

### 环境依赖（极简）
- **Python 3**（仅使用标准库，无需 `pip install`）
- 本机安装任意一款 Chromium 内核浏览器（Chrome / Chromium / Edge / Brave，用于将手绘 SVG 无头导出为 2x 高清 PNG）

---

## 首次使用（30 秒初始化你自己的口吻）

装好后，直接在 Antigravity 或 Claude Code 里对它说：

```text
用 ai-creator-writer（走 B 选项）帮我写一篇 X 长文，主题是：……
```

第一次使用时，它会自动问你 **3 个短问题**（你的账号定位、平时说话的口头禅、成稿默认保存目录）并写入 `references/author-profile.md`。之后每次写稿都会自动套用你自己的活人口吻与归档目录，你也可以随时手动编辑 `references/author-profile.md`。

---

## 目录结构

```text
ai-creator-writer/
├── SKILL.md                        # 主技能入口与 6 步工作流
├── references/
│   ├── author-profile.md           # 个人档案与口吻模板（首次使用自动初始化）
│   ├── style-and-voice.md          # 去 AI 味黑白名单与移动端排版铁律
│   ├── first-principles.md         # 第一性原理 3 步写前拆解与反装逼大白话翻译
│   ├── pstack-writing-engine.md    # 土豆姐（@poteto）pstack 严谨写作法（unslop/sharpen/解释数字/倒金字塔）
│   ├── x-viral-strategy.md         # X 爆款策略、A/B 双模式与 10× 小号离群值 + EAAR 引擎
│   ├── narrative-engineering.md    # 叙事工程（但是/所以因果链 + 5 条改稿体检）
│   ├── longform-playbooks.md       # 6 段式骨架、6 大题材变体与 4.8:1 高藏赞比 5 构件
│   ├── x-ads-compliance.md         # 全平台自媒体禁发红线、多平台分发切换表与 X Ads 规范
│   ├── shortpost-and-copy.md       # X 短推、无痛软植 4 步法与口播脚本模板
│   └── handdrawn-diagrams.md       # 暖米纸手绘水墨配图与 X 5:2 封面安全区规范
├── scripts/
│   ├── lint_article.py             # 零依赖确定性文章体检脚本（合规/OCR/去AI味/断链自动拦截）
│   ├── handdrawn_kit.py            # 暖米纸手绘 SVG 组件库（跨平台中文字体兜底）
│   └── render_svg.py               # 零依赖本地 SVG → 2x PNG 高清渲染器
└── examples/                       # 3 张手绘概念图示例（SVG + PNG）
```

---

## License & Author

- **License**：[MIT](./LICENSE)（欢迎自由使用、二改与分享；严谨写作与结构化校验理念致敬 Lauren Tan `@poteto` 开源项目 `pstack` / `backnotprop/pstack`（MIT），配图渲染思路致敬开源项目 `minimal-concept-diagrams`）
- **Author**：[@ModengSir](https://x.com/ModengSir) —— 持续在 X 分享 AI 商业落地、AI 数字人、自动化工作流与实战 Skill，欢迎关注交流。
