# ai-creator-writer

一套专为 **AI 赛道自媒体创作者、一人公司与开发者** 打造的实战写作 Skill——**开箱即用支持 Antigravity（反重力）和 Claude Code**（同样原生兼容 OpenClaw / Cursor）。

把 **高收藏 X 长文策略 + 去 AI 味活人口吻 + 好莱坞叙事工程 + X Ads 广告合规审查 + 本地暖米纸手绘墨线自动配图** 封装成一个干净的 Skill，装好就能直接出“图文齐备、拿来就能发就能投”的高质量内容。

---

## 内置自动配图效果（零 AI 生图额度 · 零中文错字）

长文定稿后自动生成 **暖米纸 `#FAF3E6` + 炭黑手绘墨线 + 朱砂红单点强调** 的 `1520×860` 高清概念图，纯本地 Python + 浏览器渲染，无需任何付费 API 或第三方 Python 依赖：

| 对比 / 破局路径图 | 双栏对照插画图 | 椭圆飞轮闭环图 |
| :---: | :---: | :---: |
| ![](examples/01_loop_vs_direct.png) | ![](examples/02_ai_vs_human.png) | ![](examples/03_mvp_flywheel.png) |

---

## 核心能力（6 步全自动闭环）

1. **A / B 双模式选题与防撞车门禁**：
   - **A 选项**：垂直精准实录版，死磕单一目标行业深度信任；
   - **B 选项**：面向 X 主力活跃人群（AI 副业 / AI 视频创作者 / 一人公司 / 程序员 / 企业老板）的 **2,000–3,000 字高密度涨粉版**，自然融入热点词与可复制交付物，附 15 秒对比视觉钩子建议。
2. **「AI 问，你说」素材挖矿 + 事实零幻觉**：缺一手经历或数据时先问 3–4 个短问题，严禁编造或冒充亲历。
3. **去 AI 味 + 好莱坞叙事工程**：清零公文腔、研报腔和「然后」流水账；用「但是 / 所以」因果链、50% 中点转向与「拒绝召唤 + 付出代价」保活人感。
4. **默认过 X Ads / Boost 广告合规**：每篇长文自动交付 **版本 A（0 Emoji / 0 `#Hashtag` 稳过审投流短推）** + **版本 B（自然流短推）** + **纯文本置顶首评**，同步清零正文与配图 OCR 敏感词、收益承诺词与诱导互动。
5. **自动暖米纸手绘概念配图 + 一键归档**：自动生成 2–4 张手绘 PNG 并按相对路径插回长文，打包存入 `<输出目录>/<文章标题>/`（含 `.md` 与 `图片和附件/`）。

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
│   ├── x-viral-strategy.md         # X 爆款策略与 A/B 双模式
│   ├── narrative-engineering.md    # 叙事工程（但是/所以因果链 + 5 条改稿体检）
│   ├── longform-playbooks.md       # 6 段式骨架与 6 大题材变体
│   ├── x-ads-compliance.md         # X Ads / Boost 广告合规红线
│   ├── shortpost-and-copy.md       # X 短推、软植与口播脚本模板
│   └── handdrawn-diagrams.md       # 暖米纸手绘水墨配图规范
├── scripts/
│   ├── handdrawn_kit.py            # 暖米纸手绘 SVG 组件库（跨平台中文字体兜底）
│   └── render_svg.py               # 零依赖本地 SVG → 2x PNG 高清渲染器
└── examples/                       # 3 张手绘概念图示例（SVG + PNG）
```

---

## License & Author

- **License**：[MIT](./LICENSE)（欢迎自由使用、二改与分享；配图渲染思路致敬开源项目 `minimal-concept-diagrams`）
- **Author**：[@ModengSir](https://x.com/ModengSir) —— 持续在 X 分享 AI 商业落地、AI 数字人、自动化工作流与实战 Skill，欢迎关注交流。
