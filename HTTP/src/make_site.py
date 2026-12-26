from pathlib import Path
import random
root=Path(__file__).parent/'site'
root.mkdir(exist_ok=True)
rng=random.Random(12)
# CSS and SVG resources; same page for both protocols.
styles=[]
for i in range(12):
    # deterministic, compressible/incompressible mixed content
    colors=['#'+''.join(rng.choices('0123456789abcdef',k=6)) for _ in range(1800)]
    css='\n'.join(f'.item{i}-{j} {{color:{c};}}' for j,c in enumerate(colors))
    (root/f'asset{i}.css').write_text(css)
    styles.append(f'<link rel="stylesheet" href="asset{i}.css">')
(root/'index.html').write_text('<!doctype html><html><head><meta charset="utf-8"><title>HTTP comparison</title>'+''.join(styles)+'</head><body><h1>HTTP/2 and HTTP/3 test page</h1><p>12 identical resources in both tests.</p></body></html>')
