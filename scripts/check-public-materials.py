from pathlib import Path
import re
root = Path('.')
allowed_roots = {'README.md', 'README.it.md', 'SECURITY.md'}
files = [p for p in root.rglob('*') if p.is_file() and '.git' not in p.parts]
for p in files:
    rel = p.as_posix()
    assert rel in allowed_roots or (rel.startswith('docs/') and p.suffix == '.md') or rel == 'scripts/check-public-materials.py' or rel == '.github/workflows/public-materials.yml', f'Unexpected public file: {rel}'
    text = p.read_text()
    patterns = [r'gh[pousr]_' + r'[A-Za-z0-9]{30,}', r'github_pat_' + r'[A-Za-z0-9_]{40,}', r'-----BEGIN ' + r'(?:RSA |EC |OPENSSH )?PRIVATE KEY-----', r'https?://' + r'[a-z0-9-]+[.]supabase[.]co', r'/Users/' + r'[a-z][^\\s]+']
    assert not any(re.search(x, text, re.I) for x in patterns), f'Sensitive pattern: {rel}'
print(f'Public documentation verified: {len(files)} files; no runtime source or binary assets.')
