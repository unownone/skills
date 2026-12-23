#!/usr/bin/env python3
"""Check catalog discovery, metadata, and local references without dependencies."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
errors = []
skills = sorted(ROOT.glob('plugins/*/skills/*/SKILL.md'))
if not skills:
    errors.append('No skills found')
seen = set()
for skill in skills:
    text = skill.read_text(encoding='utf-8')
    match = re.match(r'\A---\n(.*?)\n---\n', text, re.S)
    if not match:
        errors.append(f'{skill}: missing frontmatter')
        continue
    fields = dict(re.findall(r'^([a-z-]+):\s*(.+)$', match.group(1), re.M))
    name, description = fields.get('name', ''), fields.get('description', '')
    if name != skill.parent.name or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name):
        errors.append(f'{skill}: invalid or mismatched name')
    if name in seen:
        errors.append(f'{skill}: duplicate skill name')
    seen.add(name)
    if not description or len(description) > 1024:
        errors.append(f'{skill}: invalid description')
    if not (skill.parent / 'references/workflow.md').is_file():
        errors.append(f'{skill}: missing workflow reference')
for file in ROOT.rglob('*.json'):
    try:
        json.loads(file.read_text(encoding='utf-8'))
    except (ValueError, OSError) as exc:
        errors.append(f'{file}: {exc}')
for marketplace in [ROOT / '.claude-plugin/marketplace.json', ROOT / '.cursor-plugin/marketplace.json']:
    data = json.loads(marketplace.read_text())
    for plugin in data['plugins']:
        if not (ROOT / plugin['source']).is_dir():
            errors.append(f'{marketplace}: missing plugin {plugin["source"]}')
for document in [ROOT / 'README.md', *ROOT.glob('plugins/*/skills/*/references/workflow.md')]:
    for path in re.findall(r'\]\(([^)]+)\)', document.read_text()):
        if not path.startswith(('http:', 'https:', '#', 'mailto:')) and not (document.parent / path.split('#')[0]).exists():
            errors.append(f'{document}: broken local link {path}')
if errors:
    print('\n'.join(errors), file=sys.stderr)
    sys.exit(1)
print(f'Validated {len(skills)} skills, JSON manifests, marketplace paths, and documentation links.')
