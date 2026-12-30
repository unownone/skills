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
    data = json.loads(marketplace.read_text(encoding='utf-8'))
    for plugin in data['plugins']:
        if not (ROOT / plugin['source']).is_dir():
            errors.append(f'{marketplace}: missing plugin {plugin["source"]}')
claude_marketplace = ROOT / '.claude-plugin/marketplace.json'
claude_data = json.loads(claude_marketplace.read_text(encoding='utf-8'))
claude_name = claude_data.get('name', '')
if not isinstance(claude_name, str) or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', claude_name):
    errors.append(f'{claude_marketplace}: name must be non-empty kebab-case')
claude_owner = claude_data.get('owner')
if not isinstance(claude_owner, dict) or not isinstance(claude_owner.get('name'), str) or not claude_owner['name'].strip():
    errors.append(f'{claude_marketplace}: owner.name must be non-empty')
claude_description = claude_data.get('description')
if not isinstance(claude_description, str) or not claude_description.strip():
    errors.append(f'{claude_marketplace}: description must be non-empty')
for plugin in claude_data.get('plugins', []):
    source = plugin.get('source', '')
    if not isinstance(source, str) or not source.startswith('./') or '..' in source.split('/'):
        errors.append(f'{claude_marketplace}: plugin source must start with ./ and omit .. ({source!r})')
        continue
    plugin_dir = ROOT / source
    if not plugin_dir.is_dir():
        continue
    claude_plugin_path = plugin_dir / '.claude-plugin/plugin.json'
    if not claude_plugin_path.is_file():
        errors.append(f'{claude_marketplace}: missing .claude-plugin/plugin.json for {source}')
    else:
        claude_plugin = json.loads(claude_plugin_path.read_text(encoding='utf-8'))
        if plugin.get('name') != claude_plugin.get('name'):
            errors.append(f'{claude_marketplace}: plugin name {plugin.get("name")!r} does not match {claude_plugin_path} ({claude_plugin.get("name")!r})')
        if 'version' in claude_plugin and 'version' in plugin:
            errors.append(f'{claude_marketplace}: plugin {plugin.get("name")!r} duplicates version from {claude_plugin_path}')
    for entry in plugin_dir.rglob('*'):
        if entry.is_symlink():
            errors.append(f'{plugin_dir}: contains symlink {entry.relative_to(ROOT)}')
        if entry.is_dir() and entry.name == 'bin':
            errors.append(f'{plugin_dir}: contains disallowed bin/ directory {entry.relative_to(ROOT)}')
for mcp_file in sorted(ROOT.glob('plugins/*/.mcp.json')):
    claude_mcp = json.loads(mcp_file.read_text(encoding='utf-8'))
    servers = claude_mcp.get('mcpServers')
    if not isinstance(servers, dict) or not servers:
        errors.append(f'{mcp_file}: mcpServers must be a non-empty object')
        continue
    for server_name, server in servers.items():
        if not isinstance(server, dict):
            errors.append(f'{mcp_file}: server {server_name!r} must be an object')
            continue
        server_type = server.get('type')
        if server_type not in ('http', 'sse', 'streamable-http', 'stdio'):
            errors.append(f'{mcp_file}: server {server_name!r} has invalid type {server_type!r}')
        elif server_type in ('http', 'sse', 'streamable-http'):
            url = server.get('url', '')
            if not isinstance(url, str) or not url.startswith('https://'):
                errors.append(f'{mcp_file}: remote server {server_name!r} must use an https:// url')
skills_sh = json.loads((ROOT / 'skills.sh.json').read_text(encoding='utf-8'))
listed_skill_paths = {Path(p) for p in skills_sh.get('paths', []) if isinstance(p, str)}
for skill_dir in sorted(ROOT.glob('plugins/*/skills')):
    if skill_dir.is_dir() and skill_dir.relative_to(ROOT) not in listed_skill_paths:
        errors.append(f'skills.sh.json: missing ./{skill_dir.relative_to(ROOT).as_posix()}')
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
