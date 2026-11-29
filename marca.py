#!/usr/bin/env python3
"""marca.py — 29/11/2026, pedido dele (proteção contra cópia): marca DISCRETA «genialtarot.com» no canto
inferior direito dos retratos e quadros do site. Só nos retratos (nunca nas cartas nem nas fotos dele).

O original sem marca fica guardado em ~/imagens-diretorios/sem-marca/<caminho> e a marca é SEMPRE aplicada a
partir dessa cópia: correr duas vezes não põe duas marcas. Uso:
  python3 marca.py                 -> todos os retratos (retratos/, anjos/, quadro da sexta-feira 13)
  python3 marca.py ficheiro ...    -> só esses (ex.: um retrato novo)
Os geradores que fazem retratos novos (retratos.py, gerar-anjos.py) devem chamar isto no fim."""
import sys, os, glob, shutil, json, hashlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SITE = os.path.dirname(os.path.abspath(__file__))
GUARDA = os.path.expanduser("~/imagens-diretorios/sem-marca")
FONTE = os.path.expanduser("~/ceu-quadro/Cinzel.ttf")
TEXTO = "genialtarot.com"
REGISTO = os.path.join(GUARDA, "marcadas.json")   # caminho -> sha1 do ficheiro JÁ marcado
REG = json.load(open(REGISTO)) if os.path.exists(REGISTO) else {}


def sha(f): return hashlib.sha1(open(f, "rb").read()).hexdigest()


def lista():
    fs = glob.glob(f"{SITE}/retratos/*.webp") + glob.glob(f"{SITE}/retratos/*.jpg")
    fs += glob.glob(f"{SITE}/anjos/*.webp") + glob.glob(f"{SITE}/anjos/*.jpg")
    fs += [f"{SITE}/sexta13-gato.webp", f"{SITE}/sexta13-gato-960.webp"]
    return sorted(f for f in fs if os.path.exists(f) and not f.endswith("-og.jpg"))


def marca(f):
    rel = os.path.relpath(f, SITE)
    orig = os.path.join(GUARDA, rel)
    # se o ficheiro já não é o que eu marquei (imagem refeita), é um original novo: guarda-o por cima
    if not os.path.exists(orig) or REG.get(rel) != sha(f):
        os.makedirs(os.path.dirname(orig), exist_ok=True)
        shutil.copy2(f, orig)
    im = Image.open(orig).convert("RGB")
    w, h = im.size
    t = max(11, round(min(w, h) * 0.028))
    fonte = ImageFont.truetype(FONTE, t)
    camada = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(camada)
    x0, y0, x1, y1 = d.textbbox((0, 0), TEXTO, font=fonte)
    m = round(t * 0.9)
    x, y = w - (x1 - x0) - m, h - (y1 - y0) - m - y0
    sombra = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sombra).text((x, y), TEXTO, font=fonte, fill=(0, 0, 0, 150))
    sombra = sombra.filter(ImageFilter.GaussianBlur(max(1, t / 8)))
    d.text((x, y), TEXTO, font=fonte, fill=(255, 236, 180, 150))
    out = Image.alpha_composite(Image.alpha_composite(im.convert("RGBA"), sombra), camada).convert("RGB")
    if f.endswith(".webp"):
        out.save(f, quality=84, method=6)
    else:
        out.save(f, quality=86, optimize=True, progressive=True)
    REG[rel] = sha(f)


if __name__ == "__main__":
    fs = [os.path.abspath(a) for a in sys.argv[1:]] or lista()
    for f in fs:
        marca(f)
    json.dump(REG, open(REGISTO, "w"), indent=0)
    print(f"marca: {len(fs)} imagens com «{TEXTO}» (originais em {GUARDA})")
