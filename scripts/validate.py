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
for marketplace in [ROOT / '.claude-plugin/marketplace.json', ROOT / '.cursor-plugin/marketplace.json', ROOT / '.agents/plugins/marketplace.json', ROOT / '.grok-plugin/marketplace.json']:
    data = json.loads(marketplace.read_text())
    for plugin in data['plugins']:
        if not (ROOT / plugin['source']).is_dir():
            errors.append(f'{marketplace}: missing plugin {plugin["source"]}')
for plugin_root in sorted((ROOT / 'plugins').iterdir()):
    if not plugin_root.is_dir():
        continue
    manifest = json.loads((plugin_root / 'plugin.json').read_text())
    mcp = json.loads((plugin_root / 'mcp.json').read_text())
    cursor = json.loads((plugin_root / '.cursor-plugin/plugin.json').read_text())
    if manifest.get('$schema') != 'https://agent-plugins.org/schemas/1.0.0/plugin.schema.json' or manifest.get('name') != plugin_root.name:
        errors.append(f'{plugin_root}: invalid portable plugin manifest')
    if mcp.get('$schema') != 'https://agent-plugins.org/schemas/1.0.0/mcp.schema.json':
        errors.append(f'{plugin_root}: invalid portable MCP schema')
    for server in mcp.get('mcpServers', {}).values():
        if server.get('type') != 'streamable-http' or not server.get('url', '').startswith('https://'):
            errors.append(f'{plugin_root}: invalid portable MCP endpoint')
    if not (plugin_root / cursor.get('mcpServers', '')).is_file():
        errors.append(f'{plugin_root}: missing Cursor MCP configuration')
    interface = manifest.get('extensions', {}).get('com.openai', {}).get('interface', {})
    if len(interface.get('shortDescription', '')) > 30:
        errors.append(f'{plugin_root}: short description exceeds 30 characters')
    for key in ('logo', 'composerIcon'):
        if not (plugin_root / interface.get(key, '')).is_file():
            errors.append(f'{plugin_root}: missing {key} asset')
index = json.loads((ROOT / '.grok-plugin/plugin-index.json').read_text())
for plugin_name, plugin in index.get('plugins', {}).items():
    expected = {p.parent.name for p in (ROOT / 'plugins' / plugin_name / 'skills').glob('*/SKILL.md')}
    listed = {p['name'] for p in plugin['components']['skills']}
    if expected != listed:
        errors.append(f'Grok plugin index for {plugin_name} is out of date')
for document in [ROOT / 'README.md', *ROOT.glob('plugins/*/skills/*/references/workflow.md')]:
    for path in re.findall(r'\]\(([^)]+)\)', document.read_text()):
        if not path.startswith(('http:', 'https:', '#', 'mailto:')) and not (document.parent / path.split('#')[0]).exists():
            errors.append(f'{document}: broken local link {path}')
if errors:
    print('\n'.join(errors), file=sys.stderr)
    sys.exit(1)
print(f'Validated {len(skills)} skills, JSON manifests, marketplace paths, and documentation links.')
