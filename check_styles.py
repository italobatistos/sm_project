import re, glob

defined_styles = set()
for f in glob.glob('game/**/*.rpy', recursive=True):
    with open(f, 'r', encoding='utf-8') as fh:
        for line in fh:
            s = line.strip()
            if s.startswith('##'): continue
            m = re.match(r'^style\s+(\w+)', s)
            if m: defined_styles.add(m.group(1))

used_styles = set()
for f in glob.glob('game/**/*.rpy', recursive=True):
    with open(f, 'r', encoding='utf-8') as fh:
        for line in fh:
            s = line.strip()
            if s.startswith('##'): continue
            for m in re.findall(r'style\s+"(\w+)"', s):
                used_styles.add(m)
            for m in re.findall(r'is\s+(\w+)', s):
                used_styles.add(m)

missing = used_styles - defined_styles
for s in sorted(missing):
    print(f'MISSING style: {s}')
