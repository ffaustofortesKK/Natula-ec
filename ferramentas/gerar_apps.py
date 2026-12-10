#!/usr/bin/env python3
"""Gera as páginas instaláveis (PWA) das apps Caixa, Administrador e Stock
a partir do index.html principal, com manifesto, service worker e ícones.
Correr sempre que o index.html mudar:  python3 ferramentas/gerar_apps.py
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APPS = {
    "caixa": {"nome": "Natula-ec Caixa", "curto": "Caixa", "rotulo": "CAIXA", "cor": "#3b1631"},
    "admin": {"nome": "Natula-ec Administrador", "curto": "Admin", "rotulo": "ADMIN", "cor": "#5c3317"},
    "stock": {"nome": "Natula-ec Stock", "curto": "Stock", "rotulo": "STOCK", "cor": "#2d6a2f"},
    "loja": {"nome": "Natula-ec Loja", "curto": "Natula-ec", "rotulo": "LOJA", "cor": "#7b2d5c"},
}
OURO = (243, 210, 122)
FONTE = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
FONTE2 = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def hexrgb(h):
    h = h.lstrip("#"); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

def icone(cfg, tam, maskable=False, redondo=False):
    esc = 4; T = tam * esc
    im = Image.new("RGBA", (T, T), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    fundo = hexrgb(cfg["cor"])
    if maskable:
        d.rectangle([0, 0, T, T], fill=fundo)
    elif redondo:
        d.ellipse([0, 0, T - 1, T - 1], fill=fundo)
    else:
        d.rounded_rectangle([0, 0, T - 1, T - 1], radius=int(T * .22), fill=fundo)
    zona = .62 if maskable else .8          # área segura
    cx = T / 2
    fN = ImageFont.truetype(FONTE, int(T * zona * .62))
    bN = d.textbbox((0, 0), "N", font=fN)
    yN = T * (.5 - zona * .1) - (bN[3] + bN[1]) / 2
    d.text((cx - (bN[2] + bN[0]) / 2, yN), "N", font=fN, fill=OURO)
    fR = ImageFont.truetype(FONTE2, int(T * zona * .15))
    bR = d.textbbox((0, 0), cfg["rotulo"], font=fR)
    yR = T * (.5 + zona * .3) - (bR[3] + bR[1]) / 2
    d.text((cx - (bR[2] + bR[0]) / 2, yR), cfg["rotulo"], font=fR, fill=(255, 255, 255))
    return im.resize((tam, tam), Image.LANCZOS)

SW = """const C='natula-%s-v2';
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(['./','./manifest.webmanifest','./icon-192.png'])).catch(()=>{}));self.skipWaiting()});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n!==C&&n.startsWith('natula-%s')).map(n=>caches.delete(n)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const r=e.request;if(r.mode!=='navigate')return;
 e.respondWith(fetch(r).then(res=>{const cp=res.clone();caches.open(C).then(c=>c.put('./',cp));return res}).catch(()=>caches.match('./')))});
"""

def main():
    base = open(os.path.join(RAIZ, "index.html"), encoding="utf-8").read()
    assert '<html lang="pt">' in base and "</head>" in base
    for chave, cfg in APPS.items():
        pasta = os.path.join(RAIZ, chave); os.makedirs(pasta, exist_ok=True)
        html = base.replace('<html lang="pt">', f'<html lang="pt" data-app="{chave}">', 1)
        cabeca = (f'<link rel="manifest" href="manifest.webmanifest">\n'
                  f'<meta name="theme-color" content="{cfg["cor"]}">\n'
                  f'<link rel="icon" href="icon-192.png">\n<link rel="apple-touch-icon" href="apple-touch-icon.png">\n'
                  f'<meta name="apple-mobile-web-app-capable" content="yes">\n<meta name="mobile-web-app-capable" content="yes">\n'
                  f'<meta name="apple-mobile-web-app-title" content="{cfg["curto"]}">\n'
                  f'<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">\n'
                  "<script>if('serviceWorker' in navigator)addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}))</script>\n")
        html = html.replace("</head>", cabeca + "</head>", 1)
        html = html.replace("<title>Natula-ec</title>", f"<title>{cfg['nome']}</title>", 1)
        open(os.path.join(pasta, "index.html"), "w", encoding="utf-8").write(html)
        man = {"id": f"./?app={chave}", "name": cfg["nome"], "short_name": cfg["curto"], "lang": "pt",
               "start_url": "./", "scope": "./", "display": "standalone", "orientation": "any",
               "background_color": "#faf6ef", "theme_color": cfg["cor"],
               "icons": [{"src": "icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
                         {"src": "icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
                         {"src": "icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]}
        json.dump(man, open(os.path.join(pasta, "manifest.webmanifest"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        open(os.path.join(pasta, "sw.js"), "w").write(SW % (chave, chave))
        icone(cfg, 192).save(os.path.join(pasta, "icon-192.png"))
        icone(cfg, 512).save(os.path.join(pasta, "icon-512.png"))
        icone(cfg, 512, maskable=True).save(os.path.join(pasta, "icon-maskable-512.png"))
        icone(cfg, 180, maskable=True).convert("RGB").save(os.path.join(pasta, "apple-touch-icon.png"))
        # ícones da app Android (se a pasta do projeto existir)
        andr = sys.argv[1] if len(sys.argv) > 1 else None
        if andr:
            for dens, px in {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}.items():
                dr = os.path.join(andr, "app", "src", chave, "res", f"mipmap-{dens}"); os.makedirs(dr, exist_ok=True)
                icone(cfg, px).save(os.path.join(dr, "ic_launcher.png"))
                icone(cfg, px, redondo=True).save(os.path.join(dr, "ic_launcher_round.png"))
        print("ok", chave)

if __name__ == "__main__":
    main()
