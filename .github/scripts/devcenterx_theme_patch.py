import pathlib

p = pathlib.Path('index.html')
raw = p.read_bytes().decode('utf-8')
if raw.startswith('+<!DOCTYPE'):
    raw = raw[1:]
if 'devcenterx-theme.css' not in raw:
    nl = '\r\n' if '\r\n' in raw else '\n'
    tag = (
        f'    <meta name="theme-color" content="#0a0f16" media="(prefers-color-scheme: dark)">{nl}'
        f'    <meta name="theme-color" content="#eef1f4" media="(prefers-color-scheme: light)">{nl}'
        f'    <link rel="stylesheet" href="devcenterx-theme.css">{nl}'
    )
    if '</head>' in raw:
        raw = raw.replace('</head>', tag + '</head>', 1)
    else:
        raw = raw.replace('<body>', '<body>' + nl + tag, 1)
p.write_bytes(raw.encode('utf-8'))
print('patched index.html')
