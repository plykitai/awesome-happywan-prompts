#!/usr/bin/env python3
"""Shared, fail-closed checks for the distributable working tree (not Git history)."""
import hashlib
import json
import re
import unicodedata
from pathlib import Path

ATTRIBUTION_FIELDS = ('source_type', 'creator_handle', 'source_url', 'via_collection',
                      'license_spdx', 'sample_origin', 'takedown_contact')
ROLES = ['ecommerce_brand', 'content_social_creators', 'designers_product_teams',
         'marketers_growth', 'everyday_personal']
TASKS = [
    ('product_food_commercial', 'Product, Food & Commercial', '商品、食品与商拍'),
    ('ads_posters_thumbnails', 'Ads, Posters & Thumbnails', '广告、海报与封面'),
    ('image_editing_restoration_localization', 'Image Editing, Restoration & Localization', '图片编辑、修复与本地化'),
    ('brand_ui_game_interactive_assets', 'Brand, UI, Game & Interactive Assets', '品牌、界面、游戏与交互素材'),
    ('infographics_explainers', 'Infographics & Explainers', '信息图与知识讲解'),
    ('portrait_fashion_try_on', 'Portrait, Fashion & Try-On', '人像、时尚与试穿'),
    ('creative_art_comics_3d', 'Creative Art, Comics & 3D', '创意艺术、漫画与三维'),
    ('video_multi_step_flows', 'Video & Multi-Step Flows', '视频与多步工作流'),
]
OUTPUTS = ['single_image', 'transparent_layered_svg_perception', 'before_after_edit_tool',
           'video_clip_storyboard', 'multi_step_recipe_agent_skill']


def files(root):
    for path in sorted(root.rglob('*')):
        if '.git' in path.relative_to(root).parts:
            continue
        if path.is_symlink():
            raise ValueError(f'Symlinks are not distributable: {path.relative_to(root)}')
        if path.is_file():
            yield path


def forbidden_matches(content):
    """Escaped policy patterns let the scanner inspect its own source too."""
    normalized = unicodedata.normalize('NFKC', content).casefold()
    patterns = {
        'provider_route': r'f[a]l[.-]ai',
        'decision_193': (
            r'\u4e0d\u51fa\u7247\u4e0d\u6263|\u6ca1\u51fa\u7ed3\u679c\u4e0d\u6263|'
            r'\u4e0d\u51fa\u7ed3\u679c\u4e0d\u6263|\u5931\u8d25\u4e0d\u6263\u8d39|'
            r'\u5931\u8d25\u4e0d\u6263\u5206|\u6ca1\u51fa\u7247\u4e0d\u6263|'
            r'\u4e0d\u6ee1\u610f\u5168\u989d\u9000|'
            r'no\s+(?:result|output|video)\s*[,;:—-]?\s*no\s+(?:charge|credits?|cost)|'
            r'only\s+pay\s+(?:for\s+)?(?:successful|delivered)\s+(?:generations?|results?|outputs?)'
        ),
    }
    return [key for key, pattern in patterns.items() if re.search(pattern, normalized)]


def validate(root, config):
    errors = []
    for path in files(root):
        content = path.read_bytes().decode('utf-8', errors='replace')
        for kind in forbidden_matches(content):
            errors.append(f'{kind}: {path.relative_to(root)}')
    if any(p.is_dir() and p.name == 'skill' and '.git' not in p.parts for p in root.rglob('*')):
        errors.append('Duplicate singular skill directory')
    expected = {f'skills/{slug}/SKILL.md' for slug in config['skills']}
    found = {str(p.relative_to(root)) for p in root.rglob('SKILL.md') if '.git' not in p.parts}
    if found != expected:
        errors.append(f'Skill paths mismatch: {sorted(found ^ expected)}')
    for rel in sorted(found):
        path = root / rel
        content = path.read_text()
        if path.stat().st_size >= 4096:
            errors.append(f'Skill must be <4096 bytes: {rel}')
        # This pack deliberately uses a portable subset of YAML: single-line scalars.
        match = re.match(r'\A---\nname: ([a-z0-9-]{1,64})\ndescription: ([^\n]+)\nlicense: MIT\n---\n', content)
        if not match or match[1] != path.parent.name or len(match[2]) > 1024:
            errors.append(f'Invalid frontmatter/name/description: {rel}')
        elif not re.search('[\u4e00-\u9fff]', match[2]) or not re.search('[A-Za-z]', match[2]):
            errors.append(f'Bilingual triggers missing: {rel}')
        for link in re.findall(r'\]\(([^)]+)\)', content):
            if '://' not in link and not (path.parent / link).is_file():
                errors.append(f'Missing installed skill reference: {rel}: {link}')
        if path.parent.name == 'happywan-prompts':
            for token in ['async_sla', 'reference_media', 'audio_contract', 'Edit 30s',
                          'http_range_vide_soun_probe', 'http_range_vide_only_probe']:
                if token not in content:
                    errors.append(f'Missing video contract {token}: {rel}')
    for rel in ['LICENSE', 'ATTRIBUTION.md', 'TAKEDOWN.md', 'llms.txt', '.clawhubignore',
                'scripts/verify-workflow.yml', 'README.md', 'README.zh-CN.md']:
        if not (root / rel).is_file():
            errors.append(f'Missing required file: {rel}')
    ignore = (root / '.clawhubignore').read_text()
    if 'skills/' in ignore or 'references/' in ignore or 'SKILL.md' in ignore:
        errors.append('ClawHub ignore excludes installable content')
    workflow = (root / 'scripts/verify-workflow.yml').read_text()
    if 'python3 scripts/build_readme.py --check' not in workflow:
        errors.append('CI must run deterministic build --check')
    if list(root.rglob('*.example')):
        errors.append('Inactive example workflow remains')
    for lang in ['README.md', 'README.zh-CN.md']:
        if (root / lang).stat().st_size > 60 * 1024:
            errors.append(f'{lang} exceeds 60KB')
    if 'entries' not in config:
        return errors
    manifest_path = root / 'data/skill-export.json'
    if not manifest_path.is_file():
        errors.append('Missing canonical skill export manifest')
    else:
        for rel, digest in json.loads(manifest_path.read_text())['files'].items():
            path = root / rel
            if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != digest:
                errors.append(f'Canonical skill export drift: {rel}')
    data = json.loads((root / 'data/prompts.json').read_text())
    entries = data['entries']
    try:
        import jsonschema
        schema = json.loads((root / 'data/prompts.schema.json').read_text())
        jsonschema.Draft202012Validator.check_schema(schema)
        for error in jsonschema.Draft202012Validator(schema).iter_errors(data):
            errors.append(f'Schema {list(error.path)}: {error.message}')
    except ImportError:
        errors.append('Install jsonschema==4.23.0 to validate the published schema')
    if any(error.startswith('Schema ') for error in errors):
        return errors
    if data['total_count'] != len(entries) or len({e['id'] for e in entries}) != len(entries):
        errors.append('Invalid entry count or duplicate IDs')
    counts = {key: sum(e['shelf_status'][key] for e in entries)
              for key in ('visual_ready', 'runnable', 'index_eligible', 'public_visible')}
    if data.get('shelf_counts') != counts:
        errors.append('Shelf counts drift')
    for entry in entries:
        eid = entry['id']
        shelf = entry['shelf_status']
        if entry['visual_ready'] != shelf['visual_ready'] or entry['runnable'] != shelf['runnable']:
            errors.append(f'{eid}: shelf projection mismatch')
        can_run = entry['visual_ready'] and entry['runnable']
        if entry['cta_mode'] != ('run_on_plykit' if can_run else 'blueprint_only'):
            errors.append(f'{eid}: CTA eligibility mismatch')
        preview = entry.get('preview_asset')
        if preview and (not preview.startswith('assets/') or '..' in Path(preview).parts or not (root / preview).is_file()):
            errors.append(f'{eid}: preview asset invalid or missing')
        if entry['visual_ready'] and not preview:
            errors.append(f'{eid}: visual without local media')
        attr = entry['attribution']
        if set(attr) != set(ATTRIBUTION_FIELDS) or attr['creator_handle'] != entry['author'] or attr['source_url'] != entry['source_url']:
            errors.append(f'{eid}: attribution contract mismatch')
        if entry['origin'] == 'community' and attr['license_spdx'] == 'MIT':
            errors.append(f'{eid}: cannot infer MIT for a community source')
    return errors
