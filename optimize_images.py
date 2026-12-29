#!/usr/bin/env python3
"""Speed: recompress embedded raster images inside SVG wrappers (same URLs,
same display size, no look change) and generate small blog-card thumbnails.
Featured 1200x600 -> WebP q72; thumbs 480x240 -> WebP q58."""
import base64, io, os, re
from PIL import Image

OUT = os.path.dirname(os.path.abspath(__file__))
DATA_RE = re.compile(r'data:image/(\w+);base64,([A-Za-z0-9+/=]+)')

def _decode(svg_text):
    m = DATA_RE.search(svg_text)
    if not m:
        return None
    try:
        return Image.open(io.BytesIO(base64.b64decode(m.group(2)))).convert('RGB')
    except Exception:
        return None

def _encode_svg(im, w, h, quality):
    if im.size != (w, h):
        im = im.resize((w, h), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, 'WEBP', quality=quality, method=6)
    b64 = base64.b64encode(buf.getvalue()).decode()
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
            f'width="{w}" height="{h}"><image href="data:image/webp;base64,{b64}" '
            f'width="{w}" height="{h}"/></svg>')

def optimize_featured(path):
    """Recompress a 1200x600 embedded-raster SVG in place if it saves >15%."""
    if not os.path.exists(path) or os.path.getsize(path) < 60000:
        return 0
    im = _decode(open(path).read())
    if im is None or im.size[0] < 1000:
        return 0
    new = _encode_svg(im, 1200, 600, 72)
    old = os.path.getsize(path)
    if len(new) < old * 0.85:
        open(path, 'w').write(new)
        return old - len(new)
    return 0

def make_thumb(featured_path, thumb_path):
    """Create/refresh a 480x240 thumb SVG from a featured embedded-raster SVG."""
    if not os.path.exists(featured_path):
        return 0
    im = _decode(open(featured_path).read())
    if im is None:
        return 0
    new = _encode_svg(im, 480, 240, 58)
    if os.path.exists(thumb_path) and os.path.getsize(thumb_path) <= len(new):
        return 0
    os.makedirs(os.path.dirname(thumb_path), exist_ok=True)
    old = os.path.getsize(thumb_path) if os.path.exists(thumb_path) else 0
    open(thumb_path, 'w').write(new)
    return old - len(new)

def optimize_all(posts=None):
    saved = 0
    img_dir = os.path.join(OUT, 'images')
    for name in os.listdir(img_dir):
        if name.endswith('.svg'):
            saved += optimize_featured(os.path.join(img_dir, name))
    if posts:
        for p in posts:
            feat = os.path.join(OUT, p['image'].lstrip('/'))
            thumb = os.path.join(img_dir, 'thumbs', p['slug'] + '.svg')
            # only raster featured images get thumbs; logo SVGs stay as-is
            if os.path.exists(feat) and _decode(open(feat).read()) is not None:
                make_thumb(feat, thumb)
    return saved

if __name__ == '__main__':
    print('saved bytes:', optimize_all())
