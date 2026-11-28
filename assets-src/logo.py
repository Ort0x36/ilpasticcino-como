"""Logo do Il Pasticcino redesenhado em vetor, no sistema de coordenadas da arte original (docs/ig/02-hd.jpg).
Letras convertidas em curvas com fontTools (Cormorant Garamond 520 para PASTICCINO, Pinyon Script para "Il",
Karla 300 para os nomes pequenos), anel afinando nas pontas como no original, bignè desenhado à mão.
As fontes .ttf ficam fora do repositório; o resultado vai pronto em logo_svg.py (gerado por este script).
Uso: python3 assets-src/logo.py <pasta-com-ttfs>"""
import math, pathlib, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.varLib.instancer import instantiateVariableFont
HERE = pathlib.Path(__file__).resolve().parent
F = pathlib.Path(sys.argv[1])

def font(name, wght=None):
    f = TTFont(F / name)
    if wght and "fvar" in f: f = instantiateVariableFont(f, {"wght": wght})
    return f

def r1(s):
    import re
    return re.sub(r"-?\d+\.\d+", lambda m: f"{float(m.group()):.1f}".rstrip("0").rstrip("."), s)

def text_path(f, txt, cap, x_center, baseline, width=None, x_left=None):
    gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f["head"].unitsPerEm
    capH = getattr(f["OS/2"], "sCapHeight", 0) or upm * .7
    s = cap / capH
    names = [cmap[ord(c)] for c in txt]
    adv = [gs[n].width * s for n in names]
    nat = sum(adv)
    ls = 0 if width is None else (width - nat) / max(1, len(txt) - 1)
    total = nat + ls * (len(txt) - 1)
    x = x_left if x_left is not None else x_center - total / 2
    pen = SVGPathPen(gs)
    for n, a in zip(names, adv):
        gs[n].draw(TransformPen(pen, (s, 0, 0, -s, x, baseline)))
        x += a + ls
    return r1(pen.getCommands())

def ring():
    cx, cy = 517.5, 109.5
    a0, a1 = math.radians(112), math.radians(369)
    N = 70; out = []; inn = []
    for i in range(N + 1):
        t = i / N; a = a0 + (a1 - a0) * t
        r = 88 - 7 * (1 - t) ** 3
        w = .45 + 4.6 * max(0.0, math.sin(math.pi * t)) ** .7 * (1 - .45 * t)
        out.append((cx + (r + w / 2) * math.cos(a), cy + (r + w / 2) * math.sin(a)))
        inn.append((cx + (r - w / 2) * math.cos(a), cy + (r - w / 2) * math.sin(a)))
    pts = out + inn[::-1]
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"

FOGLIA = ("M388 241.6H498V242.6H388ZM537 241.6H637V242.6H537Z"
          "M517.5 247.5C514 245 513 240 517.5 234.5C522 240 521 245 517.5 247.5Z"
          "M516 247.5C511 247.5 507 245 505.5 240C511 239.5 515 242.5 516 247.5Z"
          "M519 247.5C524 247.5 528 245 529.5 240C524 239.5 520 242.5 519 247.5Z")

BIGNE = '''<g class="bigne">
<path style="fill:var(--b-bun,#c98a45)" d="M470 152C468 136 482 126 518 126C554 126 570 136 568 152C566 170 548 181 519 181C490 181 472 170 470 152Z"/>
<path style="fill:var(--b-bun2,#9c5e28);opacity:.6" d="M474 160C484 174 500 179 519 179C540 179 556 173 565 160C556 168 540 172 519 172C499 172 484 168 474 160Z"/>
<path style="fill:var(--b-ciok,#4b2a17)" d="M468 135C470 118 492 110 519 110C547 110 568 118 570 135C571 143 566 146 563 143C561 151 556 152 554 146C551 157 544 157 543 148C539 152 533 151 531 146C528 156 520 157 518 147C514 152 507 151 505 146C501 154 494 154 493 147C489 150 484 149 483 144C480 151 473 151 473 143C469 144 467 140 468 135Z"/>
<path style="fill:var(--b-ciok2,#74452a)" d="M480 124C490 116 505 113 519 113C536 113 551 117 559 124C549 120 535 118 519 118C503 118 490 120 480 124Z"/>
<path style="fill:var(--b-crema,#f0d7a6)" d="M482 113C478 104 486 96 497 94C503 89 511 88 519 88C530 88 538 90 543 94C553 96 559 104 556 113C552 120 537 123 519 123C500 123 486 120 482 113Z"/>
<path style="fill:var(--b-crema2,#cfa96c)" d="M484 108C496 113 520 112 553 105C550 112 530 117 505 116C495 115 488 113 484 108ZM494 98C506 101 525 100 545 96C540 101 525 104 510 104C502 104 497 102 494 98Z"/>
<path style="fill:var(--b-top,#b47c47)" d="M497 92C494 84 500 78 507 75C505 68 509 61 514 57C515 54 517 52 519 52C526 58 534 64 534 71C543 74 549 81 547 90C540 96 528 97 519 97C508 97 500 96 497 92Z"/>
<path style="fill:var(--b-top2,#7a4a26)" d="M500 86C512 88 528 84 545 80C544 85 530 90 512 91C506 91 502 89 500 86ZM507 74C516 75 526 71 534 66C534 71 524 77 512 77C509 77 508 76 507 74ZM514 59C519 61 524 60 528 58C526 62 521 64 517 63Z"/>
</g>'''

cg = font("CormorantGaramond%5Bwght%5D.ttf", 520)
pin = font("PinyonScript-Regular.ttf")
ka = font("Karla%5Bwght%5D.ttf", 300)
P = {
 "RING": ring(),
 "IL": text_path(pin, "Il", 34, 0, 189, x_left=356),
 "NOME": text_path(cg, "PASTICCINO", 36.5, 512.5, 228.5, width=325),
 "FOGLIA": FOGLIA,
 "BIGNE": BIGNE,
 "AF": text_path(ka, "ALESSANDRO FRESCA", 13.5, 512.5, 272, width=245),
 "PA": text_path(ka, "PASTICCERIA D'AUTORE", 8.5, 511.5, 289, width=178),
}
(HERE / "logo_svg.py").write_text("# gerado por logo.py\nP = " + repr(P) + "\n")
print({k: len(v) for k, v in P.items()})
