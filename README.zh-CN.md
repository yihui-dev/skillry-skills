<p align="right">
  <a href="./README.md">English</a> · <strong>简体中文</strong>
</p>

# Skillry Skills — 87 个免费精选创意 Agent Skills

[![Skills](https://img.shields.io/badge/免费技能-87-141413?style=flat-square)](https://skillry.dev/zh/skills)
[![CreatorMotion](https://img.shields.io/badge/CreatorMotion-24个动效-4338CA?style=flat-square)](https://skillry.dev/zh/skills/bs-creatormotion)
[![LaunchMotion](https://img.shields.io/badge/LaunchMotion-30个发布镜头-4338CA?style=flat-square)](https://skillry.dev/zh/skills/bs-launchmotion)
[![Skillry API](https://img.shields.io/badge/API_Key_按次计费-23个媒体技能-C2410C?style=flat-square)](https://skillry.dev/zh)
[![License: MIT](https://img.shields.io/badge/License-MIT-15803D?style=flat-square)](./LICENSE)

让你的 AI Agent 拥有真正的设计品位。本仓库是 **[Skillry](https://skillry.dev/zh)** 官方开源的 **87 个免费生产级创意 Agent Skills** 合集——包含 **24 个 CreatorMotion** 自媒体讲解动效、**30 个 LaunchMotion** 产品发布片镜头、**10 套可编辑 PPT 幻灯片**、**10 套离线可用的高颜值网页模板**、**11 套品牌 OG 图与商品营销图**，以及 **2 套完整爆款视频工作流**。

原生兼容 **Claude Code**、**Codex CLI**、**Cursor**、**OpenClaw**、**Gemini CLI**、**Antigravity**、**VS Code** 及所有支持开放 `SKILL.md` 标准的智能体。

> 需要完整 **635+ 创意技能库**（含 **122 效 CreatorMotion 完整合集** 与 **209 镜 LaunchMotion 完整合集**）？欢迎访问 **[skillry.dev/zh/skills](https://skillry.dev/zh/skills)** 或接入 **[Skillry MCP](https://github.com/yihui-dev/skillry-mcp)**。

---

## 快速安装

### 通过 `skills` CLI（`skills.sh`）一键安装

```bash
# 交互式挑选并安装本仓技能
npx skills add yihui-dev/skillry-skills

# 或者直接安装单个技能
npx skills add yihui-dev/skillry-skills --skill bs-creatormotion-type-title-takeover
npx skills add yihui-dev/skillry-skills --skill bs-launchmotion-grid-social-proof-wall
npx skills add yihui-dev/skillry-skills --skill bs-headspace-style-og
```

### 接入 Skillry MCP（在对话中搜索安装全部 635+ 技能）

```json
{
  "mcpServers": {
    "skillry": {
      "command": "npx",
      "args": ["--yes", "skillry-cli@latest", "mcp"]
    }
  }
}
```

或在 Claude Code 中一行接入：

```bash
claude mcp add skillry -- npx --yes skillry-cli@latest mcp
```

### 按次扣积分媒体生成（`SKILLRY_API_KEY`）

本仓库中有 **23 个媒体生成类技能**（品牌 OG 图、商品营销图、自带原创插画的可编辑 PPT、以及完整故事/发布视频）内置了 **`SKILLRY_API_KEY`** 支持（`skillry media` / Skillry MCP）：

1. 在 **[skillry.dev](https://skillry.dev/zh)** 创建 API Key 并按需充值积分。
2. 在环境变量中配置 `SKILLRY_API_KEY="sk_..."`，或通过 Skillry MCP 完成账号连接。
3. 运行任意媒体技能时，Agent 会先报价再按实际生成次数扣减积分，无需再单独申请或管理 FAL 等第三方生图密钥。

---

## 包含的 87 个免费技能清单

### 1. CreatorMotion · 自媒体视频动效（24 / 122）

覆盖全部 10 大动效分类（字幕排版、数据对比、流程图解、卡片列表、焦点放大、章节导航、口播分屏、证据拼贴、画中画、场景转场）。解锁全部 **122 个动效主技能** 请见 **[CreatorMotion 完整动效库](https://skillry.dev/zh/skills/bs-creatormotion)**。

| 技能名称 | Slug | 分类 | 计费方式 | 预览 |
| :--- | :--- | :--- | :---: | :---: |
| **人物后大字接全屏宣言** | `bs-creatormotion-type-title-takeover` | 字幕排版 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-creatormotion-type-title-takeover) |
| **录屏操作同步勾选** | `bs-creatormotion-cards-action-checklist` | 卡片列表 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-creatormotion-cards-action-checklist) |
| **口播关键词双色字幕** | `bs-creatormotion-type-keyword-caption` | 字幕排版 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-creatormotion-type-keyword-caption) |
| **人物后主题大字与术语云** | `bs-creatormotion-type-topic-cloud` | 字幕排版 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-creatormotion-type-topic-cloud) |
| **手机功能标签强调** | `bs-creatormotion-split-phone-callouts` | 口播分屏 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-creatormotion-split-phone-callouts) |
| **局部框选与连线注释** | `bs-creatormotion-spotlight-region-callout` | 焦点放大 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-creatormotion-spotlight-region-callout) |
| **图表与人物左右换位** | `bs-creatormotion-split-chart-swap` | 口播分屏 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-creatormotion-split-chart-swap) |
| **聊天气泡逐条叠入** | `bs-creatormotion-cards-chat-stack` | 卡片列表 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-creatormotion-cards-chat-stack) |
| **问句气泡与思考停顿** | `bs-creatormotion-type-question-bubble` | 字幕排版 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-creatormotion-type-question-bubble) |
| **修改前后成对替换** | `bs-creatormotion-comparison-paired-swap` | 数据对比 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-creatormotion-comparison-paired-swap) |
| **划错文案并替换正确表达** | `bs-creatormotion-type-copy-correction` | 字幕排版 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-creatormotion-type-copy-correction) |
| **问题拆分与逐项巡检** | `bs-creatormotion-diagram-decompose-scan` | 流程图解 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-creatormotion-diagram-decompose-scan) |
| **总体指标叠加后推进证据细节** | `bs-creatormotion-spotlight-metric-to-detail` | 焦点放大 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-creatormotion-spotlight-metric-to-detail) |
| **聊天响应与圆形讲解窗** | `bs-creatormotion-pip-chat-response` | 画中画 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-creatormotion-pip-chat-response) |
| **倾斜标题落定** | `bs-creatormotion-chapter-title-stamp` | 章节导航 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-creatormotion-chapter-title-stamp) |
| **横向时间节点依次显现** | `bs-creatormotion-diagram-timeline-nodes` | 流程图解 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-creatormotion-diagram-timeline-nodes) |
| **卡片累积联动计数** | `bs-creatormotion-cards-card-counter` | 卡片列表 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-creatormotion-cards-card-counter) |
| **资料证据墙与总结标签** | `bs-creatormotion-collage-evidence-summary` | 证据拼贴 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-creatormotion-collage-evidence-summary) |
| **章节逐字显现** | `bs-creatormotion-chapter-character-reveal` | 章节导航 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-creatormotion-chapter-character-reveal) |
| **多边形遮罩过场** | `bs-creatormotion-transition-polygon-wipe` | 场景转场 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-creatormotion-transition-polygon-wipe) |
| **算式结果展开为回报对比** | `bs-creatormotion-comparison-calculation-roi` | 数据对比 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-creatormotion-comparison-calculation-roi) |
| **折线节点与趋势线逐点绘制** | `bs-creatormotion-comparison-line-trend` | 数据对比 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-creatormotion-comparison-line-trend) |
| **双方案维度表逐行补齐** | `bs-creatormotion-comparison-feature-matrix` | 数据对比 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-creatormotion-comparison-feature-matrix) |
| **环形节点逐步搭建闭合** | `bs-creatormotion-diagram-cycle-build` | 流程图解 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-creatormotion-diagram-cycle-build) |

---

### 2. LaunchMotion · 产品发布片镜头（30 / 209）

覆盖全部 8 大发布片模块（提示词开场、动能大字、产品亮相、界面特写、流程转场、数据指标、网格与口碑墙、结尾收口）。解锁全部 **209 个镜头** 请见 **[LaunchMotion 发布动效全集](https://skillry.dev/zh/skills/bs-launchmotion)**。

| 技能名称 | Slug | 分类 | 计费方式 | 预览 |
| :--- | :--- | :--- | :---: | :---: |
| **化为墨尘** | `bs-launchmotion-prompt-find-crumbles-ink` | 提示词开场 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-launchmotion-prompt-find-crumbles-ink) |
| **资产光环** | `bs-launchmotion-data-copper-device-orbits` | 数据指标 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-launchmotion-data-copper-device-orbits) |
| **多端同步** | `bs-launchmotion-reveal-laptop-phone-terminal` | 产品亮相 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-launchmotion-reveal-laptop-phone-terminal) |
| **笔刷收尾** | `bs-launchmotion-cta-brush-wipe-sunset` | 结尾收口 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-launchmotion-cta-brush-wipe-sunset) |
| **火箭升空** | `bs-launchmotion-flow-galaxy-collapses-black` | 流程转场 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-launchmotion-flow-galaxy-collapses-black) |
| **点阵情绪** | `bs-launchmotion-type-demonstrate-parameter-system` | 字幕排版 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-launchmotion-type-demonstrate-parameter-system) |
| **情绪板拼合** | `bs-launchmotion-grid-angle-moodboards-hard` | 网格画廊 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-launchmotion-grid-angle-moodboards-hard) |
| **达人邀约** | `bs-launchmotion-ui-agent-shortlists-influencers` | 界面特写 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-launchmotion-ui-agent-shortlists-influencers) |
| **社媒口碑墙** | `bs-launchmotion-grid-social-proof-wall` | 网格画廊 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-launchmotion-grid-social-proof-wall) |
| **倾斜照片墙** | `bs-launchmotion-ui-tilted-wall-lifestyle` | 界面特写 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-launchmotion-ui-tilted-wall-lifestyle) |
| **画廊拉远** | `bs-launchmotion-cta-camera-pulls-back` | 结尾收口 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-launchmotion-cta-camera-pulls-back) |
| **曲速隧道** | `bs-launchmotion-ui-warp-tunnel-verbs` | 界面特写 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-launchmotion-ui-warp-tunnel-verbs) |
| **智能体收工** | `bs-launchmotion-cta-closing-offer-agent` | 结尾收口 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-launchmotion-cta-closing-offer-agent) |
| **点击按钮** | `bs-launchmotion-cta-approach-call-action` | 结尾收口 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-launchmotion-cta-approach-call-action) |
| **圆角拖拽** | `bs-launchmotion-data-corner-radius-drag` | 数据指标 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-launchmotion-data-corner-radius-drag) |
| **照片归档** | `bs-launchmotion-flow-files-organize-themselves` | 流程转场 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-launchmotion-flow-files-organize-themselves) |
| **提示变按钮** | `bs-launchmotion-cta-finish-prompt-hand` | 结尾收口 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-launchmotion-cta-finish-prompt-hand) |
| **自动驾驶开关** | `bs-launchmotion-ui-you-keep-control` | 界面特写 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-launchmotion-ui-you-keep-control) |
| **数据源接线** | `bs-launchmotion-data-content-sources-dragged` | 数据指标 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-launchmotion-data-content-sources-dragged) |
| **画廊风格巡游** | `bs-launchmotion-grid-pan-settles-embroidered` | 网格画廊 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-launchmotion-grid-pan-settles-embroidered) |
| **模型徽章绽放** | `bs-launchmotion-data-channel-badges-orbit` | 数据指标 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-launchmotion-data-channel-badges-orbit) |
| **爆款广告重做** | `bs-launchmotion-ui-research-evidence-recreated` | 界面特写 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-launchmotion-ui-research-evidence-recreated) |
| **一点成设计** | `bs-launchmotion-ui-blueprint-flash-authored` | 界面特写 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-launchmotion-ui-blueprint-flash-authored) |
| **主讲人宣言** | `bs-launchmotion-flow-presenter-slashes-out` | 流程转场 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-launchmotion-flow-presenter-slashes-out) |
| **硬切蒙太奇** | `bs-launchmotion-grid-what-will-you` | 网格画廊 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-launchmotion-grid-what-will-you) |
| **文字变场景** | `bs-launchmotion-reveal-headline-generated-image` | 产品亮相 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-launchmotion-reveal-headline-generated-image) |
| **痛点划掉** | `bs-launchmotion-prompt-waiting-guessing-forgetting` | 提示词开场 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-launchmotion-prompt-waiting-guessing-forgetting) |
| **草图成场景** | `bs-launchmotion-reveal-sketch-pod-snaps` | 产品亮相 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-launchmotion-reveal-sketch-pod-snaps) |
| **名称滚动** | `bs-launchmotion-type-opening-identity-handoff` | 字幕排版 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-launchmotion-type-opening-identity-handoff) |
| **提示词甩镜** | `bs-launchmotion-prompt-whip-submit-smear` | 提示词开场 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-launchmotion-prompt-whip-submit-smear) |

---

### 3. 整片视频工作流（2 个 · 支持 API Key 按次计费）

| 技能名称 | Slug | 分类 | 计费方式 | 预览 |
| :--- | :--- | :--- | :---: | :---: |
| **纸片拼贴故事视频** | `bs-paper-cutout-story-video` | 整片视频 | Skillry API Key（按次扣积分） | [预览 ↗](https://skillry.dev/skills/bs-paper-cutout-story-video) |
| **毛绒团队发布短片** | `bs-plush-crew-launch-video` | 整片视频 | Skillry API Key（按次扣积分） | [预览 ↗](https://skillry.dev/skills/bs-plush-crew-launch-video) |

---

### 4. 品牌 OG 图与商品营销图（11 个 · 支持 API Key 按次计费）

| 技能名称 | Slug | 分类 | 计费方式 | 预览 |
| :--- | :--- | :--- | :---: | :---: |
| **Headspace 风格 OG 图生成** | `bs-headspace-style-og` | 图片 / OG | Skillry API Key（按次扣积分） | [预览 ↗](https://skillry.dev/skills/bs-headspace-style-og) |
| **GitHub 风格 OG 图生成** | `bs-github-style-og` | 图片 / OG | Skillry API Key（按次扣积分） | [预览 ↗](https://skillry.dev/skills/bs-github-style-og) |
| **Mixpanel 风格 OG 图生成** | `bs-mixpanel-style-og` | 图片 / OG | Skillry API Key（按次扣积分） | [预览 ↗](https://skillry.dev/skills/bs-mixpanel-style-og) |
| **Runway 风格 OG 图生成** | `bs-runway-style-og` | 图片 / OG | Skillry API Key（按次扣积分） | [预览 ↗](https://skillry.dev/skills/bs-runway-style-og) |
| **Intercom 风格 OG 图生成** | `bs-intercom-style-og` | 图片 / OG | Skillry API Key（按次扣积分） | [预览 ↗](https://skillry.dev/skills/bs-intercom-style-og) |
| **Raycast 风格 OG 图生成** | `bs-raycast-style-og` | 图片 / OG | Skillry API Key（按次扣积分） | [预览 ↗](https://skillry.dev/skills/bs-raycast-style-og) |
| **Ramp 风格 OG 图生成** | `bs-ramp-style-og` | 图片 / OG | Skillry API Key（按次扣积分） | [预览 ↗](https://skillry.dev/skills/bs-ramp-style-og) |
| **Discord 风格 OG 图生成** | `bs-discord-style-og` | 图片 / OG | Skillry API Key（按次扣积分） | [预览 ↗](https://skillry.dev/skills/bs-discord-style-og) |
| **Loom 风格 OG 图生成** | `bs-loom-style-og` | 图片 / OG | Skillry API Key（按次扣积分） | [预览 ↗](https://skillry.dev/skills/bs-loom-style-og) |
| **Retool 风格 OG 图生成** | `bs-retool-style-og` | 图片 / OG | Skillry API Key（按次扣积分） | [预览 ↗](https://skillry.dev/skills/bs-retool-style-og) |
| **商品营销图片** | `bs-product-campaign-image` | 图片 / OG | Skillry API Key（按次扣积分） | [预览 ↗](https://skillry.dev/skills/bs-product-campaign-image) |

---

### 5. 可编辑 PPT 幻灯片（10 套 · 支持 API Key 生配图）

所有演示文稿均支持在浏览器内直接编辑，并一键导出原生可编辑 `.pptx` 文件。

| 技能名称 | Slug | 分类 | 计费方式 | 预览 |
| :--- | :--- | :--- | :---: | :---: |
| **薄荷手绘马克笔幻灯片** | `bs-mint-marker-deck` | PPT 幻灯片 | Skillry API Key（按次扣积分） | [预览 ↗](https://skillry.dev/skills/bs-mint-marker-deck) |
| **有声报告演示** | `bs-audio-report-deck` | PPT 幻灯片 | Skillry API Key（按次扣积分） | [预览 ↗](https://skillry.dev/skills/bs-audio-report-deck) |
| **光谱色块品牌策略演示** | `bs-spectrum-brand-strategy-deck` | PPT 幻灯片 | Skillry API Key（按次扣积分） | [预览 ↗](https://skillry.dev/skills/bs-spectrum-brand-strategy-deck) |
| **丁香紫玻璃路演幻灯片** | `bs-lilac-pitch-deck` | PPT 幻灯片 | Skillry API Key（按次扣积分） | [预览 ↗](https://skillry.dev/skills/bs-lilac-pitch-deck) |
| **钴蓝衬线营销演示** | `bs-cobalt-serif-marketing-deck` | PPT 幻灯片 | Skillry API Key（按次扣积分） | [预览 ↗](https://skillry.dev/skills/bs-cobalt-serif-marketing-deck) |
| **钢蓝弧线公司简介幻灯片** | `bs-steel-curve-profile-deck` | PPT 幻灯片 | Skillry API Key（按次扣积分） | [预览 ↗](https://skillry.dev/skills/bs-steel-curve-profile-deck) |
| **蓝色方块公司介绍幻灯片** | `bs-blue-block-company-deck` | PPT 幻灯片 | Skillry API Key（按次扣积分） | [预览 ↗](https://skillry.dev/skills/bs-blue-block-company-deck) |
| **潮汐蓝服务培训手册演示** | `bs-tidal-service-playbook-deck` | PPT 幻灯片 | Skillry API Key（按次扣积分） | [预览 ↗](https://skillry.dev/skills/bs-tidal-service-playbook-deck) |
| **钴蓝斜带企业介绍演示** | `bs-cobalt-ribbon-profile-deck` | PPT 幻灯片 | Skillry API Key（按次扣积分） | [预览 ↗](https://skillry.dev/skills/bs-cobalt-ribbon-profile-deck) |
| **紫罗兰编辑风团队介绍幻灯片** | `bs-lavender-editorial-team-deck` | PPT 幻灯片 | Skillry API Key（按次扣积分） | [预览 ↗](https://skillry.dev/skills/bs-lavender-editorial-team-deck) |

---

### 6. 高颜值离线网页模板（10 套 · 零依赖本地运行）

| 技能名称 | Slug | 分类 | 计费方式 | 预览 |
| :--- | :--- | :--- | :---: | :---: |
| **薄荷暗夜软件产品官网** | `bs-mint-noir-saas-site` | 网页模板 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-mint-noir-saas-site) |
| **橙焰电单车商店** | `bs-ember-ebike-store` | 网页模板 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-ember-ebike-store) |
| **清新绿药房商店** | `bs-green-pharmacy-storefront` | 网页模板 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-green-pharmacy-storefront) |
| **马克笔涂鸦品牌工作室** | `bs-marker-doodle-brand-studio` | 网页模板 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-marker-doodle-brand-studio) |
| **贴纸风赠礼应用网站** | `bs-sticker-gifting-app-landing` | 网页模板 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-sticker-gifting-app-landing) |
| **轨道协作落地站** | `bs-tracklane-devtool-landing` | 网页模板 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-tracklane-devtool-landing) |
| **黑白设计师作品集** | `bs-mono-designer-portfolio` | 网页模板 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-mono-designer-portfolio) |
| **方格纸饮品品牌网站** | `bs-gridpaper-beverage-brand-site` | 网页模板 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-gridpaper-beverage-brand-site) |
| **青柠边框设计师作品集** | `bs-lime-frame-designer-portfolio` | 网页模板 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-lime-frame-designer-portfolio) |
| **宝蓝宠物用品商店** | `bs-royal-blue-pet-store` | 网页模板 | 免费本地运行 | [预览 ↗](https://skillry.dev/skills/bs-royal-blue-pet-store) |

---

## 相关链接与支持

- **完整 635+ 技能官网**：https://skillry.dev/zh/skills
- **Skillry MCP 仓库**：https://github.com/yihui-dev/skillry-mcp
- **使用文档**：https://skillry.dev/learn/reference/skillry-mcp
- **技术支持**：support@skillry.dev
