#!/usr/bin/env python3
"""Deterministically rebuild the 3-column visual skill grids in README.md and README.zh-CN.md.

Reads `catalog.json` (source of truth for skill ordering & group membership) and
`scripts/media-manifest.json` (preview media URLs & localized titles), preserves
the top and bottom prose sections of both READMEs, and validates all 53 cards.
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
        'group': 'motion',
        'en_heading': '### 1. Skillry Motion — Motion Graphics & B-Roll Shots (20 / 505)',
        'en_intro': (
            'All **20 free Skillry Motion v3 shots** from '
            '**[skillry.dev/motion-skill](https://skillry.dev/motion-skill)** — spanning '
            'talking-head overlays, animated charts, kinetic typography, product UI demos, '
            'diagrams, chapters, and closing CTAs. Each shot renders locally in up to 4K '
            'across 16 visual styles and 4 aspect ratios (`16:9`, `9:16`, `4:3`, `3:4`) '
            'with HyperFrames and zero per-render fees. Need all **505 shots** in '
            'one master Skill? See '
            '**[Skillry Motion Complete Library](https://skillry.dev/motion-skill)**.'
        ),
        'zh_heading': '### 1. Skillry Motion · 动效与 B-Roll 镜头（20 / 505）',
        'zh_intro': (
            '完整收录官网 **[skillry.dev/zh/motion-skill](https://skillry.dev/zh/motion-skill)** '
            '全部 **20 个免费最新 v3 版 Skillry Motion 动效镜头**，覆盖口播叠加、动态图表、'
            '动态文字与标题、产品界面演示、图解流程、章节转场与结尾 CTA，支持 '
            '16 套视觉风格与 4 种画幅（`16:9`、`9:16`、`4:3`、`3:4`），基于 '
            'HyperFrames 本地直出最高 4K MP4、零按次渲染费。解锁全部 **505 个镜头主技能** '
            '请见 **[Skillry Motion 完整动效库](https://skillry.dev/zh/motion-skill)**。'
        ),
    },
    {
        'group': 'video',
        'en_heading': '### 2. Full Launch & Story Videos (2 · API Key Ready)',
        'en_intro': None,
        'zh_heading': '### 2. 整片视频工作流（2 个 · 支持 API Key 按次计费）',
        'zh_intro': None,
    },
    {
        'group': 'image',
        'en_heading': '### 3. Brand OG Images & Campaign Visuals (11 · API Key Ready)',
        'en_intro': None,
        'zh_heading': '### 3. 品牌 OG 图与商品营销图（11 个 · 支持 API Key 按次计费）',
        'zh_intro': None,
    },
    {
        'group': 'presentation',
        'en_heading': '### 4. Editable Presentation / PPTX Decks (10 · API Key Ready)',
        'en_intro': (
            'Every deck generates an interactive browser presentation that exports cleanly '
            'to native `.pptx`.'
        ),
        'zh_heading': '### 4. 可编辑 PPT 幻灯片（10 套 · 支持 API Key 生配图）',
        'zh_intro': '所有演示文稿均支持在浏览器内直接编辑，并一键导出原生可编辑 `.pptx` 文件。',
    },
    {
        'group': 'html',
        'en_heading': '### 5. Offline-Ready Website Templates (10 · Zero-Key)',
        'en_intro': None,
        'zh_heading': '### 5. 高颜值离线网页模板（10 套 · 零依赖本地运行）',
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
    expected_tables = len(SECTIONS)
    assert text.count('<table>') == expected_tables and text.count('</table>') == expected_tables, f'{label}: table tag mismatch'
    assert text.count('<tr>') == text.count('</tr>'), f'{label}: tr tag mismatch'
    assert text.count('<td ') == text.count('</td>'), f'{label}: td tag mismatch'
    assert text.count('<a ') == text.count('</a>'), f'{label}: anchor tag mismatch'
    assert text.count('<b>') == text.count('</b>'), f'{label}: bold tag mismatch'
    assert '/Users/' not in text and '/Volumes/' not in text, f'{label}: local path leaked'
    for retired in ('CreatorMotion', 'LaunchMotion', 'bs-creatormotion', 'bs-launchmotion', '920+', '87 Free', '87 个', '87 款'):
        assert retired not in text, f'{label}: retired reference {retired!r} still present'

    skill_imgs = [src for src in re.findall(r'<img src="([^"]+)"', text) if not src.startswith('assets/')]
    assert len(skill_imgs) == len(catalog_skills) == 53, f'{label}: expected 53 skill images, got {len(skill_imgs)}'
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

    assert len(catalog_skills) == 53, f'Expected 53 catalog skills, got {len(catalog_skills)}'
    assert set(manifest_by_slug) == {s['slug'] for s in catalog_skills}, 'Catalog/manifest slug mismatch'

    en_body = render_sections(catalog_skills, manifest_by_slug, zh=False)
    en_text = splice_readme(
        ROOT / 'README.md',
        '## Included Free Skills (53 Total)',
        '## Links & Support',
        en_body,
    )
    validate(en_text, catalog_skills, manifest_by_slug, zh=False, label='README.md')

    zh_body = render_sections(catalog_skills, manifest_by_slug, zh=True)
    zh_text = splice_readme(
        ROOT / 'README.zh-CN.md',
        '## 包含的 53 个免费技能清单',
        '## 相关链接与支持',
        zh_body,
    )
    validate(zh_text, catalog_skills, manifest_by_slug, zh=True, label='README.zh-CN.md')

    print(f'PASS: Built & validated README.md and README.zh-CN.md ({len(catalog_skills)} cards each, {len(SECTIONS)} sections, 3-col grids).')


if __name__ == '__main__':
    main()
