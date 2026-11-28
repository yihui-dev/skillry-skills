# Skillry Skills — 87 Free Creative Agent Skills

[![Skills](https://img.shields.io/badge/Free_Skills-87-141413?style=flat-square)](https://skillry.dev/skills)
[![CreatorMotion](https://img.shields.io/badge/CreatorMotion-24_Effects-4338CA?style=flat-square)](https://skillry.dev/skills/bs-creatormotion)
[![LaunchMotion](https://img.shields.io/badge/LaunchMotion-30_Scenes-4338CA?style=flat-square)](https://skillry.dev/skills/bs-launchmotion)
[![Skillry API](https://img.shields.io/badge/Pay--Per--Use_API-23_Media_Skills-C2410C?style=flat-square)](https://skillry.dev)
[![License: MIT](https://img.shields.io/badge/License-MIT-15803D?style=flat-square)](./LICENSE)

Give your AI coding agent real design taste. This is the official open-source collection of **87 free, production-tested creative Agent Skills** from **[Skillry](https://skillry.dev)** — covering **CreatorMotion** B-roll effects, **LaunchMotion** product launch scenes, editable **PPT slide decks**, offline-ready **websites**, **brand OG images**, and **AI story/launch videos**.

Works with **Claude Code**, **Codex CLI**, **Cursor**, **OpenClaw**, **Gemini CLI**, **Antigravity**, **VS Code**, and any agent supporting the open `SKILL.md` standard.

> Want the full **635+ creative Skills** library (including the complete **122-effect CreatorMotion** master library & **209-scene LaunchMotion** master library)? Browse at **[skillry.dev/skills](https://skillry.dev/skills)** or connect **[Skillry MCP](https://github.com/yihui-dev/skillry-mcp)**.

---

## Quick Install

### Install via `skills` CLI (`skills.sh`)

```bash
# Browse & install all or selected skills interactively
npx skills add yihui-dev/skillry-skills

# Or install a single skill directly
npx skills add yihui-dev/skillry-skills --skill bs-creatormotion-type-title-takeover
npx skills add yihui-dev/skillry-skills --skill bs-launchmotion-grid-social-proof-wall
npx skills add yihui-dev/skillry-skills --skill bs-headspace-style-og
```

### Connect Skillry MCP (Search & Install All 635+ Skills + Media Relay)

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

Or in Claude Code:

```bash
claude mcp add skillry -- npx --yes skillry-cli@latest mcp
```

### Pay-Per-Use Media Generation (`SKILLRY_API_KEY`)

23 skills in this repo (Brand OG Images, Product Campaign Image, Editable PPT Decks with custom illustrations, and Story/Launch Videos) include built-in **`SKILLRY_API_KEY`** support (`skillry media` / MCP relay):

1. Create an API key and top up pay-per-use credits at **[skillry.dev](https://skillry.dev)**.
2. Export `SKILLRY_API_KEY="sk_..."` in your shell or connect your account via Skillry MCP.
3. Run any media skill — your agent quotes credits upfront and charges only per generated asset (no separate FAL/model subscriptions required).

---

## Included Free Skills (87 Total)

### 1. CreatorMotion · Explanatory B-Roll Effects (24 / 122)

24 hand-picked single effects spanning all 10 CreatorMotion categories (typography, data comparisons, diagrams, card stacks, spotlights, chapters, split-screen, collage, PiP, transitions). Need all **122 effects** in one master Skill? See **[CreatorMotion Full Library](https://skillry.dev/skills/bs-creatormotion)**.

| Skill | Slug | Category | Skillry API Key | Preview |
| :--- | :--- | :--- | :---: | :---: |
| **CreatorMotion · Title Scene Takeover** (人物后大字接全屏宣言) | `bs-creatormotion-type-title-takeover` | 字幕排版 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-type-title-takeover) |
| **CreatorMotion · Synchronized Action Checklist** (录屏操作同步勾选) | `bs-creatormotion-cards-action-checklist` | 卡片列表 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-cards-action-checklist) |
| **CreatorMotion · Keyword Caption Build** (口播关键词双色字幕) | `bs-creatormotion-type-keyword-caption` | 字幕排版 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-type-keyword-caption) |
| **CreatorMotion · Topic Cloud Behind Presenter** (人物后主题大字与术语云) | `bs-creatormotion-type-topic-cloud` | 字幕排版 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-type-topic-cloud) |
| **CreatorMotion · Phone Feature Callouts** (手机功能标签强调) | `bs-creatormotion-split-phone-callouts` | 口播分屏 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-split-phone-callouts) |
| **CreatorMotion · Region Callout** (局部框选与连线注释) | `bs-creatormotion-spotlight-region-callout` | 焦点放大 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-spotlight-region-callout) |
| **CreatorMotion · Chart Presenter Swap** (图表与人物左右换位) | `bs-creatormotion-split-chart-swap` | 口播分屏 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-split-chart-swap) |
| **CreatorMotion · Chat Message Stack** (聊天气泡逐条叠入) | `bs-creatormotion-cards-chat-stack` | 卡片列表 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-cards-chat-stack) |
| **CreatorMotion · Question Bubble Pause** (问句气泡与思考停顿) | `bs-creatormotion-type-question-bubble` | 字幕排版 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-type-question-bubble) |
| **CreatorMotion · Paired Result Swap** (修改前后成对替换) | `bs-creatormotion-comparison-paired-swap` | 数据对比 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-comparison-paired-swap) |
| **CreatorMotion · Copy Card Correction** (划错文案并替换正确表达) | `bs-creatormotion-type-copy-correction` | 字幕排版 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-type-copy-correction) |
| **CreatorMotion · Decompose and Scan** (问题拆分与逐项巡检) | `bs-creatormotion-diagram-decompose-scan` | 流程图解 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-diagram-decompose-scan) |
| **CreatorMotion · Metric to Interface Detail** (总体指标叠加后推进证据细节) | `bs-creatormotion-spotlight-metric-to-detail` | 焦点放大 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-spotlight-metric-to-detail) |
| **CreatorMotion · Chat Response Presenter** (聊天响应与圆形讲解窗) | `bs-creatormotion-pip-chat-response` | 画中画 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-pip-chat-response) |
| **CreatorMotion · Chapter Title Stamp** (倾斜标题落定) | `bs-creatormotion-chapter-title-stamp` | 章节导航 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-chapter-title-stamp) |
| **CreatorMotion · Timeline Node Reveal** (横向时间节点依次显现) | `bs-creatormotion-diagram-timeline-nodes` | 流程图解 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-diagram-timeline-nodes) |
| **CreatorMotion · Accumulating Cards and Counter** (卡片累积联动计数) | `bs-creatormotion-cards-card-counter` | 卡片列表 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-cards-card-counter) |
| **CreatorMotion · Evidence Wall Summary** (资料证据墙与总结标签) | `bs-creatormotion-collage-evidence-summary` | 证据拼贴 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-collage-evidence-summary) |
| **CreatorMotion · Chapter Character Reveal** (章节逐字显现) | `bs-creatormotion-chapter-character-reveal` | 章节导航 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-chapter-character-reveal) |
| **CreatorMotion · Polygon Scene Wipe** (多边形遮罩过场) | `bs-creatormotion-transition-polygon-wipe` | 场景转场 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-transition-polygon-wipe) |
| **CreatorMotion · Calculation to Return** (算式结果展开为回报对比) | `bs-creatormotion-comparison-calculation-roi` | 数据对比 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-comparison-calculation-roi) |
| **CreatorMotion · Line and Trend Draw** (折线节点与趋势线逐点绘制) | `bs-creatormotion-comparison-line-trend` | 数据对比 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-comparison-line-trend) |
| **CreatorMotion · Feature Matrix Reveal** (双方案维度表逐行补齐) | `bs-creatormotion-comparison-feature-matrix` | 数据对比 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-comparison-feature-matrix) |
| **CreatorMotion · Cycle Build and Close** (环形节点逐步搭建闭合) | `bs-creatormotion-diagram-cycle-build` | 流程图解 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-diagram-cycle-build) |

---

### 2. LaunchMotion · Product Launch Video Scenes (30 / 209)

30 hand-picked editable launch-film scenes covering all 8 LaunchMotion modules (prompt hooks, kinetic type, product reveals, UI close-ups, workflow transitions, data metrics, social-proof & gallery grids, CTA finales). Need all **209 scenes**? See **[LaunchMotion Full Library](https://skillry.dev/skills/bs-launchmotion)**.

| Skill | Slug | Category | Skillry API Key | Preview |
| :--- | :--- | :--- | :---: | :---: |
| **LaunchMotion · Ink Dust Crumble** (化为墨尘) | `bs-launchmotion-prompt-find-crumbles-ink` | 提示词开场 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-prompt-find-crumbles-ink) |
| **LaunchMotion · Portfolio Ring** (资产光环) | `bs-launchmotion-data-copper-device-orbits` | 数据指标 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-data-copper-device-orbits) |
| **LaunchMotion · Every Device** (多端同步) | `bs-launchmotion-reveal-laptop-phone-terminal` | 产品亮相 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-reveal-laptop-phone-terminal) |
| **LaunchMotion · Brush Wipe Finale** (笔刷收尾) | `bs-launchmotion-cta-brush-wipe-sunset` | 结尾收口 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-cta-brush-wipe-sunset) |
| **LaunchMotion · Rocket Liftoff** (火箭升空) | `bs-launchmotion-flow-galaxy-collapses-black` | 流程转场 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-flow-galaxy-collapses-black) |
| **LaunchMotion · Dot Grid Moods** (点阵情绪) | `bs-launchmotion-type-demonstrate-parameter-system` | 字幕排版 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-type-demonstrate-parameter-system) |
| **LaunchMotion · Moodboard Snap** (情绪板拼合) | `bs-launchmotion-grid-angle-moodboards-hard` | 网格画廊 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-grid-angle-moodboards-hard) |
| **LaunchMotion · Creator Outreach** (达人邀约) | `bs-launchmotion-ui-agent-shortlists-influencers` | 界面特写 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-ui-agent-shortlists-influencers) |
| **LaunchMotion · Social Proof Wall** (社媒口碑墙) | `bs-launchmotion-grid-social-proof-wall` | 网格画廊 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-grid-social-proof-wall) |
| **LaunchMotion · Tilted Photo Wall** (倾斜照片墙) | `bs-launchmotion-ui-tilted-wall-lifestyle` | 界面特写 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-ui-tilted-wall-lifestyle) |
| **LaunchMotion · Gallery Pull-back** (画廊拉远) | `bs-launchmotion-cta-camera-pulls-back` | 结尾收口 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-cta-camera-pulls-back) |
| **LaunchMotion · Warp Tunnel** (曲速隧道) | `bs-launchmotion-ui-warp-tunnel-verbs` | 界面特写 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-ui-warp-tunnel-verbs) |
| **LaunchMotion · Agent Sign-off** (智能体收工) | `bs-launchmotion-cta-closing-offer-agent` | 结尾收口 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-cta-closing-offer-agent) |
| **LaunchMotion · CTA Click** (点击按钮) | `bs-launchmotion-cta-approach-call-action` | 结尾收口 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-cta-approach-call-action) |
| **LaunchMotion · Corner Radius Drag** (圆角拖拽) | `bs-launchmotion-data-corner-radius-drag` | 数据指标 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-data-corner-radius-drag) |
| **LaunchMotion · Photo Folders** (照片归档) | `bs-launchmotion-flow-files-organize-themselves` | 流程转场 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-flow-files-organize-themselves) |
| **LaunchMotion · Prompt to Button** (提示变按钮) | `bs-launchmotion-cta-finish-prompt-hand` | 结尾收口 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-cta-finish-prompt-hand) |
| **LaunchMotion · Autopilot Switch** (自动驾驶开关) | `bs-launchmotion-ui-you-keep-control` | 界面特写 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-ui-you-keep-control) |
| **LaunchMotion · Wired Sources** (数据源接线) | `bs-launchmotion-data-content-sources-dragged` | 数据指标 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-data-content-sources-dragged) |
| **LaunchMotion · Gallery Style Pan** (画廊风格巡游) | `bs-launchmotion-grid-pan-settles-embroidered` | 网格画廊 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-grid-pan-settles-embroidered) |
| **LaunchMotion · Model Badge Bloom** (模型徽章绽放) | `bs-launchmotion-data-channel-badges-orbit` | 数据指标 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-data-channel-badges-orbit) |
| **LaunchMotion · Ad Remake** (爆款广告重做) | `bs-launchmotion-ui-research-evidence-recreated` | 界面特写 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-ui-research-evidence-recreated) |
| **LaunchMotion · Dot to Design** (一点成设计) | `bs-launchmotion-ui-blueprint-flash-authored` | 界面特写 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-ui-blueprint-flash-authored) |
| **LaunchMotion · Presenter Shift** (主讲人宣言) | `bs-launchmotion-flow-presenter-slashes-out` | 流程转场 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-flow-presenter-slashes-out) |
| **LaunchMotion · Hard-Cut Montage** (硬切蒙太奇) | `bs-launchmotion-grid-what-will-you` | 网格画廊 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-grid-what-will-you) |
| **LaunchMotion · Typed Scene** (文字变场景) | `bs-launchmotion-reveal-headline-generated-image` | 产品亮相 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-reveal-headline-generated-image) |
| **LaunchMotion · Pain Words Crossed** (痛点划掉) | `bs-launchmotion-prompt-waiting-guessing-forgetting` | 提示词开场 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-prompt-waiting-guessing-forgetting) |
| **LaunchMotion · Sketch to Scene** (草图成场景) | `bs-launchmotion-reveal-sketch-pod-snaps` | 产品亮相 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-reveal-sketch-pod-snaps) |
| **LaunchMotion · Name Roll** (名称滚动) | `bs-launchmotion-type-opening-identity-handoff` | 字幕排版 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-type-opening-identity-handoff) |
| **LaunchMotion · Prompt Whip-Pan** (提示词甩镜) | `bs-launchmotion-prompt-whip-submit-smear` | 提示词开场 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-prompt-whip-submit-smear) |

---

### 3. Full Launch & Story Videos (2 · API Key Ready)

| Skill | Slug | Category | Skillry API Key | Preview |
| :--- | :--- | :--- | :---: | :---: |
| **Paper Cutout Story Video** (纸片拼贴故事视频) | `bs-paper-cutout-story-video` | 整片视频 | Pay-per-use | [Demo ↗](https://skillry.dev/skills/bs-paper-cutout-story-video) |
| **Plush Crew Launch Video** (毛绒团队发布短片) | `bs-plush-crew-launch-video` | 整片视频 | Pay-per-use | [Demo ↗](https://skillry.dev/skills/bs-plush-crew-launch-video) |

---

### 4. Brand OG Images & Product Campaign Visuals (11 · API Key Ready)

| Skill | Slug | Category | Skillry API Key | Preview |
| :--- | :--- | :--- | :---: | :---: |
| **Headspace Style OG Image** (Headspace 风格 OG 图生成) | `bs-headspace-style-og` | 图片 / OG | Pay-per-use | [Demo ↗](https://skillry.dev/skills/bs-headspace-style-og) |
| **GitHub Style OG Image** (GitHub 风格 OG 图生成) | `bs-github-style-og` | 图片 / OG | Pay-per-use | [Demo ↗](https://skillry.dev/skills/bs-github-style-og) |
| **Mixpanel Style OG Image** (Mixpanel 风格 OG 图生成) | `bs-mixpanel-style-og` | 图片 / OG | Pay-per-use | [Demo ↗](https://skillry.dev/skills/bs-mixpanel-style-og) |
| **Runway Style OG Image** (Runway 风格 OG 图生成) | `bs-runway-style-og` | 图片 / OG | Pay-per-use | [Demo ↗](https://skillry.dev/skills/bs-runway-style-og) |
| **Intercom Style OG Image** (Intercom 风格 OG 图生成) | `bs-intercom-style-og` | 图片 / OG | Pay-per-use | [Demo ↗](https://skillry.dev/skills/bs-intercom-style-og) |
| **Raycast Style OG Image** (Raycast 风格 OG 图生成) | `bs-raycast-style-og` | 图片 / OG | Pay-per-use | [Demo ↗](https://skillry.dev/skills/bs-raycast-style-og) |
| **Ramp Style OG Image** (Ramp 风格 OG 图生成) | `bs-ramp-style-og` | 图片 / OG | Pay-per-use | [Demo ↗](https://skillry.dev/skills/bs-ramp-style-og) |
| **Discord Style OG Image** (Discord 风格 OG 图生成) | `bs-discord-style-og` | 图片 / OG | Pay-per-use | [Demo ↗](https://skillry.dev/skills/bs-discord-style-og) |
| **Loom Style OG Image** (Loom 风格 OG 图生成) | `bs-loom-style-og` | 图片 / OG | Pay-per-use | [Demo ↗](https://skillry.dev/skills/bs-loom-style-og) |
| **Retool Style OG Image** (Retool 风格 OG 图生成) | `bs-retool-style-og` | 图片 / OG | Pay-per-use | [Demo ↗](https://skillry.dev/skills/bs-retool-style-og) |
| **Product Campaign Image** (商品营销图片) | `bs-product-campaign-image` | 图片 / OG | Pay-per-use | [Demo ↗](https://skillry.dev/skills/bs-product-campaign-image) |

---

### 5. Editable Presentation / PPTX Decks (10 · API Key Ready)

Every deck builds an in-browser editable presentation and exports to clean native `.pptx`.

| Skill | Slug | Category | Skillry API Key | Preview |
| :--- | :--- | :--- | :---: | :---: |
| **Mint Marker Deck** (薄荷手绘马克笔幻灯片) | `bs-mint-marker-deck` | PPT 幻灯片 | Pay-per-use | [Demo ↗](https://skillry.dev/skills/bs-mint-marker-deck) |
| **Narrated Report Deck** (有声报告演示) | `bs-audio-report-deck` | PPT 幻灯片 | Pay-per-use | [Demo ↗](https://skillry.dev/skills/bs-audio-report-deck) |
| **Spectrum Brand Strategy Deck** (光谱色块品牌策略演示) | `bs-spectrum-brand-strategy-deck` | PPT 幻灯片 | Pay-per-use | [Demo ↗](https://skillry.dev/skills/bs-spectrum-brand-strategy-deck) |
| **Lilac Glass Pitch Deck** (丁香紫玻璃路演幻灯片) | `bs-lilac-pitch-deck` | PPT 幻灯片 | Pay-per-use | [Demo ↗](https://skillry.dev/skills/bs-lilac-pitch-deck) |
| **Cobalt Serif Marketing Deck** (钴蓝衬线营销演示) | `bs-cobalt-serif-marketing-deck` | PPT 幻灯片 | Pay-per-use | [Demo ↗](https://skillry.dev/skills/bs-cobalt-serif-marketing-deck) |
| **Steel Curve Profile Deck** (钢蓝弧线公司简介幻灯片) | `bs-steel-curve-profile-deck` | PPT 幻灯片 | Pay-per-use | [Demo ↗](https://skillry.dev/skills/bs-steel-curve-profile-deck) |
| **Blue Block Company Deck** (蓝色方块公司介绍幻灯片) | `bs-blue-block-company-deck` | PPT 幻灯片 | Pay-per-use | [Demo ↗](https://skillry.dev/skills/bs-blue-block-company-deck) |
| **Tidal Service Playbook Deck** (潮汐蓝服务培训手册演示) | `bs-tidal-service-playbook-deck` | PPT 幻灯片 | Pay-per-use | [Demo ↗](https://skillry.dev/skills/bs-tidal-service-playbook-deck) |
| **Cobalt Ribbon Profile Deck** (钴蓝斜带企业介绍演示) | `bs-cobalt-ribbon-profile-deck` | PPT 幻灯片 | Pay-per-use | [Demo ↗](https://skillry.dev/skills/bs-cobalt-ribbon-profile-deck) |
| **Violet Editorial Team Deck** (紫罗兰编辑风团队介绍幻灯片) | `bs-lavender-editorial-team-deck` | PPT 幻灯片 | Pay-per-use | [Demo ↗](https://skillry.dev/skills/bs-lavender-editorial-team-deck) |

---

### 6. Offline-Ready Website Templates (10 · Zero-Key)

| Skill | Slug | Category | Skillry API Key | Preview |
| :--- | :--- | :--- | :---: | :---: |
| **Mint Noir SaaS Site** (薄荷暗夜软件产品官网) | `bs-mint-noir-saas-site` | 网页模板 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-mint-noir-saas-site) |
| **Ember E-Bike Store** (橙焰电单车商店) | `bs-ember-ebike-store` | 网页模板 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-ember-ebike-store) |
| **Green Pharmacy Storefront** (清新绿药房商店) | `bs-green-pharmacy-storefront` | 网页模板 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-green-pharmacy-storefront) |
| **Marker-Doodle Brand Studio** (马克笔涂鸦品牌工作室) | `bs-marker-doodle-brand-studio` | 网页模板 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-marker-doodle-brand-studio) |
| **Sticker Gifting App Landing** (贴纸风赠礼应用网站) | `bs-sticker-gifting-app-landing` | 网页模板 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-sticker-gifting-app-landing) |
| **Tracklane Devtool Landing** (轨道协作落地站) | `bs-tracklane-devtool-landing` | 网页模板 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-tracklane-devtool-landing) |
| **Mono Designer Portfolio** (黑白设计师作品集) | `bs-mono-designer-portfolio` | 网页模板 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-mono-designer-portfolio) |
| **Grid-Paper Beverage Brand Site** (方格纸饮品品牌网站) | `bs-gridpaper-beverage-brand-site` | 网页模板 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-gridpaper-beverage-brand-site) |
| **Lime-Frame Designer Portfolio** (青柠边框设计师作品集) | `bs-lime-frame-designer-portfolio` | 网页模板 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-lime-frame-designer-portfolio) |
| **Royal Blue Pet Store** (宝蓝宠物用品商店) | `bs-royal-blue-pet-store` | 网页模板 | Local / Zero-key | [Demo ↗](https://skillry.dev/skills/bs-royal-blue-pet-store) |

---

## Links & Support

- **Full 635+ Skill Catalog**: https://skillry.dev/skills
- **Skillry MCP Server**: https://github.com/yihui-dev/skillry-mcp
- **Documentation**: https://skillry.dev/learn/reference/skillry-mcp
- **Support**: support@skillry.dev
