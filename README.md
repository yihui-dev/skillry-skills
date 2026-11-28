<p align="right">
  <strong>English</strong> · <a href="./README.zh-CN.md">简体中文</a>
</p>

# Skillry Skills — 87 Free Creative Agent Skills

[![Skills](https://img.shields.io/badge/Free_Skills-87-141413?style=flat-square)](https://skillry.dev/skills)
[![CreatorMotion](https://img.shields.io/badge/CreatorMotion-24_Effects-4338CA?style=flat-square)](https://skillry.dev/skills/bs-creatormotion)
[![LaunchMotion](https://img.shields.io/badge/LaunchMotion-30_Scenes-4338CA?style=flat-square)](https://skillry.dev/skills/bs-launchmotion)
[![Skillry API](https://img.shields.io/badge/Pay--Per--Use_API-23_Media_Skills-C2410C?style=flat-square)](https://skillry.dev)
[![License: MIT](https://img.shields.io/badge/License-MIT-15803D?style=flat-square)](./LICENSE)

Give your AI coding agent real design taste. This is the official open-source collection of **87 free, production-tested creative Agent Skills** by **[Skillry](https://skillry.dev)** — featuring **24 CreatorMotion** explanatory B-roll effects, **30 LaunchMotion** product launch scenes, **10 editable PPT slide decks**, **10 offline-ready websites**, **11 brand OG & campaign image generators**, and **2 full launch/story video pipelines**.

Works with **Claude Code**, **Codex CLI**, **Cursor**, **OpenClaw**, **Gemini CLI**, **Antigravity**, **VS Code**, and any agent supporting the open `SKILL.md` specification.

> Looking for the complete **635+ creative Skills** catalog (including the full **122-effect CreatorMotion** master library and **209-scene LaunchMotion** master library)? Browse at **[skillry.dev/skills](https://skillry.dev/skills)** or connect **[Skillry MCP](https://github.com/yihui-dev/skillry-mcp)**.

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

### Connect Skillry MCP (Discover & Install All 635+ Skills + Media Relay)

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

23 skills in this repository (Brand OG Images, Product Campaign Image, Editable PPT Decks with custom artwork, and Story/Launch Videos) ship with built-in **`SKILLRY_API_KEY`** support via `skillry media` and Skillry MCP:

1. Create an API key and top up pay-per-use credits at **[skillry.dev](https://skillry.dev)**.
2. Set `SKILLRY_API_KEY="sk_..."` in your environment or connect your account through Skillry MCP.
3. Run any media skill — your agent quotes credits upfront and charges only per generated asset, with no third-party FAL or image-provider keys required.

---

## Included Free Skills (87 Total)

### 1. CreatorMotion — Explanatory B-Roll Effects (24 / 122)

24 hand-picked single effects covering all 10 CreatorMotion categories (typography, comparisons, diagrams, card stacks, spotlights, chapter navigation, split layouts, collages, picture-in-picture, and transitions). Need all **122 effects** in one master Skill? See **[CreatorMotion Complete Library](https://skillry.dev/skills/bs-creatormotion)**.

| Skill | Slug | Category | Billing | Preview |
| :--- | :--- | :--- | :---: | :---: |
| **Title Scene Takeover** | `bs-creatormotion-type-title-takeover` | Typography | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-type-title-takeover) |
| **Synchronized Action Checklist** | `bs-creatormotion-cards-action-checklist` | Cards & Lists | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-cards-action-checklist) |
| **Keyword Caption Build** | `bs-creatormotion-type-keyword-caption` | Typography | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-type-keyword-caption) |
| **Topic Cloud Behind Presenter** | `bs-creatormotion-type-topic-cloud` | Typography | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-type-topic-cloud) |
| **Phone Feature Callouts** | `bs-creatormotion-split-phone-callouts` | Split Screen | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-split-phone-callouts) |
| **Region Callout** | `bs-creatormotion-spotlight-region-callout` | Spotlight | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-spotlight-region-callout) |
| **Chart Presenter Swap** | `bs-creatormotion-split-chart-swap` | Split Screen | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-split-chart-swap) |
| **Chat Message Stack** | `bs-creatormotion-cards-chat-stack` | Cards & Lists | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-cards-chat-stack) |
| **Question Bubble Pause** | `bs-creatormotion-type-question-bubble` | Typography | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-type-question-bubble) |
| **Paired Result Swap** | `bs-creatormotion-comparison-paired-swap` | Comparison | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-comparison-paired-swap) |
| **Copy Card Correction** | `bs-creatormotion-type-copy-correction` | Typography | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-type-copy-correction) |
| **Decompose and Scan** | `bs-creatormotion-diagram-decompose-scan` | Diagram | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-diagram-decompose-scan) |
| **Metric to Interface Detail** | `bs-creatormotion-spotlight-metric-to-detail` | Spotlight | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-spotlight-metric-to-detail) |
| **Chat Response Presenter** | `bs-creatormotion-pip-chat-response` | Picture-in-Picture | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-pip-chat-response) |
| **Chapter Title Stamp** | `bs-creatormotion-chapter-title-stamp` | Chapter | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-chapter-title-stamp) |
| **Timeline Node Reveal** | `bs-creatormotion-diagram-timeline-nodes` | Diagram | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-diagram-timeline-nodes) |
| **Accumulating Cards and Counter** | `bs-creatormotion-cards-card-counter` | Cards & Lists | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-cards-card-counter) |
| **Evidence Wall Summary** | `bs-creatormotion-collage-evidence-summary` | Collage | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-collage-evidence-summary) |
| **Chapter Character Reveal** | `bs-creatormotion-chapter-character-reveal` | Chapter | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-chapter-character-reveal) |
| **Polygon Scene Wipe** | `bs-creatormotion-transition-polygon-wipe` | Transition | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-transition-polygon-wipe) |
| **Calculation to Return** | `bs-creatormotion-comparison-calculation-roi` | Comparison | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-comparison-calculation-roi) |
| **Line and Trend Draw** | `bs-creatormotion-comparison-line-trend` | Comparison | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-comparison-line-trend) |
| **Feature Matrix Reveal** | `bs-creatormotion-comparison-feature-matrix` | Comparison | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-comparison-feature-matrix) |
| **Cycle Build and Close** | `bs-creatormotion-diagram-cycle-build` | Diagram | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-creatormotion-diagram-cycle-build) |

---

### 2. LaunchMotion — Product Launch Video Scenes (30 / 209)

30 hand-picked editable launch-film scenes across all 8 LaunchMotion modules (prompt hooks, kinetic typography, product reveals, UI close-ups, workflow transitions, data metrics, social-proof & gallery grids, and CTA finales). Need all **209 scenes**? See **[LaunchMotion Full Library](https://skillry.dev/skills/bs-launchmotion)**.

| Skill | Slug | Category | Billing | Preview |
| :--- | :--- | :--- | :---: | :---: |
| **Ink Dust Crumble** | `bs-launchmotion-prompt-find-crumbles-ink` | Prompt Hook | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-prompt-find-crumbles-ink) |
| **Portfolio Ring** | `bs-launchmotion-data-copper-device-orbits` | Data & Metrics | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-data-copper-device-orbits) |
| **Every Device** | `bs-launchmotion-reveal-laptop-phone-terminal` | Product Reveal | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-reveal-laptop-phone-terminal) |
| **Brush Wipe Finale** | `bs-launchmotion-cta-brush-wipe-sunset` | CTA Finale | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-cta-brush-wipe-sunset) |
| **Rocket Liftoff** | `bs-launchmotion-flow-galaxy-collapses-black` | Workflow | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-flow-galaxy-collapses-black) |
| **Dot Grid Moods** | `bs-launchmotion-type-demonstrate-parameter-system` | Typography | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-type-demonstrate-parameter-system) |
| **Moodboard Snap** | `bs-launchmotion-grid-angle-moodboards-hard` | Grid & Wall | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-grid-angle-moodboards-hard) |
| **Creator Outreach** | `bs-launchmotion-ui-agent-shortlists-influencers` | UI Close-up | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-ui-agent-shortlists-influencers) |
| **Social Proof Wall** | `bs-launchmotion-grid-social-proof-wall` | Grid & Wall | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-grid-social-proof-wall) |
| **Tilted Photo Wall** | `bs-launchmotion-ui-tilted-wall-lifestyle` | UI Close-up | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-ui-tilted-wall-lifestyle) |
| **Gallery Pull-back** | `bs-launchmotion-cta-camera-pulls-back` | CTA Finale | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-cta-camera-pulls-back) |
| **Warp Tunnel** | `bs-launchmotion-ui-warp-tunnel-verbs` | UI Close-up | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-ui-warp-tunnel-verbs) |
| **Agent Sign-off** | `bs-launchmotion-cta-closing-offer-agent` | CTA Finale | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-cta-closing-offer-agent) |
| **CTA Click** | `bs-launchmotion-cta-approach-call-action` | CTA Finale | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-cta-approach-call-action) |
| **Corner Radius Drag** | `bs-launchmotion-data-corner-radius-drag` | Data & Metrics | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-data-corner-radius-drag) |
| **Photo Folders** | `bs-launchmotion-flow-files-organize-themselves` | Workflow | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-flow-files-organize-themselves) |
| **Prompt to Button** | `bs-launchmotion-cta-finish-prompt-hand` | CTA Finale | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-cta-finish-prompt-hand) |
| **Autopilot Switch** | `bs-launchmotion-ui-you-keep-control` | UI Close-up | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-ui-you-keep-control) |
| **Wired Sources** | `bs-launchmotion-data-content-sources-dragged` | Data & Metrics | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-data-content-sources-dragged) |
| **Gallery Style Pan** | `bs-launchmotion-grid-pan-settles-embroidered` | Grid & Wall | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-grid-pan-settles-embroidered) |
| **Model Badge Bloom** | `bs-launchmotion-data-channel-badges-orbit` | Data & Metrics | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-data-channel-badges-orbit) |
| **Ad Remake** | `bs-launchmotion-ui-research-evidence-recreated` | UI Close-up | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-ui-research-evidence-recreated) |
| **Dot to Design** | `bs-launchmotion-ui-blueprint-flash-authored` | UI Close-up | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-ui-blueprint-flash-authored) |
| **Presenter Shift** | `bs-launchmotion-flow-presenter-slashes-out` | Workflow | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-flow-presenter-slashes-out) |
| **Hard-Cut Montage** | `bs-launchmotion-grid-what-will-you` | Grid & Wall | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-grid-what-will-you) |
| **Typed Scene** | `bs-launchmotion-reveal-headline-generated-image` | Product Reveal | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-reveal-headline-generated-image) |
| **Pain Words Crossed** | `bs-launchmotion-prompt-waiting-guessing-forgetting` | Prompt Hook | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-prompt-waiting-guessing-forgetting) |
| **Sketch to Scene** | `bs-launchmotion-reveal-sketch-pod-snaps` | Product Reveal | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-reveal-sketch-pod-snaps) |
| **Name Roll** | `bs-launchmotion-type-opening-identity-handoff` | Typography | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-type-opening-identity-handoff) |
| **Prompt Whip-Pan** | `bs-launchmotion-prompt-whip-submit-smear` | Prompt Hook | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-launchmotion-prompt-whip-submit-smear) |

---

### 3. Full Launch & Story Videos (2 · API Key Ready)

| Skill | Slug | Category | Billing | Preview |
| :--- | :--- | :--- | :---: | :---: |
| **Paper Cutout Story Video** | `bs-paper-cutout-story-video` | Full Video | Skillry API Key (Pay-per-use) | [Demo ↗](https://skillry.dev/skills/bs-paper-cutout-story-video) |
| **Plush Crew Launch Video** | `bs-plush-crew-launch-video` | Full Video | Skillry API Key (Pay-per-use) | [Demo ↗](https://skillry.dev/skills/bs-plush-crew-launch-video) |

---

### 4. Brand OG Images & Campaign Visuals (11 · API Key Ready)

| Skill | Slug | Category | Billing | Preview |
| :--- | :--- | :--- | :---: | :---: |
| **Headspace Style OG Image** | `bs-headspace-style-og` | Image / OG | Skillry API Key (Pay-per-use) | [Demo ↗](https://skillry.dev/skills/bs-headspace-style-og) |
| **GitHub Style OG Image** | `bs-github-style-og` | Image / OG | Skillry API Key (Pay-per-use) | [Demo ↗](https://skillry.dev/skills/bs-github-style-og) |
| **Mixpanel Style OG Image** | `bs-mixpanel-style-og` | Image / OG | Skillry API Key (Pay-per-use) | [Demo ↗](https://skillry.dev/skills/bs-mixpanel-style-og) |
| **Runway Style OG Image** | `bs-runway-style-og` | Image / OG | Skillry API Key (Pay-per-use) | [Demo ↗](https://skillry.dev/skills/bs-runway-style-og) |
| **Intercom Style OG Image** | `bs-intercom-style-og` | Image / OG | Skillry API Key (Pay-per-use) | [Demo ↗](https://skillry.dev/skills/bs-intercom-style-og) |
| **Raycast Style OG Image** | `bs-raycast-style-og` | Image / OG | Skillry API Key (Pay-per-use) | [Demo ↗](https://skillry.dev/skills/bs-raycast-style-og) |
| **Ramp Style OG Image** | `bs-ramp-style-og` | Image / OG | Skillry API Key (Pay-per-use) | [Demo ↗](https://skillry.dev/skills/bs-ramp-style-og) |
| **Discord Style OG Image** | `bs-discord-style-og` | Image / OG | Skillry API Key (Pay-per-use) | [Demo ↗](https://skillry.dev/skills/bs-discord-style-og) |
| **Loom Style OG Image** | `bs-loom-style-og` | Image / OG | Skillry API Key (Pay-per-use) | [Demo ↗](https://skillry.dev/skills/bs-loom-style-og) |
| **Retool Style OG Image** | `bs-retool-style-og` | Image / OG | Skillry API Key (Pay-per-use) | [Demo ↗](https://skillry.dev/skills/bs-retool-style-og) |
| **Product Campaign Image** | `bs-product-campaign-image` | Image / OG | Skillry API Key (Pay-per-use) | [Demo ↗](https://skillry.dev/skills/bs-product-campaign-image) |

---

### 5. Editable Presentation / PPTX Decks (10 · API Key Ready)

Every deck generates an interactive browser presentation that exports cleanly to native `.pptx`.

| Skill | Slug | Category | Billing | Preview |
| :--- | :--- | :--- | :---: | :---: |
| **Mint Marker Deck** | `bs-mint-marker-deck` | Presentation | Skillry API Key (Pay-per-use) | [Demo ↗](https://skillry.dev/skills/bs-mint-marker-deck) |
| **Narrated Report Deck** | `bs-audio-report-deck` | Presentation | Skillry API Key (Pay-per-use) | [Demo ↗](https://skillry.dev/skills/bs-audio-report-deck) |
| **Spectrum Brand Strategy Deck** | `bs-spectrum-brand-strategy-deck` | Presentation | Skillry API Key (Pay-per-use) | [Demo ↗](https://skillry.dev/skills/bs-spectrum-brand-strategy-deck) |
| **Lilac Glass Pitch Deck** | `bs-lilac-pitch-deck` | Presentation | Skillry API Key (Pay-per-use) | [Demo ↗](https://skillry.dev/skills/bs-lilac-pitch-deck) |
| **Cobalt Serif Marketing Deck** | `bs-cobalt-serif-marketing-deck` | Presentation | Skillry API Key (Pay-per-use) | [Demo ↗](https://skillry.dev/skills/bs-cobalt-serif-marketing-deck) |
| **Steel Curve Profile Deck** | `bs-steel-curve-profile-deck` | Presentation | Skillry API Key (Pay-per-use) | [Demo ↗](https://skillry.dev/skills/bs-steel-curve-profile-deck) |
| **Blue Block Company Deck** | `bs-blue-block-company-deck` | Presentation | Skillry API Key (Pay-per-use) | [Demo ↗](https://skillry.dev/skills/bs-blue-block-company-deck) |
| **Tidal Service Playbook Deck** | `bs-tidal-service-playbook-deck` | Presentation | Skillry API Key (Pay-per-use) | [Demo ↗](https://skillry.dev/skills/bs-tidal-service-playbook-deck) |
| **Cobalt Ribbon Profile Deck** | `bs-cobalt-ribbon-profile-deck` | Presentation | Skillry API Key (Pay-per-use) | [Demo ↗](https://skillry.dev/skills/bs-cobalt-ribbon-profile-deck) |
| **Violet Editorial Team Deck** | `bs-lavender-editorial-team-deck` | Presentation | Skillry API Key (Pay-per-use) | [Demo ↗](https://skillry.dev/skills/bs-lavender-editorial-team-deck) |

---

### 6. Offline-Ready Website Templates (10 · Zero-Key)

| Skill | Slug | Category | Billing | Preview |
| :--- | :--- | :--- | :---: | :---: |
| **Mint Noir SaaS Site** | `bs-mint-noir-saas-site` | Website | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-mint-noir-saas-site) |
| **Ember E-Bike Store** | `bs-ember-ebike-store` | Website | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-ember-ebike-store) |
| **Green Pharmacy Storefront** | `bs-green-pharmacy-storefront` | Website | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-green-pharmacy-storefront) |
| **Marker-Doodle Brand Studio** | `bs-marker-doodle-brand-studio` | Website | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-marker-doodle-brand-studio) |
| **Sticker Gifting App Landing** | `bs-sticker-gifting-app-landing` | Website | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-sticker-gifting-app-landing) |
| **Tracklane Devtool Landing** | `bs-tracklane-devtool-landing` | Website | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-tracklane-devtool-landing) |
| **Mono Designer Portfolio** | `bs-mono-designer-portfolio` | Website | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-mono-designer-portfolio) |
| **Grid-Paper Beverage Brand Site** | `bs-gridpaper-beverage-brand-site` | Website | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-gridpaper-beverage-brand-site) |
| **Lime-Frame Designer Portfolio** | `bs-lime-frame-designer-portfolio` | Website | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-lime-frame-designer-portfolio) |
| **Royal Blue Pet Store** | `bs-royal-blue-pet-store` | Website | Free / Local | [Demo ↗](https://skillry.dev/skills/bs-royal-blue-pet-store) |

---

## Links & Support

- **Full 635+ Skill Catalog**: https://skillry.dev/skills
- **Skillry MCP Server**: https://github.com/yihui-dev/skillry-mcp
- **Documentation**: https://skillry.dev/learn/reference/skillry-mcp
- **Support**: support@skillry.dev
