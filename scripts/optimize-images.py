"""Generate responsive WebP variants from the retained original assets.
Run once when replacing the exported site bundle. Requires Pillow.
"""
from pathlib import Path
from PIL import Image
from hashlib import sha256
import json, re

root = Path(__file__).resolve().parent.parent
out = root / '__l5e/optimized'
out.mkdir(parents=True, exist_ok=True)
metadata = {}
for path in sorted((root / '__l5e/assets-v1').rglob('*')):
    if path.suffix.lower() not in ('.png', '.webp'):
        continue
    image = Image.open(path).convert('RGBA')
    width, height = image.size
    name = path.name.lower()
    if name.startswith(('icon-', 'step-')):
        widths = [96]
    elif 'avatars' in name:
        widths = [280, width]
    else:
        widths = sorted(set([min(width, n) for n in (480, 768, 1200)]))
    variants = []
    for size in widths:
        resized = image.resize((size, round(height * size / width)), Image.Resampling.LANCZOS)
        temp = out / 'working.webp'
        resized.save(temp, 'WEBP', quality=84 if 'carrocel' in str(path) else 80, method=4, alpha_quality=100)
        digest = sha256(temp.read_bytes()).hexdigest()[:12]
        slug = re.sub(r'[^a-zA-Z0-9_-]+', '-', path.stem)
        dest = out / f'{slug}-{size}-{digest}.webp'
        temp.replace(dest)
        variants.append({'url': '/' + dest.relative_to(root).as_posix(), 'width': size, 'bytes': dest.stat().st_size})
    metadata['/' + path.relative_to(root).as_posix()] = {'width': width, 'height': height, 'variants': variants}
(root / 'scripts/image-metadata.json').write_text(json.dumps(metadata, ensure_ascii=False, indent=2))
index = root / 'index.html'
html = index.read_text()
bundle_path = root / re.search(r'src="(/assets/[^\"]+\.js)"', html).group(1).lstrip('/')
bundle = bundle_path.read_text()
assert '__cibOptimizedImage' not in bundle, 'Bundle already optimized; do not patch twice.'
count = bundle.count('g.jsx("img",{')
assert count > 10, 'Unexpected export: verify image JSX before applying.'
bundle = bundle.replace('g.jsx("img",{', 'g.jsx(__cibOptimizedImage,{')
runtime = (root / 'scripts/image-component.js').read_text()
bundle = 'const __cibImageMetadata=' + json.dumps(metadata, ensure_ascii=False, separators=(',', ':')) + ';\n' + runtime + '\n' + bundle
name = f'index-{sha256(bundle.encode()).hexdigest()[:12]}.js'
new_path = bundle_path.with_name(name)
new_path.write_text(bundle)
html = html.replace(bundle_path.name, name)
hero = metadata['/__l5e/assets-v1/mockups/01_Mockup_Principal_Sem_Fundo.webp']
srcset = ', '.join(f"{v['url']} {v['width']}w" for v in hero['variants'])
preload = f'<link rel="preload" as="image" href="{hero["variants"][-1]["url"]}" imagesrcset="{srcset}" imagesizes="(max-width: 767px) calc(100vw - 40px), 600px" fetchpriority="high">'
html = html.replace('<meta charset="UTF-8" />', '<meta charset="UTF-8" />\n    ' + preload)
index.write_text(html)
bundle_path.unlink()
print(f'Optimized {len(metadata)} image assets; updated {count} image render sites.')
for key in ['/__l5e/assets-v1/mockups/01_Mockup_Principal_Sem_Fundo.webp']:
    original = root / key.lstrip('/')
    print(original.name, 'original bytes:', original.stat().st_size, 'variants:', metadata[key]['variants'])
