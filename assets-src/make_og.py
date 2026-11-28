"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py
Logo redesenhado grande, frase do que é, foto real do panettone (Instagram) e 2 selos verdadeiros. JPEG abaixo de 300 KB."""
import pathlib, sys
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri()
sys.path.insert(0, str(HERE))
from logo_svg import P as L
O = 'style="fill:#d9b97f"'
LOGO = (f'<svg viewBox="346 16 334 280" style="width:400px;display:block"><path {O} d="{L["RING"]}"/><path {O} d="{L["IL"]}"/><path {O} d="{L["NOME"]}"/>'
        f'<path {O} d="{L["FOGLIA"]}"/><path {O} d="{L["AF"]}"/><path {O} d="{L["PA"]}"/>{L["BIGNE"]}</svg>')
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Corben&family=Karla:wght@500;700&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}} body{{width:1200px;height:630px;overflow:hidden;font-family:Karla,sans-serif;
background:radial-gradient(110% 100% at 80% 30%,#1f4a39 0%,#0f2b20 55%,#0a1f17 100%);color:#f6efe4;position:relative}}
.sx{{position:absolute;left:70px;top:44px;width:560px}}
h1{{font-family:Corben,serif;font-weight:400;font-size:44px;line-height:1.15;color:#e8cf9e;margin:22px 0 22px}}
.sel{{display:flex;gap:12px}} .sel span{{border:2px solid rgba(232,207,158,.55);border-radius:999px;padding:9px 18px;font-weight:700;font-size:21px;color:#f6efe4}}
.foto{{position:absolute;right:70px;top:48px;width:420px;height:534px;border-radius:220px 220px 26px 26px;overflow:hidden;border:4px solid rgba(201,164,106,.7);box-shadow:0 30px 60px rgba(0,0,0,.45)}}
.foto img{{width:100%;height:100%;object-fit:cover;object-position:50% 60%}}
.anello{{position:absolute;right:30px;top:12px;width:500px;height:500px;border-radius:50%;border:3px solid #c9a46a;clip-path:inset(0 0 45% 50%)}}
</style></head><body>
<div class="sx">{LOGO}<h1>Panettoni artigianali, torte<br>e pasticceria a Como</h1>
<div class="sel"><span>4,4 su Google</span><span>Via Oltrecolle 41</span></div></div>
<div class="foto"><img src="{IMG}/panettone.jpg"></div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=86); b.close()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
