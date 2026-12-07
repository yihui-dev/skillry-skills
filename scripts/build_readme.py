#!/usr/bin/env python3
"""Deterministically rebuild the 3-column visual skill grids in README.md and README.zh-CN.md.

Reads `catalog.json` (source of truth for skill ordering & group membership) and
`scripts/media-manifest.json` (preview media URLs & localized titles), preserves
the top and bottom prose sections of both READMEs, and validates all 87 cards.
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG_PATH = ROOT / 'catalog.json'
MANIFEST_PATH = ROOT / 'scripts' / 'media-manifest.json'

SECTIONS = [
    {
        'group': 'creatormotion',
        'en_heading': '### 1. CreatorMotion — Explanatory B-Roll Effects (24 / 122)',
        'en_intro': (
            '24 hand-picked single effects covering all 10 CreatorMotion categories '
            '(typography, comparisons, diagrams, card stacks, spotlights, chapter navigation, '
            'split layouts, collages, picture-in-picture, and transitions). Need all '
            '**122 effects** in one master Skill? See '
            '**[CreatorMotion Complete Library](https://skillry.dev/skills/bs-creatormotion)**.'
        ),
        'zh_heading': '### 1. CreatorMotion · 自媒体视频动效（24 / 122）',
        'zh_intro': (
            '覆盖全部 10 大动效分类（字幕排版、数据对比、流程图解、卡片列表、焦点放大、'
            '章节导航、口播分屏、证据拼贴、画中画、场景转场）。解锁全部 **122 个动效主技能** '
            '请见 **[CreatorMotion 完整动效库](https://skillry.dev/zh/skills/bs-creatormotion)**。'
        ),
    },
    {
        'group': 'launchmotion',
        'en_heading': '### 2. LaunchMotion — Product Launch Video Scenes (30 / 209)',
        'en_intro': (
            '30 hand-picked editable launch-film scenes across all 8 LaunchMotion modules '
            '(prompt hooks, kinetic typography, product reveals, UI close-ups, workflow '
            'transitions, data metrics, social-proof & gallery grids, and CTA finales). '
            'Need all **209 scenes**? See '
            '**[LaunchMotion Full Library](https://skillry.dev/skills/bs-launchmotion)**.'
        ),
        'zh_heading': '### 2. LaunchMotion · 产品发布片镜头（30 / 209）',
        'zh_intro': (
            '覆盖全部 8 大发布片模块（提示词开场、动能大字、产品亮相、界面特写、流程转场、'
            '数据指标、网格与口碑墙、结尾收口）。解锁全部 **209 个镜头** 请见 '
            '**[LaunchMotion 发布动效全集](https://skillry.dev/zh/skills/bs-launchmotion)**。'
        ),
    },
    {
        'group': 'video',
        'en_heading': '### 3. Full Launch & Story Videos (2 · API Key Ready)',
        'en_intro': None,
        'zh_heading': '### 3. 整片视频工作流（2 个 · 支持 API Key 按次计费）',
        'zh_intro': None,
    },
    {
        'group': 'image',
        'en_heading': '### 4. Brand OG Images & Campaign Visuals (11 · API Key Ready)',
        'en_intro': None,
        'zh_heading': '### 4. 品牌 OG 图与商品营销图（11 个 · 支持 API Key 按次计费）',
        'zh_intro': None,
    },
    {
        'group': 'presentation',
        'en_heading': '### 5. Editable Presentation / PPTX Decks (10 · API Key Ready)',
        'en_intro': (
            'Every deck generates an interactive browser presentation that exports cleanly '
            'to native `.pptx`.'
        ),
        'zh_heading': '### 5. 可编辑 PPT 幻灯片（10 套 · 支持 API Key 生配图）',
        'zh_intro': '所有演示文稿均支持在浏览器内直接编辑，并一键导出原生可编辑 `.pptx` 文件。',
    },
    {
        'group': 'html',
        'en_heading': '### 6. Offline-Ready Website Templates (10 · Zero-Key)',
        'en_intro': None,
        'zh_heading': '### 6. 高颜值离线网页模板（10 套 · 零依赖本地运行）',
        'zh_intro': None,
    },
]

COLS = 3


def skill_url(slug: str, zh: bool) -> str:
    return f'https://skillry.dev/zh/skills/{slug}' if zh else f'https://skillry.dev/skills/{slug}'


def render_grid(items: list[dict], zh: bool) -> list[str]:
    lines = ['<table>']
    for i in range(0, len(items), COLS):
        row = items[i : i + COLS]
        cells = []
        for item in row:
            slug = item['slug']
            title = item['zhTitle'] if zh else item['enTitle']
            url = skill_url(slug, zh)
            img = item['previewImageUrl']
            alt = html.escape(title, quote=True)
            escaped_title = html.escape(title)
            cells.append(
                f'<td width="33%" valign="top">'
                f'<a href="{url}"><img src="{img}" alt="{alt}" width="100%" /></a>'
                f'<br><a href="{url}"><b>{escaped_title}</b></a>'
                f'</td>'
            )
        while len(cells) < COLS:
            cells.append('<td width="33%"></td>')
        lines.append('<tr>' + ''.join(cells) + '</tr>')
    lines.append('</table>')
    return lines


def render_sections(catalog_skills: list[dict], manifest_by_slug: dict[str, dict], zh: bool) -> str:
    blocks = []
    for section in SECTIONS:
        group = section['group']
        group_items = [
            manifest_by_slug[s['slug']]
            for s in catalog_skills
            if s['group'] == group
        ]
        heading = section['zh_heading'] if zh else section['en_heading']
        intro = section['zh_intro'] if zh else section['en_intro']
        part = [heading, '']
        if intro:
            part += [intro, '']
        part += render_grid(group_items, zh)
        blocks.append('\n'.join(part))
    return '\n\n---\n\n'.join(blocks)


def splice_readme(path: Path, start_marker: str, end_marker: str, body: str) -> str:
    text = path.read_text(encoding='utf-8')
    start_idx = text.index(start_marker) + len(start_marker)
    end_idx = text.index(end_marker)
    updated = text[:start_idx] + '\n\n' + body + '\n\n---\n\n' + text[end_idx:]
    path.write_text(updated, encoding='utf-8')
    return updated


def validate(text: str, catalog_skills: list[dict], manifest_by_slug: dict[str, dict], zh: bool, label: str) -> None:
    assert '| Skill | Slug |' not in text, f'{label}: legacy EN table still present'
    assert '| 技能名称 | Slug |' not in text, f'{label}: legacy ZH table still present'
    assert text.count('<table>') == 6 and text.count('</table>') == 6, f'{label}: table tag mismatch'
    assert text.count('<tr>') == text.count('</tr>'), f'{label}: tr tag mismatch'
    assert text.count('<td ') == text.count('</td>'), f'{label}: td tag mismatch'
    assert text.count('<a ') == text.count('</a>'), f'{label}: anchor tag mismatch'
    assert text.count('<b>') == text.count('</b>'), f'{label}: bold tag mismatch'
    assert '/Users/' not in text and '/Volumes/' not in text, f'{label}: local path leaked'

    imgs = re.findall(r'<img src="([^"]+)"', text)
    assert len(imgs) == len(catalog_skills) == 87, f'{label}: expected 87 images, got {len(imgs)}'
    for s in catalog_skills:
        slug = s['slug']
        expected_href = skill_url(slug, zh)
        expected_img = manifest_by_slug[slug]['previewImageUrl']
        assert f'href="{expected_href}"' in text, f'{label}: missing link for {slug}'
        assert f'src="{expected_img}"' in text, f'{label}: missing image for {slug}'

    # Ensure every table row has exactly 3 cells
    for row_html in re.findall(r'<tr>(.*?)</tr>', text):
        td_count = row_html.count('<td ')
        assert td_count == COLS, f'{label}: row has {td_count} cells instead of {COLS}'


def main() -> None:
    catalog = json.loads(CATALOG_PATH.read_text(encoding='utf-8'))
    manifest = json.loads(MANIFEST_PATH.read_text(encoding='utf-8'))
    catalog_skills = catalog['skills']
    manifest_by_slug = {item['slug']: item for item in manifest['items']}

    assert len(catalog_skills) == 87, f'Expected 87 catalog skills, got {len(catalog_skills)}'
    assert set(manifest_by_slug) == {s['slug'] for s in catalog_skills}, 'Catalog/manifest slug mismatch'

    en_body = render_sections(catalog_skills, manifest_by_slug, zh=False)
    en_text = splice_readme(
        ROOT / 'README.md',
        '## Included Free Skills (87 Total)',
        '## Links & Support',
        en_body,
    )
    validate(en_text, catalog_skills, manifest_by_slug, zh=False, label='README.md')

    zh_body = render_sections(catalog_skills, manifest_by_slug, zh=True)
    zh_text = splice_readme(
        ROOT / 'README.zh-CN.md',
        '## 包含的 87 个免费技能清单',
        '## 相关链接与支持',
        zh_body,
    )
    validate(zh_text, catalog_skills, manifest_by_slug, zh=True, label='README.zh-CN.md')

    print('PASS: Built & validated README.md and README.zh-CN.md (87 cards each, 6 sections, 3-col grids).')


if __name__ == '__main__':
    main()
